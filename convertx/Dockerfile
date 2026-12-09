# https://contributors.home-assistant.io/apps/guides/dockerfile/
#
# This starts from the image ConvertX publishes, as Questarr, Seerr and others
# here do. ConvertX publishes no release asset, and the image is where the work
# is: it compiles ConvertX into a single binary and installs every converter it
# drives, FFmpeg, LibreOffice, Calibre, ImageMagick, Inkscape, Pandoc, TeX Live
# and the rest, for amd64 and arm64 alike.
#
# The cost is that s6-overlay and bashio arrive here by hand rather than from
# the base image. Both are installed below, and the service layout under
# rootfs/ is unchanged from every other application.
#
# The image is built on Debian testing, so the Debian release underneath moves
# with each ConvertX release rather than with this repository.
ARG BUILD_FROM=ghcr.io/c4illin/convertx:v0.20.0
FROM ${BUILD_FROM}

# Set shell
SHELL ["/bin/bash", "-o", "pipefail", "-c"]

ARG BUILD_ARCH=amd64
ARG BUILD_VERSION=dev
# renovate: datasource=github-releases depName=just-containers/s6-overlay
ARG S6_OVERLAY_VERSION=3.2.3.2
# renovate: datasource=github-releases depName=hassio-addons/bashio
ARG BASHIO_VERSION=0.20.0
# nginx is what ingress and the published port reach; see nginx.conf. It comes
# from nginx.org's repository, which keeps every version, so that a pin holds
# and a new nginx produces a release rather than arriving silently. Debian's
# own archive keeps only the current version, and Debian testing's moves every
# few weeks. nginx.org builds for Debian's releases and not for testing, so
# this takes the trixie build, whose libraries testing still carries; the build
# fails at the install below if that stops being true. One version covers both
# architectures.
# renovate: datasource=deb depName=nginx registryUrl=https://nginx.org/packages/mainline/debian?suite=trixie&components=nginx&binaryArch=amd64
ARG NGINX_VERSION=1.31.11-1~trixie

# hadolint ignore=DL3008
RUN \
  apt-get update \
  \
  `# jq is what bashio reads options with, and xz-utils unpacks the s6` \
  `# tarballs. curl, bash and ca-certificates are already in the image.` \
  && apt-get install -y --no-install-recommends \
    jq \
    xz-utils \
  \
  `# apt reads an ASCII-armoured key from a .asc file as it is, so nginx.org's` \
  `# key needs no gpg to unpack it.` \
  && curl -J -L -f --retry 8 --retry-all-errors --retry-max-time 180 \
      -o /usr/share/keyrings/nginx-archive-keyring.asc \
      https://nginx.org/keys/nginx_signing.key \
  && echo "deb [signed-by=/usr/share/keyrings/nginx-archive-keyring.asc]" \
      "http://nginx.org/packages/mainline/debian trixie nginx" \
      > /etc/apt/sources.list.d/nginx.list \
  && apt-get update \
  && apt-get install -y --no-install-recommends \
    "nginx=${NGINX_VERSION}" \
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
  `# ConvertX keeps its database, the files people upload and what it` \
  `# converts them into in data/ under its working directory, /app. /data is` \
  `# where Supervisor keeps an application's own state, across updates and in` \
  `# backups. The image creates the directory empty.` \
  && rmdir /app/data \
  && ln -s /data /app/data \
  \
  && rm -f -r \
    /tmp/* \
    /var/lib/apt/lists/*

# Copy root filesystem
COPY rootfs /

# s6-overlay is pid 1 here, in place of the image's own entrypoint, which ran
# ConvertX as root unless PUID was set. The run script drops to the convertx
# user the image creates instead.
#
# A failing init-convertx stops the container rather than starting ConvertX
# with half of its setup done. Home Assistant's base images set this; s6's own
# default does not.
ENV S6_BEHAVIOUR_IF_STAGE2_FAILS=2
ENTRYPOINT ["/init"]
CMD []

# Supervisor shows the application as starting until the first result arrives,
# and with the watchdog on, restarts it when the check fails. Upstream's image
# declares no health check; ConvertX answers /healthcheck without signing in,
# under the path init-convertx gives it, which it writes to
# /run/convertx/webroot. 3002 is ConvertX with nothing in front of it, so nginx
# is not part of the check.
HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
  CMD curl -f -s -S -o /dev/null "http://127.0.0.1:3002$(cat /run/convertx/webroot)/healthcheck" || exit 1

# Expose the ports
EXPOSE 3000

LABEL \
    org.opencontainers.image.title="Home Assistant Application: ConvertX" \
    org.opencontainers.image.description="Self-hosted file converter for documents, ebooks, images, audio, video and more." \
    org.opencontainers.image.source="https://github.com/kanso-labs/home-assistant-applications" \
    org.opencontainers.image.licenses="MIT"
