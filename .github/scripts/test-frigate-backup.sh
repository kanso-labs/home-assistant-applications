#!/usr/bin/env bash
# Tests Frigate Backup in two parts.
#
#   .github/scripts/test-frigate-backup.sh <image>
#
# The first runs the logic tests in test-frigate-backup/ inside the image, with
# the rclone it ships: the hour boundary, restarts, a failed clip, retention,
# the backfill, the sensor and the notifications, and secrets kept out of every
# message.
#
# The second boots the image as Home Assistant would, against stand-ins on a
# private Docker network: a Frigate at ccab4aaf-frigate:5000 that builds each
# clip with the same ffmpeg command Frigate's clip endpoint runs, a Supervisor
# that records what it is sent, and an rclone.conf whose remote is a local
# folder. Its state says it was stopped three hours ago, part way through the
# hour before last, so the first cycle has to catch up: it copies the current
# hour's segments, turns the two finished hours into one video each, the first
# of them around two empty segments, which Frigate's clip would stop at, and
# deletes a video past the retention while leaving a file of its own age that is
# not in the application's layout. Nothing reaches Google Drive, Home Assistant
# or Frigate.
set -euo pipefail

image="${1:?usage: $0 <image>}"
readonly prefix='frigatebackuptest'
readonly toolbox="${prefix}-toolbox"
readonly app="${prefix}-app"
readonly zone='America/Sao_Paulo'
readonly fake_token='ya29.FAKE_ACCESS_TOKEN_FOR_TESTS_0123456789'
here="$(cd "$(dirname "$0")" && pwd)"
work="$(mktemp -d)"
readonly here work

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
  docker rm -f "${app}" "${prefix}-supervisor" "${prefix}-frigate" > /dev/null 2>&1 || true
  docker network rm "${prefix}-net" > /dev/null 2>&1 || true
  # Everything under work was written by root in a container.
  docker run --rm -v "${work}:/work" alpine:3.24 sh -c 'rm -rf /work/*' > /dev/null 2>&1 || true
  rm -rf "${work}"
}
trap cleanup EXIT

echo 'Running the logic tests'
if docker run --rm --entrypoint python3 -e FRIGATE_BACKUP_SHOW_LOGS="${FRIGATE_BACKUP_SHOW_LOGS:-}" \
  -v "${here}/test-frigate-backup:/tests:ro" "${image}" \
  -m unittest discover -v -s /tests; then
  pass 'the logic tests pass'
else
  fail 'the logic tests failed'
  exit 1
fi

echo 'Preparing the test network'

docker build -q -t "${toolbox}" - > /dev/null << 'DOCKERFILE'
FROM alpine:3.24
RUN apk add --no-cache ffmpeg python3 tzdata
DOCKERFILE

docker network create --subnet 172.31.252.0/24 "${prefix}-net" > /dev/null
mkdir -p "${work}/bin" "${work}/config" "${work}/data" "${work}/media" "${work}/backup"

# A segment is ten seconds, as Frigate records them, until the clock has
# passed the second minute of the hour, so the current hour has segments old
# enough to copy.
while (($(date -u +%-M) < 2)); do sleep 10; done
now="$(date -u +%s)"
current=$((now / 3600 * 3600))
readonly now current

# Frigate's layout: recordings/<date>/<hour>/<camera>/<minute>.<second>.mp4,
# in UTC, each file written as its ten seconds end. Two minutes of the hour three
# back, all of the one after it, a minute of this one, and a segment still being
# written.
cat > "${work}/bin/segments.py" << 'PYTHON'
import os, shutil, subprocess, sys
now, current = int(sys.argv[1]), int(sys.argv[2])
subprocess.run(
    ['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc=size=640x360:rate=10',
     '-t', '10', '-c:v', 'libx264', '-g', '10', '-pix_fmt', 'yuv420p', '/tmp/segment.mp4'],
    check=True)
def place(start, written, empty=False):
    import time
    folder = time.strftime('/media/frigate/recordings/%Y-%m-%d/%H/front_door', time.gmtime(start))
    os.makedirs(folder, exist_ok=True)
    path = f'{folder}/{time.strftime("%M.%S", time.gmtime(start))}.mp4'
    if empty:
        open(path, 'w').close()
    else:
        shutil.copy('/tmp/segment.mp4', path)
    os.utime(path, (written, written))
for hour in (current - 3 * 3600, current - 2 * 3600):
    for i in range(12 if hour == current - 3 * 3600 else 360):
        # Two empty ones, as an abrupt stop leaves them.
        place(hour + 10 * i, hour + 10 * i + 10, hour == current - 3 * 3600 and i in (4, 5))
for i in range(6):
    place(current + 10 * i, current + 10 * i + 10)
place(now - 5, now)
PYTHON
docker run --rm -v "${work}/bin:/work/bin:ro" -v "${work}/media:/media" "${toolbox}" \
  python3 /work/bin/segments.py "${now}" "${current}"

# Answers Frigate's config with its one camera, and a clip of any hour the way
# Frigate's recording_clip does: its segments concatenated by ffmpeg without
# re-encoding, as a fragmented MP4 written to a pipe.
cat > "${work}/bin/frigate.py" << 'PYTHON'
import http.server, json, os, subprocess, tempfile, time
class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/config':
            record = {'enabled': True, 'continuous': {'days': 7}}
            body = json.dumps({'cameras': {'front_door': {'record': record}}}).encode()
            self.send_response(200)
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path == '/api/stats':
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b'{"service": {"uptime": 86400}}')
            return
        parts = self.path.split('/')
        camera, start = parts[2], int(float(parts[4]))
        folder = time.strftime(f'/media/frigate/recordings/%Y-%m-%d/%H/{camera}', time.gmtime(start))
        names = sorted(os.listdir(folder)) if os.path.isdir(folder) else []
        if not names:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b'{"success": false, "message": "No recordings found for the specified time range"}')
            return
        playlist = tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False)
        playlist.write(''.join(f"file '{folder}/{n}'\n" for n in names))
        playlist.close()
        self.send_response(200)
        self.send_header('Content-Type', 'video/mp4')
        self.end_headers()
        ffmpeg = subprocess.Popen(
            ['ffmpeg', '-hide_banner', '-y', '-protocol_whitelist', 'pipe,file', '-f', 'concat',
             '-safe', '0', '-i', playlist.name, '-c', 'copy', '-movflags', 'frag_keyframe+empty_moov',
             '-f', 'mp4', 'pipe:'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        while chunk := ffmpeg.stdout.read(65536):
            self.wfile.write(chunk)
        ffmpeg.wait()
        os.unlink(playlist.name)
        print(f'clip of {camera} from {start}: {len(names)} segments', flush=True)
    def log_message(self, *args): pass
http.server.ThreadingHTTPServer(('0.0.0.0', 5000), Handler).serve_forever()
PYTHON

# Answers Home Assistant's config with the time zone, and records every call.
cat > "${work}/bin/supervisor.py" << 'PYTHON'
import http.server, json
class Handler(http.server.BaseHTTPRequestHandler):
    def record(self, body):
        with open('/work/supervisor.jsonl', 'a') as log:
            log.write(json.dumps({'method': self.command, 'path': self.path, 'body': body,
                                  'auth': self.headers.get('Authorization')}) + '\n')
    def do_GET(self):
        self.record(None)
        data = {'time_zone': 'America/Sao_Paulo'} if self.path == '/core/api/config' else {}
        body = json.dumps(data).encode()
        self.send_response(200)
        self.end_headers()
        self.wfile.write(body)
    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        self.record(json.loads(self.rfile.read(length) or b'null'))
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'[]')
    def log_message(self, *args): pass
http.server.ThreadingHTTPServer(('0.0.0.0', 80), Handler).serve_forever()
PYTHON

docker run -d --name "${prefix}-frigate" --network "${prefix}-net" --ip 172.31.252.3 \
  --network-alias ccab4aaf-frigate -v "${work}/bin:/work/bin:ro" -v "${work}/media:/media:ro" \
  "${toolbox}" python3 /work/bin/frigate.py > /dev/null
docker run -d --name "${prefix}-supervisor" --network "${prefix}-net" --ip 172.31.252.2 \
  -v "${work}/bin:/work/bin:ro" -v "${work}:/work" "${toolbox}" python3 /work/bin/supervisor.py > /dev/null

# The remote is a local folder. The token is a fake one, there only to be kept
# out of the log.
cat > "${work}/config/rclone.conf" << CONF
[gdrive]
type = local
token = {"access_token":"${fake_token}","token_type":"Bearer","refresh_token":"1//FAKE_REFRESH_TOKEN_0123456789"}
CONF

cat > "${work}/data/options.json" << 'JSON'
{
  "cameras": [],
  "consolidate_hourly": true,
  "frigate_url": "http://ccab4aaf-frigate:5000",
  "interval_minutes": 2,
  "log_level": "debug",
  "remote": "gdrive:/backup/Frigate",
  "retention_days": 30
}
JSON

# Stopped three hours ago, as it had begun copying the hour before last: the
# cycle starts from there. The hour before that it never saw, so it goes
# straight into its video, while the one it had begun goes up as segments
# first, as an hour does while it is being recorded.
hour_id() { date -u -d "@$1" +%Y-%m-%dT%H; }
cat > "${work}/data/state.json" << JSON
{
  "cursor": "$(hour_id $((current - 3 * 3600)))",
  "hours": {"front_door $(hour_id $((current - 2 * 3600)))": {"status": "pending"}}
}
JSON

# A video from 40 days ago, past the retention, and one from 20, inside it,
# both by the dates in their names. Beside the old one, a file of the same age
# that is not in the application's layout, which retention must leave alone.
old_video="${work}/backup/Frigate/front_door/$(date -u -d "@$((now - 40 * 86400))" +%Y-%m-%d)/09h.mp4"
kept_video="${work}/backup/Frigate/front_door/$(date -u -d "@$((now - 20 * 86400))" +%Y-%m-%d)/09h.mp4"
stranger="${work}/backup/Frigate/notes/$(date -u -d "@$((now - 40 * 86400))" +%Y-%m-%d)/notes.txt"
for file in "${old_video}" "${kept_video}" "${stranger}"; do
  mkdir -p "$(dirname "${file}")"
  echo 'an old file' > "${file}"
  touch -d "@$((now - 40 * 86400))" "${file}"
done

echo 'Starting Frigate Backup'
docker run -d --name "${app}" --network "${prefix}-net" --ip 172.31.252.10 \
  --add-host supervisor:172.31.252.2 -e SUPERVISOR_TOKEN=test -e "TZ=${zone}" \
  -v "${work}/config:/config" -v "${work}/data:/data" -v "${work}/media:/media:ro" \
  -v "${work}/backup:/backup" "${image}" > /dev/null

if wait_for 300 sh -c "docker logs ${app} 2>&1 | grep -q -E 'Cycle finished|ERROR'"; then
  pass 'the first cycle ran'
else
  fail 'the first cycle never finished'
fi

echo
echo '--- the application log'
docker logs "${app}" 2>&1 | sed -n '/Backing up Frigate/,$p'
echo '---'
echo

echo 'Checking the remote'

logs="$(docker logs "${app}" 2>&1)"
if grep -q 'ERROR' <<< "${logs}"; then fail 'the log has errors'; else pass 'the log has no errors'; fi

video_path() { echo "${work}/backup/Frigate/front_door/$(TZ="${zone}" date -d "@$1" +%Y-%m-%d/%Hh).mp4"; }
duration() {
  docker run --rm -v "${work}/backup:/backup:ro" "${toolbox}" \
    ffprobe -v error -show_entries format=duration -of csv=p=0 "${1/${work}/}"
}
for hour in $((current - 3 * 3600)) $((current - 2 * 3600)); do
  # The first hour has two empty segments of its twelve and nothing after them,
  # all of which its video shows as cards.
  video="$(video_path "${hour}")"
  name="${video#"${work}/backup/"}"
  if [[ -s "${video}" ]]; then
    seconds="$(duration "${video}")"
    if awk -v s="${seconds}" 'BEGIN { exit !(s >= 3595 && s <= 3605) }'; then
      pass "${name} lasts the whole hour (${seconds} s)"
    else
      fail "${name} lasts ${seconds} s, not the whole hour"
    fi
  else
    fail "${name} was not uploaded"
  fi
  segments="${work}/backup/Frigate/segments/$(date -u -d "@${hour}" +%Y-%m-%d/%H)"
  if [[ -e "${segments}" ]]; then
    fail "the segments of $(hour_id "${hour}") are still in the remote"
  else
    pass "no segments of $(hour_id "${hour}") are left in the remote"
  fi
done

if grep -q 'has 2 gap(s) without footage' <<< "${logs}"; then
  pass 'the hour with gaps has a card for each'
else
  fail 'the hour with gaps has no cards'
fi
clips="$(docker logs "${prefix}-frigate" 2>&1 | grep -c 'clip of')"
if [[ "${clips}" -eq 1 ]]; then
  pass 'the hour without a gap is the one clip Frigate was asked for'
else
  fail "Frigate was asked for ${clips} clips, not 1"
fi

segments="${work}/backup/Frigate/segments/$(date -u -d "@${current}" +%Y-%m-%d/%H)/front_door"
count="$(find "${segments}" -name '*.mp4' 2> /dev/null | wc -l)"
if [[ "${count}" -eq 6 ]]; then
  pass "the current hour's six finished segments are in the remote, and the one being written is not"
else
  fail "the current hour has ${count} segments in the remote, not 6"
fi

if [[ ! -e "${old_video}" && ! -e "$(dirname "${old_video}")" ]]; then
  pass 'the video past the retention is deleted, and its folder with it'
else
  fail 'the video past the retention is still there'
fi
if [[ -e "${kept_video}" ]]; then pass 'the video inside the retention is kept'; else fail 'the video inside the retention was deleted'; fi
if [[ -e "${stranger}" ]]; then
  pass 'a file outside the layout is left alone, however old'
else
  fail 'retention deleted a file outside the layout'
fi
if [[ -n "$(find "${work}/backup" -name '*.partial')" ]]; then
  fail 'a temporary upload was left behind'
else
  pass 'no temporary upload is left behind'
fi

echo 'Checking what Home Assistant was told'

sensor="$(grep '"/core/api/states/sensor.frigate_backup"' "${work}/supervisor.jsonl" | tail -n 1)"
if [[ -n "${sensor}" ]] && jq -e '.body.state != "unknown" and .body.attributes.lag_minutes == 0 and .body.attributes.failing_since == null and .body.attributes.newest_segment.front_door != null and .auth == "Bearer test"' <<< "${sensor}" > /dev/null; then
  pass "sensor.frigate_backup is set: $(jq -c '{state: .body.state, lag_minutes: .body.attributes.lag_minutes, newest_segment: .body.attributes.newest_segment, open_hours: .body.attributes.open_hours}' <<< "${sensor}")"
else
  fail "sensor.frigate_backup was not set as expected: ${sensor:-nothing posted}"
fi

# state.json is the application's own, readable by root alone.
told="$(cat "${work}/supervisor.jsonl")$(docker exec "${app}" cat /data/state.json)"
if grep -q -F -e "${fake_token}" -e 'FAKE_REFRESH_TOKEN' <<< "${logs}${told}"; then
  fail 'the token reached the log, Home Assistant or the state'
else
  pass 'the token reached neither the log, nor Home Assistant, nor the state'
fi

if docker exec "${app}" sh -c '[ -n "$(find /tmp/frigate-backup-heartbeat -mmin -60)" ]'; then
  pass 'the heartbeat the health check reads is fresh'
else
  fail 'there is no fresh heartbeat for the health check'
fi

if [[ ${failures} -gt 0 ]]; then
  echo "${failures} check(s) failed."
  exit 1
fi
echo 'Every check passed.'
