# https://contributors.home-assistant.io/apps/guides/dockerfile/
#
# Like Byparr, this starts from the image upstream publishes rather than a Home
# Assistant base image. Alpine packages ClamAV's long-term 1.4 series alone, and
# the official image built on Alpine is published for amd64 only. The Debian
# build is published for amd64 and arm64 together, at the current release.
#
# The _base tag is the one without signatures: they are downloaded into /data
# on a first start instead, and kept up to date there by freshclam, so the
# 110 MB the other tags bake in would only be replaced. .github/renovate.json reads
# the tag's version so that a new ClamAV release is offered.
#
# The cost is that s6-overlay and bashio arrive here by hand rather than from
# the base image. Both are installed below, and the service layout under
# rootfs/ is unchanged from every other application.
ARG BUILD_FROM=clamav/clamav:1.5.5_base-debian13-slim
FROM ${BUILD_FROM}

# Set shell
SHELL ["/bin/bash", "-o", "pipefail", "-c"]

ARG BUILD_ARCH=amd64
ARG BUILD_VERSION=dev
# renovate: datasource=github-releases depName=just-containers/s6-overlay
ARG S6_OVERLAY_VERSION=3.2.3.2
# renovate: datasource=github-releases depName=hassio-addons/bashio
ARG BASHIO_VERSION=0.20.0

# s6-overlay's defaults otherwise. The Home Assistant base images set both for
# every other application. The first stops the container when the init service
# fails, rather than start clamd with no signatures. The second lets that init
# service take as long as a first download of the signatures needs, where the
# default would give up after five seconds.
ENV \
  S6_BEHAVIOUR_IF_STAGE2_FAILS=2 \
  S6_CMD_WAIT_FOR_SERVICES_MAXTIME=0

# s6-overlay's noarch tarball replaces the /init the upstream image starts with,
# which ran freshclam and clamd itself. The services under rootfs/ do so now.
RUN \
  apt-get update && apt-get install --assume-yes --no-install-recommends \
    ca-certificates \
    curl \
    jq \
    xz-utils \
  && rm -rf /var/lib/apt/lists/* \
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

# s6-overlay is pid 1 here. The Home Assistant base images set this for every
# other application; this one has to set it itself.
ENTRYPOINT ["/init"]

# Supervisor shows the application as starting until the first result arrives,
# and with the watchdog on, restarts it when the check fails. This asks clamd
# itself, with the PING its protocol answers PONG to, as upstream's own check
# does. It is set here rather than inherited so that its timings are written
# down: the start period covers a first start, which downloads the signatures
# before clamd loads them, and upstream's six minutes can be short of that on
# a slow connection. clamd also answers nothing while it reloads the
# signatures after an update (ConcurrentDatabaseReload is off), which takes
# about a minute on a fast machine and more on a Raspberry Pi, so six failures
# in a row, three minutes, count as a hang rather than three.
HEALTHCHECK --interval=30s --timeout=10s --start-period=600s --retries=6 \
  CMD [ "$(printf 'PING\n' | nc -w 5 127.0.0.1 3310)" = 'PONG' ] || exit 1

LABEL \
    org.opencontainers.image.title="Home Assistant Application: ClamAV" \
    org.opencontainers.image.description="Virus scanner that Questarr sends each download to before importing it." \
    org.opencontainers.image.source="https://github.com/kanso-labs/home-assistant-applications" \
    org.opencontainers.image.licenses="MIT"
