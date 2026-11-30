#!/usr/bin/env bash
# Boots the ClamAV image and checks that clamd answers the way Questarr expects:
# PING with PONG, the EICAR test file with a detection, a clean file with OK,
# and a stream over the size limit with a refusal Questarr can recognise.
#
#   .github/scripts/test-clamav.sh <image>
#
# Everything runs on a private Docker network that stands in for Home
# Assistant's internal one: the container under test is .10, reachable as
# 2dd33fbd-clamav as Questarr reaches it, and a stand-in Supervisor is .2.
#
# The signatures come from the official image of the same ClamAV release with
# them baked in, copied into /data before the first start, rather than from
# freshclam. Docker Hub serves CI reliably, and ClamAV's own mirror rate-limits
# the shared addresses CI runs from. That also checks that a start with
# signatures already in /data uses them rather than downloading them again.
set -euo pipefail

image="${1:?usage: $0 <image>}"
readonly prefix='clamavtest'
readonly toolbox="${prefix}-toolbox"
readonly app="${prefix}-clamav"
readonly host='2dd33fbd-clamav'
work="$(mktemp -d)"
readonly work

failures=0
pass() { echo "  ✓ $*"; }
fail() {
  echo "  ✗ $*"
  failures=$((failures + 1))
}
# Retries a command for up to the given number of seconds.
wait_for() {
  local seconds="${1}"
  shift
  local deadline=$((SECONDS + seconds))
  until "$@" > /dev/null 2>&1; do
    if [[ ${SECONDS} -ge ${deadline} ]]; then return 1; fi
    sleep 5
  done
}

cleanup() {
  docker rm -f "${app}" "${prefix}-supervisor" "${prefix}-seed" > /dev/null 2>&1 || true
  docker network rm "${prefix}-net" > /dev/null 2>&1 || true
  # The data folder is written by the container's clamav user.
  docker run --rm -v "${work}:/work" alpine:3.24 rm -rf /work/data > /dev/null 2>&1 || true
  rm -rf "${work}"
}
trap cleanup EXIT

echo 'Preparing the test network'

docker build -q -t "${toolbox}" - > /dev/null << 'DOCKERFILE'
FROM alpine:3.24
RUN apk add --no-cache python3
DOCKERFILE

docker network create --subnet 172.31.251.0/24 "${prefix}-net" > /dev/null
mkdir -p "${work}/bin" "${work}/data/database"

# Answers bashio as the Supervisor would.
cat > "${work}/bin/supervisor.py" << 'PYTHON'
import http.server, json
class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/addons/self/options/config':
            data = {'checks_per_day': 12}
        else:
            data = {'version': 'test'}
        body = json.dumps({'result': 'ok', 'data': data}).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(body)
    do_POST = do_GET
    def log_message(self, *args): pass
http.server.ThreadingHTTPServer(('0.0.0.0', 80), Handler).serve_forever()
PYTHON

# Speaks clamd's protocol as Questarr does, with z-prefixed commands, and
# prints the reply. INSTREAM sends the file in 64 KB chunks, each behind its
# length, then a zero length. A stream over StreamMaxLength is answered and
# then reset while it is still being sent, so the reply is read on the way.
cat > "${work}/bin/clamd.py" << 'PYTHON'
import socket, struct, sys
host, command = sys.argv[1], sys.argv[2]
s = socket.create_connection((host, 3310), timeout=300)
if command == 'PING':
    s.sendall(b'zPING\0')
else:
    if command == 'EICAR':
        data = [rb'X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*']
    elif command == 'CLEAN':
        data = [b'Nothing to see here.\n' * 1000]
    else:
        # Size in MB, sent as zeros.
        data = (b'\0' * 1024 * 1024 for _ in range(int(command)))
    s.sendall(b'zINSTREAM\0')
    try:
        for block in data:
            for i in range(0, len(block), 65536):
                chunk = block[i:i + 65536]
                s.sendall(struct.pack('>I', len(chunk)) + chunk)
        s.sendall(struct.pack('>I', 0))
    except (BrokenPipeError, ConnectionResetError):
        pass
reply = b''
try:
    while True:
        part = s.recv(4096)
        if not part:
            break
        reply += part
except ConnectionResetError:
    pass
print(reply.replace(b'\0', b'').decode().strip())
PYTHON

docker run -d --name "${prefix}-supervisor" --network "${prefix}-net" --ip 172.31.251.2 \
  -v "${work}/bin:/work/bin:ro" "${toolbox}" python3 /work/bin/supervisor.py > /dev/null

# The release this image is built from, with its signatures: the _base tag the
# Dockerfile names, without _base.
from="$(sed -n 's/^ARG BUILD_FROM=//p' "$(dirname "$0")/../../clamav/Dockerfile")"
seed="${from/_base/}"
echo "Copying the signatures out of ${seed}"
docker pull -q "${seed}" > /dev/null
docker create --name "${prefix}-seed" "${seed}" > /dev/null
docker cp -q "${prefix}-seed:/var/lib/clamav/." "${work}/data/database"
docker rm "${prefix}-seed" > /dev/null
find "${work}/data/database" -mindepth 1 -maxdepth 1 ! -name '*.c[lv]d' -exec rm -rf {} +

clamd() {
  docker run --rm --network "${prefix}-net" -v "${work}/bin:/work/bin:ro" "${toolbox}" \
    python3 /work/bin/clamd.py "${host}" "$1"
}
healthy() {
  [[ "$(docker inspect -f '{{.State.Health.Status}}' "${app}")" == 'healthy' ]]
}

echo 'Starting ClamAV'
docker run -d --name "${app}" --network "${prefix}-net" --ip 172.31.251.10 \
  --network-alias "${host}" --add-host supervisor:172.31.251.2 \
  -e SUPERVISOR_TOKEN=test -v "${work}/data:/data" "${image}" > /dev/null

if wait_for 300 healthy; then
  pass 'the health check reports clamd healthy'
else
  fail 'the health check never reported clamd healthy'
  docker logs "${app}" 2>&1 | tail -50
  exit 1
fi

echo 'Checking clamd'

reply="$(clamd PING)"
if [[ "${reply}" == 'PONG' ]]; then pass 'PING is answered with PONG'; else fail "PING was answered with '${reply}'"; fi

reply="$(clamd EICAR)"
if [[ "${reply}" == stream:*Eicar*FOUND ]]; then
  pass "the EICAR test file is detected: ${reply}"
else
  fail "the EICAR test file was answered with '${reply}'"
fi

reply="$(clamd CLEAN)"
if [[ "${reply}" == 'stream: OK' ]]; then pass 'a clean file is answered OK'; else fail "a clean file was answered with '${reply}'"; fi

# One megabyte over StreamMaxLength. Questarr recognises the refusal by
# "size limit exceeded" and holds the download for review.
reply="$(clamd 2001)"
if [[ "${reply}" == *'size limit exceeded'* ]]; then
  pass "a stream over 2000 MB is refused: ${reply}"
else
  fail "a stream over 2000 MB was answered with '${reply}'"
fi

# Still answering after the refusal.
reply="$(clamd PING)"
if [[ "${reply}" == 'PONG' ]]; then pass 'clamd still answers after the refusal'; else fail "after the refusal, PING was answered with '${reply}'"; fi

echo 'Checking the services'

logs="$(docker logs "${app}" 2>&1)"
if grep -q 'Using the signatures kept in /data/database' <<< "${logs}" \
  && ! grep -q 'Downloading the signatures' <<< "${logs}"; then
  pass 'the signatures already in /data are used, not downloaded again'
else
  fail 'the signatures in /data were not used as they were'
fi

# Both run as the image's clamav user, uid 1000, rather than root.
for daemon in clamd freshclam; do
  uid="$(docker top "${app}" -eo pid,uid,comm | awk -v d="${daemon}" '$3 == d { print $2; exit }')"
  if [[ "${uid}" == '1000' ]]; then
    pass "${daemon} runs as the clamav user"
  else
    fail "${daemon} is not running as the clamav user (uid '${uid}')"
  fi
done

if [[ ${failures} -gt 0 ]]; then
  echo
  docker logs "${app}" 2>&1 | tail -50
  echo "${failures} check(s) failed."
  exit 1
fi
echo 'Every check passed.'
