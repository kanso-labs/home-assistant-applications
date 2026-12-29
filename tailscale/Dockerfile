# https://contributors.home-assistant.io/apps/guides/dockerfile/
ARG BUILD_FROM=ghcr.io/home-assistant/base:3.25@sha256:819f73d679a1b47a63b600c367c9c7c811326b0fc40e45aceafbc177b8ea39cd

# Tailscale's own static binaries, downloaded and checked in a stage of its own,
# so that what the check needs stays out of the image.
FROM ${BUILD_FROM} AS download

ARG BUILD_ARCH=amd64
# The version Tailscale lists for Linux archives, rather than its newest release
# on GitHub, which can be for macOS or Windows alone.
# renovate: datasource=custom.tailscale depName=tailscale/tailscale
ARG TAILSCALE_VERSION=1.106.6

COPY download/tailscale.sh /usr/local/bin/download-tailscale

RUN \
  if [ "${BUILD_ARCH}" = "aarch64" ]; then ARCH="arm64"; \
  elif [ "${BUILD_ARCH}" = "amd64" ]; then ARCH="amd64"; \
  else echo "Unsupported architecture: ${BUILD_ARCH}" && exit 1; fi \
  && apk add --no-cache openssl \
  && download-tailscale "${TAILSCALE_VERSION}" "${ARCH}"

FROM ${BUILD_FROM}

# Set shell
SHELL ["/bin/bash", "-o", "pipefail", "-c"]

ARG BUILD_ARCH=amd64
ARG BUILD_VERSION=dev

# tailscaled drives iptables and iproute2. dnsmasq and socat are the DNS proxies
# MagicDNS needs, nftables holds this application's own firewall rules, ipcalc
# and coreutils' comm work out the networks, ethtool changes how the network
# interface forwards UDP, and nginx serves ingress.
#
# The group is what the firewall rules tell tailscaled's DNS queries by.
RUN \
  apk add --no-cache \
    bind-tools \
    coreutils \
    dnsmasq \
    ethtool \
    ipcalc \
    iproute2 \
    iptables \
    nftables \
    nginx \
    socat \
  && addgroup -S tailscaled

COPY --from=download /opt/tailscale/tailscale /opt/tailscale/tailscaled /usr/local/bin/

# Copy root filesystem
COPY rootfs /

# Runs before s6-overlay reads the service definitions, and takes out the ones
# the options do not ask for.
ENV S6_STAGE2_HOOK=/etc/s6-overlay/scripts/stage2-hook.sh

# Asks whether Tailscale is connected to its control server. The script allows
# for a login that nobody has done yet and for short losses of the internet
# itself, so three failures in a row mean it has been offline for good.
HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
  CMD healthcheck

LABEL \
    org.opencontainers.image.title="Home Assistant Application: Tailscale" \
    org.opencontainers.image.description="Joins Home Assistant to your Tailscale network, to reach it from anywhere." \
    org.opencontainers.image.source="https://github.com/kanso-labs/home-assistant-applications" \
    org.opencontainers.image.licenses="MIT"
