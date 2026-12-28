# shellcheck shell=bash
# ==============================================================================
# Kanso Labs Home Assistant Application: Tailscale
# The rules this application adds to the host's firewall, beside tailscaled's
# ==============================================================================
# They are native nftables, in tables of their own, so that removing them is
# removing the table, and nothing in Docker's or tailscaled's chains is touched.
# Native rules also need none of the iptables extensions that a Home Assistant
# OS kernel may be without: meta skgid does what iptables' owner match does,
# and Home Assistant OS ships that module on every board only from 19.0.
#
# The nat chains sit just behind the ones iptables uses, at -99 rather than
# -100, so that a port a container publishes keeps going to the container.
#
# The exception is the rule in accept_magicdns_replies, which has to be in the
# chain it makes an exception to.

readonly MAGICDNS_IPV4='100.100.100.100'
readonly MAGICDNS_IPV6='fd7a:115c:a1e0::53'
readonly EGRESS_IPV4='127.100.100.100'
readonly PORTS_FILE='/run/tailscale-dns-ports'

# replace_table <family> <table>, with the table's content on standard input.
# Naming it first makes deleting it safe when it is not there, and one
# transaction never leaves the host without the rules in between.
replace_table() {
  local content
  content=$(cat)
  nft -f - << NFT
table ${1} ${2} {}
delete table ${1} ${2}
table ${1} ${2} {
${content}
}
NFT
}

remove_table() {
  nft -f - << NFT
table ${1} ${2} {}
delete table ${1} ${2}
NFT
}

# The ports the two dnsmasq listen on, chosen once when the application starts.
egress_port() { cut -d ' ' -f 1 "${PORTS_FILE}"; }
ingress_port() { cut -d ' ' -f 2 "${PORTS_FILE}"; }

# Home Assistant's DNS server asks MagicDNS through this host. Until the ingress
# proxy answers in its place, those queries are dropped: tailscaled would send
# the names it does not know back to Home Assistant's DNS server, in a loop.
hold_magicdns() {
  replace_table ip tailscale_app_hold << NFT
  chain prerouting {
    type filter hook prerouting priority -150;
    iifname "hassio" ip daddr ${MAGICDNS_IPV4} meta l4proto { tcp, udp } th dport 53 drop
  }
  chain output {
    type filter hook output priority -150;
    ip daddr ${MAGICDNS_IPV4} meta l4proto { tcp, udp } th dport 53 drop
  }
NFT
  replace_table ip6 tailscale_app_hold << NFT
  chain prerouting {
    type filter hook prerouting priority -150;
    iifname "hassio" ip6 daddr ${MAGICDNS_IPV6} meta l4proto { tcp, udp } th dport 53 drop
  }
  chain output {
    type filter hook output priority -150;
    ip6 daddr ${MAGICDNS_IPV6} meta l4proto { tcp, udp } th dport 53 drop
  }
NFT
}

release_magicdns() {
  remove_table ip tailscale_app_hold
  remove_table ip6 tailscale_app_hold
}

# resolv.conf can name an address but not a port, and another DNS server on this
# host may already hold port 53 on every address.
redirect_egress() {
  replace_table ip tailscale_app_egress << NFT
  chain output {
    type nat hook output priority -99;
    ip daddr ${EGRESS_IPV4} meta l4proto { tcp, udp } th dport 53 dnat to ${EGRESS_IPV4}:$(egress_port)
  }
NFT
}

remove_egress() {
  remove_table ip tailscale_app_egress
}

# redirect_magicdns <ip|ip6> <this node's address in that family>. Everything
# asking for MagicDNS gets the ingress proxy, except tailscaled and the proxy
# itself, which run under the group tailscaled.
redirect_magicdns() {
  local family="${1}" address="${2}" target magicdns
  if [[ "${family}" == ip6 ]]; then
    magicdns="${MAGICDNS_IPV6}"
    target="[${address}]:$(ingress_port)"
  else
    magicdns="${MAGICDNS_IPV4}"
    target="${address}:$(ingress_port)"
  fi
  replace_table "${family}" tailscale_app_magicdns << NFT
  chain prerouting {
    type nat hook prerouting priority -99;
    iifname "hassio" ${family} daddr ${magicdns} meta l4proto { tcp, udp } th dport 53 dnat to ${target}
  }
  chain output {
    type nat hook output priority -99;
    ${family} daddr ${magicdns} meta skgid != $(getent group tailscaled | cut -d : -f 3) meta l4proto { tcp, udp } th dport 53 dnat to ${target}
  }
NFT
}

remove_magicdns() {
  remove_table ip tailscale_app_magicdns
  remove_table ip6 tailscale_app_magicdns
}

# An answer the proxy gives this host itself comes from a tailnet address over
# the loopback interface, which tailscaled's own chain drops as spoofed. Only a
# rule ahead of that chain, in the same INPUT, can let it in.
# accept_magicdns_replies <iptables|ip6tables> <address> <sport|dport>
accept_magicdns_replies() {
  local proto
  for proto in udp tcp; do
    if ! "${1}" -C INPUT -i lo -s "${2}" -p "${proto}" "--${3}" 53 -j ACCEPT 2> /dev/null; then
      "${1}" -I INPUT 1 -i lo -s "${2}" -p "${proto}" "--${3}" 53 -j ACCEPT
    fi
  done
}

remove_magicdns_replies() {
  local proto port
  for proto in udp tcp; do
    for port in sport dport; do
      while iptables -D INPUT -i lo -s "${MAGICDNS_IPV4}" -p "${proto}" "--${port}" 53 -j ACCEPT 2> /dev/null; do :; done
      while ip6tables -D INPUT -i lo -s "${MAGICDNS_IPV6}" -p "${proto}" "--${port}" 53 -j ACCEPT 2> /dev/null; do :; done
    done
  done
}

# forward_to_host <ip|ip6> <this node's address> <the host's address>. What the
# tailnet sends to this node goes to the host's own address, where the ports of
# every application are, except what is meant for the ingress proxy.
forward_to_host() {
  replace_table "${1}" tailscale_app_forwarding << NFT
  chain prerouting {
    type nat hook prerouting priority -99;
    ${1} daddr ${2} meta l4proto { tcp, udp } th dport $(ingress_port) return
    ${1} daddr ${2} dnat to ${3}
  }
  chain output {
    type nat hook output priority -99;
    ${1} daddr ${2} meta l4proto { tcp, udp } th dport $(ingress_port) return
    ${1} daddr ${2} dnat to ${3}
  }
NFT
}

remove_forwarding() {
  remove_table ip tailscale_app_forwarding
  remove_table ip6 tailscale_app_forwarding
}

# Keeps TCP segments within the tunnel's MTU, for a subnet router whose clients
# do not run Tailscale. The kernel only ever lowers the size this way.
clamp_mss() {
  replace_table inet tailscale_app_mss << 'NFT'
  chain forward {
    type filter hook forward priority mangle;
    oifname "tailscale0" tcp flags & (syn | rst) == syn tcp option maxseg size set rt mtu
  }
NFT
}

remove_mss() {
  remove_table inet tailscale_app_mss
}
