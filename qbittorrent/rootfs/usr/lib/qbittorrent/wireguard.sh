# shellcheck shell=bash
# ==============================================================================
# Kanso Labs Home Assistant Application: qBittorrent
# The WireGuard tunnel, its kill switch and its DNS, shared by the services
# ==============================================================================
#
# The whole container goes through the tunnel, not only qBittorrent, and three
# layers keep it there:
#
# - Routing. Every packet the container sends is looked up in a table of its
#   own, whose default route is the tunnel and, behind that, a blackhole, so a
#   tunnel that goes away leaves no route out rather than falling back to Home
#   Assistant's. Only three kinds of packet use the main table instead: the
#   tunnel's own, which WireGuard marks; those to Home Assistant's internal
#   network, which the main table has a route of its own for; and replies sent
#   from the container's own address on that network, which is what a
#   connection from the LAN to the web interface was made to.
# - The firewall. Nothing leaves through the uplink except the tunnel's packets
#   to its endpoint, traffic to the internal network other than DNS, and replies
#   to connections that came in. That holds whatever the routing says.
# - qBittorrent itself is bound to the tunnel's interface, so it never opens a
#   socket anywhere else.
#
# None of this needs a sysctl, which an application cannot change: /proc/sys is
# read-only in its container. That is also why wg-quick is not used, since it
# sets one, and its rules for that sysctl's sake match and set packet marks
# through iptables' mark and connmark extensions, which Home Assistant OS's
# kernel does not reliably have. The marks here need no firewall at all:
# WireGuard sets its own, and the routing rules read it.

readonly wg_interface='wg0'
# WireGuard marks its own packets with this, and the routing sends them out of
# the uplink. 51820 is wg-quick's choice too.
readonly wg_fwmark=51820
readonly wg_table=51820
readonly nft_table='qbittorrent'
readonly wg_run='/run/wireguard'
# What the application changed in qBittorrent's settings, and what they were, so
# that turning WireGuard off puts them back.
readonly wg_data='/data/wireguard'
# Whether WireGuard was on the last time the options could be read, true or
# false. It lives outside wg_data, which turning WireGuard off removes.
readonly wg_last_state='/data/wireguard_enabled'

# Where the public address is asked for. The tests point this at a server of
# their own.
if [[ -n "${QBITTORRENT_IP_CHECK_URL:-}" ]]; then
  readonly ip_check_urls=("${QBITTORRENT_IP_CHECK_URL}")
else
  readonly ip_check_urls=('https://api.ipify.org' 'https://icanhazip.com')
fi

# The options as the Supervisor validated them, defaults filled in. It writes
# this file before every start of the container, so it holds the same answer
# its API would.
readonly options_file='/data/options.json'

# Prints an option, true or false, or nothing when it cannot be read. bashio
# reads the options from the Supervisor's API and answers "null" when that read
# fails, or fails outright when it cannot reach the Supervisor at all, so the
# file the Supervisor wrote before this start is asked next.
read_option() {
  local value
  value="$(bashio::config "${1}" || true)"
  if [[ "${value}" != true && "${value}" != false ]]; then
    value="$(jq -r --arg key "${1}" \
      '.[$key] | if type == "boolean" then tostring else empty end' \
      "${options_file}" 2> /dev/null || true)"
  fi
  if [[ "${value}" == true || "${value}" == false ]]; then
    echo "${value}"
  fi
}

# Whether an option is on. One that cannot be read either way would start
# qBittorrent without what it asks for, so anything but a plain true or false
# stops the service instead. Every option asked about this way has a default,
# so it is always there to read.
option_on() {
  case "$(read_option "${1}")" in
    true) return 0 ;;
    false) return 1 ;;
    *) bashio::exit.nok "Could not read the ${1} option from the Supervisor or ${options_file}, so nothing is started." ;;
  esac
}

# Whether WireGuard is on. The answer last read is kept in /data, so that when
# neither the Supervisor nor its file can be read, the application does what it
# did the last time it could: one that had WireGuard off starts as it always
# has, and one that had it on stops rather than start qBittorrent without the
# tunnel. 1.4.0 kept no such note, but left its saved settings behind while
# WireGuard was on, so those count too. With no note at all, nothing says the
# tunnel is not wanted, so nothing starts.
wireguard_wanted() {
  local value last=''
  value="$(read_option 'wireguard_enabled')"
  if [[ -n "${value}" ]]; then
    echo "${value}" > "${wg_last_state}"
    [[ "${value}" == true ]]
    return
  fi
  if [[ -f "${wg_last_state}" ]]; then
    last="$(< "${wg_last_state}")"
  fi
  if [[ "${last}" == true || -f "${wg_data}/restore" ]]; then
    bashio::exit.nok "Could not read the wireguard_enabled option from the Supervisor or ${options_file}, and WireGuard was on when it last could, so nothing is started."
  fi
  if [[ "${last}" == false ]]; then
    bashio::log.warning "Could not read the wireguard_enabled option from the Supervisor or ${options_file}. WireGuard was off when it last could, so qBittorrent starts without it."
    return 1
  fi
  bashio::exit.nok "Could not read the wireguard_enabled option from the Supervisor or ${options_file}, and it has never been read before, so nothing is started."
}

# Whether init-qbittorrent brought the tunnel up, which it marks last of all.
# The services that start after it ask this rather than read the option again,
# so that they always agree with it.
tunnel_is_set_up() { [[ -f "${wg_run}/uplink" ]]; }

is_ipv4() { [[ "${1}" =~ ^[0-9]{1,3}(\.[0-9]{1,3}){3}(/[0-9]{1,2})?$ ]]; }
is_ipv6() { [[ "${1}" == *:* && "${1}" =~ ^[0-9A-Fa-f:.]+(/[0-9]{1,3})?$ ]]; }

# Prints the public IPv4 address the container's traffic leaves under, or fails.
public_ip() {
  local url address
  for url in "${ip_check_urls[@]}"; do
    address="$(curl -4 -f -s -S --max-time 10 "${url}" 2> /dev/null || true)"
    address="${address//[[:space:]]/}"
    if is_ipv4 "${address}"; then
      echo "${address}"
      return 0
    fi
  done
  return 1
}

# The seconds since the oldest of the peers' latest handshakes, or a very large
# number when one has never shaken hands.
handshake_age() {
  local now oldest=0 peer time
  now="$(date +%s)"
  while read -r peer time; do
    [[ -n "${peer}" ]] || continue
    if [[ "${time}" -eq 0 ]]; then
      echo 999999
      return 0
    fi
    if [[ "${oldest}" -eq 0 || "${time}" -lt "${oldest}" ]]; then
      oldest="${time}"
    fi
  done < <(wg show "${wg_interface}" latest-handshakes 2> /dev/null || true)
  if [[ "${oldest}" -eq 0 ]]; then
    echo 999999
  else
    echo $((now - oldest))
  fi
}

# Sends one packet into the tunnel, to its first DNS server, so that WireGuard
# has traffic to shake hands for. It is not a DNS query, and its answer, if any,
# does not matter.
nudge_tunnel() {
  local target
  target="$(head -n 1 "${wg_run}/probe" 2> /dev/null || true)"
  [[ -n "${target}" ]] || return 0
  { printf '\0' > "/dev/udp/${target}/53"; } 2> /dev/null || true
}

# The WireGuard configuration chosen on the Configuration tab, or the only
# .conf file in the configuration folder when none is chosen.
find_wireguard_config() {
  local name
  local -a found=()
  if bashio::config.has_value 'wireguard_config'; then
    name="$(bashio::config 'wireguard_config')"
    if [[ ! -f "/config/${name}" ]]; then
      bashio::exit.nok "WireGuard is on, but /config/${name} does not exist. Put the provider's WireGuard file in this application's configuration folder, under that name."
    fi
    echo "/config/${name}"
    return 0
  fi
  mapfile -t found < <(find /config -maxdepth 1 -type f -name '*.conf' | sort)
  case "${#found[@]}" in
    0) bashio::exit.nok "WireGuard is on, but this application's configuration folder holds no .conf file. Put the provider's WireGuard file there, then set wireguard_config to its name." ;;
    1) echo "${found[0]}" ;;
    *) bashio::exit.nok "WireGuard is on, and the configuration folder holds more than one .conf file. Set wireguard_config to the one to use." ;;
  esac
}

# Splits a wg-quick file into what wg itself reads, written to
# ${wg_run}/wg.conf, and the [Interface] keys only wg-quick knows, printed as
# "key<TAB>value" lines. Comments and blank lines go. PreUp, PostUp, PreDown
# and PostDown are never run: they are shell commands, and the application
# makes its own routes and rules.
split_wireguard_config() {
  awk -v out="${wg_run}/wg.conf" '
    {
      sub(/\r$/, "")
      line = $0
      sub(/#.*/, "", line)
      gsub(/^[ \t]+|[ \t]+$/, "", line)
      if (line == "") next
    }
    line ~ /^\[.*\]$/ { section = tolower(line); print line > out; next }
    {
      key = line; sub(/[ \t]*=.*$/, "", key)
      value = line; sub(/^[^=]*=[ \t]*/, "", value)
      name = tolower(key)
    }
    section == "[interface]" && (name == "address" || name == "dns" || name == "mtu") {
      print name "\t" value
      next
    }
    section == "[interface]" && (name == "table" || name == "saveconfig" || name ~ /^(pre|post)(up|down)$/) {
      print "ignored\t" key
      next
    }
    { print line > out }
  ' "${1}"
}

# Prints the uplink's internal networks, one per line, for one family.
internal_networks() {
  local family="${1}" uplink="${2}"
  ip "-${family}" -o route show dev "${uplink}" 2> /dev/null \
    | awk '$1 != "default" && $1 !~ /^(fe80:|ff00:|multicast)/ { print $1 }'
}

# Prints the container's own addresses on the uplink, one per line.
uplink_addresses() {
  local family="${1}" uplink="${2}"
  ip "-${family}" -o address show dev "${uplink}" scope global 2> /dev/null \
    | awk '{ split($4, a, "/"); print a[1] }'
}

# The kill switch, as one nftables table covering IPv4 and IPv6, loaded in a
# single transaction, so that there is never a moment with half of it written.
#
# It is written in nft's own language rather than through iptables, because
# every iptables match beyond the plainest goes through nftables' xt
# compatibility layer and needs the kernel's module for that match. Home
# Assistant OS builds few of them: its kernel has no xt_multiport, which is
# what stopped 1.4.0 from starting there, while the kernels Docker Desktop and
# GitHub's runners bring have them all. Everything below is native nftables:
# interface names, addresses, ports and nft_ct for the connection state, all
# of which Home Assistant OS has. The test fails if the table ever holds an xt
# expression.
write_firewall() {
  local uplink="${1}" carried4="${2}" carried6="${3}" have_ipv6="${4}"
  local rules="${wg_run}/firewall.nft" network endpoint address port family
  {
    # Creating the table before deleting it lets the delete succeed on the
    # first start, when there is none yet.
    echo "table inet ${nft_table}"
    echo "delete table inet ${nft_table}"
    echo "table inet ${nft_table} {"
    echo '  chain output {'
    echo '    type filter hook output priority filter; policy drop;'
    # Docker's own resolver, which the container's resolv.conf named until
    # now. It listens on the loopback interface, but Docker sends its queries
    # on from the host, outside this firewall, so it is closed outright.
    echo '    oifname "lo" ip daddr 127.0.0.11 drop'
    echo '    oifname "lo" accept'
    if [[ "${carried4}" == 'true' ]]; then
      echo "    oifname \"${wg_interface}\" meta nfproto ipv4 accept"
    fi
    if [[ "${carried6}" == 'true' ]]; then
      echo "    oifname \"${wg_interface}\" meta nfproto ipv6 accept"
    fi
    while read -r endpoint; do
      [[ -n "${endpoint}" ]] || continue
      port="${endpoint##*:}"
      address="${endpoint%:*}"
      address="${address#[}"
      address="${address%]}"
      if is_ipv4 "${address}"; then family='ip'; else family='ip6'; fi
      echo "    oifname \"${uplink}\" ${family} daddr ${address} udp dport ${port} accept"
    done < "${wg_run}/endpoints"
    # Replies to connections that came in, from the LAN to the web interface or
    # from Home Assistant through ingress. A connection the container opens
    # itself is never one of these.
    echo "    oifname \"${uplink}\" ct direction reply ct state established,related accept"
    # Home Assistant's DNS server is on the internal network, and asking it
    # would leak every name looked up, so DNS is turned away there before the
    # rest of that network is let through.
    echo "    oifname \"${uplink}\" udp dport 53 drop"
    echo "    oifname \"${uplink}\" tcp dport 53 drop"
    while read -r network; do
      [[ -n "${network}" ]] || continue
      echo "    oifname \"${uplink}\" ip daddr ${network} accept"
    done < <(internal_networks 4 "${uplink}")
    if [[ "${have_ipv6}" == 'true' ]]; then
      while read -r network; do
        [[ -n "${network}" ]] || continue
        echo "    oifname \"${uplink}\" ip6 daddr ${network} accept"
      done < <(internal_networks 6 "${uplink}")
      # Neighbour discovery, without which IPv6 on the internal network stops.
      echo "    oifname \"${uplink}\" ip6 daddr { fe80::/10, ff02::/16 } accept"
    fi
    echo '  }'

    # The provider's side of the tunnel reaches only the peer port: the web
    # interface, ingress and the proxy answer on the internal network alone.
    # Through the uplink, only the internal network and the published web
    # interface get an answer. A peer still trying the host's own address, from
    # before WireGuard was on, gets nothing back, not even a refusal.
    echo '  chain input {'
    echo '    type filter hook input priority filter; policy accept;'
    echo "    iifname \"${wg_interface}\" tcp dport { 8080, 8099, 8118 } drop"
    echo "    iifname \"${uplink}\" ct state established,related accept"
    while read -r network; do
      [[ -n "${network}" ]] || continue
      echo "    iifname \"${uplink}\" ip saddr ${network} accept"
    done < <(internal_networks 4 "${uplink}")
    if [[ "${have_ipv6}" == 'true' ]]; then
      while read -r network; do
        [[ -n "${network}" ]] || continue
        echo "    iifname \"${uplink}\" ip6 saddr ${network} accept"
      done < <(internal_networks 6 "${uplink}")
      echo "    iifname \"${uplink}\" ip6 saddr fe80::/10 accept"
    fi
    echo "    iifname \"${uplink}\" tcp dport 8080 accept"
    echo "    iifname \"${uplink}\" drop"
    echo '  }'
    echo '}'
  } > "${rules}"
  if ! nft -f "${rules}" 2> "${wg_run}/error"; then
    bashio::exit.nok "Could not write the kill switch, so nothing is started: $(< "${wg_run}/error")"
  fi
}

# The routing for one family, as the header describes it.
write_routes() {
  local family="${1}" uplink="${2}" carried="${3}" address
  ip "-${family}" route flush table "${wg_table}" 2> /dev/null || true
  if [[ "${carried}" == 'true' ]]; then
    ip "-${family}" route add default dev "${wg_interface}" table "${wg_table}"
  fi
  ip "-${family}" route add blackhole default metric 4096 table "${wg_table}"
  ip "-${family}" rule add pref 100 fwmark "${wg_fwmark}" lookup main
  while read -r address; do
    [[ -n "${address}" ]] || continue
    ip "-${family}" rule add pref 101 from "${address}" lookup main
  done < <(uplink_addresses "${family}" "${uplink}")
  ip "-${family}" rule add pref 102 lookup main suppress_prefixlength 0
  ip "-${family}" rule add pref 103 lookup "${wg_table}"
}

# Brings the tunnel up, with its kill switch, its routes and its DNS. Any
# failure stops the application before qBittorrent starts.
wireguard_up() {
  local source key value uplink gateway mtu='' carried4=false carried6=false
  local have_ipv6=false entry server
  local -a addresses=() dns=() search=() nameservers=()

  rm -rf "${wg_run}"
  mkdir -p "${wg_run}"
  chmod 700 "${wg_run}"

  source="$(find_wireguard_config)"
  bashio::log.info "WireGuard is on, with ${source##*/}"

  while IFS=$'\t' read -r key value; do
    case "${key}" in
      address) IFS=', ' read -ra entry <<< "${value}"; addresses+=("${entry[@]}") ;;
      dns) IFS=', ' read -ra entry <<< "${value}"; dns+=("${entry[@]}") ;;
      mtu) mtu="${value}" ;;
      ignored) bashio::log.warning "${source##*/} sets ${value}, which this application ignores: it makes its own routes and rules." ;;
    esac
  done < <(split_wireguard_config "${source}")
  chmod 600 "${wg_run}/wg.conf"

  if [[ ${#addresses[@]} -eq 0 ]]; then
    bashio::exit.nok "${source##*/} gives the tunnel no Address, so it is not a WireGuard file from a VPN provider."
  fi

  # The uplink is how the container reaches Home Assistant, and everything else
  # until now.
  read -r uplink gateway < <(ip -4 route show default \
    | awk '{ for (i = 1; i < NF; i++) { if ($i == "dev") d = $(i + 1); if ($i == "via") g = $(i + 1) } } END { print d, g }')
  if [[ -z "${uplink}" ]]; then
    bashio::exit.nok 'The container has no default route, so there is nothing to reach the VPN through.'
  fi

  # Asked through the uplink, before anything is blocked, so that the monitor
  # can tell a leak from the tunnel.
  if public_ip > "${wg_run}/real-ip"; then
    bashio::log.info "Without the tunnel, traffic leaves under $(< "${wg_run}/real-ip")"
  else
    rm -f "${wg_run}/real-ip"
    bashio::log.warning 'Could not find out the public address without the tunnel, so the monitor cannot compare against it.'
  fi

  if ! ip link add "${wg_interface}" type wireguard 2> "${wg_run}/error"; then
    bashio::exit.nok "Could not create the WireGuard interface: $(< "${wg_run}/error"). The host's kernel needs WireGuard, which Home Assistant OS has."
  fi
  # wg resolves an Endpoint given as a host name now, while DNS still goes
  # where it always has. Nothing after this resolves anything outside the
  # tunnel.
  if ! wg setconf "${wg_interface}" "${wg_run}/wg.conf" 2> "${wg_run}/error"; then
    bashio::exit.nok "WireGuard did not accept ${source##*/}: $(< "${wg_run}/error")"
  fi
  wg set "${wg_interface}" fwmark "${wg_fwmark}"
  wg show "${wg_interface}" endpoints | awk '{ print $2 }' > "${wg_run}/endpoints"
  if grep -q -F '(none)' "${wg_run}/endpoints" || [[ ! -s "${wg_run}/endpoints" ]]; then
    bashio::exit.nok "Every peer in ${source##*/} needs an Endpoint, the VPN server to connect to."
  fi
  # The configuration as wg now holds it, with each endpoint as an address, for
  # the monitor to start the peers over with when the tunnel is lost.
  wg showconf "${wg_interface}" > "${wg_run}/peers.conf"
  chmod 600 "${wg_run}/peers.conf"

  # A family is carried when the tunnel has an address in it and its peers
  # accept everything in it. One that is not is blocked outright.
  for entry in "${addresses[@]}"; do
    if is_ipv4 "${entry}"; then carried4=true; fi
    if is_ipv6 "${entry}"; then carried6=true; fi
  done
  if ! wg show "${wg_interface}" allowed-ips | grep -q -w -F '0.0.0.0/0'; then
    carried4=false
  fi
  if ! wg show "${wg_interface}" allowed-ips | grep -q -w -F '::/0'; then
    carried6=false
  fi
  if [[ "${carried4}" != 'true' ]]; then
    bashio::exit.nok "${source##*/} does not send all IPv4 traffic through the tunnel. Its Address needs an IPv4 address, and its AllowedIPs 0.0.0.0/0."
  fi

  # IPv6 is blocked by the firewall like IPv4, whenever the container has it
  # at all. Without it, nothing can leak over it.
  if [[ -e /proc/net/if_inet6 ]]; then
    have_ipv6=true
  elif [[ "${carried6}" == 'true' ]]; then
    bashio::log.warning 'The tunnel carries IPv6, but the container has none, so the tunnel is used for IPv4 alone.'
    carried6=false
  fi

  write_firewall "${uplink}" "${carried4}" "${carried6}" "${have_ipv6}"

  for entry in "${addresses[@]}"; do
    if is_ipv6 "${entry}" && [[ "${carried6}" != 'true' ]]; then
      continue
    fi
    ip address add "${entry}" dev "${wg_interface}"
  done
  # 1420 is wg-quick's default, which fits inside an uplink of 1500.
  ip link set "${wg_interface}" mtu "${mtu:-1420}" up

  write_routes 4 "${uplink}" "${carried4}"
  if [[ "${have_ipv6}" == 'true' ]]; then
    write_routes 6 "${uplink}" "${carried6}" 2> /dev/null \
      || bashio::log.warning 'Could not write the IPv6 routes; the firewall still blocks IPv6 outside the tunnel.'
  fi

  # DNS goes to the configuration's servers, through the tunnel, or to the
  # wireguard_dns option's when the configuration has none. An entry that is
  # not an address is a search domain, as wg-quick reads it.
  if [[ ${#dns[@]} -eq 0 ]] && bashio::config.has_value 'wireguard_dns'; then
    IFS=', ' read -ra dns <<< "$(bashio::config 'wireguard_dns')"
  fi
  for entry in "${dns[@]}"; do
    [[ -n "${entry}" ]] || continue
    if is_ipv4 "${entry}" || { is_ipv6 "${entry}" && [[ "${carried6}" == 'true' ]]; }; then
      nameservers+=("${entry}")
    elif ! is_ipv6 "${entry}"; then
      search+=("${entry}")
    fi
  done
  if [[ ${#nameservers[@]} -eq 0 ]]; then
    bashio::exit.nok "${source##*/} names no DNS server. Set wireguard_dns to the one your provider gives, so that names are looked up through the tunnel."
  fi
  for server in "${nameservers[@]}"; do
    if [[ "$(ip route get "${server}" 2> /dev/null)" != *"dev ${wg_interface}"* ]]; then
      bashio::exit.nok "The DNS server ${server} would not be reached through the tunnel, so it cannot be used."
    fi
  done
  {
    echo '# Written by the qBittorrent application: DNS goes through WireGuard.'
    for server in "${nameservers[@]}"; do
      echo "nameserver ${server}"
    done
    if [[ ${#search[@]} -gt 0 ]]; then
      echo "search ${search[*]}"
    fi
  } > /etc/resolv.conf
  # The first DNS server is what the tunnel is nudged towards, and the first
  # IPv4 one is where NAT-PMP is asked.
  echo "${nameservers[0]}" > "${wg_run}/probe"
  printf '%s\n' "${nameservers[@]}" | grep -v ':' | head -n 1 > "${wg_run}/gateway-natpmp" || true
  bashio::log.info "DNS goes to ${nameservers[*]}, through the tunnel"

  # Nothing starts until the tunnel answers.
  local waited
  for waited in $(seq 1 30); do
    if [[ "$(handshake_age)" -lt 999999 ]]; then
      break
    fi
    nudge_tunnel
    sleep 1
  done
  if [[ "$(handshake_age)" -ge 999999 ]]; then
    bashio::exit.nok "The VPN server did not answer within 30 seconds. Check that ${source##*/} is current: providers revoke a key when its configuration is deleted."
  fi
  bashio::log.info "The tunnel is up, after ${waited} seconds"

  if public_ip > "${wg_run}/vpn-ip"; then
    if [[ -f "${wg_run}/real-ip" && "$(< "${wg_run}/vpn-ip")" == "$(< "${wg_run}/real-ip")" ]]; then
      bashio::exit.nok 'Traffic still leaves under the address it had without the tunnel, so qBittorrent is not started.'
    fi
    bashio::log.info "Traffic leaves through the tunnel, under $(< "${wg_run}/vpn-ip")"
  else
    bashio::log.warning 'Could not find out the public address through the tunnel. The monitor keeps asking.'
  fi

  echo "${uplink}" > "${wg_run}/uplink"
  echo "${gateway}" > "${wg_run}/gateway"
}

# qBittorrent's settings that WireGuard changes, as "section<TAB>key".
readonly bound_settings=(
  $'BitTorrent\tSession\\Interface'
  $'BitTorrent\tSession\\InterfaceName'
  $'BitTorrent\tSession\\InterfaceAddress'
  $'Network\tPortForwardingEnabled'
  $'BitTorrent\tSession\\Port'
)

# Binds qBittorrent to the tunnel and turns its UPnP and NAT-PMP off, which
# would otherwise ask Home Assistant's router to forward a port to an address
# qBittorrent no longer listens on. What each setting was is kept the first
# time, for turning WireGuard off again.
bind_qbittorrent() {
  local setting section key value
  mkdir -p "${wg_data}"
  if [[ ! -f "${wg_data}/restore" ]]; then
    for setting in "${bound_settings[@]}"; do
      IFS=$'\t' read -r section key <<< "${setting}"
      if value="$(ini_get "${qbt_config}" "${section}" "${key}")"; then
        printf '%s\t%s\tset\t%s\n' "${section}" "${key}" "${value}"
      else
        printf '%s\t%s\tunset\t\n' "${section}" "${key}"
      fi
    done > "${wg_data}/restore"
  fi
  ini_set "${qbt_config}" BitTorrent 'Session\Interface' "${wg_interface}"
  ini_set "${qbt_config}" BitTorrent 'Session\InterfaceName' "${wg_interface}"
  ini_unset "${qbt_config}" BitTorrent 'Session\InterfaceAddress'
  ini_set "${qbt_config}" Network 'PortForwardingEnabled' 'false'
  bashio::log.info "qBittorrent is bound to ${wg_interface}, with UPnP and NAT-PMP to the router off"
}

# Puts back what bind_qbittorrent changed. The peer port goes back only when it
# is still the one the VPN forwarded, so a port chosen by hand meanwhile stays.
unbind_qbittorrent() {
  local section key state value forwarded current created
  [[ -f "${wg_data}/restore" ]] || return 0
  # The API key goes too if the application made it and it was not replaced
  # since, as it gives the API without a password.
  created="$(cat "${wg_data}/api-key" 2> /dev/null || true)"
  current="$(ini_get "${qbt_config}" Preferences 'WebUI\APIKey' || true)"
  if [[ -n "${created}" && "${current}" == "${created}" ]]; then
    ini_unset "${qbt_config}" Preferences 'WebUI\APIKey'
  elif [[ -z "${created}" && -n "${current}" ]]; then
    # 1.4.0 made a key without noting that it had, so one it made cannot be
    # told from one made by hand, and is left where it is.
    bashio::log.warning 'qBittorrent has an API key, which opens its API without a password. If it is the one the application made for port forwarding, remove it under Tools, Options, WebUI.'
  fi
  forwarded="$(cat "${wg_data}/forwarded-port" 2> /dev/null || true)"
  while IFS=$'\t' read -r section key state value; do
    if [[ "${key}" == 'Session\Port' ]]; then
      current="$(ini_get "${qbt_config}" "${section}" "${key}" || true)"
      [[ -n "${forwarded}" && "${current}" == "${forwarded}" ]] || continue
    fi
    if [[ "${state}" == 'set' ]]; then
      ini_set "${qbt_config}" "${section}" "${key}" "${value}"
    else
      ini_unset "${qbt_config}" "${section}" "${key}"
    fi
  done < "${wg_data}/restore"
  rm -rf "${wg_data}"
  bashio::log.info 'WireGuard is off, so qBittorrent has its own network settings back'
}

# qBittorrent's API is how the forwarded port reaches it, and it has a key of
# its own for that, which skips the sign-in. One is made when there is none.
ensure_api_key() {
  local key random
  key="$(ini_get "${qbt_config}" Preferences 'WebUI\APIKey' || true)"
  if [[ "${key}" =~ ^qbt_.{28}$ ]]; then
    return 0
  fi
  random="$(LC_ALL=C tr -dc 'A-Za-z0-9' < <(head -c 1024 /dev/urandom))"
  ini_set "${qbt_config}" Preferences 'WebUI\APIKey' "qbt_${random:0:28}"
  # Remembered, so that turning WireGuard off takes away the key it brought.
  echo "qbt_${random:0:28}" > "${wg_data}/api-key"
  chmod 600 "${wg_data}/api-key"
  bashio::log.info 'Gave qBittorrent an API key, which the application uses to set the forwarded port'
}
