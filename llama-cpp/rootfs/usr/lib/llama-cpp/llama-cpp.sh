# shellcheck shell=bash
# ==============================================================================
# Kanso Labs Home Assistant Application: llama.cpp
# Reads the options, finds the model and builds llama-server's command line
# ==============================================================================
# Every function returns 1 after logging what is wrong, and the run script then
# exits, which stops the application. Nothing here logs an option's value when
# it could be a secret: the API key, the Hugging Face token or an extra
# argument.

# The test overrides these, to run without the image.
readonly models_dir="${LLAMA_CPP_MODELS_DIR:-/data/models}"
readonly prompt_cache_dir="${LLAMA_CPP_PROMPT_CACHE_DIR:-/data/prompt-cache}"
readonly config_dir="${LLAMA_CPP_CONFIG_DIR:-/config}"
readonly app_dir="${LLAMA_CPP_APP_DIR:-/app}"
readonly retry_delay_first="${LLAMA_CPP_RETRY_DELAY:-10}"
readonly progress_interval="${LLAMA_CPP_PROGRESS_INTERVAL:-30}"
# How often the disk is looked at during a download. At 1 Gbit/s, five seconds
# are 600 MB, less than the margin below.
readonly space_interval="${LLAMA_CPP_SPACE_INTERVAL:-5}"
# The variable Hugging Face's own tools read for a mirror.
readonly endpoint="${HF_ENDPOINT:-https://huggingface.co}"

readonly retry_delay_longest=300
# How often in a row a download may fail without a single new byte before the
# start gives up. With the delays above, that is over half an hour.
readonly tries_without_progress="${LLAMA_CPP_TRIES:-12}"
# Left free on the disk after a download. Home Assistant keeps its own database
# on the same one.
readonly disk_margin=$((1024 * 1024 * 1024))

download_pid=''
timer_pid=''

gb() {
  numfmt --to=si --round=nearest --format='%.1f' "${1}" | sed -E 's/([A-Za-z]?)$/ \1B/'
}

option() {
  if bashio::config.has_value "${1}"; then
    bashio::config "${1}"
  fi
}

# ------------------------------------------------------------------------------
# Options
# ------------------------------------------------------------------------------
read_options() {
  model="$(option model)"
  model_file="$(option model_file)"
  huggingface_token="$(option huggingface_token)"
  delete_unused_models="$(option delete_unused_models)"
  context_size="$(option context_size)"
  reasoning="$(option reasoning)"
  parallel_slots="$(option parallel_slots)"
  threads="$(option threads)"
  prompt_cache_mb="$(option prompt_cache_mb)"
  unload_after_minutes="$(option unload_after_minutes)"
  api_key="$(option api_key)"
  extra_args="$(option extra_args)"
  log_level="$(option log_level)"

  # The Configuration tab refuses most of this already. It says which option is
  # wrong rather than why, and does not look at a file name or a key.
  if [[ -n "${model_file}" ]]; then
    if [[ "${model_file}" == /* || "/${model_file}/" == */../* || "${model_file}" != *.gguf ]]; then
      bashio::log.error "model_file has to be the name of a .gguf file inside this application's folder, such as my-model.gguf."
      return 1
    fi
  elif [[ ! "${model}" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*(:[A-Za-z0-9._-]+)?$ ]]; then
    bashio::log.error "model has to be a Hugging Face repository, with the quantization after a colon, such as unsloth/Qwen3.5-4B-GGUF:Q4_K_M."
    return 1
  fi

  # llama-server reads its keys as a row of CSV: a comma ends one key and starts
  # the next, and a double quote at the start is taken off. The key it checked
  # for would not be the one typed here. A quote further in is kept as it is.
  if [[ -n "${api_key}" && ! "${api_key}" =~ ^[^,[:space:][:cntrl:]]+$ ]]; then
    bashio::log.error "api_key cannot contain a comma or a space."
    return 1
  fi
  if [[ "${api_key}" == '"'* ]]; then
    bashio::log.error "api_key cannot start with a double quote."
    return 1
  fi
  if [[ -n "${huggingface_token}" && ! "${huggingface_token}" =~ ^[A-Za-z0-9_-]+$ ]]; then
    bashio::log.error "huggingface_token is not a Hugging Face token. One starts with hf_ and has only letters and digits after it."
    return 1
  fi

  extra_arguments=()
  if [[ -n "${extra_args}" ]]; then
    # xargs reads quotes and backslashes as a shell does, and expands nothing.
    local words
    if ! words="$(xargs -n 1 printf '%s\n' <<< "${extra_args}" 2> /dev/null)"; then
      bashio::log.error "extra_args has a quote that is never closed."
      return 1
    fi
    if [[ -n "${words}" ]]; then
      mapfile -t extra_arguments <<< "${words}"
    fi
  fi
}

# ------------------------------------------------------------------------------
# The model
# ------------------------------------------------------------------------------
# Sets model_path, model_id and model_size.
resolve_model() {
  # Another choice of model, even one that fails, lets a broken one be tried
  # again.
  if [[ -f "${broken_record}" && ( -n "${model_file}" || "$(cut -f 1 "${broken_record}")" != "${model}" ) ]]; then
    rm -f "${broken_record}"
  fi

  if [[ -n "${model_file}" ]]; then
    use_own_file || return 1
  else
    use_huggingface || return 1
  fi

  # The name clients see and Home Assistant stores: the file's, without what a
  # split model adds to it. llama-server reads a comma as a second name.
  model_id="$(basename "${model_path}" .gguf)"
  if [[ "${model_id}" =~ ^(.+)-[0-9]{5}-of-[0-9]{5}$ ]]; then
    model_id="${BASH_REMATCH[1]}"
  fi
  model_id="${model_id//,/-}"
}

is_gguf() {
  [[ "$(head -c 4 "${1}" 2> /dev/null | tr -d '\0')" == 'GGUF' ]]
}

use_own_file() {
  model_path="${config_dir}/${model_file}"
  if [[ ! -f "${model_path}" ]]; then
    bashio::log.error "There is no ${model_file} in this application's folder. The Documentation tab says where that folder is."
    return 1
  fi
  if ! is_gguf "${model_path}"; then
    bashio::log.error "${model_file} is not a GGUF model. If it was still being copied, start the application again when it has finished."
    return 1
  fi

  # A split model is loaded by its first part, which finds the others.
  local parts=("${model_path}")
  if [[ "${model_path}" =~ ^(.+)-[0-9]{5}-of-([0-9]{5})\.gguf$ ]]; then
    local base="${BASH_REMATCH[1]}" count="${BASH_REMATCH[2]}" part
    parts=()
    for ((part = 1; part <= 10#${count}; part++)); do
      parts+=("$(printf '%s-%05d-of-%s.gguf' "${base}" "${part}" "${count}")")
      if [[ ! -f "${parts[-1]}" ]]; then
        bashio::log.error "$(basename "${parts[-1]}") is missing from this application's folder. A split model needs all ${count} of its parts."
        return 1
      fi
    done
    model_path="${parts[0]}"
  fi
  model_size="$(total_size "${parts[@]}")"
  bashio::log.info "Using ${model_file}, $(gb "${model_size}"), from this application's folder."
}

total_size() {
  stat --dereference --format=%s "$@" | awk '{ total += $1 } END { printf "%d", total }'
}

# A finished download leaves a record naming its files, so that later starts use
# them without asking Hugging Face, whether or not there is a connection, and
# whatever the repository has replaced them with since.
use_huggingface() {
  local repository="${model%%:*}" tag=''
  if [[ "${model}" == *:* ]]; then
    tag="${model#*:}"
  fi
  repository="$(known_as "${repository}")"
  local record="${models_dir}/${repository}/.${tag:-default}.files"
  mkdir -p "${models_dir}/${repository}"

  if ! recorded_files "${record}"; then
    download_model "${repository}" "${tag}" "${record}" || return 1
    recorded_files "${record}" || return 1
  else
    bashio::log.info "Using ${model}, downloaded before."
  fi

  model_path="${files[0]}"
  model_size="$(total_size "${files[@]}")"
  unused_models
}

# Hugging Face finds a repository by its name in any case, and the folder is named
# after the option. Prints the name of the folder that is there already, so that
# another spelling is not another model.
known_as() {
  local folder="${models_dir}/${1}" other=''
  if [[ ! -d "${folder}" && -d "${models_dir}" ]]; then
    other="$(find "${models_dir}" -mindepth 2 -maxdepth 2 -type d -ipath "${models_dir}/${1}" -print -quit)"
  fi
  folder="${other:-${folder}}"
  echo "${folder#"${models_dir}/"}"
}

# Sets files to the ones a record names, and fails unless all are there.
recorded_files() {
  files=()
  [[ -s "${1}" ]] || return 1
  local name
  while IFS= read -r name; do
    files+=("${models_dir}/${name}")
    [[ -f "${files[-1]}" ]] || return 1
  done < "${1}"
}

# Asks Hugging Face for a URL. The token goes in through standard input rather
# than the command line, where any process could read it, and curl does not
# carry it over to the host a download is redirected to. It replaces the shell
# it runs in, so that a stop reaches curl itself.
huggingface() {
  exec curl --location --silent --connect-timeout 30 --speed-limit 1 --speed-time 60 \
    --write-out '%{http_code}' --header @- "$@" \
    <<< "${huggingface_token:+Authorization: Bearer ${huggingface_token}}"
}

# Which files a model is, the same choice llama.cpp's own -hf makes: the first
# whose name carries the quantization, and for a repository alone Q4_K_M, then
# Q4_K, then Q8_0, then the first model there is. A split model is all of its
# parts. Prints path, size and SHA-256, separated by tabs.
readonly choose_files='
  def name: split("/") | last;
  def part: capture("^(?<base>.*)-(?<index>[0-9]{5})-of-(?<count>[0-9]{5})\\.gguf$");
  [.[] | select(.type == "file" and (.path | endswith(".gguf")))
    | select(.path | name | test("imatrix|mmproj|mtp-|dflash-|eagle3-|dspark-") | not)] as $models
  | [$models[] | select((.path | [part] | first.index // "00001") == "00001")] as $first
  | (if $tag == "" then ["Q4_K_M", "Q4_K", "Q8_0"] else [$tag] end) as $tags
  | [$tags[] as $t
      | ("(^|[-./])" + ($t | gsub("\\."; "\\.")) + "[.-]") as $pattern
      | $first[] | select(.path | test($pattern; "i"))] as $tagged
  | ($tagged[0] // (if $tag == "" then $first[0] else null end)) as $chosen
  | if $chosen == null then empty
    else ($chosen.path | [part] | first) as $split
    | if $split == null then $chosen
      else $models[] | select((.path | [part] | first) as $p
        | $p != null and $p.base == $split.base and $p.count == $split.count)
      end
    end
  | [.path, .size, .lfs.oid // ""] | @tsv'

download_model() {
  local repository="${1}" tag="${2}" record="${3}"
  local listing status delay="${retry_delay_first}"

  bashio::log.info "Looking up ${model} on Hugging Face."
  listing="$(mktemp)"
  while :; do
    status="$(huggingface --output "${listing}" "${endpoint}/api/models/${repository}/tree/main?recursive=true")" || true
    case "${status}" in
      200) break ;;
      401 | 403 | 404)
        refused "${repository}"
        rm -f "${listing}"
        return 1
        ;;
    esac
    wait_to_retry "Hugging Face could not be reached ($(describe "${status}"))." "${delay}"
    delay="$(next_delay "${delay}")"
  done

  # llama.cpp reads such a repository as settings naming other models.
  if jq --exit-status 'any(.[]; .path == "preset.ini")' "${listing}" > /dev/null; then
    bashio::log.error "${repository} holds a llama.cpp preset rather than a model. Choose the repository of the model itself."
    rm -f "${listing}"
    return 1
  fi

  local chosen
  chosen="$(jq --raw-output --arg tag "${tag}" "${choose_files}" "${listing}")"
  if [[ -z "${chosen}" ]]; then
    bashio::log.error "${repository} has no GGUF model${tag:+ named ${tag}}. The .gguf files it has are:"
    jq --raw-output '[.[].path | select(endswith(".gguf"))] | if . == [] then ["none"] else .[:40] end | .[]' "${listing}" \
      | while IFS= read -r name; do bashio::log.error "  ${name}"; done
    rm -f "${listing}"
    return 1
  fi
  rm -f "${listing}"

  local -a paths=() sizes=() hashes=()
  local path size hash
  while IFS=$'\t' read -r path size hash; do
    # The name decides where the file is written.
    if [[ "${path}" == /* || "/${path}/" == */../* ]]; then
      bashio::log.error "${repository} names a file outside its own folder. It is not downloaded."
      return 1
    fi
    paths+=("${path}")
    sizes+=("${size}")
    hashes+=("${hash}")
  done <<< "${chosen}"
  not_broken_before "${hashes[@]}" || return 1

  # What this download keeps, if the others have to go to make room for it.
  files=()
  unfinished=()
  local index total=0 left=0 target here
  for index in "${!paths[@]}"; do
    total=$((total + sizes[index]))
    target="${models_dir}/${repository}/${paths[index]}"
    files+=("${target}" "${target}.part")
    unfinished+=("${target}.part")
    if [[ ! -f "${target}" ]]; then
      here="$(size_so_far "${target}.part")"
      left=$((left + (here < sizes[index] ? sizes[index] - here : 0)))
    fi
  done

  bashio::log.info "${model} is ${paths[0]}, $(gb "${total}") in all, and needs about that much memory while it runs."
  if [[ ${left} -lt ${total} ]]; then
    bashio::log.info "$(gb $((total - left))) of it is already here."
  fi
  # With nothing left to download there is nothing to refuse: the same model
  # under another spelling of the option starts as it did before. A refusal
  # deletes what is unfinished, and never a finished file.
  if [[ ${left} -gt 0 ]] && ! has_room "${left}"; then
    rm -f "${unfinished[@]}"
    return 1
  fi

  for index in "${!paths[@]}"; do
    download_file "${repository}" "${paths[index]}" "${sizes[index]}" "${hashes[index]}" || return 1
  done

  printf "${repository}/%s\n" "${paths[@]}" > "${record}.new"
  mv "${record}.new" "${record}"
  bashio::log.info "Downloaded ${model}. It is kept in /data/models, and later starts use it without downloading it again."
}

# Home Assistant can start the application again each time it stops, and a file
# that always arrives broken, because of failing memory or a proxy that changes
# it, would then be downloaded without end. So the hash that never matched is
# kept, and the same model with the same hash is refused before any download.
readonly broken_record="${models_dir}/.broken"

not_broken_before() {
  [[ -f "${broken_record}" ]] || return 0
  local broken_model broken_hash hash
  IFS=$'\t' read -r broken_model broken_hash < "${broken_record}" || true
  if [[ "${broken_model}" == "${model}" ]]; then
    for hash in "$@"; do
      if [[ "${hash}" == "${broken_hash}" ]]; then
        bashio::log.error "${model} was downloaded twice before, and arrived broken both times, so it is not downloaded again. The machine's memory or disk may be failing, or something on the network may be changing the file."
        how_to_try_again
        return 1
      fi
    done
  fi
}

how_to_try_again() {
  bashio::log.error "To try again, choose another model and start the application. It can be stopped at once, with no need to wait for that model's download. Then choose this one again."
}

describe() {
  if [[ "${1:-000}" == '000' ]]; then
    echo 'no answer'
  else
    echo "HTTP ${1}"
  fi
}

refused() {
  if [[ -n "${huggingface_token}" ]]; then
    bashio::log.error "Hugging Face refused ${1}. Check its name, that the token is valid, and that the token's account has accepted the model's terms on its page."
  else
    bashio::log.error "Hugging Face refused ${1}. Either there is no such repository, or it needs an account: accept its terms on its page, then set huggingface_token."
  fi
}

next_delay() {
  local next=$((${1} * 2))
  echo $((next > retry_delay_longest ? retry_delay_longest : next))
}

# Waits in the background, since bash only acts on a stop between commands.
wait_to_retry() {
  bashio::log.warning "${1} Trying again in ${2} seconds."
  sleep "${2}" &
  timer_pid=$!
  wait "${timer_pid}" || true
  timer_pid=''
}

available_bytes() {
  df --block-size=1 --output=avail "${models_dir}" | tail -n 1 | tr -d ' '
}

# The saved prompt cache has to fit on the disk as well. llama-server removes old
# files only once a new one is written, and one file can be the whole cache, so
# it is counted twice.
has_room() {
  local needed=$((${1} + 2 * prompt_cache_mb * 1024 * 1024 + disk_margin)) available
  available="$(available_bytes)"
  if [[ ${available} -ge ${needed} ]]; then
    return 0
  fi

  # The other models go first only when that is what makes this one fit. Where
  # there is room for both, they stay until this one is downloaded and checked.
  local -a unused=()
  local reclaimable=0 enough='false'
  find_unused
  if [[ ${#unused[@]} -gt 0 ]]; then
    reclaimable="$(total_size "${unused[@]}")"
  fi
  if [[ $((available + reclaimable)) -ge ${needed} ]]; then
    enough='true'
  fi
  if [[ "${enough}" == 'true' && "${delete_unused_models}" == 'true' ]]; then
    bashio::log.info "The disk is short of space, so the other models are deleted before the download rather than after it."
    unused_models
    return 0
  fi

  bashio::log.error "The disk has $(gb "${available}") free and this needs $(gb "${needed}"): $(gb "${1}") to download, up to $((2 * prompt_cache_mb)) MB for the prompt cache, and $(gb "${disk_margin}") left over for Home Assistant."
  if [[ "${enough}" == 'true' ]]; then
    bashio::log.error "Turning on delete_unused_models makes enough room: the models that are not in use take $(gb "${reclaimable}")."
  elif [[ ${reclaimable} -gt 0 ]]; then
    bashio::log.error "The models that are not in use take $(gb "${reclaimable}"). Deleting them would not be enough, so they are kept."
  fi
  # Without a prompt cache, and without the other models if they are to go.
  if [[ "${delete_unused_models}" == 'true' ]]; then
    available=$((available + reclaimable))
  fi
  if [[ ${prompt_cache_mb} -gt 0 && ${available} -ge $((${1} + disk_margin)) ]]; then
    bashio::log.error "To keep this model, lower prompt_cache_mb. Each MB less needs 2 MB less of the disk, and 0 needs $((2 * prompt_cache_mb)) MB less."
  fi
  bashio::log.error "Otherwise free some space, or choose a smaller model."
  return 1
}

stop_download() {
  local pid
  for pid in "${download_pid}" "${timer_pid}"; do
    if [[ -n "${pid}" ]]; then
      kill "${pid}" 2> /dev/null || true
    fi
  done
  if [[ -n "${download_pid}" ]]; then
    bashio::log.info "Stopping. The download carries on from here on the next start."
  fi
}

# Downloads one file beside its final name, and moves it there once its size and
# hash are the ones Hugging Face lists, so a file under its own name is whole.
download_file() {
  local repository="${1}" path="${2}" size="${3}" hash="${4}"
  local target="${models_dir}/${repository}/${path}"
  local part="${target}.part" answer="${target}.status"
  local delay="${retry_delay_first}" before now status code
  local broken=0 restarts=0 idle=0

  if [[ -f "${target}" ]]; then
    return 0
  fi
  mkdir -p "$(dirname "${target}")"

  while :; do
    before="$(size_so_far "${part}")"

    if [[ ${before} -lt ${size} ]]; then
      huggingface --fail --continue-at - --output "${part}" \
        "${endpoint}/${repository}/resolve/main/${path}" > "${answer}" &
      download_pid=$!
      status=0
      watch_download "${part}" "${path##*/}" "${size}" || status=$?
      download_pid=''
      code="$(cat "${answer}")"
      rm -f "${answer}"
      now="$(size_so_far "${part}")"

      # 23 is curl's own, for a write that failed.
      if [[ ${status} -eq 23 || ${status} -eq ${out_of_space} ]]; then
        # Home Assistant's database is on this disk, and needs the room more.
        rm -f "${unfinished[@]}"
        bashio::log.error "The disk is running out of space, so the download was stopped and the unfinished file deleted. Free some space, or choose a smaller model."
        return 1
      fi

      if [[ ${status} -ne 0 || ${now} -lt ${size} ]]; then
        case "${code}" in
          401 | 403 | 404)
            refused "${repository}"
            return 1
            ;;
        esac
        # 33: the server cannot carry on from the middle. 416: what is here is
        # not the start of the file any more. Neither says that the file is
        # broken, so the next start may try again.
        if [[ ${status} -eq 33 || "${code}" == '416' ]]; then
          rm -f "${part}"
          restarts=$((restarts + 1))
          if [[ ${restarts} -ge 2 ]]; then
            bashio::log.error "${model} could not be downloaded. The connection dropped twice, and the server did not carry on from where it stopped. Start the application again to try once more."
            return 1
          fi
          wait_to_retry "The server does not carry on from $(gb "${now}") of $(gb "${size}"), so the download starts from the beginning." "${delay}"
          continue
        fi
        # Any progress means the connection is worth trying again soon.
        if [[ ${now} -gt ${before} ]]; then
          delay="${retry_delay_first}"
          idle=0
        else
          idle=$((idle + 1))
          if [[ ${idle} -ge ${tries_without_progress} ]]; then
            bashio::log.error "${model} could not be downloaded. The connection to Hugging Face failed ${idle} times in a row (curl error ${status}, $(describe "${code}")). The download carries on from $(gb "${now}") when the application is started again."
            return 1
          fi
        fi
        wait_to_retry "The download stopped at $(gb "${now}") of $(gb "${size}") (curl error ${status}, $(describe "${code}"))." "${delay}"
        delay="$(next_delay "${delay}")"
        continue
      fi
    fi

    if [[ "$(size_so_far "${part}")" -eq "${size}" ]] && has_hash "${part}" "${hash}"; then
      mv "${part}" "${target}"
      return 0
    fi

    # All of it is here, and it is not the file Hugging Face lists.
    rm -f "${part}"
    broken=$((broken + 1))
    if [[ ${broken} -ge 2 ]]; then
      printf '%s\t%s\n' "${model}" "${hash}" > "${broken_record}"
      bashio::log.error "The download of ${model} arrived broken twice, so it is not tried again. The machine's memory or disk may be failing, or something on the network may be changing the file."
      how_to_try_again
      return 1
    fi
    bashio::log.warning "${path##*/} does not match what Hugging Face lists, so it is downloaded again."
  done
}

size_so_far() {
  if [[ -f "${1}" ]]; then
    total_size "${1}"
  else
    echo 0
  fi
}

# Waits for the download in download_pid, and returns what curl did. It logs the
# progress on the way, and stops the download while the margin is still free.
readonly out_of_space=200

watch_download() {
  local part="${1}" name="${2}" size="${3}"
  local status finished now logged="${SECONDS}"
  while :; do
    sleep "${space_interval}" &
    timer_pid=$!
    finished=''
    status=0
    wait -n -p finished "${download_pid}" "${timer_pid}" || status=$?
    if [[ "${finished:-}" != "${timer_pid}" ]]; then
      break
    fi
    if [[ "$(available_bytes)" -lt ${disk_margin} ]]; then
      kill "${download_pid}" 2> /dev/null || true
      wait "${download_pid}" 2> /dev/null || true
      timer_pid=''
      return "${out_of_space}"
    fi
    if [[ $((SECONDS - logged)) -ge ${progress_interval} ]]; then
      logged="${SECONDS}"
      now="$(size_so_far "${part}")"
      bashio::log.info "Downloading ${name}: $(gb "${now}") of $(gb "${size}"), $((now * 100 / size))%."
    fi
  done
  kill "${timer_pid}" 2> /dev/null || true
  wait "${timer_pid}" 2> /dev/null || true
  timer_pid=''
  return "${status}"
}

has_hash() {
  if [[ -z "${2}" ]]; then
    return 0
  fi
  bashio::log.info "Checking the download."
  [[ "$(sha256sum "${1}" | cut -d ' ' -f 1)" == "${2}" ]]
}

# Sets unused to every model file but the ones files names.
find_unused() {
  local file keep
  unused=()
  while IFS= read -r -d '' file; do
    for keep in "${files[@]}"; do
      if [[ "${file}" == "${keep}" ]]; then continue 2; fi
    done
    unused+=("${file}")
  done < <(find "${models_dir}" -type f \( -name '*.gguf' -o -name '*.part' \) -print0)
}

# Deletes every model but the one files names, or says how much space they take.
unused_models() {
  local -a unused=()
  find_unused
  if [[ ${#unused[@]} -eq 0 ]]; then
    return 0
  fi
  local size
  size="$(gb "$(total_size "${unused[@]}")")"
  if [[ "${delete_unused_models}" == 'true' ]]; then
    rm -f "${unused[@]}"
    bashio::log.info "Deleted ${size} of models that are not in use."
  else
    bashio::log.info "Models that are not in use take ${size}. Turn on delete_unused_models to delete them."
  fi
}

# ------------------------------------------------------------------------------
# Memory
# ------------------------------------------------------------------------------
# Says what the model needs beside what there is, and never stops the start: the
# kernel decides, and it can only be right about memory it was asked for. Most
# weights are copied into a layout the processor reads faster, so a model that
# does not fit is not read from the disk as it goes: llama-server is killed.
report_memory() {
  local available context needed what
  available="$(awk '/^MemAvailable:/ { printf "%d", $2 * 1024 }' "${LLAMA_CPP_MEMINFO:-/proc/meminfo}")"
  context="$(context_memory)"
  needed=$((model_size + ${context:-0} + prompt_cache_mb * 1024 * 1024))
  what="${context_size} tokens for each of ${parallel_slots} at a time"
  if [[ -n "${context}" ]]; then
    what+=", $(gb "${context}")"
  else
    what+=", which is not counted here and takes more the larger it is"
  fi
  bashio::log.info "Model: $(gb "${model_size}"). Context: ${what}. Prompt cache: up to ${prompt_cache_mb} MB. In all $(gb "${needed}"), and $(gb "${available}") of memory is available."
  if [[ $((model_size + ${context:-0})) -gt ${available} ]]; then
    bashio::log.warning "This does not fit in the memory available. llama-server will most likely be killed, and other applications with it. Choose a smaller model, or lower context_size or parallel_slots."
  elif [[ $((needed + disk_margin)) -gt ${available} ]]; then
    bashio::log.warning "This leaves little memory for the rest of the machine. If anything becomes slow or stops, lower prompt_cache_mb or context_size, or choose a smaller model."
  fi
}

# What the context and the buffers around it take, in bytes, from llama.cpp's
# own estimate, which reads the model's header and allocates nothing. It prints
# "Host <model> <context> <compute>" in MiB. Prints nothing if that ever changes.
context_memory() {
  (cd "${app_dir}" && timeout 60 ./llama fit-params --model "${model_path}" \
    --ctx-size $((context_size * parallel_slots)) --parallel "${parallel_slots}" --fit-print on 2> /dev/null) \
    | awk '$1 == "Host" && NF == 4 && $3 $4 ~ /^[0-9]+$/ { printf "%d", ($3 + $4) * 1024 * 1024; exit }' || true
}

# ------------------------------------------------------------------------------
# llama-server
# ------------------------------------------------------------------------------
# The number of llama.cpp's build. What one build saved is not given to another:
# the files carry a format version, but upstream still calls them experimental.
server_build() {
  local version
  version="$( (cd "${app_dir}" && ./llama-server --version) 2>&1 || true)"
  if [[ "${version}" =~ build[[:space:]:]+([0-9]+) ]]; then
    echo "${BASH_REMATCH[1]}"
  else
    echo 'unknown'
  fi
}

build_arguments() {
  local -A levels=([error]=1 [warning]=2 [info]=3 [debug]=5)

  arguments=(
    --model "${model_path}"
    --alias "${model_id}"
    --host 0.0.0.0
    --port 8080
    # llama-server divides its context between the slots. The option is what
    # one request gets.
    --ctx-size $((context_size * parallel_slots))
    --parallel "${parallel_slots}"
    --reasoning "${reasoning}"
    --log-verbosity "${levels[${log_level}]:-3}"
    # The web pages of other sites get no answer, only llama-server's own chat
    # page. Its default lets any page a browser on the network opens use it.
    --cors-origins localhost
    --cache-ram "${prompt_cache_mb}"
  )
  if [[ -n "${threads}" ]]; then
    arguments+=(--threads "${threads}")
  fi
  if [[ -n "${unload_after_minutes}" ]]; then
    arguments+=(--sleep-idle-seconds $((unload_after_minutes * 60)))
  fi

  # What the prompt cache holds in memory is written here on the way out, and
  # read back by the first request that starts the same way.
  if [[ ${prompt_cache_mb} -gt 0 ]]; then
    local build cache
    build="$(server_build)"
    cache="${prompt_cache_dir}/${build}"
    if [[ "${build}" == 'unknown' ]]; then
      bashio::log.warning "llama-server does not say which build it is, so the saved prompt cache is not used: another build may have written it."
      rm -r -f "${cache}"
    fi
    mkdir -p "${cache}"
    chmod 700 "${prompt_cache_dir}"
    find "${prompt_cache_dir}" -mindepth 1 -maxdepth 1 ! -name "${build}" -exec rm -r -f {} +
    arguments+=(
      --cache-disk "${cache}"
      --cache-disk-max-size "${prompt_cache_mb}"
      # The default, 1024, suits a GPU. A processor takes long enough over 256
      # tokens for reading them back to be worth it.
      --cache-disk-min-tokens 256
    )
  else
    rm -r -f "${prompt_cache_dir}"
  fi

  if [[ ${#extra_arguments[@]} -gt 0 ]]; then
    arguments+=("${extra_arguments[@]}")
    bashio::log.warning "Passing ${#extra_arguments[@]} words of extra_args to llama-server. This application does not check them."
  fi

  # llama-server logs the end of a key it is given on its own, and only the
  # number of them when there are more. The same key twice is one key.
  if [[ -n "${api_key}" ]]; then
    export LLAMA_API_KEY="${api_key},${api_key}"
  else
    unset LLAMA_API_KEY
    bashio::log.info "No api_key is set, so anything that can reach llama-server can use it."
  fi
}
