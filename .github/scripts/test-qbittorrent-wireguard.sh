#!/usr/bin/env bash
# Boots the qBittorrent image with WireGuard off and on, against a throwaway VPN
# server, and checks that nothing leaves the container outside the tunnel.
#
#   .github/scripts/test-qbittorrent-wireguard.sh <image>
#
# The host's kernel needs WireGuard, as Home Assistant OS's has. Everything runs
# on two private Docker networks, which stand in for these:
#
#   lan  172.31.250.0/24  Home Assistant's internal network. The container
#                         under test is .10, a stand-in Supervisor .2, and a
#                         router .254, which the container's default route is
#                         pointed at, as Home Assistant's host would be.
#   wan  10.231.0.0/24    The internet. The router is .254 and masquerades the
#                         LAN behind it, so .254 is the "real" public address.
#                         The VPN server is .10 and masquerades its tunnel, so
#                         .10 is the address traffic through the tunnel leaves
#                         under. .20 answers HTTP with the caller's address.
#
# The VPN server also runs dnsmasq on its tunnel address, 10.13.13.1, which is
# the only resolver that knows echo.test, and answers NAT-PMP there with port
# 41234, as Proton VPN's 10.2.0.1 does.
set -euo pipefail

image="${1:?usage: $0 <image>}"
readonly prefix='qbtwg'
readonly toolbox="${prefix}-toolbox"
work="$(mktemp -d)"
readonly work

failures=0
pass() { echo "  ✓ $*"; }
fail() {
  echo "  ✗ $*"
  failures=$((failures + 1))
}
check() {
  local description="${1}"
  shift
  if "$@" > /dev/null 2>&1; then pass "${description}"; else fail "${description}"; fi
}
check_not() {
  local description="${1}"
  shift
  if "$@" > /dev/null 2>&1; then fail "${description}"; else pass "${description}"; fi
}
# Retries a command for up to the given number of seconds.
wait_for() {
  local seconds="${1}"
  shift
  local deadline=$((SECONDS + seconds))
  until "$@" > /dev/null 2>&1; do
    if [[ ${SECONDS} -ge ${deadline} ]]; then return 1; fi
    sleep 2
  done
}

cleanup() {
  docker rm -f "${prefix}-qbt" "${prefix}-supervisor" "${prefix}-router" \
    "${prefix}-vpn" "${prefix}-echo" > /dev/null 2>&1 || true
  docker network rm "${prefix}-lan" "${prefix}-wan" > /dev/null 2>&1 || true
  # The configuration folder is written by root inside the container.
  docker run --rm -v "${work}:/work" alpine:3.24 rm -rf /work/config /work/data /work/data-fresh /work/data-none \
    > /dev/null 2>&1 || true
  rm -rf "${work}"
}
trap cleanup EXIT

echo 'Preparing the test network'

docker build -q -t "${toolbox}" - > /dev/null << 'DOCKERFILE'
FROM alpine:3.24
RUN apk add --no-cache curl dnsmasq iproute2 iptables python3 tcpdump wireguard-tools-wg
DOCKERFILE

docker network create --subnet 172.31.250.0/24 "${prefix}-lan" > /dev/null
docker network create --subnet 10.231.0.0/24 "${prefix}-wan" > /dev/null

mkdir -p "${work}/bin" "${work}/config" "${work}/data" "${work}/data-fresh" "${work}/data-none"

# Answers bashio as the Supervisor would, with the options in options.json, or
# fails every request as a Supervisor in trouble would when that file says
# error.
cat > "${work}/bin/supervisor.py" << 'PYTHON'
import http.server, json
class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        options = open('/work/options.json').read().strip()
        if options == 'error':
            body = json.dumps({'result': 'error', 'message': 'test'}).encode()
            self.send_response(500)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path == '/addons/self/options/config':
            data = json.loads(options)
        else:
            data = {'ingress_entry': '/api/hassio_ingress/test', 'version': 'test'}
        body = json.dumps({'result': 'ok', 'data': data}).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(body)
    do_POST = do_GET
    def log_message(self, *args): pass
http.server.ThreadingHTTPServer(('0.0.0.0', 80), Handler).serve_forever()
PYTHON

# Answers with the address the request came from.
cat > "${work}/bin/echo.py" << 'PYTHON'
import http.server
class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = (self.client_address[0] + '\n').encode()
        self.send_response(200)
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *args): pass
http.server.ThreadingHTTPServer(('0.0.0.0', 80), Handler).serve_forever()
PYTHON

# NAT-PMP, RFC 6886: the public address, and a mapping to a fixed port. natpmpc
# turns away a private public address, so it is given one that is not, which
# nothing here ever connects to.
cat > "${work}/bin/natpmp.py" << 'PYTHON'
import socket, struct, time
start = time.time()
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(('10.13.13.1', 5351))
while True:
    data, peer = s.recvfrom(64)
    epoch = int(time.time() - start)
    if len(data) >= 2 and data[1] == 0:
        s.sendto(struct.pack('!BBHI4s', 0, 128, 0, epoch, socket.inet_aton('1.2.3.4')), peer)
    elif len(data) >= 12 and data[1] in (1, 2):
        _, op, _, internal, _, lifetime = struct.unpack('!BBHHHI', data[:12])
        s.sendto(struct.pack('!BBHIHHI', 0, 128 + op, 0, epoch, internal, 41234, lifetime), peer)
PYTHON

wg_key() { docker run --rm "${toolbox}" sh -c "${1}"; }
server_key="$(wg_key 'wg genkey')"
client_key="$(wg_key 'wg genkey')"
server_pub="$(docker run --rm -i "${toolbox}" wg pubkey <<< "${server_key}")"
client_pub="$(docker run --rm -i "${toolbox}" wg pubkey <<< "${client_key}")"

docker run -d --name "${prefix}-supervisor" --network "${prefix}-lan" \
  --ip 172.31.250.2 -v "${work}:/work" "${toolbox}" \
  python3 /work/bin/supervisor.py > /dev/null

docker run -d --name "${prefix}-echo" --network "${prefix}-wan" --ip 10.231.0.20 \
  --cap-add NET_ADMIN -v "${work}:/work" "${toolbox}" \
  sh -c 'ip route add 172.31.250.0/24 via 10.231.0.254 && exec python3 /work/bin/echo.py' > /dev/null

docker create --name "${prefix}-router" --network "${prefix}-lan" --ip 172.31.250.254 \
  --cap-add NET_ADMIN --sysctl net.ipv4.ip_forward=1 "${toolbox}" sleep infinity > /dev/null
docker network connect --ip 10.231.0.254 "${prefix}-wan" "${prefix}-router"
docker start "${prefix}-router" > /dev/null
router_wan="$(docker exec "${prefix}-router" sh -c "ip -o -4 address show | awk '/10\\.231\\.0\\.254/ { print \$2 }'")"
router_lan="$(docker exec "${prefix}-router" sh -c "ip -o -4 address show | awk '/172\\.31\\.250\\.254/ { print \$2 }'")"
docker exec "${prefix}-router" iptables -t nat -A POSTROUTING -s 172.31.250.0/24 -o "${router_wan}" -j MASQUERADE

docker run -d --name "${prefix}-vpn" --network "${prefix}-wan" --ip 10.231.0.10 \
  --cap-add NET_ADMIN --sysctl net.ipv4.ip_forward=1 -v "${work}:/work" "${toolbox}" \
  sleep infinity > /dev/null
docker exec -i "${prefix}-vpn" sh -c 'cat > /tmp/wg.conf' << CONF
[Interface]
PrivateKey = ${server_key}
ListenPort = 51820

[Peer]
PublicKey = ${client_pub}
AllowedIPs = 10.13.13.2/32
CONF
docker exec "${prefix}-vpn" sh -c '
  ip link add wg0 type wireguard &&
  wg setconf wg0 /tmp/wg.conf &&
  ip address add 10.13.13.1/24 dev wg0 &&
  ip link set wg0 up &&
  iptables -t nat -A POSTROUTING -s 10.13.13.0/24 -o eth0 -j MASQUERADE'
docker exec -d "${prefix}-vpn" dnsmasq --no-daemon --no-resolv --listen-address=10.13.13.1 \
  --bind-interfaces --address=/echo.test/10.231.0.20 --log-queries --log-facility=/tmp/dns.log
docker exec -d "${prefix}-vpn" python3 /work/bin/natpmp.py

# The provider's file. The PostUp line must never run.
cat > "${work}/config/proton.conf" << CONF
# A comment, as providers write them
[Interface]
PrivateKey = ${client_key}
Address = 10.13.13.2/32
DNS = 10.13.13.1
PostUp = touch /tmp/postup-ran

[Peer]
PublicKey = ${server_pub}
AllowedIPs = 0.0.0.0/0, ::/0
Endpoint = 10.231.0.10:51820
CONF

# Starts the container under test, with its default route through the router,
# the options the stub Supervisor answers with, and /data from the folder named,
# data by default.
start_qbittorrent() {
  echo "${1}" > "${work}/options.json"
  docker rm -f "${prefix}-qbt" > /dev/null 2>&1 || true
  docker run -d --name "${prefix}-qbt" --network "${prefix}-lan" --ip 172.31.250.10 \
    --cap-add NET_ADMIN --add-host supervisor:172.31.250.2 \
    -e SUPERVISOR_TOKEN=test -e QBITTORRENT_IP_CHECK_URL=http://10.231.0.20/ \
    -v "${work}/config:/config" -v "${work}/${2:-data}:/data" \
    --entrypoint /bin/sh "${image}" \
    -c 'ip route replace default via 172.31.250.254 && exec /init' > /dev/null
}
in_qbt() { docker exec "${prefix}-qbt" "$@"; }
# Not a pipe: grep -q stops reading at its first match, and under pipefail the
# SIGPIPE that docker logs then takes would turn a match into a failure.
log_has() { grep -q -F -- "${1}" < <(docker logs "${prefix}-qbt" 2>&1); }
conf() { in_qbt cat /config/qBittorrent/config/qBittorrent.conf; }
api() {
  local key
  key="$(conf | sed -n 's/^WebUI\\APIKey=//p')"
  in_qbt curl -f -s --max-time 5 -H "Authorization: Bearer ${key}" "http://127.0.0.1:8080/api/v2/${1}"
}
pref() { api app/preferences | jq -r ".${1}"; }
egress_ip() { in_qbt curl -f -s --max-time 5 "$@" | tr -d '[:space:]'; }
is() { [[ "$("${@:2}")" == "${1}" ]]; }
webui_up() { in_qbt curl -f -s -o /dev/null --max-time 5 http://127.0.0.1:8080/; }
# Everything the container sent past the router's LAN side during a capture,
# other than to the LAN itself.
egress_packets() {
  docker exec "${prefix}-router" tcpdump -n -r /tmp/capture.pcap \
    'src host 172.31.250.10 and not dst net 172.31.250.0/24' 2> /dev/null
}
start_capture() {
  docker exec "${prefix}-router" rm -f /tmp/capture.pcap
  docker exec -d "${prefix}-router" tcpdump -i "${router_lan}" -n -U -w /tmp/capture.pcap host 172.31.250.10
  sleep 2
}
stop_capture() {
  sleep 2
  docker exec "${prefix}-router" pkill tcpdump || true
  sleep 1
}
# Replies from the web interface to the client beyond the internal network are
# expected, and nothing else but the tunnel.
# qBittorrent's bounding set, which must not hold NET_ADMIN, bit 12.
qbittorrent_lacks_net_admin() {
  local mask
  mask="$(in_qbt sh -c 'grep CapBnd /proc/$(pgrep -x qbittorrent-nox)/status' | awk '{ print $2 }')"
  [[ -n "${mask}" ]] && (((16#${mask} & 0x1000) == 0))
}
container_stopped() { [[ "$(docker inspect -f '{{.State.Running}}' "${prefix}-qbt")" == 'false' ]]; }
only_tunnel_left() {
  local others
  others="$(egress_packets | grep -v -E ' > 10\.231\.0\.10\.51820: UDP| 172\.31\.250\.10\.8080 > ' || true)"
  if [[ -n "${others}" ]]; then
    echo "${others}" | head -n 20 >&2
    return 1
  fi
}

echo
echo 'WireGuard off: the application behaves as it always has'
start_qbittorrent '{"wireguard_enabled": false, "wireguard_port_forwarding": false, "wireguard_proxy": false}'
if wait_for 120 webui_up; then pass 'the web interface answers'; else fail 'the web interface answers'; fi
check_not 'there is no WireGuard interface' in_qbt ip link show wg0
check_not 'there is no kill switch' in_qbt nft list table inet qbittorrent
check 'traffic leaves under the real address' is 10.231.0.254 egress_ip http://10.231.0.20/
check 'qBittorrent is bound to no interface' sh -c "! docker exec ${prefix}-qbt grep -q 'Session\\\\Interface=' /config/qBittorrent/config/qBittorrent.conf"
check 'the default peer port is seeded' sh -c "docker exec ${prefix}-qbt grep -qx 'Session\\\\Port=6881' /config/qBittorrent/config/qBittorrent.conf"
check 'the proxy is not running' sh -c "! docker exec ${prefix}-qbt pgrep tinyproxy"
docker stop "${prefix}-qbt" > /dev/null

echo
echo 'WireGuard on, with port forwarding and the proxy'
start_qbittorrent '{"wireguard_enabled": true, "wireguard_config": "proton.conf", "wireguard_port_forwarding": true, "wireguard_proxy": true}'
if wait_for 90 log_has 'The tunnel is up'; then
  pass 'the tunnel comes up'
else
  fail 'the tunnel comes up'
  docker logs "${prefix}-qbt" 2>&1 | tail -n 60
  exit 1
fi
start_capture
if wait_for 120 webui_up; then pass 'the web interface answers'; else fail 'the web interface answers'; fi
check 'qBittorrent started only after the tunnel' sh -c "docker logs ${prefix}-qbt 2>&1 | awk '/The tunnel is up/ { up = 1 } /Starting qBittorrent/ { exit !up }'"
check 'traffic leaves under the VPN server address' is 10.231.0.10 egress_ip http://10.231.0.20/
check 'DNS is the tunnel resolver alone' sh -c "docker exec ${prefix}-qbt grep '^nameserver' /etc/resolv.conf | grep -qx 'nameserver 10.13.13.1'"
check 'names resolve through the tunnel' is 10.231.0.10 egress_ip http://echo.test/
check 'the VPN server answered the lookup from the tunnel' sh -c "docker exec ${prefix}-vpn grep -q 'echo.test from 10.13.13.2' /tmp/dns.log"
check_not "a lookup through Docker's resolver, outside the tunnel, fails" in_qbt nslookup example.com 127.0.0.11
check_not 'a connection forced out of the uplink is blocked' egress_ip --interface eth0 http://10.231.0.20/
docker exec "${prefix}-qbt" ip rule add pref 50 lookup main
check_not 'with the routing broken, the firewall still blocks' egress_ip http://10.231.0.20/
docker exec "${prefix}-qbt" ip rule del pref 50 lookup main
check_not 'the PostUp line did not run' in_qbt test -e /tmp/postup-ran
check 'qBittorrent is bound to wg0' is wg0 pref current_network_interface
check 'qBittorrent runs without NET_ADMIN' qbittorrent_lacks_net_admin
check 'UPnP and NAT-PMP to the router are off' is false pref upnp
if wait_for 90 is 41234 pref listen_port; then
  pass 'qBittorrent listens on the forwarded port'
else
  fail 'qBittorrent listens on the forwarded port'
  docker logs "${prefix}-qbt" 2>&1 | grep -i -E 'port|nat-pmp|monitor' >&2 || true
  in_qbt natpmpc -g 10.13.13.1 -a 1 0 udp 60 >&2 || true
fi
check 'the web interface answers a client beyond the internal network' docker exec "${prefix}-echo" curl -f -s -o /dev/null --max-time 5 http://172.31.250.10:8080/
if wait_for 30 docker exec "${prefix}-router" curl -f -s --max-time 5 -x http://172.31.250.10:8118 http://10.231.0.20/; then
  check 'the proxy fetches through the tunnel' is 10.231.0.10 sh -c "docker exec ${prefix}-router curl -f -s --max-time 5 -x http://172.31.250.10:8118 http://10.231.0.20/ | tr -d '[:space:]'"
else
  fail 'the proxy answers on the internal network'
fi
stop_capture
if only_tunnel_left; then pass 'nothing left the uplink but the tunnel'; else fail 'nothing left the uplink but the tunnel'; fi
check 'no DNS left the container outside the tunnel' sh -c "! docker exec ${prefix}-router tcpdump -n -r /tmp/capture.pcap 'src host 172.31.250.10 and port 53' 2> /dev/null | grep -q ."
check 'the kill switch drops what it does not allow' sh -c "docker exec ${prefix}-qbt nft list chain inet qbittorrent output | grep -q 'policy drop'"
# Home Assistant OS's kernel has few of the xt extensions that iptables
# matches go through, and the kernels this runs on have them all, so a rule
# that needs one would pass here and fail there. The kill switch is native
# nftables alone, which shows as no xt expression in its table. The JSON is
# read rather than the text, which nft may print in a translated form.
no_xt_expression() {
  in_qbt nft -j list table inet qbittorrent \
    | jq -e '([.. | objects | select(has("chain"))] | length > 0) and ([.. | objects | select(has("xt"))] | length == 0)' > /dev/null
}
check 'the kill switch needs no xt extension' no_xt_expression

echo
echo 'The tunnel drops'
start_capture
docker exec "${prefix}-vpn" ip link set wg0 down
check_not 'nothing reaches the internet' egress_ip http://10.231.0.20/
check_not 'nothing reaches it by name either' egress_ip http://echo.test/
# The monitor waits for a handshake 240 seconds old, and the last one can be
# up to two minutes old when the server stops, so this takes up to six.
if wait_for 480 log_has 'The WireGuard tunnel is down'; then pass 'the monitor reports the tunnel down'; else fail 'the monitor reports the tunnel down'; fi
stop_capture
if only_tunnel_left; then pass 'only the tunnel tried to leave while it was down'; else fail 'only the tunnel tried to leave while it was down'; fi
docker exec "${prefix}-vpn" ip link set wg0 up
if wait_for 300 log_has 'The WireGuard tunnel is back'; then pass 'the monitor reports the tunnel back'; else fail 'the monitor reports the tunnel back'; fi
check 'traffic leaves through the tunnel again' is 10.231.0.10 egress_ip http://10.231.0.20/
docker stop "${prefix}-qbt" > /dev/null

echo
echo 'The options cannot be read, and WireGuard was on: nothing starts'
start_qbittorrent 'error'
if wait_for 60 container_stopped; then pass 'the application stops'; else fail 'the application stops'; fi
check 'the log says why' log_has 'Could not read the wireguard_enabled option'
check_not 'qBittorrent never started' log_has 'Starting qBittorrent'

echo
echo 'WireGuard off again: qBittorrent gets its settings back'
start_qbittorrent '{"wireguard_enabled": false, "wireguard_port_forwarding": false, "wireguard_proxy": false}'
if wait_for 120 webui_up; then pass 'the web interface answers'; else fail 'the web interface answers'; fi
check 'qBittorrent is bound to no interface' sh -c "! docker exec ${prefix}-qbt grep -q 'Session\\\\Interface=' /config/qBittorrent/config/qBittorrent.conf"
check "the API key the application made is gone" sh -c "! docker exec ${prefix}-qbt grep -q 'WebUI\\\\APIKey=' /config/qBittorrent/config/qBittorrent.conf"
check 'the peer port is back to 6881' sh -c "docker exec ${prefix}-qbt grep -qx 'Session\\\\Port=6881' /config/qBittorrent/config/qBittorrent.conf"
check 'traffic leaves under the real address' is 10.231.0.254 egress_ip http://10.231.0.20/

docker stop "${prefix}-qbt" > /dev/null

echo
echo 'The options cannot be read, and WireGuard was off: it starts as before'
start_qbittorrent 'error'
if wait_for 120 webui_up; then pass 'the web interface answers'; else fail 'the web interface answers'; fi
check 'the log says why WireGuard is off' log_has 'WireGuard was off when it last could'
check_not 'there is no WireGuard interface' in_qbt ip link show wg0
docker stop "${prefix}-qbt" > /dev/null

# The Supervisor writes the options to /data/options.json before every start,
# so the first start after WireGuard is turned on still finds it on when the
# API does not answer. A /data of its own stands for that first start.
echo
echo "The API cannot be read on WireGuard's first start, but its file can: the tunnel comes up"
echo '{"wireguard_enabled": true, "wireguard_config": "proton.conf", "wireguard_port_forwarding": false, "wireguard_proxy": false}' \
  > "${work}/data-fresh/options.json"
start_qbittorrent 'error' data-fresh
if wait_for 90 log_has 'The tunnel is up'; then pass 'the tunnel comes up'; else fail 'the tunnel comes up'; fi
if wait_for 120 webui_up; then pass 'the web interface answers'; else fail 'the web interface answers'; fi
check 'traffic leaves under the VPN server address' is 10.231.0.10 egress_ip http://10.231.0.20/
check 'qBittorrent is bound to wg0' sh -c "docker exec ${prefix}-qbt grep -qx 'Session\\\\Interface=wg0' /config/qBittorrent/config/qBittorrent.conf"
docker stop "${prefix}-qbt" > /dev/null

echo
echo 'Neither the API nor its file can be read, and never could: nothing starts'
start_qbittorrent 'error' data-none
if wait_for 60 container_stopped; then pass 'the application stops'; else fail 'the application stops'; fi
check 'the log says why' log_has 'it has never been read before'
check_not 'qBittorrent never started' log_has 'Starting qBittorrent'

echo
if [[ ${failures} -gt 0 ]]; then
  echo "${failures} checks failed. The container's log:"
  docker logs "${prefix}-qbt" 2>&1 | tail -n 80
  exit 1
fi
echo 'Every check passed.'
