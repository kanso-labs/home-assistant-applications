#!/command/with-contenv bashio
# shellcheck shell=bash
# ==============================================================================
# Kanso Labs Home Assistant Application: Tailscale
# Leaves out the services the options do not ask for
# ==============================================================================
# s6-overlay runs this before it reads the service definitions, so what is
# removed here never starts.
#
# It also changes two options that cannot work as they are. Refusing to start
# would be the plain answer, but this application may be the only way to reach
# the Home Assistant whose options have to be corrected.

# shellcheck source-path=SCRIPTDIR/../../.. source=usr/lib/tailscale/common.sh
source /usr/lib/tailscale/common.sh

readonly BUNDLE='/etc/s6-overlay/user-bundles.d/user/contents.d'
readonly SERVICES='/etc/s6-overlay/s6-rc.d'

declare dns target

# Without the options, everything below would decide wrongly, and in silence.
if ! eval "bashio::api.supervisor GET /addons/self/options/config false &> /dev/null ${LOG_FD}> /dev/null"; then
  bashio::exit.nok 'Supervisor did not give this application its options'
fi

for dns in $(bashio::dns.locals); do
  if [[ "${dns}" == 'dns://100.100.100.100' || "${dns}" == 'dns://fd7a:115c:a1e0::53' ]]; then
    log_error_with_banner "MagicDNS's address, ${dns#dns://}, is a DNS server under Settings, System, Network, which would send DNS queries in a loop."
    log_error_with_banner 'userspace_networking has been turned on, which turns MagicDNS off. Remove the address there, see "DNS" in the documentation, then turn the option off again.'
    bashio::app.option 'userspace_networking' '^true'
    break
  fi
done

if bashio::config.true 'advertise_exit_node' && bashio::config.has_value 'exit_node'; then
  log_error_with_banner 'This device cannot be an exit node and use one. exit_node has been cleared, and advertise_exit_node kept.'
  bashio::app.option 'exit_node'
fi

for target in $(
  bashio::config 'services' \
    | jq -r '.target // empty | capture("^[^:]+://\\[(?<address>[^\\]]+)\\]:[0-9]+$").address'
); do
  if ! ipcalc -c "${target}/128" &> /dev/null; then
    log_error_with_banner "${target}, in services, is not an IPv6 address. No service is changed until it is corrected."
    rm -f "${BUNDLE}/tailscale-services" \
      "${SERVICES}/share-homeassistant/dependencies.d/tailscale-services"
    touch "${SERVICES}/share-homeassistant/dependencies.d/tailscale-up"
  fi
done

if bashio::config.true 'userspace_networking'; then
  # No interface, and so no firewall, no routes and no MagicDNS on this host.
  rm -f "${BUNDLE}/forwarding" "${BUNDLE}/magicdns-ingress-proxy" \
    "${BUNDLE}/magicdns-watch" "${BUNDLE}/mss-clamping" \
    "${SERVICES}/tailscaled/dependencies.d/magicdns-egress-proxy"
elif bashio::config.false 'accept_dns' || bashio::config.has_value 'exit_node'; then
  # The proxies are then set up the same way whatever the tailnet's DNS settings
  # become.
  rm -f "${BUNDLE}/magicdns-watch"
fi

if bashio::config.true 'userspace_networking' || bashio::config.false 'accept_routes'; then
  rm -f "${SERVICES}/tailscale-up/dependencies.d/protect-subnets"
fi

if bashio::config.false 'taildrop'; then
  rm -f "${BUNDLE}/taildrop"
fi

if bashio::config.equals 'share_homeassistant' 'disabled'; then
  rm -f "${BUNDLE}/share-homeassistant"
fi
