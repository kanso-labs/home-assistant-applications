# https://contributors.home-assistant.io/apps/guides/dockerfile/
#
# There is no third-party application here: rclone's official build, on the
# Home Assistant base image with Python, and the script in rootfs that decides
# what to copy, when to turn an hour into one video, and what to tell Home
# Assistant. The script needs nothing beyond Python's standard library, and
# ffmpeg for the hours whose video it joins itself.
ARG BUILD_FROM=ghcr.io/home-assistant/base-python:3.15-alpine3.24@sha256:028776e0357d99735476e66e60c324034b456ef65c43d76fb4e249df27ff98e6
FROM ${BUILD_FROM}

# Set shell
SHELL ["/bin/bash", "-o", "pipefail", "-c"]

ARG BUILD_ARCH=amd64
ARG BUILD_VERSION=dev
# renovate: datasource=github-releases depName=rclone/rclone
ARG RCLONE_VERSION=1.76.1

# The fingerprint of the key rclone's releases are signed with, Nick
# Craig-Wood's, as https://rclone.org/release_signing/ gives it. The key itself
# is fetched with the release, and is trusted only if it is this one.
ARG SIGNING_KEY=FBF737ECE9F8AB18604BD2AC93935E02FF3B54FA

# tzdata is what names the hourly videos in Home Assistant's time zone. ffmpeg
# joins the segments of an hour that has a gap or an empty one, and encodes the
# picture shown for the gap, whose text is in Cantarell. gnupg checks the
# signature on rclone's checksums, and is removed again afterwards.
RUN \
  if [ "${BUILD_ARCH}" = "aarch64" ]; then ARCH="arm64"; \
  elif [ "${BUILD_ARCH}" = "amd64" ]; then ARCH="amd64"; \
  else echo "Unsupported architecture: ${BUILD_ARCH}" && exit 1; fi \
  \
  && apk add --no-cache ffmpeg font-cantarell tzdata \
  && apk add --no-cache --virtual .build-dependencies gnupg \
  \
  && release="https://github.com/rclone/rclone/releases/download/v${RCLONE_VERSION}" \
  && archive="rclone-v${RCLONE_VERSION}-linux-${ARCH}.zip" \
  && curl -J -L -f --retry 8 --retry-all-errors --retry-max-time 180 \
      -o "/tmp/${archive}" "${release}/${archive}" \
  && curl -J -L -f --retry 8 --retry-all-errors --retry-max-time 180 \
      -o /tmp/SHA256SUMS "${release}/SHA256SUMS" \
  && curl -J -L -f --retry 8 --retry-all-errors --retry-max-time 180 \
      -o /tmp/KEYS https://rclone.org/KEYS \
  \
  `# The release publishes a signed list of checksums. The signature has to` \
  `# be good and made by the pinned key, and the archive has to match its line` \
  `# in that list, so a truncated or substituted download fails here rather` \
  `# than at run time.` \
  && export GNUPGHOME=/tmp/gnupg \
  && mkdir -m 700 "${GNUPGHOME}" \
  && gpg --batch --quiet --import /tmp/KEYS \
  `# grep reads to the end rather than stopping at the match with -q, which` \
  `# would fail gpg on a closed pipe.` \
  && gpg --batch --status-fd 1 --verify /tmp/SHA256SUMS 2> /dev/null \
    | grep -E "^\[GNUPG:\] VALIDSIG .* ${SIGNING_KEY}$" > /dev/null \
  && gpg --batch --quiet --decrypt /tmp/SHA256SUMS 2> /dev/null > /tmp/SHA256SUMS.verified \
  && (cd /tmp && grep " ${archive}$" SHA256SUMS.verified | sha256sum -c -) \
  \
  && unzip -q -j "/tmp/${archive}" "rclone-v${RCLONE_VERSION}-linux-${ARCH}/rclone" -d /usr/local/bin \
  && chmod 755 /usr/local/bin/rclone \
  `# rclone reads RCLONE_ variables as flags, and the version ARG would be` \
  `# read as its --version.` \
  && env -u RCLONE_VERSION rclone version \
  \
  && apk del --no-cache .build-dependencies \
  && rm -f -r \
    /tmp/*

# Copy root filesystem
COPY rootfs /

# Supervisor shows the application as starting until the first result arrives,
# and with the watchdog on, restarts it when the check fails. The application
# serves nothing to probe, so the check asks whether the loop is still turning:
# it writes a heartbeat after every cycle, and a cycle that has not ended in an
# hour is stuck, since even one that uploads a whole day's catch-up writes it
# between hours. The start period covers the first cycle, which may be long.
HEALTHCHECK --interval=60s --timeout=10s --start-period=3600s --retries=3 \
  CMD [ -n "$(find /tmp/frigate-backup-heartbeat -mmin -60 2> /dev/null)" ] || exit 1

LABEL \
    org.opencontainers.image.title="Home Assistant Application: Frigate Backup" \
    org.opencontainers.image.description="Copies Frigate's recordings to Google Drive or any other rclone remote." \
    org.opencontainers.image.source="https://github.com/kanso-labs/home-assistant-applications" \
    org.opencontainers.image.licenses="MIT"
