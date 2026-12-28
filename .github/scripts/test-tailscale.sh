#!/usr/bin/env bash
# Boots the Tailscale image against a control server of its own, Headscale, and
# checks what a tailnet and a Home Assistant would see. Nothing here logs in to
# Tailscale, and the DNS server it uses knows no name of the internet.
#
#   .github/scripts/test-tailscale.sh <image>
#
# HEADSCALE_VERSION and COMMUNITY_VERSION name the images of Headscale and of
# the Home Assistant Community App, whose identity this application takes over.
# With APPARMOR=<profile>, the application runs under that profile, which has to
# be loaded already.
#
# Everything runs on private Docker networks:
#
#   hassio  172.30.32.0/23  Home Assistant's internal network, at the addresses
#                           it really has: the host at .32.1, a stand-in
#                           Supervisor at .32.2 and its DNS server at .32.3.
#   lan     10.231.1.0/24   The home network: the host at .10, Headscale at .5,
#                           and another device of the tailnet, client, at .20.
#   subnet  10.231.9.0/24   A network only the host is on, at .10, with a
#                           device at .20 that answers with the caller's address.
#
# The host is a container too. The application joins its network, as an
# application with host_network joins Home Assistant's, so what it leaves behind
# when it stops can be read there. Home Assistant is a web server on the host's
# port 8123, and another application one on the host's own address alone, at
# port 8124.
set -euo pipefail

image="${1:?usage: $0 <image>}"
readonly image
readonly headscale="docker.io/headscale/headscale:${HEADSCALE_VERSION:?}"
readonly community="ghcr.io/hassio-addons/tailscale:${COMMUNITY_VERSION#v}"
readonly prefix='tsapp'
readonly toolbox="${prefix}-toolbox"
readonly token='supervisor-token-that-must-not-be-logged'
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
check_equal() {
  if [[ "${2}" == "${3}" ]]; then
    pass "${1}"
  else
    fail "${1}"
    printf '      expected: %s\n      got:      %s\n' "${2}" "${3}"
  fi
}
# Retries a command for up to the given number of seconds.
wait_for() {
  local seconds="${1}"
  shift
  local deadline=$((SECONDS + seconds))
  until "$@" > /dev/null 2>&1; do
    if [[ ${SECONDS} -ge ${deadline} ]]; then return 1; fi
    sleep 1
  done
}
# For what nothing after it can do without.
need() {
  local description="${1}"
  shift
  if "$@"; then
    pass "${description}"
  else
    fail "${description}"
    docker logs "${prefix}-app" 2>&1 | tail -n 120 || true
    exit 1
  fi
}

cleanup() {
  local name
  for name in app rival client headscale device dns supervisor host; do
    docker rm -f "${prefix}-${name}" > /dev/null 2>&1 || true
  done
  for name in hassio lan subnet; do
    docker network rm "${prefix}-${name}" > /dev/null 2>&1 || true
  done
  # The applications write their folders as root.
  docker run --rm -v "${work}:/work" "${toolbox}" find /work -mindepth 1 -delete > /dev/null 2>&1 || true
  docker rmi "${toolbox}" > /dev/null 2>&1 || true
  rm -rf "${work}"
}
trap cleanup EXIT

on_host() { docker exec "${prefix}-host" "$@"; }
# Writes standard input to a file in /work, as root, as the containers do.
write() { docker exec -i "${prefix}-host" tee "/work/${1}" > /dev/null; }
in_app() { docker exec "${prefix}-app" "$@"; }
on_client() { docker exec "${prefix}-client" "$@"; }
control() { docker exec "${prefix}-headscale" headscale "$@"; }
logged() { docker logs "${prefix}-app" 2>&1 | grep -F -- "${1}" > /dev/null; }
exited() { [[ "$(docker inspect -f '{{.State.Running}}' "${prefix}-app")" == false ]]; }
started() { in_app test -f /run/tailscale-started; }
started_or_exited() { started || exited; }

# ------------------------------------------------------------------- Stand-ins

echo 'Preparing the test networks'

docker build -q -t "${toolbox}" - > /dev/null << 'DOCKERFILE'
FROM alpine:3.24
RUN apk add --no-cache bind-tools curl dbus dnsmasq iproute2 iptables jq nftables python3
DOCKERFILE

docker network create --subnet 172.30.32.0/23 --gateway 172.30.33.254 "${prefix}-hassio" > /dev/null
docker network create --subnet 10.231.1.0/24 "${prefix}-lan" > /dev/null
docker network create --subnet 10.231.9.0/24 "${prefix}-subnet" > /dev/null

mkdir -p "${work}/bin" "${work}/fake" "${work}/headscale" "${work}/share"

# Answers as Supervisor does what the application asks, from the files in /work,
# and saves the options the application changes.
cat > "${work}/bin/supervisor.py" << 'PYTHON'
import http.server, json, os, re

def read(name, default):
    path = '/work/' + name
    return json.load(open(path)) if os.path.exists(path) else default

def interface():
    return {
        'interface': 'lan', 'enabled': True, 'connected': True, 'primary': True,
        'ipv4': {'method': 'auto', 'address': [read('address.json', '10.231.1.10/24')], 'gateway': '10.231.1.1'},
        'ipv6': {'method': 'auto', 'address': ['fe80::1/64'], 'gateway': None},
    }

class Handler(http.server.BaseHTTPRequestHandler):
    def answer(self, data, code=200):
        result = {'result': 'ok', 'data': data} if code == 200 else {'result': 'error', 'message': data}
        body = json.dumps(result).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        options = read('options.json', {})
        dns = read('dns.json', {'servers': ['dns://100.100.100.100'], 'locals': []})
        if self.path == '/addons/a0d7b954_tailscale/info':
            state = read('community.json', None)
            return self.answer({'state': state}) if state else self.answer('App is not installed', 404)
        answers = {
            '/addons/self/options/config': options,
            '/addons/self/info': {
                'slug': '2dd33fbd_tailscale', 'ip_address': '172.30.32.1', 'ingress_port': 8099,
                'ingress_entry': '/api/hassio_ingress/test', 'watchdog': True, 'version': 'test',
                'network': read('network.json', {'41641/udp': None}), 'options': options,
            },
            '/info': {'hostname': 'homeassistant'},
            '/core/info': {'port': 8123, 'ssl': False},
            '/dns/info': {**dns, 'host': '172.30.32.3'},
            '/network/info': {'interfaces': [interface()], 'host_internet': True},
        }
        if re.match(r'^/network/interface/(default|lan)/info$', self.path):
            if os.path.exists('/work/network-broken'):
                return self.answer('Test', 500)
            return self.answer(interface())
        if self.path in answers:
            return self.answer(answers[self.path])
        self.answer('Not found: ' + self.path, 404)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))) or '{}')
        if self.path == '/addons/self/options' and 'options' in body:
            json.dump(body['options'], open('/work/options.json', 'w'))
        self.answer({})

    def log_message(self, *args): pass

http.server.ThreadingHTTPServer(('0.0.0.0', 80), Handler).serve_forever()
PYTHON

# Answers with the address the request came from. While /work/no-proxy exists it
# refuses a reverse proxy, as Home Assistant does until it is told to trust one.
cat > "${work}/bin/echo.py" << 'PYTHON'
import http.server, os, sys
class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        refused = 'X-Forwarded-For' in self.headers and os.path.exists('/work/no-proxy')
        body = (self.client_address[0] + '\n').encode()
        self.send_response(400 if refused else 200)
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *args): pass
http.server.ThreadingHTTPServer((sys.argv[1], int(sys.argv[2])), Handler).serve_forever()
PYTHON

# The host. Its interfaces get the names Home Assistant and Supervisor use.
docker run -d --name "${prefix}-host" --privileged --network "${prefix}-hassio" --ip 172.30.32.1 \
  --sysctl net.ipv4.ip_forward=1 --sysctl net.ipv6.conf.all.forwarding=1 \
  --sysctl net.ipv6.conf.all.disable_ipv6=0 --sysctl net.ipv6.conf.default.disable_ipv6=0 \
  --add-host supervisor:172.30.32.2 \
  -v "${work}:/work" "${toolbox}" sleep infinity > /dev/null
docker network connect --ip 10.231.1.10 "${prefix}-lan" "${prefix}-host"
docker network connect --ip 10.231.9.10 "${prefix}-subnet" "${prefix}-host"
rename() {
  # shellcheck disable=SC2016
  on_host sh -c '
    name=$(ip -4 -o addr | awk -v address="$1/" "index(\$4, address) == 1 { print \$2 }")
    ip link set "$name" down && ip link set "$name" name "$2" && ip link set "$2" up' \
    sh "${1}" "${2}"
}
rename 172.30.32.1 hassio
rename 10.231.1.10 lan
on_host ip route replace default via 10.231.1.1
# Joining a network without IPv6 turns this off again.
on_host sysctl -q -w net.ipv6.conf.all.forwarding=1
docker exec -d "${prefix}-host" python3 /work/bin/echo.py 0.0.0.0 8123
docker exec -d "${prefix}-host" python3 /work/bin/echo.py 10.231.1.10 8124

docker run -d --name "${prefix}-supervisor" --network "${prefix}-hassio" --ip 172.30.32.2 \
  -v "${work}:/work" "${toolbox}" python3 /work/bin/supervisor.py > /dev/null
# Home Assistant's DNS server, which knows its own name and one other. It
# reaches MagicDNS's address through the host, as the real one does.
docker run -d --name "${prefix}-dns" --network "${prefix}-hassio" --ip 172.30.32.3 --cap-add NET_ADMIN \
  "${toolbox}" sh -c 'ip route add 100.100.100.100/32 via 172.30.32.1 && exec dnsmasq -k \
    --log-facility=- --log-queries --no-resolv --no-hosts \
    --address=/dns.local.hass.io/172.30.32.3 --address=/outside.test/192.0.2.7' > /dev/null
docker run -d --name "${prefix}-device" --network "${prefix}-subnet" --ip 10.231.9.20 \
  -v "${work}:/work" "${toolbox}" python3 /work/bin/echo.py 0.0.0.0 80 > /dev/null

# Headscale. The node attributes are what Tailscale's policy file grants for
# HTTPS certificates and Taildrive.
cat > "${work}/headscale/config.yaml" << 'YAML'
server_url: http://10.231.1.5:8080
listen_addr: 0.0.0.0:8080
noise:
  private_key_path: /var/lib/headscale/noise_private.key
prefixes:
  v4: 100.64.0.0/10
  v6: fd7a:115c:a1e0::/48
derp:
  server:
    enabled: true
    region_id: 999
    region_code: test
    region_name: Test
    stun_listen_addr: 0.0.0.0:3478
    private_key_path: /var/lib/headscale/derp_server_private.key
    automatically_add_embedded_derp_region: true
    ipv4: 10.231.1.5
  urls: []
disable_check_updates: true
database:
  type: sqlite
  sqlite:
    path: /var/lib/headscale/db.sqlite
policy:
  mode: file
  path: /etc/headscale/policy.json
dns:
  magic_dns: true
  base_domain: tailnet.test
  override_local_dns: false
unix_socket: /var/run/headscale/headscale.sock
YAML
cat > "${work}/headscale/policy.json" << 'JSON'
{
  "acls": [{ "action": "accept", "src": ["*"], "dst": ["*:*"] }],
  "grants": [
    {
      "src": ["*"],
      "dst": ["*"],
      "app": { "tailscale.com/cap/drive": [{ "shares": ["*"], "access": "ro" }] }
    }
  ],
  "nodeAttrs": [{ "target": ["*"], "attr": ["drive:access", "drive:share", "https"] }]
}
JSON
docker run -d --name "${prefix}-headscale" --network "${prefix}-lan" --ip 10.231.1.5 \
  --tmpfs /var/lib/headscale --tmpfs /var/run/headscale \
  -v "${work}/headscale:/etc/headscale:ro" "${headscale}" serve > /dev/null
if ! wait_for 60 control users list; then
  docker logs "${prefix}-headscale"
  exit 1
fi
control users create home > /dev/null
# How headscale's list names this application's node, by its address.
node_id() {
  control nodes list -o json | jq -r --arg ip "${1}" '.[] | select(.ip_addresses | index($ip)) | .id'
}

# Another device of the tailnet, which logs in with a key Headscale makes.
key="$(control preauthkeys create --user 1 -o json | jq -r '.key')"
docker run -d --name "${prefix}-client" --hostname client --network "${prefix}-lan" --ip 10.231.1.20 \
  --cap-add NET_ADMIN --cap-add NET_RAW --device /dev/net/tun \
  -e "TS_AUTHKEY=${key}" --entrypoint bash "${image}" -c '
    tailscaled --state=mem: --no-logs-no-support &
    until tailscale up --login-server=http://10.231.1.5:8080 --auth-key="${TS_AUTHKEY}" --accept-routes; do sleep 1; done
    wait' > /dev/null
if ! wait_for 60 on_client tailscale ip -4; then
  docker logs "${prefix}-client" 2>&1 | tail -n 60
  exit 1
fi
client="$(on_client tailscale ip -4)"
echo "  ✓ client is in the tailnet, at ${client}"

# --------------------------------------------------------------- Running it

readonly defaults='{
  "accept_dns": true, "accept_routes": false, "advertise_connector": false,
  "advertise_exit_node": false, "advertise_routes": [], "advertise_tags": [],
  "log_suppression": true, "log_upload": false,
  "login_server": "https://controlplane.tailscale.com", "services": [],
  "share_homeassistant": "disabled", "share_on_port": 443,
  "snat_subnet_routes": true, "stateful_filtering": false,
  "taildrive": {"app_configs": false, "backup": false, "config": false,
    "local_apps": false, "media": false, "share": false, "ssl": false},
  "taildrop": false, "tweaks": {"always_use_derp": false, "force_noise_443": false},
  "userspace_networking": false}'
# The options, as the defaults with a change.
options() {
  jq -c ". * ${1}" <<< "${defaults}" | write options.json
}
option() { on_host jq -c "${1}" /work/options.json; }

# run <image> <data folder> [docker options…]. A container is made anew each
# time, as Supervisor does at every start.
run() {
  local what="${1}" data="${2}"
  shift 2
  docker rm -f "${prefix}-app" > /dev/null 2>&1 || true
  # Supervisor mounts nothing over it, but writes its own DNS server into it.
  echo 'nameserver 172.30.32.3' | write resolv.conf
  mkdir -p "${work}/${data}"
  docker run -d --name "${prefix}-app" --network "container:${prefix}-host" \
    --cap-add NET_ADMIN --cap-add NET_RAW --device /dev/net/tun \
    --security-opt seccomp=unconfined \
    ${APPARMOR:+--security-opt "apparmor=${APPARMOR}"} \
    -e "SUPERVISOR_TOKEN=${token}" \
    -v "${work}/${data}:/data" -v "${work}/share:/share" -v "${work}/headscale:/config" \
    -v "${work}/resolv.conf:/etc/resolv.conf" \
    "$@" "${what}" > /dev/null
}

no_secrets() {
  # Tailscale writes a private key as privkey: and its hexadecimal digits.
  ! docker logs "${prefix}-app" 2>&1 | grep -E "${token}|privkey:|tskey-|PrivateNodeKey" > /dev/null
}

# login: completes a login the way a person does, from the address in the log.
login_address() {
  docker logs "${prefix}-app" 2>&1 | grep -o 'http://10.231.1.5:8080/register/[^[:space:]"]*' | tail -n 1
}
login() {
  local address
  if ! wait_for 120 login_address; then return 1; fi
  address="$(login_address)"
  control auth register --user home --auth-id "${address##*/}" > /dev/null
}

# What the application or tailscaled added to the host.
host_rules() {
  on_host sh -c '
    nft list tables | grep tailscale_app
    iptables-save 2> /dev/null | grep -E "ts-|100\.100\.100\.100"
    ip6tables-save 2> /dev/null | grep -E "ts-|a1e0::53"
    { ip -4 rule; ip -6 rule; } | grep -E "^5[0-9]{3}:"
    ip link show dev tailscale0 2> /dev/null
    true'
}

# ------------------------------------------------------------- The arguments

echo 'With stand-ins for tailscale and tailscaled, which write down what they are given'

cat > "${work}/fake/tailscaled" << 'SH'
#!/bin/bash
echo "tailscaled $* derp=${TS_DEBUG_ALWAYS_USE_DERP:-} 443=${TS_FORCE_NOISE_443:-} firewall=${TS_DEBUG_FIREWALL_MODE:-}" >> /tmp/calls
mkdir -p /var/run/tailscale
printf 'HTTP/1.0 200 OK\r\n\r\n{}' > /tmp/nothing
exec socat UNIX-LISTEN:/var/run/tailscale/tailscaled.sock,fork 'SYSTEM:cat /tmp/nothing'
SH
cat > "${work}/fake/tailscale" << 'SH'
#!/bin/bash
case "$*" in
  status* | 'serve status'* | 'drive list') ;;
  *) echo "tailscale $*" >> /tmp/calls ;;
esac
case "$*" in
  status*)
    echo '{"BackendState":"Running","Self":{"Online":true,"DNSName":"homeassistant.tailnet.test.","CapMap":{"https":null,"funnel":null,"drive:share":null}}}'
    ;;
  'serve status'*) cat /tmp/serve.json 2> /dev/null || echo '{"Services":{"svc:old":{}}}' ;;
  'serve --bg=false'* | 'funnel --bg=false'*)
    echo "{\"Foreground\":{\"1\":{\"Web\":{\"homeassistant.tailnet.test:${3#--https=}\":{\"Handlers\":{\"/\":{\"Proxy\":\"${5}\"}}}}}}}" > /tmp/serve.json
    exec sleep infinity
    ;;
  'drive list') printf 'name path as\n---- ---- --\nmedia /media root\nmine /mine root\n' ;;
  web*)
    printf 'HTTP/1.0 200 OK\r\n\r\npage' > /tmp/page
    exec socat TCP-LISTEN:25899,bind=127.0.0.1,reuseaddr,fork 'SYSTEM:cat /tmp/page'
    ;;
  up*)
    if [[ -f /data/other-server && "$*" != *--force-reauth* ]]; then
      echo "can't change --login-server without --force-reauth" >&2
      exit 1
    fi
    ;;
esac
SH
chmod +x "${work}/fake/tailscale" "${work}/fake/tailscaled"

fake() {
  options "{\"userspace_networking\": true} * ${1}"
  shift
  run "${image}" data-fake \
    -v "${work}/fake/tailscale:/usr/local/bin/tailscale:ro" \
    -v "${work}/fake/tailscaled:/usr/local/bin/tailscaled:ro" "$@"
}
called() { in_app grep -Fx -- "${1}" /tmp/calls; }
calls() { in_app grep -E -- "${1}" /tmp/calls || true; }
fake_started() {
  wait_for 90 started_or_exited || true
  if ! started 2> /dev/null; then
    fail "${1}: did not start"
    docker logs "${prefix}-app" 2>&1 | tail -n 40
  fi
}

fake '{}'
fake_started 'defaults'
check_equal 'the defaults become the arguments of tailscale up' \
  'tailscale up --hostname homeassistant --accept-dns --accept-routes=false --advertise-exit-node=false --exit-node= --exit-node-allow-lan-access=false --advertise-connector=false --login-server=https://controlplane.tailscale.com --stateful-filtering=false --snat-subnet-routes --advertise-tags= --advertise-routes=' \
  "$(calls '^tailscale up')"
check_equal 'and those of tailscaled' \
  'tailscaled --state=/data/tailscaled.state --statedir=/data/state --no-logs-no-support --tun=userspace-networking derp= 443= firewall=iptables' \
  "$(calls '^tailscaled')"
check 'a service no longer in the options is withdrawn' called 'tailscale serve clear svc:old'
check 'a folder no longer in the options is no longer shared' called 'tailscale drive unshare media'
check_not 'a share this application did not make is left alone' called 'tailscale drive unshare mine'
check_not 'Home Assistant is not shared' in_app grep -E '(serve|funnel) --bg' /tmp/calls

echo '{"41641/udp": 41642}' > "${work}/network.json"
fake '{"accept_dns": false, "accept_routes": true, "advertise_connector": true,
  "advertise_exit_node": true, "advertise_routes": ["10.231.9.7/24", "10.231.9.0/24", "fd12::1/64"],
  "advertise_tags": ["tag:one", "tag:two"], "log_upload": true, "log_suppression": false,
  "login_server": "https://headscale.test:8443", "snat_subnet_routes": false, "stateful_filtering": true,
  "taildrive": {"config": true, "media": true},
  "tweaks": {"always_use_derp": true, "force_noise_443": true}}'
fake_started 'every option'
check_equal 'every option turned the other way reaches tailscale up' \
  'tailscale up --hostname homeassistant --accept-dns=false --accept-routes --advertise-exit-node --exit-node= --exit-node-allow-lan-access=false --advertise-connector --login-server=https://headscale.test:8443 --stateful-filtering --snat-subnet-routes=false --advertise-tags=tag:one,tag:two --advertise-routes=10.231.9.0/24,fd12::/64' \
  "$(calls '^tailscale up')"
check_equal 'and tailscaled' \
  'tailscaled --state=/data/tailscaled.state --statedir=/data/state --port=41642 --tun=userspace-networking derp=true 443=true firewall=iptables' \
  "$(calls '^tailscaled')"
check 'a folder in the options is shared' called 'tailscale drive share config /config'
check_not 'one that was shared already is not shared again' called 'tailscale drive share media /media'
rm "${work}/network.json"

fake '{"exit_node": "100.64.0.99", "advertise_routes": ["10.231.9.0/24"]}'
fake_started 'an exit node'
check 'an exit node is used with the local network still reachable' \
  in_app grep -F -- '--exit-node=100.64.0.99 --exit-node-allow-lan-access=true' /tmp/calls

check 'a single route is advertised' in_app grep -E 'tailscale up .*--advertise-routes=10\.231\.9\.0/24$' /tmp/calls

fake '{"services": [
  {"name": "svc:music", "target": "http://127.0.0.1:13378", "protocol": "http", "port": 80, "path": "/m"},
  {"name": "svc:shell", "target": "tcp://192.168.1.10:22", "protocol": "tcp", "port": 2222}]}'
fake_started 'services'
check 'a service is advertised, with its path' \
  called 'tailscale serve --service=svc:music --http=80 --set-path=/m http://127.0.0.1:13378'
check 'and one without a path' called 'tailscale serve --service=svc:shell --tcp=2222 tcp://192.168.1.10:22'

fake '{"services": [{"name": "svc:six", "target": "http://[fd00::zz]:80", "protocol": "http", "port": 80}]}'
fake_started 'a service with a wrong address'
check 'a service with a wrong address is reported, and the rest starts' logged 'is not an IPv6 address'
check_not 'and no service is touched' in_app grep -F 'serve clear' /tmp/calls

fake '{"share_homeassistant": "funnel", "share_on_port": 8443}'
fake_started 'Funnel'
check 'Home Assistant is shared with Funnel' \
  called 'tailscale funnel --bg=false --https=8443 --set-path=/ http://127.0.0.1:8123'

touch "${work}/no-proxy"
fake '{"share_homeassistant": "serve"}'
wait_for 90 exited || true
check 'sharing stops the start while Home Assistant refuses a reverse proxy' exited
check 'and says so' logged 'Home Assistant turns away requests from a reverse proxy'
rm "${work}/no-proxy"

fake '{"advertise_exit_node": true, "exit_node": "100.64.0.99"}'
fake_started 'both exit node options'
check_equal 'being an exit node wins over using one, and the option says so' 'false' "$(option 'has("exit_node")')"
check 'which the log repeats at the end' logged 'Something went wrong while starting'

echo '{"servers": [], "locals": ["dns://100.100.100.100"]}' > "${work}/dns.json"
fake '{"userspace_networking": false}'
fake_started 'MagicDNS as the network'\''s DNS server'
check_equal 'MagicDNS as the network'\''s own DNS server turns userspace networking on' \
  'true' "$(option '.userspace_networking')"
rm "${work}/dns.json"

touch "${work}/data-fake/other-server" 2> /dev/null || on_host touch /work/data-fake/other-server
fake '{"login_server": "https://headscale.test"}'
fake_started 'another login server'
check 'another login server logs in again' in_app grep -E 'tailscale up .*--force-reauth$' /tmp/calls
check 'nothing secret is in the log' no_secrets

echo '"started"' > "${work}/community.json"
fake '{}'
wait_for 60 exited || true
check 'it refuses to start while the community app is running' exited
check 'and says what to do' logged 'The two cannot run at once'
check_not 'without having started tailscaled' logged 'Starting tailscaled'
rm "${work}/community.json"

# ----------------------------------------------------------- A real tailnet

echo 'In a tailnet of its own'

on_host ip link add tailscale0 type dummy
options '{"login_server": "http://10.231.1.5:8080"}'
run "${image}" data
wait_for 60 exited || true
check 'it refuses to start beside another tailscale0' logged 'already has a tailscale0 interface'
on_host ip link del tailscale0

options '{"login_server": "http://10.231.1.5:8080", "advertise_routes": ["10.231.9.0/24"],
  "accept_routes": true, "advertise_exit_node": true, "stateful_filtering": true,
  "taildrop": true, "taildrive": {"config": true}, "share_homeassistant": "serve"}'
run "${image}" data
need 'it logs in from the address in its log' login
need 'it starts' wait_for 180 started
address="$(in_app tailscale ip -4)"
node="$(node_id "${address}")"
check 'the health check passes' in_app healthcheck
check 'nothing secret is in the log' no_secrets

check 'Supervisor reaches the page through ingress' \
  docker exec "${prefix}-supervisor" sh -c 'curl -sf http://172.30.32.1:8099/ | grep -i tailscale'
check_equal 'and nobody else does' '403' \
  "$(docker exec "${prefix}-dns" curl -s -o /dev/null -w '%{http_code}' http://172.30.32.1:8099/)"

from() { on_client curl -s -m 10 "http://${1}/" || true; }
check 'the client reaches Home Assistant' wait_for 60 on_client curl -sf -m 5 "http://${address}:8123/"
check_equal 'which sees the client'\''s own address' "${client}" "$(from "${address}:8123")"
check_equal 'and an application that listens on the host'\''s address alone' "${client}" "$(from "${address}:8124")"

advertised() { in_app tailscale debug prefs | jq -e --arg route "${1}" '.AdvertiseRoutes | index($route)'; }
check 'the route is advertised' advertised 10.231.9.0/24
check_not 'the subnet is out of reach until it is approved' on_client curl -sf -m 5 http://10.231.9.20/
control nodes approve-routes --identifier "${node}" --routes 10.231.9.0/24 > /dev/null
check 'the client reaches the subnet through the advertised route' \
  wait_for 60 on_client curl -sf -m 5 http://10.231.9.20/
check_equal 'which sees the host' '10.231.9.10' "$(from 10.231.9.20)"

in_app tailscale serve --bg --http 8090 http://127.0.0.1:8123 > /dev/null
check 'a port served with tailscale serve is reached' \
  wait_for 30 on_client curl -sf -m 5 -H 'Host: homeassistant.tailnet.test:8090' "http://${address}:8090/"
in_app tailscale serve --http 8090 off > /dev/null
check 'share_homeassistant is set up with Serve' \
  in_app sh -c 'tailscale serve status --json | jq -e ".Foreground[].Web[\"homeassistant.tailnet.test:443\"]"'
check 'Taildrive shares the folder in the options' \
  in_app sh -c 'tailscale drive list | grep -E "^config +/config"'

drive='http://100.100.100.100:8080/tailnet.test/homeassistant/config'
check 'and the client reads a file in it' \
  wait_for 30 on_client sh -c "curl -sf -m 5 ${drive}/policy.json | grep nodeAttrs"
check_equal 'but writes none, as the policy says' '403' \
  "$(on_client curl -s -o /dev/null -w '%{http_code}' -m 5 -T /etc/hostname "${drive}/written")"

on_client sh -c 'echo hello > /tmp/hello.txt'
wait_for 30 on_client tailscale file cp /tmp/hello.txt "${address}:" || true
check 'Taildrop puts a file in /share/taildrop' wait_for 30 on_host grep hello /work/share/taildrop/hello.txt

asked() { docker exec "${prefix}-dns" dig +short +time=2 +tries=1 "@100.100.100.100" "${1}"; }
check_equal "Home Assistant's DNS server gets the tailnet's names from MagicDNS" \
  "${client}" "$(asked client.tailnet.test)"
check_equal 'and no other name, which would be a loop' '' "$(asked outside.test)"
check_equal 'so does the host itself' "${client}" \
  "$(on_host dig +short +time=2 +tries=1 @100.100.100.100 client.tailnet.test)"
# As tailscaled asks, whose queries the firewall tells apart by their group.
check_equal "tailscaled resolves other names through Home Assistant's DNS server" '192.0.2.7' \
  "$(in_app bash -c 's6-setuidgid "0:$(getent group tailscaled | cut -d : -f 3)" \
    dig +short +time=2 +tries=1 outside.test')"

check 'the network this host is on stays ahead of the accepted routes' \
  on_host sh -c 'ip -4 rule | grep "^5000:.*to 10.231.1.0/24 lookup main"'
# The home network changes under it. The host gets an address on another network
# beside the one it has, so that Headscale stays within reach, and Supervisor
# knows the new one alone. At first it fails when asked about it.
touch "${work}/network-broken"
on_host ip addr add 10.231.2.10/24 dev lan
docker exec -d "${prefix}-host" python3 /work/bin/echo.py 10.231.2.10 8125
check 'a change of address that Supervisor does not answer about is waited out' \
  wait_for 40 logged 'Trying again until it does'
check_not 'without stopping' exited
check 'and with the connection as it was' on_client curl -sf -m 5 "http://${address}:8124/"
echo '"10.231.2.10/24"' > "${work}/address.json"
rm "${work}/network-broken"
check 'then the tailnet is sent to the new address' \
  wait_for 40 on_client curl -sf -m 5 "http://${address}:8125/"
rule_for() { on_host sh -c "ip -4 rule | grep '^5000:.*to ${1} lookup main'"; }
check 'the new network stays ahead of the accepted routes' wait_for 20 rule_for 10.231.2.0/24
check_not 'and the old one no longer does' rule_for 10.231.1.0/24
rm "${work}/address.json"
on_host ip addr del 10.231.2.10/24 dev lan
check 'and all of it goes back' wait_for 40 on_client curl -sf -m 5 "http://${address}:8124/"
wait_for 20 rule_for 10.231.1.0/24 || fail 'the first network has its rule again'

check 'TCP segments are kept within the tunnel' on_host nft list table inet tailscale_app_mss

# Everything tailscaled asks of iptables, against what Home Assistant OS has.
# The kernel here has them all, so a new one would pass everywhere but there.
extensions="$(on_host sh -c '{ iptables-save; ip6tables-save; } 2> /dev/null \
  | grep -E "ts-|100\.100\.100\.100|a1e0::53" \
  | grep -oE -- "(-m|-j) [A-Za-z]+[A-Za-z0-9-]*" | sort -u | grep -vE "^-j ts"' | tr '\n' ';')"
echo "    iptables is asked for: ${extensions}"
unknown="$(tr ';' '\n' <<< "${extensions}" \
  | grep -vE '^(-m (comment|connmark|conntrack|mark|tcp|udp)|-j (ACCEPT|CONNMARK|DROP|MARK|MASQUERADE|RETURN|TCPMSS)|)$' || true)"
check_equal 'every iptables extension in use is in Home Assistant OS' '' "${unknown}"

# A second tailscaled on this host, without the check that keeps it from
# starting.
docker run --name "${prefix}-rival" --network "container:${prefix}-host" --cap-add NET_ADMIN --cap-add NET_RAW \
  --device /dev/net/tun --entrypoint timeout "${image}" 20 \
  tailscaled --state=mem: --no-logs-no-support --socket=/tmp/rival.sock > "${work}/rival.log" 2>&1 || true
check 'a second Tailscale cannot have the interface at the same time' grep -i 'busy' "${work}/rival.log"
if ! grep -i 'busy' "${work}/rival.log" > /dev/null; then tail -n 20 "${work}/rival.log"; fi
check_not 'and takes the connection of the first with it, as DOCS.md warns' \
  wait_for 10 on_client curl -sf -m 5 "http://${address}:8123/"

# Five minutes later, by the clock of the health check.
later() {
  in_app bash -c 'touch -d "@$(($(date +%s) - 400))" /run/tailscale-health-online'
}
check 'the health check allows for a short loss' in_app healthcheck
later
check_not 'and fails after five minutes, for Watchdog to restart it' in_app healthcheck

docker stop -t 120 "${prefix}-app" > /dev/null
check_equal 'it stops without an error' '0' "$(docker inspect -f '{{.State.ExitCode}}' "${prefix}-app")"
check_equal 'and leaves nothing on the host' '' "$(host_rules)"
check 'nothing secret is in the log' no_secrets

control nodes rename --identifier "${node}" renamed > /dev/null
run "${image}" data
need 'a new container starts from the same data' wait_for 180 started
later
check 'which is healthy again' in_app healthcheck
check 'and shares Home Assistant under the name the device was given meanwhile' \
  in_app sh -c 'tailscale serve status --json | jq -e ".Foreground[].Web[\"renamed.tailnet.test:443\"]"'
check_equal 'as the same device' "${address}" "$(in_app tailscale ip -4)"
check_equal 'without another login' '' "$(login_address)"
check 'and the subnet is still approved' wait_for 60 on_client curl -sf -m 5 http://10.231.9.20/

docker kill "${prefix}-app" > /dev/null
options '{"login_server": "http://10.231.1.5:8080", "userspace_networking": true}'
run "${image}" data
need 'after being killed, it starts with userspace networking' wait_for 180 started
later
check 'the health check passes without an interface' wait_for 30 in_app healthcheck
check_equal 'which clears what was left, and adds no rule and no interface' '' \
  "$(host_rules | grep -vE 'ts-|^5[12][0-9]{2}:' || true)"
check 'the client still reaches Home Assistant' wait_for 60 on_client curl -sf -m 5 "http://${address}:8123/"
check_equal 'which sees this host' '127.0.0.1' "$(from "${address}:8123")"
docker stop -t 120 "${prefix}-app" > /dev/null

# ------------------------------------------------- Moving from the community app

echo 'Moving from the community app'

# In its normal mode, with the interface. It listens to the host's NetworkManager
# on D-Bus, so there is a bus, with nobody on it.
control nodes delete --identifier "${node}" --force > /dev/null
mkdir -p "${work}/dbus"
docker exec -d "${prefix}-host" dbus-daemon --system --nofork --nopidfile \
  --address=unix:path=/work/dbus/system_bus_socket
options '{"login_server": "http://10.231.1.5:8080", "accept_routes": true, "advertise_routes": ["10.231.9.0/24"]}'
APPARMOR='' run "${community}" data-community --privileged -v "${work}/dbus:/run/dbus"
need 'the community app logs in' login
connected() { in_app /opt/tailscale ip -4; }
need 'and is connected' wait_for 120 connected
before="$(connected)"
node="$(node_id "${before}")"
control nodes approve-routes --identifier "${node}" --routes 10.231.9.0/24 > /dev/null
need 'and routes the subnet' wait_for 90 on_client curl -sf -m 5 http://10.231.9.20/
check 'with its interface' on_host ip link show dev tailscale0
docker stop -t 120 "${prefix}-app" > /dev/null
on_host cp -a /work/data-community /work/data-moved
nodes="$(control nodes list -o json | jq length)"

for start in 'from a copy of its data' 'again'; do
  run "${image}" data-moved
  need "this application starts ${start}" wait_for 180 started
  check_equal 'as the same device' "${before}" "$(in_app tailscale ip -4)"
  check_equal 'without a login' '' "$(login_address)"
  check_equal 'and without adding a device to the tailnet' "${nodes}" "$(control nodes list -o json | jq length)"
  check 'the client reaches Home Assistant at the address it had' \
    wait_for 60 on_client curl -sf -m 5 "http://${before}:8123/"
  check 'and the subnet, with nothing approved again' wait_for 60 on_client curl -sf -m 5 http://10.231.9.20/
  check_equal 'which sees the host' '10.231.9.10' "$(from 10.231.9.20)"
  docker stop -t 120 "${prefix}-app" > /dev/null
done
check_equal 'and nothing is left on the host' '' "$(host_rules)"

echo
if [[ ${failures} -gt 0 ]]; then
  echo "${failures} checks failed"
  exit 1
fi
echo 'Every check passed'
