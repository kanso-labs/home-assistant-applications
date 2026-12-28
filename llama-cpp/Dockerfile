# https://contributors.home-assistant.io/apps/guides/dockerfile/
#
# Like Byparr and ClamAV, this starts from the image upstream publishes rather
# than a Home Assistant base image. llama.cpp publishes it for amd64 and arm64
# together, with a build of its CPU code for each generation of processor and
# the choice between them made at startup, so one image is fast on a new machine
# and still runs on an old one. A build on Alpine would give that up for whatever
# the compiler was told here, and would be this repository's to keep working.
#
# This is the plain server tag, which runs on the processor alone. Upstream's
# CUDA, Vulkan and other GPU images are other tags.
#
# The cost is that s6-overlay and bashio arrive here by hand rather than from
# the base image. Both are installed below, and the service layout under
# rootfs/ is unchanged from every other application.
#
# Upstream makes several numbered builds a day, and an image of about one of them.
# .github/renovate.json reads the number and says how often to take one.
ARG BUILD_FROM=ghcr.io/ggml-org/llama.cpp:server-b13741
FROM ${BUILD_FROM}

# Set shell
SHELL ["/bin/bash", "-o", "pipefail", "-c"]

ARG BUILD_ARCH=amd64
ARG BUILD_VERSION=dev
# renovate: datasource=github-releases depName=just-containers/s6-overlay
ARG S6_OVERLAY_VERSION=3.2.3.2
# renovate: datasource=github-releases depName=hassio-addons/bashio
ARG BASHIO_VERSION=0.20.0

# nginx is Ubuntu's own, unpinned: only Supervisor reaches it, see nginx.conf.
RUN \
  apt-get update && apt-get install --assume-yes --no-install-recommends \
    ca-certificates \
    curl \
    jq \
    nginx-light \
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
# other application; this one has to set it itself. Upstream's image runs
# llama-server as root and defines no other user, so the service does too.
ENTRYPOINT ["/init"]

# Supervisor shows the application as starting until the first result arrives,
# and with the watchdog on, restarts it when the check fails. llama-server
# answers /health with 200 once the model is loaded, with 503 before that, and
# needs no API key for it.
#
# The start period is a day because a first start downloads the model, which is
# gigabytes and takes as long as the connection makes it, and a restart in the
# middle would only delay it. It costs nothing later: a check that passes ends
# it, and from then on three failures in a row are a hang.
HEALTHCHECK --interval=30s --timeout=10s --start-period=24h --retries=3 \
  CMD curl -f -s -o /dev/null http://127.0.0.1:8080/health || exit 1

LABEL \
    org.opencontainers.image.title="Home Assistant Application: llama.cpp" \
    org.opencontainers.image.description="Runs a language model on your own processor, for Home Assistant's voice assistants and anything else that speaks the OpenAI API." \
    org.opencontainers.image.source="https://github.com/kanso-labs/home-assistant-applications" \
    org.opencontainers.image.licenses="MIT"
