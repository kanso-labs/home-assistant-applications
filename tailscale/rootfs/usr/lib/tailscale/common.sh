# shellcheck shell=bash
# ==============================================================================
# Kanso Labs Home Assistant Application: Tailscale
# What more than one of the services needs
# ==============================================================================

# Logs an error that did not stop the start, and has error-banner point at it
# once everything is up.
log_error_with_banner() {
  touch /run/tailscale-error
  bashio::log.error "$*"
}

# Whether Supervisor knows the network this host's default route is on.
default_interface_known() {
  eval "bashio::api.supervisor GET /network/interface/default/info false &> /dev/null ${LOG_FD}> /dev/null"
}

# Whether Supervisor answers about the network at all. While it does not, it
# reports no addresses, which must not be read as the host having none.
network_known() {
  eval "bashio::api.supervisor GET /network/info false &> /dev/null ${LOG_FD}> /dev/null"
}

# Whether the kernel forwards packets of the family of an address or a route.
forwarding_enabled() {
  if [[ "${1}" == *:* ]]; then
    [[ $(< /proc/sys/net/ipv6/conf/all/forwarding) -ne 0 ]]
  else
    [[ $(< /proc/sys/net/ipv4/ip_forward) -ne 0 ]]
  fi
}

link_local() {
  [[ "${1}" =~ ^fe[89ab][0-9a-f]: || "${1}" == 169.254.* ]]
}

# Reads addresses with their prefix, one per line, and prints the network of
# each, without duplicates.
networks_of() {
  local address info
  # The last line may lack its newline, and read then fails although it read it.
  while IFS= read -r address || [[ -n "${address}" ]]; do
    if bashio::var.is_empty "${address}" || link_local "${address}" \
      || ! forwarding_enabled "${address}"; then
      continue
    fi
    info=$(ipcalc --json "${address}")
    bashio::jq "${info}" '.NETWORK + "/" + .PREFIX'
  done | sort -u
}

# The networks this host is on, as Supervisor knows them, which leaves out
# Docker's own. It fails when Supervisor does not answer, rather than print the
# networks it got so far, since the missing ones would then lose their rules.
local_networks() {
  local interface interfaces family found addresses=''
  interfaces=$(bashio::network.interfaces) || return 1
  for interface in ${interfaces}; do
    for family in ipv4 ipv6; do
      found=$("bashio::network.${family}_address" "${interface}") || return 1
      addresses+="${found}"$'\n'
    done
  done
  networks_of <<< "${addresses}"
}

# This node's own addresses, or nothing while the interface does not have them.
tailscale_ipv4() {
  if ip -4 -o addr show dev tailscale0 2> /dev/null | grep 'inet ' > /dev/null; then
    tailscale ip -4 || true
  fi
}

tailscale_ipv6() {
  if ip -6 -o addr show dev tailscale0 scope global 2> /dev/null | grep 'inet6 ' > /dev/null; then
    tailscale ip -6 || true
  fi
}

# Every address of this host's own interfaces. The containers' and Tailscale's
# come and go without the network having changed. Docker names a bridge br- and
# twelve hexadecimal digits, which tells it from a bridge of the host's own.
host_addresses() {
  ip -o addr show scope global \
    | awk '$2 !~ /^(tailscale|veth|docker|hassio$)/ && $2 !~ /^br-[0-9a-f]{12}$/ { print $2, $3, $4 }' \
    | sort
}

# watch_network <function> [calls]. Calls the function whenever this host's addresses
# change, for as long as the service lives. The kernel has a new address before
# Supervisor does, so the function is called every ten seconds for five minutes
# after a change, and has to do nothing when there is nothing to do. When it
# fails, as it should while Supervisor does not answer, it is called until it
# succeeds: the rules from before stay, and the connection with them.
#
# With a number as well, it starts with that many calls still to make.
watch_network() {
  local addresses_before addresses_now calls_left="${2:-0}" failing=false
  # Two services watch at once, and bashio takes what the other one has just
  # flushed for an empty answer, so each has a cache of its own.
  __BASHIO_CACHE_DIR="/tmp/.bashio-${1}"
  addresses_before=$(host_addresses)
  while sleep 10; do
    addresses_now=$(host_addresses)
    if [[ "${addresses_now}" != "${addresses_before}" ]]; then
      bashio::log.info 'The addresses of this host have changed'
      addresses_before="${addresses_now}"
      calls_left=30
    fi
    if ((calls_left > 0)); then
      bashio::cache.flush_all
      if network_known && "${1}"; then
        calls_left=$((calls_left - 1))
        failing=false
      elif bashio::var.false "${failing}"; then
        bashio::log.warning 'Supervisor does not know the network right now. Trying again until it does.'
        failing=true
      fi
    fi
  done
}

# Tailscale looks its own routes up at priority 5270. A rule ahead of that, for
# each local network, leaves those to the host's own routing table.
readonly PROTECT_PRIORITY=5000

# The networks that have such a rule. ip leaves out the prefix of a single
# address.
protected_networks() {
  { ip -4 rule list; ip -6 rule list; } \
    | awk -v rule="${PROTECT_PRIORITY}:" '
      $1 == rule && $2 == "from" && $3 == "all" && $4 == "to" && $6 == "lookup" && $7 == "main" {
        if ($5 !~ /\//) $5 = $5 ($5 ~ /:/ ? "/128" : "/32")
        print $5
      }' \
    | sort -u
}

# protect_network <add|del> <network>
protect_network() {
  local family=-4
  if [[ "${2}" == *:* ]]; then family=-6; fi
  ip "${family}" rule "${1}" to "${2}" priority "${PROTECT_PRIORITY}" table main
}

# take_down <exit code> <signal> <service>, the arguments s6 gives a finish script.
# Any service that fails takes the application down with it, so that Supervisor
# sees it stop. Before everything has started once, exit code 125 tells s6 that
# the service will not come up, which fails the start as a whole.
take_down() {
  local code="${1}" signal="${2}" service="${3}" container
  container=$(< /run/s6-linux-init-container-results/exitcode)

  bashio::log.info \
    "Service ${service} exited with code ${code}" \
    "(by signal ${signal})"

  if [[ "${code}" -eq 256 ]]; then
    # Home Assistant stops an application with SIGTERM, so that is a shutdown
    # rather than a failure.
    if [[ "${signal}" -ne 15 && "${container}" -eq 0 ]]; then
      echo "$((128 + signal))" > /run/s6-linux-init-container-results/exitcode
    fi
    if [[ "${signal}" -eq 15 ]]; then
      exec /run/s6/basedir/bin/halt
    fi
  elif [[ "${code}" -ne 0 ]]; then
    if [[ "${container}" -eq 0 ]]; then
      echo "${code}" > /run/s6-linux-init-container-results/exitcode
    fi
    if ! bashio::fs.file_exists /run/tailscale-started; then
      exit 125
    fi
    exec /run/s6/basedir/bin/halt
  fi
}
