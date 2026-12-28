#!/usr/bin/env bash
# ==============================================================================
# Kanso Labs Home Assistant Application: Tailscale
# Downloads Tailscale's official static binaries and checks their signature
# ==============================================================================
# Runs in the first stage of the Dockerfile, and nothing here reaches the image
# but the two binaries it leaves in /opt/tailscale.
#
#   tailscale.sh <version> <arm64|amd64>
#
# Tailscale signs in two steps, as its own updater checks them, in
# https://github.com/tailscale/tailscale/tree/main/clientupdate/distsign: a root
# key, kept offline, signs distsign.pub, the keys releases are signed with, and
# one of those signs the archive. What it signs is the archive's BLAKE2s-256
# digest followed by its length, as 64 bits with the lowest byte first. Every
# key is Ed25519.
#
# Tailscale can replace the release key, and then no longer vouches for an
# archive signed with the old one. The build of a version that old fails here,
# and moving to the current version is what repairs it.
set -euo pipefail

readonly version="${1:?usage: $0 <version> <arch>}"
readonly arch="${2:?usage: $0 <version> <arch>}"
readonly site='https://pkgs.tailscale.com'
readonly archive="tailscale_${version}_${arch}.tgz"

# The root keys, from clientupdate/distsign/roots in Tailscale's source, where
# they are compiled into the client. They are the one thing here that is trusted
# rather than checked.
readonly roots=(
  'Psrabv2YNiEDhPlnLVSMtB5EKACm7zxvKxfvYD4i7X8='
  'ZjjKhUHBtLNRSO1dhOTjrXJGJ8lDe1594WM2XDuheVQ='
)

work="$(mktemp -d)"
readonly work
trap 'rm -rf "${work}"' EXIT
cd "${work}"

fetch() {
  curl -J -L -f -sS --retry 8 --retry-all-errors --retry-max-time 180 \
    -o "${1}" "${2}"
}

# verify <base64 public key> <message> <signature>. The bytes in front of the
# key are what make it an Ed25519 public key in the form openssl reads.
verify() {
  {
    printf '\x30\x2a\x30\x05\x06\x03\x2b\x65\x70\x03\x21\x00'
    base64 -d <<< "${1}"
  } > key.der
  openssl pkeyutl -verify -pubin -keyform DER -inkey key.der -rawin \
    -in "${2}" -sigfile "${3}" > /dev/null 2>&1
}

# signed_by_any <message> <signature> <key>…
signed_by_any() {
  local message="${1}" signature="${2}" key
  shift 2
  for key in "$@"; do
    if verify "${key}" "${message}" "${signature}"; then return 0; fi
  done
  return 1
}

fetch distsign.pub "${site}/distsign.pub"
fetch distsign.pub.sig "${site}/distsign.pub.sig"
if ! signed_by_any distsign.pub distsign.pub.sig "${roots[@]}"; then
  echo 'The release keys are not signed by a Tailscale root key.' >&2
  exit 1
fi
mapfile -t release_keys < <(grep -v -e '-----' distsign.pub)

fetch "${archive}" "${site}/stable/${archive}"
fetch "${archive}.sig" "${site}/stable/${archive}.sig"
length="$(printf '%016x' "$(stat -c %s "${archive}")")"
{
  openssl dgst -blake2s256 -binary "${archive}"
  for ((i = 14; i >= 0; i -= 2)); do printf '%b' "\\x${length:i:2}"; done
} > message
if ! signed_by_any message "${archive}.sig" "${release_keys[@]}"; then
  echo "${archive} is not signed by a Tailscale release key." >&2
  exit 1
fi
echo "${archive}: signature OK"

mkdir -p /opt/tailscale
tar -x -z -f "${archive}" -C /opt/tailscale --strip-components 1 \
  "tailscale_${version}_${arch}/tailscale" \
  "tailscale_${version}_${arch}/tailscaled"
