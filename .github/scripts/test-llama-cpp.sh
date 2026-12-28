#!/usr/bin/env bash
# Boots the llama.cpp image as Home Assistant would, and asks llama-server what
# Home Assistant asks: which models there are, for an answer, and for one with
# tools.
#
#   .github/scripts/test-llama-cpp.sh <image>
#
# Everything runs on a Docker network with the addresses Home Assistant's own
# has, since the application answers ingress for the Supervisor's address alone.
# The Supervisor and Hugging Face are stand-ins. The model is a real one of 1.2 MB, too small
# to say anything sensible, so this checks that llama-server answers and never
# what. Hugging Face's stand-in cuts the first download off half way.
#
# What the application does before llama-server starts has a test of its own,
# test-llama-cpp/logic.sh, which needs no image.
set -euo pipefail

image="${1:?usage: $0 <image>}"
readonly prefix='llamacpptest'
readonly toolbox="${prefix}-toolbox"
readonly app="${prefix}-app"
readonly host='2dd33fbd-llama-cpp'
readonly key='sk-TESTKEY-ZqXw'
readonly model='stories260K-f32'
readonly model_commit='479896ec924af6d40fd419ab8f4d1eb2101de00d'
readonly model_sha256='270cba1bd5109f42d03350f60406024560464db173c0e387d91f0426d3bd256d'
here="$(cd "$(dirname "$0")" && pwd)"
work="$(mktemp -d)"
readonly here work

failures=0
pass() { echo "  ✓ $*"; }
fail() {
  echo "  ✗ $*"
  failures=$((failures + 1))
}
check() {
  local what="${1}"
  shift
  if "$@"; then pass "${what}"; else fail "${what}"; fi
}
# Retries a command for up to the given number of seconds.
wait_for() {
  local seconds="${1}"
  shift
  local deadline=$((SECONDS + seconds))
  until "$@" > /dev/null 2>&1; do
    if [[ ${SECONDS} -ge ${deadline} ]]; then return 1; fi
    sleep 2
  done
}

cleanup() {
  docker rm -f "${app}" "${prefix}-supervisor" "${prefix}-huggingface" > /dev/null 2>&1 || true
  docker network rm "${prefix}-net" > /dev/null 2>&1 || true
  # The data folder is written by root in the container.
  docker run --rm -v "${work}:/work" alpine:3.24 rm -rf /work/data > /dev/null 2>&1 || true
  rm -rf "${work}"
}
trap cleanup EXIT

echo 'Preparing the test network'
docker build -q -t "${toolbox}" - > /dev/null << 'DOCKERFILE'
FROM alpine:3.24
RUN apk add --no-cache curl python3
DOCKERFILE

mkdir -p "${work}/bin" "${work}/data" "${work}/config" "${work}/hub/test/stories-dropped"
curl -L -f -s --retry 8 --retry-all-errors --retry-max-time 180 \
  -o "${work}/hub/test/stories-dropped/${model}.gguf" \
  "https://huggingface.co/ggml-org/test-model-stories260K/resolve/${model_commit}/${model}.gguf"
echo "${model_sha256}  ${work}/hub/test/stories-dropped/${model}.gguf" | sha256sum --check --quiet
cp "${here}/test-llama-cpp/huggingface.py" "${work}/bin/"
: > "${work}/requests"

# Answers bashio as the Supervisor would, with the options below.
cat > "${work}/bin/supervisor.py" << 'PYTHON'
import http.server, json
class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/addons/self/options/config':
            with open('/work/options.json') as file:
                data = json.load(file)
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
options() {
  cat > "${work}/options.json" << JSON
{
  "api_key": "${key}", "context_size": 2048, "delete_unused_models": false,
  "log_level": "debug", "model": "${1}", "parallel_slots": 1,
  "prompt_cache_mb": 64, "reasoning": "off", "threads": 2
}
JSON
}

docker network create --subnet 172.30.32.0/23 "${prefix}-net" > /dev/null
docker run -d --name "${prefix}-supervisor" --network "${prefix}-net" --ip 172.30.32.2 \
  -v "${work}:/work:ro" "${toolbox}" python3 /work/bin/supervisor.py > /dev/null
docker run -d --name "${prefix}-huggingface" --network "${prefix}-net" --ip 172.30.32.3 \
  -v "${work}/bin:/work/bin:ro" -v "${work}/hub:/work/hub:ro" -v "${work}/requests:/work/requests" \
  "${toolbox}" python3 /work/bin/huggingface.py 80 /work/hub /work/requests > /dev/null

# Supervisor creates a new container on every start, which keeps /data alone.
start() {
  docker rm -f "${app}" > /dev/null 2>&1 || true
  docker run -d --name "${app}" --network "${prefix}-net" --ip 172.30.33.10 \
    --network-alias "${host}" --add-host supervisor:172.30.32.2 \
    -e SUPERVISOR_TOKEN=test -e HF_ENDPOINT=http://172.30.32.3 \
    -v "${work}/data:/data" -v "${work}/config:/config:ro" "${image}" > /dev/null
}
healthy() { [[ "$(docker inspect -f '{{.State.Health.Status}}' "${app}")" == 'healthy' ]]; }
stopped() { [[ "$(docker inspect -f '{{.State.Running}}' "${app}")" == 'false' ]]; }
settled() { healthy || stopped; }
exit_code() { docker inspect -f '{{.State.ExitCode}}' "${app}"; }
logs() { docker logs "${app}" 2>&1; }
# Everything the application logs, over every container, for the secrets check.
keep_logs() { logs >> "${work}/logs"; }
request() {
  docker run --rm -i --network "${prefix}-net" "${toolbox}" curl -s --max-time 120 "$@"
}
api() { request -H "Authorization: Bearer ${key}" -H 'Content-Type: application/json' "$@"; }
status() { request -o /dev/null -w '%{http_code}' "$@"; }

# As ingress asks: from the Supervisor, and naming the address the browser is on.
# Home Assistant takes Accept-Encoding off, and Supervisor's HTTP client puts
# its own back today, so both are asked for.
ingress() {
  docker exec -i "${prefix}-supervisor" curl -s --max-time 120 -H 'Host: homeassistant.local:8123' \
    -H 'Origin: http://homeassistant.local:8123' -H 'Sec-Fetch-Site: same-origin' "$@"
}

# Whether the last answer is what a jq expression says it should be.
answered() { jq -e "${1}" <<< "${answer}" > /dev/null; }

# A system prompt long enough for the disk cache to keep.
devices="$(for number in $(seq 60); do printf 'Lamp %s is off. ' "${number}"; done)"
readonly devices
chat() {
  jq -n --arg system "You control a house. ${devices}" --argjson more "${1:-{\}}" '{
    model: "'"${model}"'", max_tokens: 16, messages: [
      {role: "system", content: $system}, {role: "user", content: "Turn on the lamp."}]} + $more' \
    | api -d @- "http://${host}:8080/v1/chat/completions"
}
readonly tools='{"tools": [{"type": "function", "function": {"name": "HassTurnOn",
  "description": "Turns on a device",
  "parameters": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}}}]}'

echo 'Starting llama.cpp for the first time'
options 'test/stories-dropped:F32'
start
wait_for 180 settled || true
if ! healthy; then
  fail 'the health check never reported llama-server healthy'
  logs | tail -50
  exit 1
fi
pass 'the health check reports llama-server healthy'
check 'the download that was cut off carried on' grep -q 'resolve/main/.* bytes=[1-9]' "${work}/requests"

echo 'Asking what Home Assistant asks'
base="http://${host}:8080"
check '/v1/models lists the model by its file name' \
  test "$(api "${base}/v1/models" | jq -r '.data[].id')" = "${model}"
answer="$(chat)"
check 'a chat completion is answered' answered '.choices[0].message.role == "assistant"'
check 'its timings are there' answered '.timings.prompt_n > 256 and .timings.cache_n == 0'
answer="$(chat)"
check 'the same prompt again comes out of the cache' answered '.timings.cache_n > 256'
answer="$(chat "${tools}")"
check 'a request with tools is accepted' answered '.choices | length == 1'
answer="$(chat '{"stream": true}')"
check 'an answer can be streamed' grep -q '^data: \[DONE\]' <<< "${answer}"

echo 'Opening the chat page'
answer="$(ingress "http://${host}:8099/")"
check 'ingress gets the page, uncompressed' grep -q -i '<!doctype html>' <<< "${answer}"
check 'and compressed when it asks for that' \
  grep -q -i '<!doctype html>' <<< "$(ingress --compressed -H 'Accept-Encoding: gzip, deflate' "http://${host}:8099/")"
script="$(grep -o -m 1 '_app/immutable/entry/start[^"]*\.js' <<< "${answer}" | head -n 1 || true)"
check 'and its scripts' test "$(ingress -o /dev/null -w '%{http_code}' "http://${host}:8099/${script:-missing}")" = 200
answer="$(ingress -H "Authorization: Bearer ${key}" -H 'Content-Type: application/json' \
  -d '{"messages": [{"role": "user", "content": "Hello"}], "max_tokens": 4}' "http://${host}:8099/v1/chat/completions")"
check 'and can hold a conversation' answered '.choices | length == 1'

echo 'Asking what nobody should'
check 'a request without the key is refused' test "$(status "${base}/v1/models")" = 401
check 'a page of another site is refused' \
  test "$(status -H "Authorization: Bearer ${key}" -H 'Origin: http://elsewhere.example' "${base}/v1/models")" = 403
check 'the ingress port answers only the Supervisor' test "$(status "http://${host}:8099/")" = 403
check 'llama-server is not given the Supervisor token' \
  docker exec "${app}" bash -c "! tr '\0' '\n' < /proc/\$(pgrep -x llama-server)/environ | grep -q '^SUPERVISOR_TOKEN='"

echo 'Stopping, and starting again'
docker stop -t 60 "${app}" > /dev/null
keep_logs
check 'a stop is not a failure' test "$(exit_code)" = 0
check 'the prompt cache is saved' test -n "$(docker run --rm -v "${work}/data:/data:ro" "${toolbox}" find /data/prompt-cache -name '*.cache' -size +0)"
# A build whose number cannot be read loses its cache at every start.
build="$(sed -n -E 's/^ARG BUILD_FROM=.*:server-b([0-9]+).*/\1/p' "${here}/../../llama-cpp/Dockerfile")"
check "under the number of the pinned build, ${build:-unknown}" \
  test "$(docker run --rm -v "${work}/data:/data:ro" "${toolbox}" ls /data/prompt-cache)" = "${build:-unread}"
before="$(wc -l < "${work}/requests")"
start
check 'it is healthy again' wait_for 120 healthy
check 'Hugging Face is not asked again' test "$(wc -l < "${work}/requests")" = "${before}"
answer="$(chat "${tools}")"
check 'the first prompt comes out of the saved cache' answered '.timings.cache_n > 256'
echo "    timings: $(jq -c '.timings | {cache_n, prompt_n}' <<< "${answer}")"
docker stop -t 60 "${app}" > /dev/null
keep_logs

# As the kernel does when memory runs out. s6 would start it again for ever.
echo 'Killing llama-server'
start
check 'it is healthy before that' wait_for 120 healthy
docker exec "${app}" pkill -KILL -x llama-server
check 'the application stops rather than starting it again' wait_for 30 stopped
check 'as a failure' test "$(exit_code)" = 137
check 'and says that memory probably ran out' grep -q 'ran out of memory' <<< "$(logs)"
keep_logs

echo 'Starting with a model that is not there'
options 'test/missing:Q4_K_M'
start
check 'it stops rather than trying for ever' wait_for 60 stopped
check 'with an error' test "$(exit_code)" != 0
check 'that says why' grep -q 'Hugging Face refused test/missing' <<< "$(logs)"
keep_logs

# Nor its last four characters, which llama-server would log for one key alone.
if grep -q "${key: -4}" "${work}/logs"; then fail 'the API key is never logged'; else pass 'the API key is never logged'; fi

if [[ ${failures} -gt 0 ]]; then
  echo
  tail -80 "${work}/logs"
  echo "${failures} check(s) failed."
  exit 1
fi
echo 'Every check passed.'
