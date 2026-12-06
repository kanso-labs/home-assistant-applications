"""Backs up Frigate's recordings to an rclone remote.

Every cycle, a few minutes apart, this:

1. copies the new segments of the hours still open to `<remote>/segments/`,
   listing only the remote folders of those hours;
2. turns each finished hour into one video, fetched from Frigate's own clip
   endpoint and streamed to `<remote>/<camera>/<date>/<HH>h.mp4`, checks it,
   and only then deletes that hour's segments from the remote;
3. once a day, deletes what is older than the retention through the remote's
   trash;
4. reports what it did to Home Assistant, as a sensor, and raises a persistent
   notification when it has been failing for more than half an hour.

What it has done is kept in /data/state.json, so a restart neither does an hour
twice nor skips one. Nothing it logs or reports carries a secret out of
rclone.conf: every message passes through the Redactor first.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import signal
import statistics
import struct
import subprocess
import sys
import tempfile
import time
import traceback
import urllib.error
import urllib.parse
import urllib.request
import zoneinfo

UTC = dt.timezone.utc
HOUR = dt.timedelta(hours=1)

# A segment younger than this may still be being written.
MIN_AGE = dt.timedelta(seconds=30)
# An hour is turned into one video once it has been over for this long, so the
# last segment Frigate writes for it has landed and been copied.
SETTLE = dt.timedelta(minutes=10)
# An hour whose video still cannot be made this long after it ended keeps its
# segments for good, rather than being retried forever.
GIVE_UP = dt.timedelta(hours=24)
# How long the backup has to keep failing before Home Assistant is told.
NOTIFY_AFTER = dt.timedelta(minutes=30)
# The hourly video holds the same frames as the segments, remuxed rather than
# re-encoded, so its size and duration come out close to theirs. These are the
# least of each it has to show before the segments are deleted.
SIZE_RATIO = 0.9
DURATION_RATIO = 0.8

ENTITY_ID = 'sensor.frigate_backup'
NOTIFICATION_ID = 'frigate_backup_failing'

LOG_LEVELS = ['trace', 'debug', 'info', 'notice', 'warning', 'error', 'fatal']


class BackupError(Exception):
    """A step failed in a way the next cycle may get past."""


# --------------------------------------------------------------------------
# Secrets


class Redactor:
    """Takes every secret out of a text before it is logged or reported.

    The secrets of rclone.conf are known by value, so they are removed wherever
    they turn up, and the shapes OAuth tokens take are removed besides, in case
    one arrives that the file did not hold, such as a token rclone has just
    refreshed.
    """

    SECRET_KEYS = {
        'access_token',
        'client_secret',
        'id_token',
        'key',
        'pass',
        'password',
        'password2',
        'refresh_token',
        'secret_access_key',
        'service_account_credentials',
        'session_token',
        'token',
    }
    PATTERNS = [
        # A key and its value, as JSON or as rclone.conf writes it.
        re.compile(
            r'(?i)(["\']?\b(?:access_token|refresh_token|id_token|client_secret'
            r'|token|password|secret_access_key|session_token)\b["\']?\s*[:=]\s*["\']?)'
            r'([^"\'\s,}]+)'
        ),
        # Google's access and refresh tokens.
        re.compile(r'ya29\.[0-9A-Za-z_\-.]+'),
        re.compile(r'1//[0-9A-Za-z_\-]{10,}'),
        re.compile(r'(?i)(\bbearer\s+)[^\s"\']+'),
    ]
    MASK = '[redacted]'

    def __init__(self, secrets=()):
        self.secrets = sorted(
            {s for s in secrets if isinstance(s, str) and len(s) >= 6},
            key=len,
            reverse=True,
        )

    @classmethod
    def from_rclone_config(cls, path, extra=()):
        secrets = list(extra)
        try:
            with open(path, encoding='utf-8', errors='replace') as file:
                lines = file.read().splitlines()
        except OSError:
            lines = []
        for line in lines:
            key, sep, value = line.partition('=')
            if not sep:
                continue
            key, value = key.strip().lower(), value.strip()
            if key not in cls.SECRET_KEYS or not value:
                continue
            secrets.append(value)
            # rclone keeps an OAuth token as JSON, whose parts may turn up on
            # their own.
            try:
                parsed = json.loads(value)
            except ValueError:
                continue
            if isinstance(parsed, dict):
                secrets.extend(v for v in parsed.values() if isinstance(v, str))
        return cls(secrets)

    def __call__(self, text):
        text = str(text)
        for secret in self.secrets:
            text = text.replace(secret, self.MASK)
        for pattern in self.PATTERNS:
            if pattern.groups:
                text = pattern.sub(lambda m: m.group(1) + self.MASK, text)
            else:
                text = pattern.sub(self.MASK, text)
        return text


class Logger:
    """Logs the way bashio does, through the Redactor, at the configured level."""

    def __init__(self, redact, level='info', stream=None):
        self.redact = redact
        self.threshold = LOG_LEVELS.index(level) if level in LOG_LEVELS else 2
        self.stream = stream or sys.stdout

    def log(self, level, message):
        if LOG_LEVELS.index(level) < self.threshold:
            return
        stamp = dt.datetime.now().strftime('%H:%M:%S')
        print(
            f'[{stamp}] {level.upper()}: {self.redact(message)}',
            file=self.stream,
            flush=True,
        )

    def debug(self, message):
        self.log('debug', message)

    def info(self, message):
        self.log('info', message)

    def warning(self, message):
        self.log('warning', message)

    def error(self, message):
        self.log('error', message)


# --------------------------------------------------------------------------
# MP4 duration


class Mp4Duration:
    """Reads an MP4's duration from the bytes as they stream past.

    Frigate's clip endpoint writes a fragmented MP4 to a pipe, with an empty
    moov at the start, so the duration is nowhere in the header: it is the sum
    of the samples in every moof that follows. The moov and moof boxes are
    small and kept whole; mdat, which is nearly all of the file, is only
    counted past. An ordinary MP4, whose moov carries the duration, is read too.
    """

    def __init__(self):
        self.buffer = b''
        self.skip = 0
        self.box = None  # (type, size) of a moov or moof being collected
        self.tracks = {}  # track id -> {'timescale', 'handler', 'default'}
        self.movie = None  # (duration, timescale) from mvhd
        self.spans = {}  # track id -> [start, end] in its timescale
        self.next_time = {}  # track id -> decode time when a traf has no tfdt

    def feed(self, data):
        self.buffer += data
        while True:
            if self.skip:
                taken = min(self.skip, len(self.buffer))
                self.buffer = self.buffer[taken:]
                self.skip -= taken
                if self.skip:
                    return
            if self.box:
                kind, size = self.box
                if len(self.buffer) < size:
                    return
                body, self.buffer = self.buffer[:size], self.buffer[size:]
                self.box = None
                self._parse_top(kind, body)
                continue
            header = self._header(self.buffer, 0)
            if header is None:
                return
            kind, size, offset = header
            if size == 0:
                # The box runs to the end of the file.
                self.buffer = b''
                self.skip = float('inf')
                return
            if kind in (b'moov', b'moof'):
                self.buffer = self.buffer[offset:]
                self.box = (kind, size - offset)
            else:
                self.skip = size

    @staticmethod
    def _header(data, at):
        if len(data) - at < 8:
            return None
        size, kind = struct.unpack_from('>I4s', data, at)
        offset = 8
        if size == 1:
            if len(data) - at < 16:
                return None
            (size,) = struct.unpack_from('>Q', data, at + 8)
            offset = 16
        return kind, size, offset

    def _children(self, body):
        at = 0
        while at + 8 <= len(body):
            kind, size, offset = self._header(body, at)
            if size == 0:
                size = len(body) - at
            if size < offset:
                return
            yield kind, body[at + offset : at + size]
            at += size

    def _parse_top(self, kind, body):
        if kind == b'moov':
            self._parse_moov(body)
        else:
            for child, data in self._children(body):
                if child == b'traf':
                    self._parse_traf(data)

    def _parse_moov(self, body):
        for kind, data in self._children(body):
            if kind == b'mvhd':
                version = data[0]
                if version == 1:
                    timescale, duration = struct.unpack_from('>IQ', data, 20)
                else:
                    timescale, duration = struct.unpack_from('>II', data, 12)
                self.movie = (duration, timescale)
            elif kind == b'trak':
                self._parse_trak(data)
            elif kind == b'mvex':
                for child, trex in self._children(data):
                    if child == b'trex':
                        track_id, _, duration = struct.unpack_from('>III', trex, 4)
                        self.tracks.setdefault(track_id, {})['default'] = duration

    def _parse_trak(self, body):
        track = {}
        track_id = None
        for kind, data in self._children(body):
            if kind == b'tkhd':
                at = 20 if data[0] == 1 else 12
                (track_id,) = struct.unpack_from('>I', data, at)
            elif kind == b'mdia':
                for child, mdia in self._children(data):
                    if child == b'mdhd':
                        if mdia[0] == 1:
                            timescale, duration = struct.unpack_from('>IQ', mdia, 20)
                        else:
                            timescale, duration = struct.unpack_from('>II', mdia, 12)
                        track['timescale'] = timescale
                        track['duration'] = duration
                    elif child == b'hdlr':
                        track['handler'] = mdia[8:12]
        if track_id is not None:
            self.tracks.setdefault(track_id, {}).update(track)

    def _parse_traf(self, body):
        track_id = None
        default = None
        start = None
        total = 0
        for kind, data in self._children(body):
            if kind == b'tfhd':
                (flags,) = struct.unpack_from('>I', data, 0)
                flags &= 0xFFFFFF
                (track_id,) = struct.unpack_from('>I', data, 4)
                at = 8
                if flags & 0x01:
                    at += 8
                if flags & 0x02:
                    at += 4
                if flags & 0x08:
                    (default,) = struct.unpack_from('>I', data, at)
            elif kind == b'tfdt':
                if data[0] == 1:
                    (start,) = struct.unpack_from('>Q', data, 4)
                else:
                    (start,) = struct.unpack_from('>I', data, 4)
            elif kind == b'trun':
                (flags,) = struct.unpack_from('>I', data, 0)
                flags &= 0xFFFFFF
                (count,) = struct.unpack_from('>I', data, 4)
                at = 8
                if flags & 0x01:
                    at += 4
                if flags & 0x04:
                    at += 4
                fields = sum(4 for bit in (0x100, 0x200, 0x400, 0x800) if flags & bit)
                if default is None and track_id in self.tracks:
                    default = self.tracks[track_id].get('default')
                for _ in range(count):
                    if flags & 0x100:
                        (duration,) = struct.unpack_from('>I', data, at)
                    else:
                        duration = default or 0
                    total += duration
                    at += fields
        if track_id is None:
            return
        if start is None:
            start = self.next_time.get(track_id, 0)
        self.next_time[track_id] = start + total
        span = self.spans.setdefault(track_id, [start, start + total])
        span[0] = min(span[0], start)
        span[1] = max(span[1], start + total)

    def seconds(self):
        """The video track's duration, or the longest track's, or None."""
        found = []
        for track_id, track in self.tracks.items():
            timescale = track.get('timescale')
            if not timescale:
                continue
            if track_id in self.spans:
                start, end = self.spans[track_id]
                length = (end - start) / timescale
            elif track.get('duration'):
                length = track['duration'] / timescale
            else:
                continue
            found.append((track.get('handler') == b'vide', length))
        if found:
            videos = [length for is_video, length in found if is_video]
            return max(videos) if videos else max(length for _, length in found)
        if self.movie and self.movie[1]:
            return self.movie[0] / self.movie[1]
        return None


# --------------------------------------------------------------------------
# Paths


def floor_hour(moment):
    return moment.astimezone(UTC).replace(minute=0, second=0, microsecond=0)


def hour_id(hour):
    """How an hour is written in state.json: 2026-12-06T13, in UTC."""
    return hour.strftime('%Y-%m-%dT%H')


def parse_hour(text):
    return dt.datetime.strptime(text, '%Y-%m-%dT%H').replace(tzinfo=UTC)


def join(remote, *parts):
    """Joins a remote such as gdrive:Frigate, or a bare gdrive:, with a path."""
    path = '/'.join(p.strip('/') for p in parts if p)
    if remote.endswith(':'):
        return remote + path
    return remote.rstrip('/') + '/' + path


def video_name(hour, zone):
    """The hourly video's date folder and file name, in Home Assistant's zone.

    The second of two hours that share a local name, when the clocks go back,
    gets -2 after its name, and a zone whose offset is not whole hours keeps its
    minutes, so no two hours are ever written to the same file.
    """
    local = hour.astimezone(zone)
    name = f'{local:%H}h'
    if local.minute:
        name += f'{local:%M}'
    if local.fold:
        name += '-2'
    return f'{local:%Y-%m-%d}', name + '.mp4'


def segment_seconds(names):
    """Estimates how much footage segments named MM.SS.mp4 within an hour hold.

    Each segment lasts until the next one starts. The last one, and any gap
    longer than twice the usual, where the camera was off, counts as one usual
    segment. The usual length is the commonest gap, the shortest of them on a
    tie.
    """
    starts = []
    for name in names:
        match = re.fullmatch(r'(\d{2})\.(\d{2})\.mp4', name)
        if match:
            starts.append(int(match[1]) * 60 + int(match[2]))
    starts.sort()
    if not starts:
        return 0
    gaps = [b - a for a, b in zip(starts, starts[1:]) if b > a]
    usual = min(statistics.multimode(gaps)) if gaps else 10
    return sum(g if g <= 2 * usual else usual for g in gaps) + usual


# --------------------------------------------------------------------------
# The backup


class Settings:
    def __init__(self, options, environ=None):
        environ = os.environ if environ is None else environ
        self.remote = str(options.get('remote') or 'gdrive:Frigate')
        self.interval = max(1, int(options.get('interval_minutes', 2)))
        self.retention_days = max(1, int(options.get('retention_days', 30)))
        self.frigate_url = str(
            options.get('frigate_url') or 'http://ccab4aaf-frigate:5000'
        ).rstrip('/')
        self.cameras = [str(c) for c in options.get('cameras') or []]
        self.consolidate = bool(options.get('consolidate_hourly', True))
        self.log_level = str(options.get('log_level') or 'info')
        self.recordings = environ.get(
            'FRIGATE_BACKUP_RECORDINGS', '/media/frigate/recordings'
        )
        self.data = environ.get('FRIGATE_BACKUP_DATA', '/data')
        self.rclone_config = environ.get(
            'FRIGATE_BACKUP_RCLONE_CONFIG', '/config/rclone.conf'
        )
        self.rclone = environ.get('FRIGATE_BACKUP_RCLONE', 'rclone')
        self.supervisor = environ.get(
            'FRIGATE_BACKUP_SUPERVISOR', 'http://supervisor'
        ).rstrip('/')
        self.token = environ.get('SUPERVISOR_TOKEN', '')
        self.timezone = environ.get('TZ', '')


class Backup:
    def __init__(self, settings, log=None, redact=None):
        self.settings = settings
        self.redact = redact or Redactor.from_rclone_config(
            settings.rclone_config, [settings.token]
        )
        self.log = log or Logger(self.redact, settings.log_level)
        self.state_path = os.path.join(settings.data, 'state.json')
        self.state = self._load_state()
        self.zone = None
        self.frigate_cameras = None
        self.heartbeat = os.environ.get(
            'FRIGATE_BACKUP_HEARTBEAT', '/tmp/frigate-backup-heartbeat'
        )

    def beat(self):
        """Tells the health check the loop is still turning."""
        try:
            with open(self.heartbeat, 'w', encoding='utf-8') as file:
                file.write(dt.datetime.now(UTC).isoformat())
        except OSError:
            pass

    # -- state ---------------------------------------------------------------

    def _load_state(self):
        try:
            with open(self.state_path, encoding='utf-8') as file:
                state = json.load(file)
        except FileNotFoundError:
            state = {}
        except (OSError, ValueError) as error:
            # A state that cannot be read would otherwise stop every cycle.
            # Starting over redoes at most the hours still open.
            self.log.warning(f'Could not read {self.state_path}, starting over: {error}')
            state = {}
        state.setdefault('hours', {})
        return state

    def save(self):
        directory = os.path.dirname(self.state_path) or '.'
        fd, temporary = tempfile.mkstemp(dir=directory, prefix='.state-')
        with os.fdopen(fd, 'w', encoding='utf-8') as file:
            json.dump(self.state, file, indent=2, sort_keys=True)
        os.replace(temporary, self.state_path)

    # -- rclone --------------------------------------------------------------

    def rclone(self, *args, ok_codes=(0,)):
        command = [
            self.settings.rclone,
            '--config',
            self.settings.rclone_config,
            *args,
        ]
        self.log.log('trace', 'rclone ' + ' '.join(args))
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode not in ok_codes:
            raise BackupError(
                f'rclone {args[0]} failed with code {result.returncode}: '
                + self.redact(self._tail(result.stderr))
            )
        return result

    @staticmethod
    def _tail(text, lines=5):
        kept = [line for line in (text or '').strip().splitlines() if line.strip()]
        return ' / '.join(kept[-lines:]) or 'no output'

    def list_remote(self, path):
        """Name and size of each file in one remote folder, without recursing."""
        # 3 is rclone's code for a folder that does not exist, which is the
        # same as an empty one here.
        result = self.rclone('lsjson', '--files-only', path, ok_codes=(0, 3))
        if result.returncode == 3:
            return {}
        try:
            entries = json.loads(result.stdout or '[]')
        except ValueError as error:
            raise BackupError(f'rclone lsjson returned something unreadable: {error}')
        return {entry['Name']: entry['Size'] for entry in entries}

    # -- Home Assistant and Frigate -------------------------------------------

    def _request(self, method, url, body=None, timeout=30):
        data = None if body is None else json.dumps(body).encode()
        request = urllib.request.Request(url, data=data, method=method)
        request.add_header('Authorization', f'Bearer {self.settings.token}')
        if data is not None:
            request.add_header('Content-Type', 'application/json')
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read() or b'null')

    def home_assistant(self, method, path, body=None):
        return self._request(method, f'{self.settings.supervisor}/core/api/{path}', body)

    def time_zone(self):
        """Home Assistant's time zone, which names the hourly videos."""
        if self.zone:
            return self.zone
        names = [self.settings.timezone]
        try:
            names.insert(0, self.home_assistant('GET', 'config').get('time_zone'))
        except (OSError, ValueError, AttributeError) as error:
            self.log.debug(f'Could not read the time zone from Home Assistant: {error}')
        for name in names:
            if not name:
                continue
            try:
                self.zone = zoneinfo.ZoneInfo(name)
                self.log.info(f'Naming the hourly videos in {name} time')
                return self.zone
            except (zoneinfo.ZoneInfoNotFoundError, ValueError):
                self.log.warning(f'Unknown time zone {name}')
        # Not remembered, so the next cycle asks again.
        self.log.warning('No time zone known yet, so hourly videos wait for one')
        return None

    def load_frigate_cameras(self):
        url = f'{self.settings.frigate_url}/api/config'
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                config = json.loads(response.read())
            cameras = sorted((config.get('cameras') or {}).keys())
        except (OSError, ValueError, AttributeError) as error:
            # Said once, not every cycle, until Frigate answers again.
            if self.frigate_cameras is not None or not hasattr(self, '_frigate_warned'):
                self.log.warning(
                    f'Could not read the cameras from Frigate at {url}: {error}. '
                    'Backing up every camera folder found instead.'
                )
                self._frigate_warned = True
            self.frigate_cameras = None
            return
        if cameras != self.frigate_cameras:
            self.log.info(f'Frigate has the cameras {", ".join(cameras) or "(none)"}')
            unknown = [c for c in self.settings.cameras if c not in cameras]
            if unknown:
                self.log.warning(f'Frigate has no camera called {", ".join(unknown)}')
        self.frigate_cameras = cameras

    def selected(self, camera):
        if self.settings.cameras:
            return camera in self.settings.cameras
        if self.frigate_cameras is not None:
            return camera in self.frigate_cameras
        return True

    # -- local recordings ------------------------------------------------------

    def local_dir(self, hour, camera=None):
        path = os.path.join(
            self.settings.recordings, hour.strftime('%Y-%m-%d'), hour.strftime('%H')
        )
        return os.path.join(path, camera) if camera else path

    def local_cameras(self, hour):
        try:
            return sorted(
                entry.name for entry in os.scandir(self.local_dir(hour)) if entry.is_dir()
            )
        except FileNotFoundError:
            return []

    def local_segments(self, hour, camera, now):
        """Each finished segment of an hour, by name, with its size and mtime."""
        found = {}
        try:
            entries = list(os.scandir(self.local_dir(hour, camera)))
        except FileNotFoundError:
            return found
        cutoff = (now - MIN_AGE).timestamp()
        for entry in entries:
            if not entry.is_file() or not entry.name.endswith('.mp4'):
                continue
            stat = entry.stat()
            if stat.st_mtime <= cutoff:
                found[entry.name] = (stat.st_size, stat.st_mtime)
        return found

    def segments_path(self, hour, camera):
        return join(
            self.settings.remote,
            'segments',
            hour.strftime('%Y-%m-%d'),
            hour.strftime('%H'),
            camera,
        )

    # -- step 1: segments ------------------------------------------------------

    def copy_segments(self, hour, camera, now):
        """Copies the segments of one camera's hour that the remote lacks.

        Returns how many finished segments the hour has locally.
        """
        local = self.local_segments(hour, camera, now)
        if not local:
            return 0
        destination = self.segments_path(hour, camera)
        remote = self.list_remote(destination)
        missing = sorted(
            name for name, (size, _) in local.items() if remote.get(name) != size
        )
        if missing:
            with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as listing:
                listing.write('\n'.join(missing) + '\n')
            try:
                self.rclone(
                    'copy',
                    self.local_dir(hour, camera),
                    destination,
                    '--files-from-raw',
                    listing.name,
                    '--no-traverse',
                )
            finally:
                os.unlink(listing.name)
            self.state['last_upload'] = now.isoformat()
            self.state['last_upload_file'] = f'{destination}/{missing[-1]}'
            self.log.info(
                f'Copied {len(missing)} segment(s) of {camera} for '
                f'{hour:%Y-%m-%d %H}:00 UTC'
            )
        return len(local)

    # -- step 2: hourly videos -------------------------------------------------

    def stream_clip(self, hour, camera, destination):
        """Streams Frigate's clip of one hour to the remote.

        Returns the bytes sent and the duration read from them. Nothing touches
        the disk: the clip goes from Frigate to rclone through this process.
        """
        start = int(hour.timestamp())
        end = int((hour + HOUR).timestamp())
        url = (
            f'{self.settings.frigate_url}/api/{urllib.parse.quote(camera)}'
            f'/start/{start}/end/{end}/clip.mp4'
        )
        try:
            response = urllib.request.urlopen(url, timeout=600)
        except urllib.error.HTTPError as error:
            with error:
                detail = error.read(500).decode(errors='replace').strip()
            raise BackupError(
                f'Frigate answered {error.code} for {camera} at {hour:%Y-%m-%d %H}:00 UTC: '
                + self.redact(detail)
            )
        except OSError as error:
            raise BackupError(f'Could not reach Frigate at {url}: {error}')
        parser = Mp4Duration()
        sent = 0
        with response:
            first = response.read(1 << 20)
            if not first:
                raise BackupError(f'Frigate sent an empty clip for {camera}')
            with tempfile.TemporaryFile() as errors:
                process = subprocess.Popen(
                    [
                        self.settings.rclone,
                        '--config',
                        self.settings.rclone_config,
                        'rcat',
                        destination,
                    ],
                    stdin=subprocess.PIPE,
                    stdout=subprocess.DEVNULL,
                    stderr=errors,
                )
                try:
                    chunk = first
                    while chunk:
                        parser.feed(chunk)
                        process.stdin.write(chunk)
                        sent += len(chunk)
                        chunk = response.read(1 << 20)
                except (OSError, ValueError) as error:
                    process.kill()
                    process.wait()
                    raise BackupError(f'The clip of {camera} broke off: {error}')
                finally:
                    try:
                        process.stdin.close()
                    except OSError:
                        pass
                code = process.wait()
                if code != 0:
                    errors.seek(0)
                    output = errors.read().decode(errors='replace')
                    raise BackupError(
                        f'rclone rcat failed with code {code}: '
                        + self.redact(self._tail(output))
                    )
        return sent, parser.seconds()

    def consolidate(self, hour, camera, entry, now):
        key = f'{camera} {hour_id(hour)}'
        segments = self.segments_path(hour, camera)
        if entry['status'] == 'pending':
            zone = self.time_zone()
            if zone is None:
                return
            remote = self.list_remote(segments)
            local = {
                name: size for name, (size, _) in self.local_segments(hour, camera, now).items()
            }
            missing = [name for name in local if name not in remote]
            if remote and missing:
                raise BackupError(
                    f'{len(missing)} segment(s) of {key} are not in the remote yet'
                )
            # What is about to be deleted is what the video has to account
            # for, or, when nothing was copied, what Frigate holds.
            reference = remote or local
            if not reference:
                self.log.info(f'No recordings of {camera} for {hour:%Y-%m-%d %H}:00 UTC')
                entry['status'] = 'done'
                return
            folder, name = video_name(hour, zone)
            video = join(self.settings.remote, camera, folder, name)
            self.log.info(f'Making the video of {camera} for {hour:%Y-%m-%d %H}:00 UTC')
            sent, seconds = self.stream_clip(hour, camera, video)
            uploaded = self.list_remote(join(self.settings.remote, camera, folder)).get(name)
            expected_size = sum(reference.values())
            expected_seconds = segment_seconds(reference)
            problems = []
            if uploaded != sent:
                problems.append(f'the remote holds {uploaded} bytes of the {sent} sent')
            if sent < SIZE_RATIO * expected_size:
                problems.append(
                    f'it is {sent} bytes, against {expected_size} in its segments'
                )
            if seconds is None:
                problems.append('its duration could not be read')
            elif seconds < DURATION_RATIO * expected_seconds:
                problems.append(
                    f'it lasts {seconds:.0f} s, against about {expected_seconds} s '
                    'in its segments'
                )
            if problems:
                raise BackupError(
                    f'The video {video} was not accepted: ' + '; '.join(problems)
                    + '. Its segments are kept.'
                )
            entry.update(
                status='uploaded', video=video, size=sent, seconds=round(seconds, 1)
            )
            self.state['last_upload'] = now.isoformat()
            self.state['last_upload_file'] = video
            self.save()
            self.log.info(
                f'Uploaded {video}: {sent / 1e6:.1f} MB, {seconds / 60:.1f} minutes, '
                f'from {len(reference)} segment(s)'
            )
        if entry['status'] == 'uploaded':
            # After a restart this is all that is left to do, and the video
            # is checked again rather than trusted.
            folder, name = entry['video'].rsplit('/', 1)
            if self.list_remote(folder).get(name) != entry['size']:
                entry['status'] = 'pending'
                raise BackupError(f'{entry["video"]} is no longer in the remote as uploaded')
            # Permanently, past the trash, for this step alone: the video
            # holds the same footage, and a trash full of segments would
            # count against the Drive's space for another 30 days.
            if self.list_remote(segments):
                self.rclone('purge', segments, '--drive-use-trash=false')
            hour_folder = segments.rsplit('/', 1)[0]
            for folder in (hour_folder, hour_folder.rsplit('/', 1)[0]):
                # rmdir refuses a folder that still holds anything, such as
                # another camera's segments, which is all that is wanted.
                self.rclone('rmdir', '--retries', '1', folder, ok_codes=(0, 1, 3))
            entry['status'] = 'done'
            self.log.info(f'Deleted the segments of {key}, now in {entry["video"]}')

    # -- step 3: retention -----------------------------------------------------

    def retention(self, now):
        today = now.astimezone(UTC).strftime('%Y-%m-%d')
        if self.state.get('last_retention') == today:
            return
        cutoff = (now - dt.timedelta(days=self.settings.retention_days)).astimezone(UTC)
        self.log.info(
            f'Deleting what is older than {self.settings.retention_days} days '
            f'from {self.settings.remote}'
        )
        # Through the remote's trash, as rclone's default for Google Drive is:
        # a mistake here can still be undone for as long as Drive keeps it.
        result = self.rclone(
            'delete',
            self.settings.remote,
            '--min-age',
            cutoff.strftime('%Y-%m-%dT%H:%M:%S'),
            '-v',
            ok_codes=(0, 3),
        )
        deleted = len(re.findall(r': Deleted$', result.stderr or '', re.M))
        # Then the folders that left empty, the days and cameras that are
        # gone. rmdirs removes only empty ones, and keeps the remote's root.
        self.rclone('rmdirs', self.settings.remote, '--leave-root', ok_codes=(0, 3))
        self.log.info(f'Retention deleted {deleted} file(s) older than {cutoff:%Y-%m-%d %H:%M} UTC')
        self.state['last_retention'] = today

    # -- the cycle -------------------------------------------------------------

    def run_cycle(self, now):
        errors = []

        def failed(what, error):
            message = self.redact(f'{what}: {error}')
            errors.append(message)
            self.log.error(message)

        current = floor_hour(now)
        cursor = self.state.get('cursor')
        first = parse_hour(cursor) if cursor else current - HOUR
        if first > current:
            first = current - HOUR
        hours_state = self.state['hours']

        self.load_frigate_cameras()

        # Step 1: copy what is new, hour by hour from the oldest still open.
        copy_failed = set()
        hour = first
        while hour <= current:
            settled = hour + HOUR + SETTLE <= now
            for camera in self.local_cameras(hour):
                if not self.selected(camera):
                    continue
                key = f'{camera} {hour_id(hour)}'
                entry = hours_state.get(key)
                if entry and entry['status'] != 'pending':
                    continue
                # An hour already over, met for the first time after the
                # application was down, goes straight into its video, rather
                # than up as segments and then again as a video. Its segments
                # go up only if the video fails.
                if self.settings.consolidate and settled and entry is None:
                    if self.local_segments(hour, camera, now):
                        hours_state[key] = {'status': 'pending'}
                    continue
                try:
                    if self.copy_segments(hour, camera, now):
                        hours_state.setdefault(key, {'status': 'pending'})
                except BackupError as error:
                    copy_failed.add(key)
                    failed(f'Copying the segments of {key}', error)
            hour += HOUR
        self.save()
        if not copy_failed:
            self.state['synced_at'] = now.isoformat()

        # Step 2: one video for each hour that is over.
        for key in sorted(hours_state, key=lambda k: (k.split(' ')[1], k)):
            entry = hours_state[key]
            camera, text = key.rsplit(' ', 1)
            hour = parse_hour(text)
            if entry['status'] not in ('pending', 'uploaded'):
                continue
            if hour + HOUR + SETTLE > now or key in copy_failed:
                continue
            if not self.settings.consolidate:
                entry['status'] = 'done'
                continue
            try:
                self.consolidate(hour, camera, entry, now)
            except BackupError as error:
                entry['attempts'] = entry.get('attempts', 0) + 1
                failed(f'Making the video of {key}', error)
                if hour + HOUR + GIVE_UP <= now and entry['status'] == 'pending':
                    if self.list_remote(self.segments_path(hour, camera)):
                        entry['status'] = 'kept'
                        self.log.warning(
                            f'Gave up on the video of {key}; its segments stay in the remote'
                        )
            self.save()
            self.beat()

        # Step 3: once a day, what is past the retention.
        try:
            self.retention(now)
        except BackupError as error:
            failed('Applying the retention', error)

        # The oldest hour anything is still owed for is where the next cycle
        # starts, so a restart picks up exactly there.
        open_hours = [
            parse_hour(k.rsplit(' ', 1)[1])
            for k, e in hours_state.items()
            if e['status'] in ('pending', 'uploaded')
        ]
        cursor = min(open_hours + [current - HOUR])
        self.state['cursor'] = hour_id(cursor)
        for key in [
            k for k, e in hours_state.items()
            if parse_hour(k.rsplit(' ', 1)[1]) < cursor
            and e['status'] not in ('pending', 'uploaded')
        ]:
            del hours_state[key]

        self.report(now, errors)
        self.save()
        return errors

    # -- step 4: status ----------------------------------------------------------

    def report(self, now, errors):
        state = self.state
        if errors:
            state['last_error'] = errors[-1]
            state['last_error_at'] = now.isoformat()
            state['failing_since'] = state.get('failing_since') or now.isoformat()
        else:
            state['failing_since'] = None

        failing_since = state.get('failing_since')
        if failing_since and not state.get('notified'):
            if now - dt.datetime.fromisoformat(failing_since) > NOTIFY_AFTER:
                try:
                    self.home_assistant(
                        'POST',
                        'services/persistent_notification/create',
                        {
                            'notification_id': NOTIFICATION_ID,
                            'title': 'Frigate Backup is failing',
                            'message': (
                                f'Recordings have not reached {self.settings.remote} '
                                f'since {failing_since}. The last error was: '
                                f'{state.get("last_error")}'
                            ),
                        },
                    )
                    state['notified'] = True
                    self.log.warning('Told Home Assistant the backup is failing')
                except (OSError, ValueError) as error:
                    self.log.warning(f'Could not raise the notification: {error}')
        elif not failing_since and state.get('notified'):
            try:
                self.home_assistant(
                    'POST',
                    'services/persistent_notification/dismiss',
                    {'notification_id': NOTIFICATION_ID},
                )
                state['notified'] = False
                self.log.info('The backup has recovered; dismissed the notification')
            except (OSError, ValueError) as error:
                self.log.warning(f'Could not dismiss the notification: {error}')

        synced_at = state.get('synced_at')
        lag = None
        if synced_at:
            lag = max(0, round((now - dt.datetime.fromisoformat(synced_at)).total_seconds() / 60))
        pending = sum(
            1 for e in state['hours'].values() if e['status'] in ('pending', 'uploaded')
        )
        attributes = {
            'device_class': 'timestamp',
            'failing_since': failing_since,
            'friendly_name': 'Frigate Backup',
            'icon': 'mdi:cctv',
            'lag_minutes': lag,
            'last_error': state.get('last_error'),
            'last_error_at': state.get('last_error_at'),
            'last_upload_file': state.get('last_upload_file'),
            'open_hours': pending,
            'remote': self.settings.remote,
        }
        body = {
            'state': state.get('last_upload') or 'unknown',
            'attributes': json.loads(self.redact(json.dumps(attributes))),
        }
        try:
            self.home_assistant('POST', f'states/{ENTITY_ID}', body)
        except (OSError, ValueError) as error:
            self.log.warning(f'Could not update {ENTITY_ID}: {error}')


# --------------------------------------------------------------------------


def main():
    options_path = os.environ.get('FRIGATE_BACKUP_OPTIONS', '/data/options.json')
    with open(options_path, encoding='utf-8') as file:
        options = json.load(file)
    settings = Settings(options)
    backup = Backup(settings)
    log = backup.log
    log.info(
        f'Backing up Frigate at {settings.frigate_url} to {settings.remote} '
        f'every {settings.interval} minute(s), keeping {settings.retention_days} days'
    )
    if not settings.consolidate:
        log.info('consolidate_hourly is off, so segments are kept as they are')

    stopping = []
    signal.signal(signal.SIGTERM, lambda *_: stopping.append(True))
    signal.signal(signal.SIGINT, lambda *_: stopping.append(True))
    while not stopping:
        started = time.monotonic()
        try:
            errors = backup.run_cycle(dt.datetime.now(UTC))
            if not errors:
                log.debug('Cycle finished')
        except Exception:  # noqa: BLE001 - one bad cycle must not end the loop
            log.error('The cycle failed: ' + traceback.format_exc(limit=3))
        backup.beat()
        deadline = started + settings.interval * 60
        while not stopping and time.monotonic() < deadline:
            time.sleep(1)
    log.info('Stopped')


if __name__ == '__main__':
    main()
