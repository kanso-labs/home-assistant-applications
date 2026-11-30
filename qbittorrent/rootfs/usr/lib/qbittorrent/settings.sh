# shellcheck shell=bash
# ==============================================================================
# Kanso Labs Home Assistant Application: qBittorrent
# Reads and writes qBittorrent's own configuration file, and calls its API
# ==============================================================================

readonly qbt_config='/config/qBittorrent/config/qBittorrent.conf'

# qBittorrent's keys hold backslashes, as in Session\Interface, which awk would
# read as escapes in a -v assignment, so the section, key and value reach awk
# through the environment instead, and are compared as plain strings.

# Prints the value of a key in a section. It fails when the key is missing, so
# that a key set to nothing can be told from one that is absent.
ini_get() {
  local file="${1}"
  [[ -f "${file}" ]] || return 1
  INI_SECTION="${2}" INI_KEY="${3}" awk '
    BEGIN { section = "[" ENVIRON["INI_SECTION"] "]"; key = ENVIRON["INI_KEY"] "=" }
    /^\[.*\]$/ { inside = ($0 == section); next }
    inside && index($0, key) == 1 { print substr($0, length(key) + 1); found = 1; exit }
    END { exit !found }
  ' "${file}"
}

# Sets a key in a section, adding the section and the key where they are
# missing, and leaves every other line as it was.
ini_set() {
  local file="${1}" tmp
  tmp="$(mktemp "${file}.XXXXXX")"
  [[ -f "${file}" ]] || : > "${file}"
  INI_SECTION="${2}" INI_KEY="${3}" INI_VALUE="${4}" awk '
    BEGIN {
      section = "[" ENVIRON["INI_SECTION"] "]"
      key = ENVIRON["INI_KEY"] "="
      line = key ENVIRON["INI_VALUE"]
    }
    /^\[.*\]$/ {
      if (inside && !done) { print line; done = 1 }
      inside = ($0 == section)
      print
      next
    }
    inside && index($0, key) == 1 { if (!done) { print line; done = 1 }; next }
    { print }
    END {
      if (!done) {
        if (!inside) { if (NR > 0) print ""; print section }
        print line
      }
    }
  ' "${file}" > "${tmp}"
  mv "${tmp}" "${file}"
}

# Removes a key from a section, wherever it is.
ini_unset() {
  local file="${1}" tmp
  [[ -f "${file}" ]] || return 0
  tmp="$(mktemp "${file}.XXXXXX")"
  INI_SECTION="${2}" INI_KEY="${3}" awk '
    BEGIN { section = "[" ENVIRON["INI_SECTION"] "]"; key = ENVIRON["INI_KEY"] "=" }
    /^\[.*\]$/ { inside = ($0 == section); print; next }
    inside && index($0, key) == 1 { next }
    { print }
  ' "${file}" > "${tmp}"
  mv "${tmp}" "${file}"
}

# Calls qBittorrent's API with its API key, which skips the sign-in and the
# cross-site check alike. The key is read on every call, because it can be
# regenerated from the web interface at any time.
qbt_api() {
  local path="${1}" key
  shift
  key="$(ini_get "${qbt_config}" Preferences 'WebUI\APIKey')" || return 1
  [[ -n "${key}" ]] || return 1
  curl -f -s -S --max-time 10 \
    -H "Authorization: Bearer ${key}" \
    "http://127.0.0.1:8080/api/v2/${path}" "$@"
}
