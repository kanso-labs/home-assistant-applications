#!/usr/bin/env bash
# Tests what the llama.cpp application does before llama-server starts, with no
# image and no Home Assistant: the options it refuses, the command line it
# builds, the file it picks out of a repository, and a download that is cut
# off, refused, corrupted, stopped or too large. Hugging Face is a stand-in on
# this machine, and the "models" are a few kilobytes.
#
#   .github/scripts/test-llama-cpp/logic.sh
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
library="${here}/../../../llama-cpp/rootfs/usr/lib/llama-cpp/llama-cpp.sh"
work="$(mktemp -d)"
readonly here library work
readonly port="${LLAMA_CPP_TEST_PORT:-18455}"
readonly token='hf_TESTTOKEN0123456789012345678901234567'
readonly key='sk-TESTKEY-0123456789'

failures=0
pass() { echo "  ✓ $*"; }
fail() {
  echo "  ✗ $*"
  sed 's/^/      /' "${work}/log" 2> /dev/null || true
  failures=$((failures + 1))
}

# Hugging Face's stand-in, with the repositories below.
hub="${work}/hub"
model() {
  mkdir -p "$(dirname "${hub}/${1}")"
  { printf 'GGUF' && head -c "${2:-3000}" /dev/urandom; } > "${hub}/${1}"
}
model owner/plain/imatrix-Q4_K_M.gguf
model owner/plain/mmproj-Q4_K_M.gguf
model owner/plain/Plain-F16.gguf
model owner/plain/Plain-Q4_K_M.gguf
model owner/plain/Plain-Q8_0.gguf
model owner/untagged/Only-IQ2.gguf
model owner/split/Q4_K_M/Split-Q4_K_M-00001-of-00003.gguf
model owner/split/Q4_K_M/Split-Q4_K_M-00002-of-00003.gguf
model owner/split/Q4_K_M/Split-Q4_K_M-00003-of-00003.gguf
model owner/split/Split-Q8_0.gguf
for name in busy corrupt dead dropped filling-stuck gated huge norange private stuck; do
  model "owner/is-${name}/Some-Q4_K_M.gguf" 200000
done
model owner/is-halfway-stuck/Two-Q4_K_M-00001-of-00002.gguf
model owner/is-halfway-stuck/Two-Q4_K_M-00002-of-00002.gguf 200000
model owner/preset/Some-Q4_K_M.gguf
touch "${hub}/owner/preset/preset.ini"
mkdir -p "${hub}/owner/empty"
touch "${hub}/owner/empty/README.md"

python3 "${here}/huggingface.py" "${port}" "${hub}" "${work}/requests" &
readonly server=$!
trap 'kill ${server} 2> /dev/null || true; rm -rf "${work}"' EXIT
until curl -s -o /dev/null "http://127.0.0.1:${port}/api/models/none/none"; do sleep 0.1; done

# The run script with bashio stood in for. It prints the arguments
# llama-server would be started with, one per line.
cat > "${work}/driver.sh" << 'SCRIPT'
set -o errexit -o errtrace -o nounset -o pipefail
bashio::config.has_value() { jq -e --arg k "$1" '.[$k] != null and .[$k] != ""' "${WORK}/options.json" > /dev/null; }
bashio::config() { jq -r --arg k "$1" '.[$k]' "${WORK}/options.json"; }
# A disk with as much room as the test says, once it says so.
df() {
  if [[ -f "${WORK}/available" ]]; then printf 'Avail\n%s\n' "$(cat "${WORK}/available")"; else command df "$@"; fi
}
for level in info warning error; do
  eval "bashio::log.${level}() { echo \"${level}: \$*\" >&2; }"
done
source "${LIBRARY}"
trap 'stop_download; exit 0' TERM
read_options || exit 1
resolve_model || exit 1
report_memory
build_arguments || exit 1
printf '%s\n' "${arguments[@]}" "KEY=${LLAMA_API_KEY:-}"
SCRIPT

readonly defaults='{
  "model": "owner/plain:Q4_K_M", "delete_unused_models": false, "context_size": 8192,
  "reasoning": "off", "parallel_slots": 1, "prompt_cache_mb": 0, "log_level": "info"
}'
fresh() { rm -rf "${work}/data" && mkdir -p "${work}/data" "${work}/config" && : > "${work}/requests"; }
# Runs the application with these options over the defaults. Its log is left in
# the log file and its arguments in the arguments file. Nothing here takes more
# than a few seconds, so one that retries where it should give up is cut off.
start() {
  jq -n --argjson defaults "${defaults}" "\$defaults + (${1:-{\}})" > "${work}/options.json"
  WORK="${work}" LIBRARY="${library}" HF_ENDPOINT="http://127.0.0.1:${port}" \
    LLAMA_CPP_MODELS_DIR="${work}/data/models" LLAMA_CPP_CONFIG_DIR="${work}/config" \
    LLAMA_CPP_PROMPT_CACHE_DIR="${work}/data/prompt-cache" LLAMA_CPP_RETRY_DELAY=1 \
    LLAMA_CPP_PROGRESS_INTERVAL=1 LLAMA_CPP_SPACE_INTERVAL=0.5 LLAMA_CPP_TRIES=3 \
    LLAMA_CPP_MEMINFO="${work}/meminfo" LLAMA_CPP_APP_DIR="${work}/app" \
    timeout 30 bash "${work}/driver.sh" > "${work}/arguments" 2> "${work}/log"
}
starts() { if start "${2}"; then pass "${1}"; else fail "${1}"; fi; }
refuses() {
  if start "${2}"; then
    fail "${1}: it started"
  elif grep -q -- "error: .*${3}" "${work}/log"; then
    pass "${1}"
  else
    fail "${1}: the log does not say '${3}'"
  fi
}
not_logged() { if grep -q -- "${2}" "${work}/log"; then fail "${1}"; else pass "${1}"; fi; }
there() { if [[ -f "${work}/data/models/${2}" ]]; then pass "${1}"; else fail "${1}"; fi; }
gone() { if [[ -e "${work}/data/models/${2}" ]]; then fail "${1}"; else pass "${1}"; fi; }
logged() { if grep -q -- "${2}" "${work}/log"; then pass "${1}"; else fail "${1}"; fi; }
# The value after a flag.
argument() { grep -x -A 1 -- "${1}" "${work}/arguments" | tail -n 1; }
is() { if [[ "${2}" == "${3}" ]]; then pass "${1}"; else fail "${1}: '${2}' rather than '${3}'"; fi; }
requests() { grep -c "${1}" "${work}/requests" || true; }
echo 'MemAvailable:   16000000 kB' > "${work}/meminfo"

# llama.cpp itself, as far as the application asks it anything before starting.
mkdir "${work}/app"
cat > "${work}/app/llama-server" << 'SCRIPT'
#!/bin/sh
echo 'version: 1.2.0-dev (build 13741, commit 0000000)' >&2
SCRIPT
cat > "${work}/app/llama" << 'SCRIPT'
#!/bin/sh
echo 'a line of its log' >&2
echo 'Host 1305 4146 638 '
SCRIPT
chmod +x "${work}/app/llama-server" "${work}/app/llama"

echo 'Options'
fresh
starts 'the defaults start' '{}'
is 'the context size is passed' "$(argument --ctx-size)" 8192
is 'reasoning is passed' "$(argument --reasoning)" off
is 'one slot is passed' "$(argument --parallel)" 1
is 'the log level is passed' "$(argument --log-verbosity)" 3
is 'pages of other sites are kept out' "$(argument --cors-origins)" localhost
is 'the model is named after its file' "$(argument --alias)" 'Plain-Q4_K_M'
is 'an unset option adds nothing' "$(grep -c -E -- '--(threads|sleep-idle-seconds|cache-disk)' "${work}/arguments" || true)" 0
is 'no key is set' "$(grep '^KEY=' "${work}/arguments")" 'KEY='
starts 'every option set starts' "{parallel_slots: 2, threads: 3, unload_after_minutes: 5, prompt_cache_mb: 64,
  reasoning: \"auto\", log_level: \"debug\", api_key: \"${key}\", extra_args: \"--mlock --x '{\\\"a b\\\": 1}'\"}"
is 'each slot gets the whole context' "$(argument --ctx-size)" 16384
is 'threads are passed' "$(argument --threads)" 3
is 'minutes become seconds' "$(argument --sleep-idle-seconds)" 300
is 'the cache in memory is limited' "$(argument --cache-ram)" 64
is 'the cache on disk has the same limit' "$(argument --cache-disk-max-size)" 64
is 'the cache on disk is the one of this build' "$(argument --cache-disk)" "${work}/data/prompt-cache/13741"
is 'and private' "$(stat -c %a "${work}/data/prompt-cache")" 700
is 'debug is passed' "$(argument --log-verbosity)" 5
is 'a quoted extra argument stays whole' "$(argument --x)" '{"a b": 1}'
is 'the key is given twice' "$(grep '^KEY=' "${work}/arguments")" "KEY=${key},${key}"
mkdir "${work}/data/prompt-cache/13700" && start '{prompt_cache_mb: 64}'
is 'the cache of an earlier build is deleted' "$(ls "${work}/data/prompt-cache")" 13741
cp "${work}/app/llama-server" "${work}/llama-server"
echo 'echo "version: 1.2.0-dev"' > "${work}/app/llama-server"
mkdir "${work}/data/prompt-cache/unknown" && touch "${work}/data/prompt-cache/unknown/old.cache"
starts 'a build that does not say its number starts' '{prompt_cache_mb: 64}'
is 'with nothing another build may have saved' "$(find "${work}/data/prompt-cache" -type f | wc -l)" 0
logged 'and says so' 'warning: llama-server does not say which build'
cp "${work}/llama-server" "${work}/app/llama-server"
starts 'the prompt cache can be turned off' '{}'
if [[ -e "${work}/data/prompt-cache" ]]; then fail 'its folder is deleted'; else pass 'its folder is deleted'; fi
refuses 'a model that is not a repository is refused' '{model: "just-a-name"}' 'has to be a Hugging Face repository'
refuses 'a model that climbs out of the folder is refused' '{model: "../etc"}' 'has to be a Hugging Face repository'
refuses 'a key with a comma is refused' '{api_key: "one,two"}' 'comma or a space'
refuses 'a key llama-server would take a quote off is refused' '{api_key: "\"abc"}' 'start with a double quote'
starts 'a key with a quote further in is not' '{api_key: "ab\"c"}'
refuses 'a token that could add a header is refused' '{huggingface_token: "hf_a\nX-Other: b"}' 'not a Hugging Face token'
refuses 'an unclosed quote is refused' "{extra_args: \"--x 'a\"}" 'never closed'

echo 'Choosing the file'
fresh
start '{model: "owner/plain"}' && is 'a repository alone is Q4_K_M' "$(argument --alias)" 'Plain-Q4_K_M'
start '{model: "owner/plain:f16"}' && is 'the quantization is found in any case' "$(argument --alias)" 'Plain-F16'
start '{model: "owner/untagged"}' && is 'without a usual one, the first model' "$(argument --alias)" 'Only-IQ2'
start '{model: "owner/split:Q4_K_M"}' && is 'a split model is named without its part' "$(argument --alias)" 'Split-Q4_K_M'
is 'every part of it is downloaded' "$(find "${work}/data/models/owner/split" -name '*.gguf' | wc -l)" 3
is 'it is loaded by the first' "$(argument --model)" "${work}/data/models/owner/split/Q4_K_M/Split-Q4_K_M-00001-of-00003.gguf"
refuses 'a quantization that is not there is refused' '{model: "owner/plain:Q2_K"}' 'no GGUF model named Q2_K'
logged 'the files there are listed' 'Plain-Q8_0.gguf'
refuses 'a repository without a model is refused' '{model: "owner/empty"}' 'no GGUF model'
refuses 'a preset repository is refused' '{model: "owner/preset"}' 'preset rather than a model'

echo 'Downloading'
fresh
start '{}' && start '{}'
is 'a second start asks Hugging Face for nothing' "$(wc -l < "${work}/requests")" 2
logged 'and says so' 'downloaded before'
rm "${work}/data/models/owner/plain/Plain-Q4_K_M.gguf"
start '{}' && is 'a deleted model is downloaded again' "$(requests /resolve/)" 2
fresh
starts 'a busy Hugging Face is asked again' '{model: "owner/is-busy"}'
logged 'and the wait is logged' 'HTTP 503.*Trying again'
starts 'a dropped download carries on' '{model: "owner/is-dropped"}'
is 'from where it stopped' "$(grep dropped/resolve "${work}/requests" | cut -d ' ' -f 2 | paste -s -d ' ')" '- bytes=100002-'
cmp -s "${hub}/owner/is-dropped/Some-Q4_K_M.gguf" "$(argument --model)" && pass 'and the file is whole' || fail 'and the file is whole'
refuses 'a corrupt download is refused' '{model: "owner/is-corrupt"}' 'arrived broken twice'
is 'after a second try' "$(requests corrupt/resolve)" 2
is 'and nothing of it is kept' "$(find "${work}/data/models/owner/is-corrupt" -type f | wc -l)" 0
refuses 'the next start refuses it at once' '{model: "owner/is-corrupt"}' 'downloaded twice before'
is 'without downloading it' "$(requests corrupt/resolve)" 2
jq --null-input --raw-output '"owner/is-corrupt\t1111"' > "${work}/data/models/.broken"
refuses 'unless Hugging Face lists another hash' '{model: "owner/is-corrupt"}' 'arrived broken twice'
logged 'and the way to try again is short' 'can be stopped at once'
start '{}'
refuses 'or another model was chosen in between' '{model: "owner/is-corrupt"}' 'arrived broken twice'
refuses 'a repository that is not there is refused' '{model: "owner/missing"}' 'no such repository'
refuses 'a model larger than the disk is refused' '{model: "owner/is-huge"}' 'The disk has'
is 'before any of it is downloaded' "$(requests huge/resolve)" 0

fresh
refuses 'a server that cannot resume ends the start' '{model: "owner/is-norange"}' 'did not carry on from where it stopped'
is 'after a second try' "$(requests norange/resolve)" 4
not_logged 'which is not blamed on the machine' 'memory or disk'
gone 'nor recorded as a broken model' .broken
starts 'the next start downloads it' '{model: "owner/is-norange"}'
refuses 'a connection that never gets anywhere ends the start' '{model: "owner/is-dead"}' 'failed 3 times in a row'
gone 'and is not recorded as a broken model either' .broken

fresh
start '{model: "owner/is-stuck"}' &
running=$!
until [[ -s "${work}/data/models/owner/is-stuck/Some-Q4_K_M.gguf.part" ]]; do sleep 0.1; done
sleep 1.5
pkill -TERM -f "^bash ${work}/driver.sh"
code=0
wait "${running}" || code=$?
is 'a stop during a download is not a failure' "${code}" 0
logged 'its progress was logged' 'Downloading Some-Q4_K_M.gguf: .* of 200.0 kB, 49%'
if pgrep -f ":${port}/owner/is-stuck/resolve" > /dev/null; then fail 'curl is stopped with it'; else pass 'curl is stopped with it'; fi
start '{model: "owner/is-stuck"}'
if [[ "$(tail -n 1 "${work}/requests")" == *bytes=[1-9]* ]]; then pass 'the next start carries on'; else fail 'the next start carries on'; fi

fresh
echo 9000000000 > "${work}/available"
start '{model: "owner/is-filling-stuck"}' &
running=$!
until [[ -s "${work}/data/models/owner/is-filling-stuck/Some-Q4_K_M.gguf.part" ]]; do sleep 0.1; done
echo 1000000000 > "${work}/available"
code=0
wait "${running}" || code=$?
is 'a disk that fills stops the download' "${code}" 1
logged 'and says so' 'error: .*running out of space'
is 'and leaves nothing of it behind' "$(find "${work}/data/models" -type f | wc -l)" 0
refuses 'and it is not started again without room' '{model: "owner/is-filling-stuck"}' 'The disk has'
rm "${work}/available"

echo 'Keeping finished models when there is no room'
readonly plain='owner/plain/Plain-Q4_K_M.gguf' cache='prompt_cache_mb: 1024'
fresh
start '{}'
# Less than the margin and twice the cache need, and more than they would need
# with the cache counted once.
echo 3000000000 > "${work}/available"
starts 'the same model in another case starts on a short disk' "{model: \"owner/plain:q4_k_m\", ${cache}}"
there 'and is still there' "${plain}"
starts 'and without its quantization' "{model: \"owner/plain\", ${cache}}"
there 'and is still there' "${plain}"
is 'neither downloads it again' "$(requests /resolve/)" 1
refuses 'room is kept for twice the prompt cache' "{model: \"owner/untagged\", ${cache}}" 'up to 2048 MB for the prompt cache'
logged 'and lowering it is offered' 'lower prompt_cache_mb.* 0 needs 2048 MB less'
starts 'which makes the room' '{model: "owner/untagged"}'
rm "${work}/available"
starts 'with room it is no second model either' '{model: "owner/PLAIN"}'
is 'there is one copy' "$(find "${work}/data/models" -iname 'Plain-Q4_K_M.gguf' | wc -l)" 1
is 'and one download' "$(requests plain/resolve)" 1
start '{model: "owner/split:Q4_K_M"}'
split="${work}/data/models/owner/split/Q4_K_M/Split-Q4_K_M"
mv "${split}-00002-of-00003.gguf" "${split}-00002-of-00003.gguf.part"
truncate -s 1000 "${split}-00002-of-00003.gguf.part"
echo 1000000000 > "${work}/available"
refuses 'a split model missing a part is refused without room' '{model: "owner/split:Q4_K_M"}' 'The disk has'
is 'its finished parts are still there' "$(find "${split%/*}" -name '*.gguf' | wc -l)" 2
is 'and the unfinished one is not' "$(find "${split%/*}" -name '*.part' | wc -l)" 0
two="${work}/data/models/owner/is-halfway-stuck"
mkdir -p "${two}"
cp "${hub}/owner/is-halfway-stuck/Two-Q4_K_M-00001-of-00002.gguf" "${two}/"
echo 9000000000 > "${work}/available"
start '{model: "owner/is-halfway-stuck"}' &
running=$!
until [[ -s "${two}/Two-Q4_K_M-00002-of-00002.gguf.part" ]]; do sleep 0.1; done
echo 1000000000 > "${work}/available"
wait "${running}" || true
is 'a disk that fills costs only the unfinished part' "$(ls "${two}")" 'Two-Q4_K_M-00001-of-00002.gguf'

fresh
rm "${work}/available"
start '{}'
echo 5000000000 > "${work}/available"
refuses 'a model too large even without the others is refused' "{model: \"owner/is-huge\", delete_unused_models: true, ${cache}}" 'would not be enough, so they are kept'
there 'the others are still there' "${plain}"
not_logged 'and no option is offered that is on already' 'Turning on'
not_logged 'nor the prompt cache, which would not be enough' 'prompt_cache_mb'
refuses 'a download that fails with room for both' '{model: "owner/is-corrupt", delete_unused_models: true}' 'arrived broken twice'
there 'leaves the other model too' "${plain}"
# The margin and a little: room for a second model only without the first.
echo 1073743000 > "${work}/available"
refuses 'without room for both it is refused' '{model: "owner/untagged"}' 'Turning on delete_unused_models makes enough room'
there 'and the other is kept' "${plain}"
before="$(requests plain/resolve)"
starts 'its repository in another case starts, with the others to be deleted' '{model: "Owner/PLAIN", delete_unused_models: true}'
there 'and it is not one of the others' "${plain}"
is 'nor downloaded again' "$(requests plain/resolve)" "${before}"
starts 'unless the others are to be deleted' '{model: "owner/untagged", delete_unused_models: true}'
gone 'and then they are' "${plain}"
rm "${work}/available"

echo 'Secrets'
fresh
refuses 'a gated model without a token is refused' '{model: "owner/is-gated"}' 'huggingface_token'
starts 'and downloaded with one' "{model: \"owner/is-gated\", huggingface_token: \"${token}\", api_key: \"${key}\"}"
is 'a wrong token is sent' "$(start '{model: "owner/is-private", huggingface_token: "hf_wrong"}' || tail -n 1 "${work}/requests" | cut -d ' ' -f 3)" other-token
starts 'a private model is downloaded with its token' "{model: \"owner/is-private\", huggingface_token: \"${token}\", api_key: \"${key}\", extra_args: \"--secret-value\", log_level: \"debug\"}"
if grep -q -e "${token}" -e "${key}" -e secret-value "${work}/log"; then
  fail 'no secret is logged'
else
  pass 'no secret is logged'
fi

echo 'Models of your own'
fresh
model ../config/Mine-Q5_K.gguf
model ../config/Half-00001-of-00002.gguf
echo 'not a model' > "${work}/config/text.gguf"
starts 'a file in the folder starts' '{model_file: "Mine-Q5_K.gguf"}'
is 'it is named after the file' "$(argument --alias)" 'Mine-Q5_K'
is 'Hugging Face is not asked' "$(wc -l < "${work}/requests")" 0
refuses 'a missing file is refused' '{model_file: "Other.gguf"}' 'There is no Other.gguf'
refuses 'a file that is not a model is refused' '{model_file: "text.gguf"}' 'not a GGUF model'
refuses 'a path out of the folder is refused' '{model_file: "../data/x.gguf"}' 'inside this application'
refuses 'a split model missing a part is refused' '{model_file: "Half-00001-of-00002.gguf"}' 'Half-00002-of-00002.gguf is missing'

echo 'Unused models and memory'
fresh
start '{}' && start '{model: "owner/untagged"}'
logged 'an unused model is mentioned' 'not in use take 3'
is 'and kept' "$(find "${work}/data/models" -name '*.gguf' | wc -l)" 2
start '{model: "owner/untagged", delete_unused_models: true}'
is 'unless asked to delete it' "$(find "${work}/data/models" -name '*.gguf')" "${work}/data/models/owner/untagged/Only-IQ2.gguf"
logged 'the context is counted' 'at a time, 5.0 GB'
logged 'and is in the total' 'In all 5.0 GB'
echo 'MemAvailable:   4000000 kB' > "${work}/meminfo"
starts 'a context larger than memory still starts' '{}'
logged 'with a warning' 'warning: This does not fit'
echo 'exit 1' > "${work}/app/llama"
starts 'without an estimate of the context it starts too' '{}'
logged 'and says that it is not counted' 'not counted here'

if [[ ${failures} -gt 0 ]]; then
  echo "${failures} check(s) failed."
  exit 1
fi
echo 'Every check passed.'
