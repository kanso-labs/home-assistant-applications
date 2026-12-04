# https://contributors.home-assistant.io/apps/guides/dockerfile/
#
# This starts from the image Authentik publishes, as Cleanuparr, Seerr, Lingarr
# and Profilarr do. Authentik's releases carry outpost binaries and OCI tarballs
# rather than a server archive, and building the server here would mean a Rust
# toolchain, a Node web build and a uv-locked Python environment — reproducing
# upstream's build rather than using it.
#
# What is different from those four is what gets added on top. Authentik is
# three containers upstream: PostgreSQL, a server and a worker. A Home Assistant
# application is one container, so PostgreSQL is installed here and the server
# and worker collapse into the single `allinone` mode upstream's entrypoint
# already supports. See DOCS.md.
ARG BUILD_FROM=ghcr.io/goauthentik/server:2026.11.0
FROM ${BUILD_FROM}

# s6-overlay has to come up as pid 1, and the base image ends on USER 1000.
USER root

# Set shell
SHELL ["/bin/bash", "-o", "pipefail", "-c"]

ARG BUILD_ARCH=amd64
ARG BUILD_VERSION=dev
# renovate: datasource=github-releases depName=just-containers/s6-overlay
ARG S6_OVERLAY_VERSION=3.2.3.2
# renovate: datasource=github-releases depName=hassio-addons/bashio
ARG BASHIO_VERSION=0.20.0

RUN \
  `# The base image purges curl on its way out, and bashio needs it at run` \
  `# time as well as for the downloads below. PostgreSQL is the whole reason` \
  `# this application can stand on its own, and its major version is named` \
  `# rather than left to Debian's postgresql, which follows the release. A` \
  `# base image on the next Debian would otherwise bring a server that cannot` \
  `# open the cluster every install already has; named, it fails this build` \
  `# at the package instead. The postgres service says what moving takes.` \
  `# openssl is not named: the image ships Authentik's own FIPS build and` \
  `# holds it, so naming it asks apt to swap in Debian's newer one and apt` \
  `# refuses. The run script's openssl rand uses the held one, and so does` \
  `# nginx, which installs against it without moving it. nginx is what` \
  `# ingress reaches, on a port of its own; the configuration its package` \
  `# ships is replaced by the one in rootfs/, which serves nothing else.` \
  apt-get update \
  && apt-get install --assume-yes --no-install-recommends \
    ca-certificates \
    curl \
    jq \
    nginx \
    postgresql-17 \
    xz-utils \
  \
  `# Debian creates a cluster at install time through its own wrapper, under` \
  `# /var/lib/postgresql, which is inside the image rather than on a volume.` \
  `# The service script makes its own cluster in /data instead, so this one` \
  `# would be a confusing copy that is never started and never backed up.` \
  && pg_dropcluster --stop 17 main \
  \
  && rm -f -r /var/lib/apt/lists/* \
  \
  && if [ "${BUILD_ARCH}" = "aarch64" ]; then S6_ARCH="aarch64"; \
  elif [ "${BUILD_ARCH}" = "amd64" ]; then S6_ARCH="x86_64"; \
  else echo "Unsupported architecture: ${BUILD_ARCH}" && exit 1; fi \
  \
  && curl -J -L -f --retry 8 --retry-all-errors --retry-max-time 180 \
      -o /tmp/s6-noarch.tar.xz \
      "https://github.com/just-containers/s6-overlay/releases/download/v${S6_OVERLAY_VERSION}/s6-overlay-noarch.tar.xz" \
  && curl -J -L -f --retry 8 --retry-all-errors --retry-max-time 180 \
      -o /tmp/s6-arch.tar.xz \
      "https://github.com/just-containers/s6-overlay/releases/download/v${S6_OVERLAY_VERSION}/s6-overlay-${S6_ARCH}.tar.xz" \
  && tar -C / -Jxpf /tmp/s6-noarch.tar.xz \
  && tar -C / -Jxpf /tmp/s6-arch.tar.xz \
  \
  `# bashio is what the service scripts read application options with, and` \
  `# the Home Assistant base images are the only place it ships prebuilt.` \
  && curl -J -L -f --retry 8 --retry-all-errors --retry-max-time 180 \
      -o /tmp/bashio.tar.gz \
      "https://github.com/hassio-addons/bashio/archive/v${BASHIO_VERSION}.tar.gz" \
  && mkdir -p /tmp/bashio \
  && tar -xzf /tmp/bashio.tar.gz --strip-components=1 -C /tmp/bashio \
  && mv /tmp/bashio/lib /usr/lib/bashio \
  && ln -s /usr/lib/bashio/bashio /usr/bin/bashio \
  \
  && rm -f -r \
    /tmp/*

# Copy root filesystem
COPY rootfs /

# Ingress rewrites the base Authentik writes into every page, in the two meta
# tags of header_js.html, and the interfaces' scripts build every address from
# it: the API, the websocket, the login flow they send a signed-out browser to,
# the other interface and their own assets. sub_filter matches nothing
# silently, so a release that moved the base out of those tags, or scripts that
# went back to an address written from the root, would leave ingress sending
# the browser to Home Assistant's own root while the published port, the health
# check and every other check here stayed green. So this fails the build when
# the template no longer holds either tag as nginx expects it, when the scripts
# no longer read the relative base from its tag or build the login flow's
# address from the base, and when the two root addresses 2026.8 wrote out whole,
# which nginx rewrote until 2026.11, come back. Any of those is the moment to
# look at rootfs/etc/nginx/nginx.conf again. nginx -t then reads that
# configuration with the nginx just installed.
RUN \
  for pattern in \
    '<meta name="ak-base-url" content="{{ base_url }}">' \
    '<meta name="ak-base-url-rel" content="{{ base_url_rel }}">' \
  ; do \
    grep -q -F -e "${pattern}" /authentik/core/templates/base/header_js.html \
      || { echo "header_js.html no longer holds ${pattern}" >&2; exit 1; }; \
  done \
  && for pattern in \
    'BaseURLRel:"ak-base-url-rel"' \
    '.api.base}flows/-/default/authentication/`' \
  ; do \
    grep -r -q -F --include='*.js' -e "${pattern}" /web/dist \
      || { echo "Authentik's scripts no longer hold ${pattern}" >&2; exit 1; }; \
  done \
  && for pattern in \
    '"/flows/-/default/authentication/"' \
    'window.location.assign("/if/user/")' \
  ; do \
    if grep -r -q -F --include='*.js' -e "${pattern}" /web/dist; then \
      echo "Authentik's scripts hold ${pattern} again" >&2; exit 1; \
    fi; \
  done \
  && echo "Authentik's page template and scripts take the base ingress rewrites" \
  && nginx -t -q

# s6-overlay is pid 1 here, in place of the image's own dumb-init and `ak`
# entrypoint. The run script still calls `ak`, so upstream keeps ownership of
# migrations and of waiting for the database.
ENTRYPOINT ["/init"]

# The base image's health check runs `ak healthcheck`, which as root chowns
# /data to the authentik user — and the PostgreSQL cluster lives under /data.
# It has to be replaced rather than removed: Supervisor reads the container's
# `Healthcheck` config, and `HEALTHCHECK NONE` writes `Test: ["NONE"]`, which is
# truthy. An application with no health check at all is reported started as soon
# as it runs, but one with an inert check waits in `startup` for a health status
# Docker never emits, and never comes out of it.
#
# A plain request for the liveness endpoint has none of `ak healthcheck`'s side
# effects and works whatever the host maps the port to. The start period is long
# because a first boot runs every migration and imports the default flows. 9000
# is Authentik with nothing in front of it, so nginx is not part of the check.
HEALTHCHECK --interval=30s --timeout=10s --start-period=600s --retries=5 \
    CMD curl -f -s -S -o /dev/null http://127.0.0.1:9000/-/health/live/ || exit 1

# Expose the ports
EXPOSE 9000 9443

LABEL \
    org.opencontainers.image.title="Home Assistant Application: Authentik" \
    org.opencontainers.image.description="Self-hosted identity provider for single sign-on." \
    org.opencontainers.image.source="https://github.com/kanso-labs/home-assistant-applications" \
    org.opencontainers.image.licenses="MIT"
