"""Tests Frigate Backup's logic against stand-ins, inside the application image.

    python3 -m unittest discover -s .github/scripts/test-frigate-backup

The image brings the rclone the application runs. Everything else is a
stand-in: Frigate is a small HTTP server that serves a camera list and a
fragmented MP4 shaped the way Frigate's clip endpoint writes one, Home
Assistant is another that records what it is sent, and the remote is a local
folder behind rclone's local backend. The image's ffmpeg is real too, and joins
segments it made itself. Nothing here reaches Google Drive, Home
Assistant or Frigate. The clock is passed in, so an hour can be crossed in a
test without waiting for one.
"""

from __future__ import annotations

import datetime as dt
import errno
import http.client
import io
import json
import os
import re
import shutil
import string
import struct
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import unittest.mock
import urllib.parse
import urllib.request
import zoneinfo
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.path.insert(0, os.environ.get('FRIGATE_BACKUP_LIB', '/usr/lib/frigate-backup'))

import frigate_backup as fb  # noqa: E402

UTC = dt.timezone.utc
ZONE = 'America/Sao_Paulo'
ACCESS_TOKEN = 'ya29.a0AfB_TESTACCESSTOKEN_0123456789'
REFRESH_TOKEN = '1//0gTESTREFRESHTOKEN-abcdefghij'
CLIENT_SECRET = 'GOCSPX-TESTCLIENTSECRET42'
SUPERVISOR_TOKEN = 'supervisor-test-token-0123456789'
SECRETS = [ACCESS_TOKEN, REFRESH_TOKEN, CLIENT_SECRET, SUPERVISOR_TOKEN]
SEGMENT_SIZE = 4000


# --------------------------------------------------------------------------
# A fragmented MP4, built box by box


def box(kind, payload):
    return struct.pack('>I4s', 8 + len(payload), kind) + payload


def full(kind, version, flags, payload):
    return box(kind, bytes([version]) + flags.to_bytes(3, 'big') + payload)


def fragmented_mp4(seconds, size=0, timescale=90000, fps=10, durations_in_trun=False):
    """An MP4 as Frigate's clip endpoint writes one: an empty moov, then a
    moof and an mdat per second. The duration is in the fragments alone."""
    ftyp = box(b'ftyp', b'isom' + b'\0\0\2\0' + b'isomiso6mp41')
    mvhd = full(b'mvhd', 0, 0, struct.pack('>IIII', 0, 0, 1000, 0) + b'\0' * 80)
    tkhd = full(b'tkhd', 0, 3, struct.pack('>IIII', 0, 0, 1, 0) + b'\0' * 64)
    mdhd = full(b'mdhd', 0, 0, struct.pack('>IIII', 0, 0, timescale, 0) + b'\0' * 4)
    hdlr = full(b'hdlr', 0, 0, b'\0' * 4 + b'vide' + b'\0' * 12 + b'VideoHandler\0')
    trak = box(b'trak', tkhd + box(b'mdia', mdhd + hdlr))
    trex = full(b'trex', 0, 0, struct.pack('>IIIII', 1, 1, timescale // fps, 0, 0))
    moov = box(b'moov', mvhd + trak + box(b'mvex', trex))
    sample = timescale // fps
    count = max(1, int(seconds))

    def build(padding):
        return b''.join([ftyp, moov] + [fragment(second, padding) for second in range(count)])

    def fragment(second, padding):
        tfhd = full(b'tfhd', 0, 0x020000, struct.pack('>I', 1))
        tfdt = full(b'tfdt', 1, 0, struct.pack('>Q', second * timescale))
        if durations_in_trun:
            flags = 0x000001 | 0x000100 | 0x000200
            samples = b''.join(struct.pack('>II', sample, 10) for _ in range(fps))
        else:
            flags = 0x000001 | 0x000200
            samples = b''.join(struct.pack('>I', 10) for _ in range(fps))
        trun = full(b'trun', 0, flags, struct.pack('>Ii', fps, 0) + samples)
        moof = box(b'moof', full(b'mfhd', 0, 0, struct.pack('>I', second + 1)) + box(b'traf', tfhd + tfdt + trun))
        return moof + box(b'mdat', b'\0' * (10 * fps + padding))

    # Padded out to about the size asked for, as a remux of the hour's
    # segments comes out.
    bare = len(build(0))
    return build(max(0, size - bare) // count + 1 if size else 0)


# --------------------------------------------------------------------------
# Stand-ins


class Server:
    def __init__(self, handler):
        self.httpd = ThreadingHTTPServer(('127.0.0.1', 0), handler)
        self.httpd.owner = self
        self.url = f'http://127.0.0.1:{self.httpd.server_address[1]}'
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def close(self):
        self.httpd.shutdown()
        self.httpd.server_close()


class Quiet(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, code, body, kind='application/json'):
        self.send_response(code)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)


class FrigateHandler(Quiet):
    def do_GET(self):
        frigate = self.server.owner
        if self.path == '/api/config':
            if frigate.mode == 'down':
                return self.reply(503, b'{}')
            cameras = {name: frigate.configs.get(name, {}) for name in frigate.cameras}
            return self.reply(200, json.dumps({'cameras': cameras}).encode())
        if self.path == '/api/stats' and frigate.uptime is not None:
            return self.reply(200, json.dumps({'service': {'uptime': frigate.uptime}}).encode())
        path, _, query = self.path.partition('?')
        parts = path.split('/')
        # /api/<camera>/recordings?after=<start>&before=<end>
        if len(parts) == 4 and parts[-1] == 'recordings':
            if frigate.mode == 'down':
                return self.reply(503, b'{}')
            camera = parts[2]
            after, before = (
                int(urllib.parse.parse_qs(query)[key][0]) for key in ('after', 'before')
            )
            hour = fb.floor_hour(dt.datetime.fromtimestamp(after, UTC))
            frigate.asked.append((camera, fb.hour_id(hour)))
            if frigate.recordings_answer is not None:
                return self.reply(*frigate.recordings_answer)
            body = [
                {'id': f'{begins}.0-abcdef', 'start_time': float(begins), 'end_time': ends}
                for begins, ends, _ in frigate.rows(camera, after, before)
            ]
            return self.reply(200, json.dumps(body).encode())
        # /api/<camera>/start/<start>/end/<end>/clip.mp4
        if len(parts) == 8 and parts[-1] == 'clip.mp4':
            camera, start = parts[2], int(float(parts[4]))
            frigate.requests.append((camera, start))
            frigate.ends.append(int(float(parts[6])))
            hour = fb.hour_id(dt.datetime.fromtimestamp(start, UTC))
            if (camera, hour) in frigate.untracked:
                # Files on disk that Frigate's database does not know.
                body = b'{"success":false,"message":"No recordings found for the specified time range"}'
                return self.reply(400, body)
            if frigate.mode == 'fail':
                # An error that happens to carry a secret, which must not
                # come out the other end.
                body = f'ffmpeg failed, Authorization: Bearer {ACCESS_TOKEN}'.encode()
                return self.reply(500, body, 'text/plain')
            if frigate.joins:
                return self.reply(200, frigate.join(camera, start, frigate.ends[-1]), 'video/mp4')
            seconds, size = frigate.clip_for(camera, start)
            if frigate.mode == 'short':
                seconds = max(1, seconds // 10)
            data = fragmented_mp4(seconds, size) if seconds else b''
            if camera in frigate.cut:
                # Frigate streams the clip in chunks, and dies part way
                # through one: the client sees an IncompleteRead.
                self.send_response(200)
                self.send_header('Content-Type', 'video/mp4')
                self.send_header('Transfer-Encoding', 'chunked')
                self.end_headers()
                self.wfile.write(f'{len(data):x}\r\n'.encode() + data[: len(data) // 2])
                self.wfile.flush()
                self.close_connection = True
                return None
            return self.reply(200, data, 'video/mp4')
        self.reply(404, b'{}')


class FakeFrigate(Server):
    def __init__(self, recordings, cameras):
        self.recordings = recordings
        self.cameras = cameras
        self.mode = 'ok'
        # Each camera's config as /api/config serves it; none records by
        # default, as in Frigate.
        self.configs = {}
        self.cut = set()
        # For how many seconds it has been running, or None when it does not
        # answer that.
        self.uptime = 86400
        self.requests = []
        # When each of those clips was to end.
        self.ends = []
        # Whether a clip is made of the segments on disk, as Frigate makes it,
        # rather than made up to look like one.
        self.joins = False
        # The hours, as (camera, hour_id), whose files Frigate's database no
        # longer knows, and those its recordings were asked for.
        self.untracked = set()
        self.asked = []
        # When each segment on disk that the database has not starts, and each
        # one in the database that is not on disk.
        self.unlisted = set()
        self.ghosts = set()
        # The code and the body it answers for its recordings, when not its own.
        self.recordings_answer = None
        super().__init__(FrigateHandler)

    def sizes(self, camera, hour):
        folder = os.path.join(self.recordings, f'{hour:%Y-%m-%d}', f'{hour:%H}', camera)
        names = sorted(os.listdir(folder)) if os.path.isdir(folder) else []
        return [(n, os.path.getsize(os.path.join(folder, n))) for n in names]

    def rows(self, camera, start, end):
        """The database's recordings between two times, as (start, end, path):
        one for each file, unless `untracked`, `unlisted` or `ghosts` says
        otherwise."""
        found = []
        for hour in (start // 3600 - 1, start // 3600, start // 3600 + 1):
            when = dt.datetime.fromtimestamp(hour * 3600, UTC)
            if (camera, fb.hour_id(when)) in self.untracked:
                continue
            folder = os.path.join(self.recordings, f'{when:%Y-%m-%d}', f'{when:%H}', camera)
            begun = {
                hour * 3600 + int(name[:2]) * 60 + int(name[3:5])
                for name, _ in self.sizes(camera, when) if fb.SEGMENT_NAME.fullmatch(name)
            }
            begun |= {s for s in self.ghosts if s // 3600 == hour}
            for begins in sorted(begun - self.unlisted):
                path = os.path.join(folder, time.strftime('%M.%S.mp4', time.gmtime(begins)))
                piece = fb.Piece.of(path)
                ends = begins + (piece.seconds if piece else 10)
                if begins <= end and ends >= start:
                    found.append((begins, ends, path))
        return found

    def join(self, camera, start, end):
        """The clip Frigate 0.18's recording_clip makes: the same choice of
        segments, inpoint, outpoint and command."""
        listing = ''
        for begins, ends, path in self.rows(camera, start, end):
            listing += f"file '{path}'\n"
            if begins < start:
                listing += f'inpoint {int(start - begins)}\n'
            if ends > end:
                listing += f'outpoint {int(end - begins)}\n'
        return subprocess.run(
            [
                'ffmpeg', '-hide_banner', '-v', 'quiet', '-protocol_whitelist', 'pipe,file',
                '-f', 'concat', '-safe', '0', '-i', 'pipe:0', '-c', 'copy',
                '-movflags', 'frag_keyframe+empty_moov', '-f', 'mp4', 'pipe:1',
            ],
            input=listing.replace("file '", "file 'file:").encode(), capture_output=True,
        ).stdout

    def clip_for(self, camera, start, whole=False):
        """As long, and about as big, as the segments the hour has on disk, up
        to the first empty one unless `whole`, where Frigate's ffmpeg stops."""
        hour = dt.datetime.fromtimestamp(start, UTC)
        held = self.sizes(camera, hour)
        if not whole:
            # The last segment of the hour before is in the clip too, as when
            # it runs into this one.
            before = self.sizes(camera, hour - dt.timedelta(hours=1))
            if before and not before[-1][1]:
                return 0, 0
            empty = [n for n, (_, size) in enumerate(held) if not size]
            held = held[: empty[0]] if empty else held
        return fb.segment_seconds([n for n, _ in held]), sum(size for _, size in held)


class SupervisorHandler(Quiet):
    def do_GET(self):
        self.server.owner.calls.append(('GET', self.path, None))
        if self.path == '/core/api/config':
            owner = self.server.owner
            if owner.answer is not None:
                return self.reply(200, owner.answer)
            if owner.language is None:
                return self.reply(503, b'{}')
            config = {'language': owner.language}
            if owner.time_zone:
                config['time_zone'] = owner.time_zone
            return self.reply(200, json.dumps(config).encode())
        self.reply(404, b'{}')

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = json.loads(self.rfile.read(length) or b'null')
        self.server.owner.calls.append(('POST', self.path, body))
        self.server.owner.headers.append(self.headers.get('Authorization'))
        self.reply(self.server.owner.refuse or 200, b'[]')


class FakeSupervisor(Server):
    def __init__(self):
        self.calls = []
        self.headers = []
        # Home Assistant's language, or None for a config it does not serve;
        # its time zone, or None for one it has not set; and, when not None,
        # the whole answer it gives instead.
        self.language = 'en'
        self.time_zone = ZONE
        self.answer = None
        # The code every POST is answered with, when it is not taken.
        self.refuse = None
        super().__init__(SupervisorHandler)

    def posts(self, path):
        return [body for method, p, body in self.calls if method == 'POST' and p == path]


# --------------------------------------------------------------------------


def at(text):
    return dt.datetime.fromisoformat(text).replace(tzinfo=UTC)


class BackupTest(unittest.TestCase):
    cameras = ['front_door']

    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='frigate-backup-test-')
        self.recordings = os.path.join(self.root, 'recordings')
        self.data = os.path.join(self.root, 'data')
        self.remote_root = os.path.join(self.root, 'remote')
        for path in (self.recordings, self.data, self.remote_root):
            os.makedirs(path)
        self.config = os.path.join(self.root, 'rclone.conf')
        with open(self.config, 'w', encoding='utf-8') as file:
            token = json.dumps(
                {'access_token': ACCESS_TOKEN, 'refresh_token': REFRESH_TOKEN, 'token_type': 'Bearer'}
            )
            # The local backend ignores the Drive keys, which are only here to
            # be kept out of every message.
            file.write(
                f'[test]\ntype = local\nclient_secret = {CLIENT_SECRET}\ntoken = {token}\n'
            )
        self.frigate = FakeFrigate(self.recordings, self.cameras)
        self.supervisor = FakeSupervisor()
        self.output = io.StringIO()
        self.options = {
            'cameras': [],
            'consolidate_hourly': True,
            'frigate_url': self.frigate.url,
            'interval_minutes': 2,
            'log_level': 'debug',
            'remote': f'test:{self.remote_root}/Frigate',
            'retention_days': 30,
        }
        self.environ = {
            'FRIGATE_BACKUP_DATA': self.data,
            'FRIGATE_BACKUP_RCLONE_CONFIG': self.config,
            'FRIGATE_BACKUP_RECORDINGS': self.recordings,
            'FRIGATE_BACKUP_SUPERVISOR': self.supervisor.url,
            'SUPERVISOR_TOKEN': SUPERVISOR_TOKEN,
        }

    def tearDown(self):
        self.frigate.close()
        self.supervisor.close()
        shutil.rmtree(self.root, ignore_errors=True)
        if os.environ.get('FRIGATE_BACKUP_SHOW_LOGS'):
            sys.stderr.write(f'\n--- {self.id()}\n{self.output.getvalue()}')

    # -- helpers -------------------------------------------------------------

    def backup(self, **options):
        """A fresh instance, as after a restart: only /data carries over."""
        settings = fb.Settings({**self.options, **options}, self.environ)
        redact = fb.Redactor.from_rclone_config(self.config, [SUPERVISOR_TOKEN])
        return fb.Backup(settings, log=fb.Logger(redact, 'debug', self.output), redact=redact)

    def segment(self, when, camera='front_door', written=None, size=SEGMENT_SIZE):
        """Writes the segment Frigate starts at `when`, finished `written`."""
        folder = os.path.join(self.recordings, f'{when:%Y-%m-%d}', f'{when:%H}', camera)
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, f'{when:%M.%S}.mp4')
        with open(path, 'wb') as file:
            file.write(os.urandom(size))
        stamp = (written or when + dt.timedelta(seconds=10)).timestamp()
        os.utime(path, (stamp, stamp))
        return path

    def minutes(self, start, count, camera='front_door', step=10):
        for i in range(count):
            self.segment(start + dt.timedelta(seconds=step * i), camera)

    def remote(self, *parts):
        return os.path.join(self.remote_root, 'Frigate', *parts)

    def place(self, *parts, when=None, body=b'video'):
        """Puts a file in the remote, as if uploaded at `when`."""
        path = self.remote(*parts)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'wb') as file:
            file.write(body)
        if when is not None:
            os.utime(path, (when.timestamp(), when.timestamp()))
        return path

    def remote_segments(self, hour, camera='front_door'):
        folder = self.remote('segments', f'{hour:%Y-%m-%d}', f'{hour:%H}', camera)
        return sorted(os.listdir(folder)) if os.path.isdir(folder) else []

    def video(self, hour, camera='front_door'):
        folder, name = fb.video_name(hour, zoneinfo.ZoneInfo(ZONE))
        return self.remote(camera, folder, name)

    def state(self):
        with open(os.path.join(self.data, 'state.json'), encoding='utf-8') as file:
            return json.load(file)

    def sensor(self):
        return self.supervisor.posts(f'/core/api/states/{fb.ENTITY_ID}')[-1]


class Segments(BackupTest):
    def test_copies_the_open_hours_only_and_skips_young_segments(self):
        now = at('2026-12-06T13:05:00')
        older = at('2026-12-06T11:00:00')
        self.minutes(older, 3)
        self.minutes(at('2026-12-06T12:50:00'), 3)
        self.minutes(at('2026-12-06T13:00:00'), 6)
        # Still being written: 10 seconds old.
        self.segment(at('2026-12-06T13:04:40'), written=now - dt.timedelta(seconds=10))

        self.assertEqual(self.backup().run_cycle(now), [])

        self.assertEqual(len(self.remote_segments(at('2026-12-06T12:00:00'))), 3)
        self.assertEqual(
            self.remote_segments(at('2026-12-06T13:00:00')),
            ['00.00.mp4', '00.10.mp4', '00.20.mp4', '00.30.mp4', '00.40.mp4', '00.50.mp4'],
        )
        # Older than the previous hour, on a first start: not looked at.
        self.assertEqual(self.remote_segments(older), [])

        # Two minutes later the young one is old enough, and only it goes up.
        later = now + dt.timedelta(minutes=2)
        self.assertEqual(self.backup().run_cycle(later), [])
        self.assertIn('04.40.mp4', self.remote_segments(at('2026-12-06T13:00:00')))
        self.assertIn('Copied 1 segment(s) of front_door for 2026-12-06 13:00', self.output.getvalue())

    def test_only_the_chosen_cameras(self):
        self.frigate.cameras = ['front_door', 'garage']
        hour = at('2026-12-06T13:00:00')
        self.minutes(hour, 2, 'front_door')
        self.minutes(hour, 2, 'garage')
        self.minutes(hour, 2, 'not_a_frigate_camera')
        self.backup(cameras=['garage']).run_cycle(at('2026-12-06T13:05:00'))
        self.assertEqual(self.remote_segments(hour, 'front_door'), [])
        self.assertEqual(len(self.remote_segments(hour, 'garage')), 2)

        # Empty means every camera Frigate has, and only those.
        self.backup().run_cycle(at('2026-12-06T13:07:00'))
        self.assertEqual(len(self.remote_segments(hour, 'front_door')), 2)
        self.assertEqual(self.remote_segments(hour, 'not_a_frigate_camera'), [])


class SegmentNames(BackupTest):
    cameras = ['front_door', 'segments']

    def test_only_segment_names_go_up_and_a_camera_called_segments_is_skipped(self):
        hour = at('2026-12-06T13:00:00')
        self.minutes(hour, 2)
        folder = os.path.dirname(self.segment(hour))
        for name in ('preview.mp4', '00.20.mp4.tmp', '0.30.mp4'):
            with open(os.path.join(folder, name), 'wb') as file:
                file.write(b'not a segment')
            stamp = (hour + dt.timedelta(minutes=1)).timestamp()
            os.utime(os.path.join(folder, name), (stamp, stamp))
        self.minutes(hour, 2, 'segments')

        backup = self.backup()
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:05:00')), [])
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:07:00')), [])
        # Retention deletes only MM.SS.mp4, so only those go up.
        self.assertEqual(self.remote_segments(hour), ['00.00.mp4', '00.10.mp4'])
        # It would land among every camera's segments, where nothing tells it
        # apart from them.
        self.assertFalse(os.path.exists(self.remote('segments', '2026-12-06', '13', 'segments')))
        self.assertEqual(self.output.getvalue().count('A camera called segments is not backed up'), 1)


class HourBoundary(BackupTest):
    def test_an_hour_becomes_one_video_ten_minutes_after_it_ends(self):
        thirteen, fourteen = at('2026-12-06T13:00:00'), at('2026-12-06T14:00:00')
        self.minutes(at('2026-12-06T13:58:00'), 12)  # 13:58:00 to 13:59:50
        self.minutes(fourteen, 6)

        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:01:30')), [])
        self.assertEqual(len(self.remote_segments(thirteen)), 12)
        self.assertEqual(len(self.remote_segments(fourteen)), 6)
        self.assertEqual(self.frigate.requests, [])

        # Not a second early.
        self.backup().run_cycle(at('2026-12-06T14:09:59'))
        self.assertEqual(self.frigate.requests, [])
        self.assertFalse(os.path.exists(self.video(thirteen)))

        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertEqual(self.frigate.requests, [('front_door', int(thirteen.timestamp()))])
        # 13:00 UTC is 10:00 in São Paulo.
        self.assertTrue(self.video(thirteen).endswith('/front_door/2026-12-06/10h.mp4'))
        self.assertGreater(os.path.getsize(self.video(thirteen)), 0.9 * 12 * SEGMENT_SIZE)
        # The finished hour's segments are gone, folders and all; the open
        # hour's are untouched.
        self.assertFalse(os.path.exists(self.remote('segments', '2026-12-06', '13')))
        self.assertEqual(len(self.remote_segments(fourteen)), 6)
        self.assertEqual(self.state()['hours']['front_door 2026-12-06T13']['status'], 'done')

        # And it is not made again.
        self.backup().run_cycle(at('2026-12-06T14:30:00'))
        self.assertEqual(len(self.frigate.requests), 1)
        self.assertEqual(self.remote_segments(at('2026-12-06T13:00:00')), [])

    def test_off_keeps_the_segments(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 4)
        self.backup(consolidate_hourly=False).run_cycle(at('2026-12-06T13:30:00'))
        self.backup(consolidate_hourly=False).run_cycle(at('2026-12-06T14:20:00'))
        self.assertEqual(self.frigate.requests, [])
        self.assertEqual(len(self.remote_segments(thirteen)), 4)


class Restart(BackupTest):
    def test_a_restart_mid_hour_neither_redoes_nor_skips(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 6)
        self.backup().run_cycle(at('2026-12-06T13:20:00'))
        self.output.seek(0)
        self.output.truncate(0)

        # Restarted at 13:40, with two segments written meanwhile.
        self.minutes(at('2026-12-06T13:30:00'), 2)
        self.backup().run_cycle(at('2026-12-06T13:40:00'))
        self.assertIn('Copied 2 segment(s)', self.output.getvalue())
        self.assertEqual(len(self.remote_segments(thirteen)), 8)

        # Then down from 13:40 until 16:15, while Frigate kept recording.
        self.minutes(at('2026-12-06T13:50:00'), 3)
        self.minutes(at('2026-12-06T14:00:00'), 5)
        self.minutes(at('2026-12-06T15:00:00'), 4)
        self.minutes(at('2026-12-06T16:00:00'), 3)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T16:15:00')), [])

        for hour in ('13', '14', '15'):
            self.assertTrue(os.path.exists(self.video(at(f'2026-12-06T{hour}:00:00'))), hour)
        self.assertEqual(
            sorted(start for _, start in self.frigate.requests),
            [int(at(f'2026-12-06T{h}:00:00').timestamp()) for h in ('13', '14', '15')],
        )
        # 13:50 to 13:50:20 went up as segments before its video was made,
        # so the video accounts for all eleven.
        self.assertIn('from 11 segment(s)', self.output.getvalue())
        # The hours that ended while it was down went straight into videos.
        self.assertEqual(self.remote_segments(at('2026-12-06T14:00:00')), [])
        self.assertEqual(len(self.remote_segments(at('2026-12-06T16:00:00'))), 3)

        # One more restart does nothing twice.
        self.backup().run_cycle(at('2026-12-06T16:17:00'))
        self.assertEqual(len(self.frigate.requests), 3)

    def test_a_restart_between_upload_and_deletion_finishes_the_deletion(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 6)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))

        crashing = self.backup()
        real = crashing.rclone

        def rclone(*args, **kwargs):
            if args[0] == 'purge':
                raise fb.BackupError('the application was stopped here')
            return real(*args, **kwargs)

        crashing.rclone = rclone
        crashing.run_cycle(at('2026-12-06T14:10:00'))
        self.assertEqual(self.state()['hours']['front_door 2026-12-06T13']['status'], 'uploaded')
        self.assertEqual(len(self.remote_segments(thirteen)), 6)

        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:12:00')), [])
        self.assertEqual(len(self.frigate.requests), 1)
        self.assertEqual(self.remote_segments(thirteen), [])
        self.assertTrue(os.path.exists(self.video(thirteen)))


class FailedClip(BackupTest):
    def test_a_failed_clip_keeps_its_segments_and_is_tried_again(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 6)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))

        self.frigate.mode = 'fail'
        errors = self.backup().run_cycle(at('2026-12-06T14:10:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('Frigate answered 500', errors[0])
        self.assertEqual(len(self.remote_segments(thirteen)), 6)
        self.assertFalse(os.path.exists(self.video(thirteen)))
        self.assertIn('Frigate answered 500', self.sensor()['attributes']['last_error'])

        self.frigate.mode = 'ok'
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:12:00')), [])
        self.assertTrue(os.path.exists(self.video(thirteen)))
        self.assertEqual(self.remote_segments(thirteen), [])

    def test_an_hour_frigate_no_longer_tracks_goes_up_as_segments(self):
        # Met for the first time after the application was down, so it goes
        # straight into its video, which Frigate cannot make: it has the
        # files, but its database lost them.
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 3)
        self.frigate.untracked.add(('front_door', '2026-12-06T13'))
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertEqual(len(self.remote_segments(thirteen)), 3)
        self.assertFalse(os.path.exists(self.video(thirteen)))
        self.assertIn('Frigate no longer tracks front_door 2026-12-06T13', self.output.getvalue())
        self.assertEqual(self.state()['hours'].get('front_door 2026-12-06T13'), {'status': 'untracked'})
        # Nothing failed, so nothing is raised, and it is not tried again.
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:12:00')), [])
        self.assertEqual(len(self.frigate.requests), 1)
        self.assertEqual(self.supervisor.posts('/core/api/services/persistent_notification/create'), [])
        self.assertIsNone(self.sensor()['attributes']['last_error'])
        self.assertEqual(len(self.remote_segments(thirteen)), 3)

    def test_an_hour_frigate_deleted_while_its_video_failed_stays_a_failure(self):
        # Its video fails for a real reason, and Frigate's own retention then
        # deletes the hour, files and recordings together. Frigate holding no
        # recordings of it says nothing about why the video failed.
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 3)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.frigate.mode = 'fail'
        self.backup().run_cycle(at('2026-12-06T14:10:00'))
        shutil.rmtree(os.path.join(self.recordings, '2026-12-06', '13'))
        self.backup().run_cycle(at('2026-12-06T14:20:00'))
        self.assertEqual(self.state()['hours']['front_door 2026-12-06T13']['status'], 'pending')
        self.assertNotIn('Frigate no longer tracks', self.output.getvalue())
        self.backup().run_cycle(at('2026-12-07T14:20:00'))
        self.assertIn('Gave up on the video of front_door 2026-12-06T13', self.output.getvalue())
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertIn(fb.VIDEO_NOTIFICATION_ID, [c['notification_id'] for c in created])

    def test_an_untracked_hour_stays_a_failure_while_frigate_cannot_say(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 3)
        self.frigate.untracked.add(('front_door', '2026-12-06T13'))
        self.frigate.mode = 'down'
        errors = self.backup().run_cycle(at('2026-12-06T14:10:00'))
        self.assertTrue(any('Frigate answered 400' in e for e in errors), errors)
        entry = self.state()['hours']['front_door 2026-12-06T13']
        self.assertEqual(entry['status'], 'pending')
        self.assertEqual(entry['attempts'], 1)

    def test_an_untracked_hour_stays_a_failure_when_frigate_times_out(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 3)
        self.frigate.untracked.add(('front_door', '2026-12-06T13'))
        real = urllib.request.urlopen

        def urlopen(url, *args, **kwargs):
            if '/recordings?' in str(url):
                raise TimeoutError('timed out')
            return real(url, *args, **kwargs)

        with unittest.mock.patch('urllib.request.urlopen', urlopen):
            errors = self.backup().run_cycle(at('2026-12-06T14:10:00'))
        self.assertTrue(any('Frigate answered 400' in e for e in errors), errors)
        entry = self.state()['hours']['front_door 2026-12-06T13']
        self.assertEqual(entry['status'], 'pending')
        self.assertEqual(entry['attempts'], 1)

    def test_an_hour_inside_the_settle_is_not_asked_about(self):
        # Frigate inserts a segment's row as it moves the file out of its
        # cache, so an hour that just ended can look untracked for a moment.
        # Neither it nor the hour being recorded is asked about yet.
        self.minutes(at('2026-12-06T13:00:00'), 3)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.minutes(at('2026-12-06T14:00:00'), 3)
        self.frigate.untracked |= {('front_door', '2026-12-06T13'), ('front_door', '2026-12-06T14')}
        self.backup().run_cycle(at('2026-12-06T14:05:00'))
        self.assertEqual(self.frigate.requests, [])
        self.assertEqual(self.frigate.asked, [])
        for hour in ('13', '14'):
            self.assertEqual(self.state()['hours'][f'front_door 2026-12-06T{hour}']['status'], 'pending')

    def test_a_clip_shorter_than_its_segments_is_refused(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 30)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.frigate.mode = 'short'
        errors = self.backup().run_cycle(at('2026-12-06T14:10:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('was not accepted', errors[0])
        self.assertIn('Its segments are kept', errors[0])
        self.assertEqual(len(self.remote_segments(thirteen)), 30)

    def test_an_hour_that_never_gets_its_video_keeps_its_segments_for_good(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 3)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.frigate.mode = 'fail'
        self.backup().run_cycle(at('2026-12-07T14:10:00'))
        self.assertIn('Gave up on the video of front_door 2026-12-06T13', self.output.getvalue())
        self.assertEqual(len(self.remote_segments(thirteen)), 3)
        # Waiting will not fix it, so Home Assistant is told, apart from the
        # footage, which is safe.
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertEqual([c['notification_id'] for c in created], [fb.VIDEO_NOTIFICATION_ID])
        self.assertIn('front_door at 2026-12-06 10:00 (gave up', created[0]['message'])
        self.assertIn('10-second segments are safe in', created[0]['message'])
        # And it is left alone from then on, and the notification is not
        # raised again.
        self.frigate.mode = 'ok'
        self.backup().run_cycle(at('2026-12-07T14:12:00'))
        self.assertEqual(len(self.frigate.requests), 1)
        self.assertEqual(len(self.remote_segments(thirteen)), 3)
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertEqual([c['notification_id'] for c in created], [fb.VIDEO_NOTIFICATION_ID])

        # The next hour's video works, and the hour given up on is still
        # named, since its segments are still all there is of it.
        self.minutes(at('2026-12-07T14:00:00'), 3)
        self.backup().run_cycle(at('2026-12-07T14:30:00'))
        self.assertEqual(self.backup().run_cycle(at('2026-12-07T15:10:00')), [])
        self.assertTrue(os.path.exists(self.video(at('2026-12-07T14:00:00'))))
        self.assertEqual(self.supervisor.posts('/core/api/services/persistent_notification/dismiss'), [])
        self.assertIn('front_door 2026-12-06T13', self.state()['video_trouble'])
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertEqual(len(created), 1)

        # Once its segments are past the retention, the notification goes.
        self.backup().run_cycle(at('2027-01-05T14:10:00'))
        dismissed = self.supervisor.posts('/core/api/services/persistent_notification/dismiss')
        self.assertEqual(dismissed, [{'notification_id': fb.VIDEO_NOTIFICATION_ID}])


class Status(BackupTest):
    def test_the_sensor_and_the_notification(self):
        start = at('2026-12-06T13:00:00')
        self.minutes(start, 3)
        self.backup().run_cycle(at('2026-12-06T13:02:00'))
        sensor = self.sensor()
        self.assertEqual(sensor['state'], '2026-12-06T13:02:00+00:00')
        self.assertEqual(sensor['attributes']['lag_minutes'], 0)
        self.assertEqual(sensor['attributes']['device_class'], 'timestamp')
        self.assertIsNone(sensor['attributes']['failing_since'])
        self.assertIn(f'Bearer {SUPERVISOR_TOKEN}', self.supervisor.headers)

        # The remote goes away: every copy fails from 13:11.
        self.options['remote'] = 'missing:Frigate'
        for minute in (11, 21, 42):
            self.segment(at(f'2026-12-06T13:{minute - 1:02}:00'))
            self.backup().run_cycle(at(f'2026-12-06T13:{minute}:00'))
            if minute < 42:
                self.assertEqual(
                    self.supervisor.posts('/core/api/services/persistent_notification/create'), []
                )
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertEqual(len(created), 1)
        self.assertEqual(created[0]['notification_id'], fb.NOTIFICATION_ID)
        sensor = self.sensor()
        self.assertEqual(sensor['attributes']['lag_minutes'], 40)
        self.assertEqual(sensor['attributes']['failing_since'], '2026-12-06T13:11:00+00:00')

        # Still failing: raised again every cycle, under the same id, so it
        # comes back after Home Assistant restarts and forgets it.
        self.backup().run_cycle(at('2026-12-06T13:50:00'))
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertEqual(len(created), 2)
        self.assertEqual({c['notification_id'] for c in created}, {fb.NOTIFICATION_ID})
        self.assertEqual(self.output.getvalue().count('Told Home Assistant the backup is failing'), 1)

        # Back: the notification is dismissed and the lag drops.
        self.options['remote'] = f'test:{self.remote_root}/Frigate'
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:52:00')), [])
        dismissed = self.supervisor.posts('/core/api/services/persistent_notification/dismiss')
        self.assertEqual(dismissed, [{'notification_id': fb.NOTIFICATION_ID}])
        sensor = self.sensor()
        self.assertEqual(sensor['attributes']['lag_minutes'], 0)
        self.assertIsNone(sensor['attributes']['failing_since'])
        self.assertIn('missing', sensor['attributes']['last_error'])


class Language(BackupTest):
    """The notifications are written in Home Assistant's language, with its
    time zone's dates and times."""

    def created(self):
        return self.supervisor.posts('/core/api/services/persistent_notification/create')

    def config_calls(self):
        return [c for c in self.supervisor.calls if c[:2] == ('GET', '/core/api/config')]

    def failing(self, backup, minutes=(11, 21, 42)):
        """Has every copy fail from 13:11, so the backup is failing at 13:42."""
        self.minutes(at('2026-12-06T13:00:00'), 3)
        backup.run_cycle(at('2026-12-06T13:02:00'))
        backup.settings.remote = 'missing:Frigate'
        for minute in minutes:
            self.segment(at(f'2026-12-06T13:{minute - 1:02}:00'))
            backup.run_cycle(at(f'2026-12-06T13:{minute}:00'))

    # -- the table ---------------------------------------------------------

    @staticmethod
    def forms(text):
        """Each sentence a text can be, by its form, or by None for one with
        no count."""
        return text if isinstance(text, dict) else {None: text}

    @staticmethod
    def fields(text):
        return {name for _, name, _, _ in string.Formatter().parse(text) if name}

    def test_every_language_says_everything_english_does(self):
        english = fb.NOTIFICATIONS['en']
        for language, texts in fb.NOTIFICATIONS.items():
            self.assertEqual(set(texts), set(english), language)
            for key, text in texts.items():
                self.assertEqual(
                    set(self.forms(text)), set(self.forms(english[key])), f'{language} {key}'
                )
                for form, sentence in self.forms(text).items():
                    self.assertEqual(
                        self.fields(sentence),
                        self.fields(self.forms(english[key])[form]),
                        f'{language} {key} {form}',
                    )

    def test_a_text_with_a_count_has_both_forms(self):
        for language, texts in fb.NOTIFICATIONS.items():
            for key, text in texts.items():
                if not isinstance(text, dict):
                    continue
                counts = fb.PLURAL_BY.get(key, ('count',))
                if len(counts) == 1:
                    expected = {'one', 'other'}
                else:
                    expected = {('one', 'one'), ('one', 'other'), ('other', 'one'), ('other', 'other')}
                self.assertEqual(set(text), expected, f'{language} {key}')

    def test_one_is_singular_and_any_other_count_plural(self):
        self.assertEqual([fb.plural(n) for n in (0, 1, 2, 331)], ['other', 'one', 'other', 'other'])

    # -- which language ----------------------------------------------------

    def test_any_other_language_gets_english(self):
        for language in ('de', 'pt', 'en-GB', 'pt_BR', ''):
            with self.subTest(language=language):
                self.supervisor.language = language
                backup = self.backup()
                backup.run_cycle(at('2026-12-06T13:02:00'))
                self.assertEqual(backup.text('failing_title'), 'Frigate Backup is failing')

    def test_the_case_of_the_language_does_not_matter(self):
        self.supervisor.language = 'pt-br'
        backup = self.backup()
        backup.run_cycle(at('2026-12-06T13:02:00'))
        self.assertEqual(backup.text('failing_title'), 'O Frigate Backup está falhando')

    def test_without_an_answer_the_last_language_is_kept(self):
        self.supervisor.language = 'pt-BR'
        backup = self.backup()
        backup.run_cycle(at('2026-12-06T13:02:00'))
        self.supervisor.language = None
        backup.run_cycle(at('2026-12-06T13:04:00'))
        self.assertEqual(backup.text('failing_title'), 'O Frigate Backup está falhando')
        # And English when Home Assistant has never answered.
        self.assertEqual(self.backup().text('failing_title'), 'Frigate Backup is failing')

    def test_a_timeout_keeps_the_last_language(self):
        self.supervisor.language = 'pt-BR'
        backup = self.backup()
        backup.run_cycle(at('2026-12-06T13:02:00'))
        real = backup._request

        def request(method, url, body=None, timeout=30):
            if url.endswith('/core/api/config'):
                raise TimeoutError('timed out')
            return real(method, url, body, timeout)

        with unittest.mock.patch.object(backup, '_request', request):
            backup.run_cycle(at('2026-12-06T13:04:00'))
            self.assertEqual(backup.text('failing_title'), 'O Frigate Backup está falhando')

    def test_an_answer_that_names_no_language_gets_english(self):
        for answer in (
            {'time_zone': ZONE},
            {'language': None, 'time_zone': ZONE},
            [],
            None,
        ):
            with self.subTest(answer=answer):
                self.supervisor.language = 'pt-BR'
                self.supervisor.answer = None
                backup = self.backup()
                backup.run_cycle(at('2026-12-06T13:02:00'))
                self.assertEqual(backup.language(), 'pt-BR')
                # Not the last language, as when Home Assistant does not
                # answer: an answer without one is English.
                self.supervisor.answer = json.dumps(answer).encode()
                backup.run_cycle(at('2026-12-06T13:04:00'))
                self.assertEqual(backup.text('failing_title'), 'Frigate Backup is failing')
        self.assertIn('Writing the notifications in en, for Home Assistant, which named none',
                      self.output.getvalue())

    def test_one_request_for_the_time_zone_and_the_language(self):
        self.supervisor.language = 'pt-BR'
        self.minutes(at('2026-12-06T13:00:00'), 3)
        backup = self.backup()
        backup.run_cycle(at('2026-12-06T13:02:00'))
        self.assertEqual(len(self.config_calls()), 1)
        self.assertEqual(backup.time_zone().key, ZONE)
        self.assertEqual(backup.language(), 'pt-BR')
        # A healthy cycle asks for neither again.
        backup.run_cycle(at('2026-12-06T13:04:00'))
        self.assertEqual(len(self.config_calls()), 1)

    def test_a_change_of_language_needs_no_restart(self):
        backup = self.backup()
        self.failing(backup)
        self.assertEqual(self.created()[-1]['title'], 'Frigate Backup is failing')
        self.supervisor.language = 'pt-BR'
        self.segment(at('2026-12-06T13:49:00'))
        backup.run_cycle(at('2026-12-06T13:50:00'))
        created = self.created()
        self.assertEqual(created[-1]['title'], 'O Frigate Backup está falhando')
        # The same notification, replaced in place.
        self.assertEqual({c['notification_id'] for c in created}, {fb.NOTIFICATION_ID})

    # -- what stays in English ---------------------------------------------

    def test_the_failing_notification_in_brazilian_portuguese(self):
        self.supervisor.language = 'pt-BR'
        self.failing(self.backup())
        created = self.created()
        self.assertEqual([c['notification_id'] for c in created], [fb.NOTIFICATION_ID])
        self.assertEqual(created[0]['title'], 'O Frigate Backup está falhando')
        # 13:11 UTC is 10:11 in São Paulo.
        self.assertTrue(
            created[0]['message'].startswith(
                'Nenhuma gravação chegou a missing:Frigate desde 06/12/2026 às 10:11. '
                'Último erro: '
            ),
            created[0]['message'],
        )
        # The error itself is the log's, in English.
        self.assertIn('Copying the segments of front_door', created[0]['message'])
        log = self.output.getvalue()
        self.assertIn('Writing the notifications in pt-BR', log)
        # The log stays in English.
        self.assertIn('Told Home Assistant the backup is failing', log)
        for portuguese in ('Frigate Backup está', 'gravação', 'Último erro'):
            self.assertNotIn(portuguese, log)

    def test_an_unexpected_error_is_named_in_english(self):
        self.supervisor.language = 'pt-BR'
        backup = self.backup()
        backup.state['video_trouble'] = {'front_door 2026-12-06T13': "TypeError: 'NoneType'"}
        backup.report(at('2026-12-07T14:10:00'), [])
        message = self.created()[-1]['message']
        self.assertIn("front_door em 06/12/2026 às 10h (TypeError: 'NoneType')", message)

    def test_the_video_notification_in_brazilian_portuguese(self):
        self.supervisor.language = 'pt-BR'
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 3)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.frigate.mode = 'fail'
        self.backup().run_cycle(at('2026-12-07T14:10:00'))
        created = self.created()
        self.assertEqual([c['notification_id'] for c in created], [fb.VIDEO_NOTIFICATION_ID])
        self.assertEqual(
            created[0]['title'], 'O Frigate Backup não está gerando os vídeos de cada hora'
        )
        self.assertEqual(
            created[0]['message'],
            'Não foi possível gerar o vídeo de front_door em 06/12/2026 às 10h '
            '(tentativas encerradas um dia depois do fim da hora). Os segmentos de 10 segundos '
            f'estão guardados em test:{self.remote_root}/Frigate/segments até a retenção '
            'apagá-los. O motivo está no log do aplicativo.',
        )


class Rendering(BackupTest):
    """Every notification, in each language, with one hour and with more, in
    a known time zone and without one."""

    REMOTE = 'gdrive:Frigate'

    def render(self, language, count, zone=ZONE):
        """The three notifications, as (title, message), with `count` hours in
        each of their lists."""
        self.supervisor.language = language
        self.supervisor.time_zone = zone
        backup = self.backup(remote=self.REMOTE)
        backup.run_cycle(at('2026-12-06T13:02:00'))
        hours = [f'camera_{n} 2026-12-06T{9 + n:02}' for n in range(count)]
        backup.state['video_trouble'] = {
            key: (fb.GAVE_UP, fb.BACKFILL_FAILED)[n % 2] for n, key in enumerate(hours)
        }
        backup.state['failing_since'] = '2026-12-06T13:11:00+00:00'
        failing = ['Copying the segments of camera_0 2026-12-06T13: rclone failed']
        backup.report(at('2026-12-06T13:42:00'), failing, failing)
        progress = {
            'before': '2026-12-06T15',
            'done': count,
            'failed': hours,
            'notified': False,
            'queue': [],
            'skipped': {reason: count for reason in fb.BACKFILL_SKIPS},
            'status': 'finished',
            'thinned': hours,
            'uncopied': hours,
            'untracked': hours,
        }
        backup._announce_backfill(progress)
        created = {
            c['notification_id']: (c['title'], c['message'])
            for c in self.supervisor.posts('/core/api/services/persistent_notification/create')
        }
        return [
            created[i] for i in (fb.NOTIFICATION_ID, fb.VIDEO_NOTIFICATION_ID, fb.BACKFILL_NOTIFICATION_ID)
        ]

    def test_english_with_one_hour(self):
        self.assertEqual(self.render('en', 1), [
            (
                'Frigate Backup is failing',
                'Recordings have not reached gdrive:Frigate since 2026-12-06 10:11. The last '
                'error was: Copying the segments of camera_0 2026-12-06T13: rclone failed',
            ),
            (
                'Frigate Backup is not making hourly videos',
                'No hourly video could be made for camera_0 at 2026-12-06 06:00 (gave up a '
                'day after the hour ended). Its 10-second segments are safe in '
                'gdrive:Frigate/segments, and stay there until the retention deletes them. '
                'The application log says why.',
            ),
            (
                'Frigate Backup finished the backfill',
                'Frigate Backup has finished backing up the recordings Frigate held from '
                'before 2026-12-06 12:00. 1 hour went up to gdrive:Frigate, and 4 were '
                'skipped: 1 already in the remote, 1 deleted by Frigate before it could be '
                'uploaded, 1 past the retention, 1 of a camera no longer backed up. No video '
                'could be made of 1 hour, whose 10-second segments went up to '
                'gdrive:Frigate/segments instead: camera_0 at 2026-12-06 06:00. 1 hour could '
                'not be uploaded at all, as its segments failed to copy 3 times: camera_0 at '
                '2026-12-06 06:00. Frigate deleted part of 1 hour while it was going up, so '
                'the 10-second segments it still held of it went up to '
                'gdrive:Frigate/segments: camera_0 at 2026-12-06 06:00. Frigate no longer '
                'tracks 1 hour whose files were still on its disk, so no video can be made '
                'of it, and its 10-second segments went up to gdrive:Frigate/segments: '
                'camera_0 at 2026-12-06 06:00.',
            ),
        ])

    def test_english_with_more_hours(self):
        hours = 'camera_0 at 2026-12-06 06:00; camera_1 at 2026-12-06 07:00; camera_2 at 2026-12-06 08:00'
        self.assertEqual(self.render('en', 3)[1:], [
            (
                'Frigate Backup is not making hourly videos',
                'No hourly video could be made for camera_0 at 2026-12-06 06:00 (gave up a '
                'day after the hour ended); camera_1 at 2026-12-06 07:00 (the backfill could '
                'not make its video); camera_2 at 2026-12-06 08:00 (gave up a day after the '
                'hour ended). Their 10-second segments are safe in gdrive:Frigate/segments, '
                'and stay there until the retention deletes them. The application log says '
                'why.',
            ),
            (
                'Frigate Backup finished the backfill',
                'Frigate Backup has finished backing up the recordings Frigate held from '
                'before 2026-12-06 12:00. 3 hours went up to gdrive:Frigate, and 12 were '
                'skipped: 3 already in the remote, 3 deleted by Frigate before they could be '
                'uploaded, 3 past the retention, 3 of cameras no longer backed up. No video '
                'could be made of 3 hours, whose 10-second segments went up to '
                f'gdrive:Frigate/segments instead: {hours}. 3 hours could not be uploaded at '
                f'all, as their segments failed to copy 3 times: {hours}. Frigate deleted '
                'part of 3 hours while they were going up, so the 10-second segments it '
                f'still held of them went up to gdrive:Frigate/segments: {hours}. Frigate no '
                'longer tracks 3 hours whose files were still on its disk, so no video can be '
                'made of them, and their 10-second segments went up to '
                f'gdrive:Frigate/segments: {hours}.',
            ),
        ])

    def test_brazilian_portuguese_with_one_hour(self):
        self.assertEqual(self.render('pt-BR', 1), [
            (
                'O Frigate Backup está falhando',
                'Nenhuma gravação chegou a gdrive:Frigate desde 06/12/2026 às 10:11. Último '
                'erro: Copying the segments of camera_0 2026-12-06T13: rclone failed',
            ),
            (
                'O Frigate Backup não está gerando os vídeos de cada hora',
                'Não foi possível gerar o vídeo de camera_0 em 06/12/2026 às 06h (tentativas '
                'encerradas um dia depois do fim da hora). Os segmentos de 10 segundos estão '
                'guardados em gdrive:Frigate/segments até a retenção apagá-los. O motivo está '
                'no log do aplicativo.',
            ),
            (
                'O Frigate Backup terminou de copiar as gravações anteriores',
                'O Frigate Backup terminou de copiar as gravações que o Frigate tinha de antes '
                'de 06/12/2026 às 12h. 1 hora foi enviada para gdrive:Frigate, e 4 foram '
                'puladas: 1 já estava no destino, 1 apagada pelo Frigate antes de ser '
                'enviada, 1 já tinha passado da retenção, 1 de uma câmera que não é mais '
                'copiada. Não foi possível gerar o vídeo de 1 hora. No lugar dele, os '
                'segmentos de 10 segundos foram enviados para gdrive:Frigate/segments: '
                'camera_0 em 06/12/2026 às 06h. Não foi possível enviar 1 hora, porque a '
                'cópia dos segmentos falhou 3 vezes: camera_0 em 06/12/2026 às 06h. O Frigate '
                'apagou parte de 1 hora enquanto ela era enviada, então os segmentos de 10 '
                'segundos que restavam foram enviados para gdrive:Frigate/segments: camera_0 '
                'em 06/12/2026 às 06h. O Frigate não registra mais 1 hora cujos arquivos ainda '
                'estavam no disco. Como não dá para gerar o vídeo dela, os segmentos de 10 '
                'segundos foram enviados para gdrive:Frigate/segments: camera_0 em 06/12/2026 '
                'às 06h.',
            ),
        ])

    def test_brazilian_portuguese_with_more_hours(self):
        hours = (
            'camera_0 em 06/12/2026 às 06h; camera_1 em 06/12/2026 às 07h; '
            'camera_2 em 06/12/2026 às 08h'
        )
        self.assertEqual(self.render('pt-BR', 3)[1:], [
            (
                'O Frigate Backup não está gerando os vídeos de cada hora',
                'Não foi possível gerar os vídeos de camera_0 em 06/12/2026 às 06h (tentativas '
                'encerradas um dia depois do fim da hora); camera_1 em 06/12/2026 às 07h (a '
                'cópia das gravações anteriores não conseguiu gerar o vídeo); camera_2 em '
                '06/12/2026 às 08h (tentativas encerradas um dia depois do fim da hora). Os '
                'segmentos de 10 segundos estão guardados em gdrive:Frigate/segments até a '
                'retenção apagá-los. O motivo está no log do aplicativo.',
            ),
            (
                'O Frigate Backup terminou de copiar as gravações anteriores',
                'O Frigate Backup terminou de copiar as gravações que o Frigate tinha de antes '
                'de 06/12/2026 às 12h. 3 horas foram enviadas para gdrive:Frigate, e 12 foram '
                'puladas: 3 já estavam no destino, 3 apagadas pelo Frigate antes de serem '
                'enviadas, 3 já tinham passado da retenção, 3 de câmeras que não são mais '
                'copiadas. Não foi possível gerar os vídeos de 3 horas. No lugar deles, os '
                'segmentos de 10 segundos foram enviados para gdrive:Frigate/segments: '
                f'{hours}. Não foi possível enviar 3 horas, porque a cópia dos segmentos '
                f'falhou 3 vezes: {hours}. O Frigate apagou parte de 3 horas enquanto elas '
                'eram enviadas, então os segmentos de 10 segundos que restavam foram enviados '
                f'para gdrive:Frigate/segments: {hours}. O Frigate não registra mais 3 horas '
                'cujos arquivos ainda estavam no disco. Como não dá para gerar o vídeo delas, '
                'os segmentos de 10 segundos foram enviados para gdrive:Frigate/segments: '
                f'{hours}.',
            ),
        ])

    def test_without_a_time_zone_the_times_are_in_utc_and_say_so(self):
        failing, videos, finished = self.render('pt-BR', 1, zone=None)
        self.assertIn('desde 06/12/2026 às 13:11 UTC.', failing[1])
        self.assertIn('camera_0 em 06/12/2026 às 09h UTC (', videos[1])
        self.assertIn('antes de 06/12/2026 às 15h UTC.', finished[1])
        failing, videos, finished = self.render('en', 1, zone=None)
        self.assertIn('since 2026-12-06 13:11 UTC.', failing[1])
        self.assertIn('camera_0 at 2026-12-06 09:00 UTC (', videos[1])
        self.assertIn('before 2026-12-06 15:00 UTC.', finished[1])

    def test_a_zone_off_the_hour_names_the_minutes(self):
        _, videos, finished = self.render('pt-BR', 1, zone='Asia/Kolkata')
        # 09:00 UTC is 14:30 in India.
        self.assertIn('camera_0 em 06/12/2026 às 14:30 (', videos[1])
        self.assertIn('antes de 06/12/2026 às 20:30.', finished[1])
        _, videos, _ = self.render('en', 1, zone='Asia/Kolkata')
        self.assertIn('camera_0 at 2026-12-06 14:30 (', videos[1])


class OncePerHour(BackupTest):
    """The notification about hourly videos is raised once for each hour."""

    KEY = 'front_door 2026-12-06T{}'

    def created(self):
        return [
            body for body in self.supervisor.posts('/core/api/services/persistent_notification/create')
            if body['notification_id'] == fb.VIDEO_NOTIFICATION_ID
        ]

    def dismissed(self):
        return self.supervisor.posts('/core/api/services/persistent_notification/dismiss')

    def report(self, minute, **trouble):
        """One cycle's report, from a fresh start, with `trouble` as the hours
        to name: h13=why for 13:00."""
        backup = self.backup()
        backup.state['video_trouble'] = {
            self.KEY.format(hour[1:]): why for hour, why in trouble.items()
        }
        now = at('2026-12-07T15:00:00') + dt.timedelta(minutes=minute)
        backup.report(now, [])
        backup.save()

    def test_a_new_hour_raises_it_and_one_gone_does_not(self):
        self.report(0, h12=fb.GAVE_UP)
        self.report(2, h12=fb.GAVE_UP)
        self.assertEqual(len(self.created()), 1)
        # Another hour raises it, naming both.
        self.report(4, h12=fb.GAVE_UP, h13=fb.GAVE_UP)
        self.report(6, h12=fb.GAVE_UP, h13=fb.GAVE_UP)
        self.assertEqual(len(self.created()), 2)
        self.assertIn('09:00 (gave up', self.created()[1]['message'])
        self.assertIn('10:00 (gave up', self.created()[1]['message'])
        # One going does not, and the last one going dismisses it, once.
        self.report(8, h13=fb.GAVE_UP)
        self.assertEqual(len(self.created()), 2)
        self.assertEqual(self.dismissed(), [])
        self.report(10)
        self.report(12)
        self.assertEqual(len(self.created()), 2)
        self.assertEqual(self.dismissed(), [{'notification_id': fb.VIDEO_NOTIFICATION_ID}])

    def test_a_failure_nobody_expected_given_up_on_is_told_once(self):
        self.report(0, h13='TypeError: odd')
        self.report(2, h13=fb.GAVE_UP)
        self.assertEqual(len(self.created()), 1)

    def test_an_hour_that_comes_and_goes_is_told_again_only_when_given_up_on(self):
        # Each video of its camera that works withdraws it, and its next try
        # fails again.
        self.report(0, h13='TypeError: odd')
        for minute in range(2, 10, 4):
            self.report(minute)
            self.report(minute + 2, h13='TypeError: odd')
        self.assertEqual(len(self.created()), 1)
        self.assertEqual(len(self.dismissed()), 1)
        self.report(10, h13=fb.GAVE_UP)
        self.report(12, h13=fb.GAVE_UP)
        self.assertEqual(len(self.created()), 2)
        self.assertIn('(gave up', self.created()[1]['message'])

    def test_a_call_home_assistant_refuses_is_made_again(self):
        self.supervisor.refuse = 502
        self.report(0, h13=fb.GAVE_UP)
        self.report(2, h13=fb.GAVE_UP)
        self.assertEqual(len(self.created()), 2)
        self.supervisor.refuse = None
        self.report(4, h13=fb.GAVE_UP)
        self.report(6, h13=fb.GAVE_UP)
        self.assertEqual(len(self.created()), 3)
        self.assertEqual(self.output.getvalue().count('Told Home Assistant the hourly videos'), 1)

    def left_by_0_4_1(self, told):
        state = {
            'hours': {},
            'video_trouble': {self.KEY.format('13'): fb.GAVE_UP},
            'videos_notified': told,
        }
        with open(os.path.join(self.data, 'state.json'), 'w', encoding='utf-8') as file:
            json.dump(state, file)

    def test_after_the_update_an_hour_already_told_is_not_told_again(self):
        self.left_by_0_4_1(True)
        self.report(0, h13=fb.GAVE_UP)
        self.report(2, h13=fb.GAVE_UP)
        self.assertEqual(self.created(), [])
        self.report(4, h13=fb.GAVE_UP, h14=fb.GAVE_UP)
        self.assertEqual(len(self.created()), 1)
        self.report(6)
        self.assertEqual(len(self.dismissed()), 1)

    def test_after_the_update_an_hour_never_told_is(self):
        self.left_by_0_4_1(False)
        self.report(0, h13=fb.GAVE_UP)
        self.assertEqual(len(self.created()), 1)

    def test_hours_past_the_retention_are_forgotten(self):
        self.report(0, h13=fb.GAVE_UP)
        self.report(2)
        self.assertEqual(self.state()['videos_told'], {self.KEY.format('13'): 'withdrawn'})
        self.report(60 * 24 * 31)
        self.assertEqual(self.state()['videos_told'], {})


class Retention(BackupTest):
    def test_once_a_day_what_is_older_goes_and_empty_folders_with_it(self):
        now = at('2026-12-06T13:00:00')

        def place(*parts, days):
            path = self.remote(*parts)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'wb') as file:
                file.write(b'video')
            stamp = (now - dt.timedelta(days=days)).timestamp()
            os.utime(path, (stamp, stamp))
            return path

        old = place('front_door', '2026-10-27', '09h.mp4', days=40)
        older = place('front_door', '2026-10-25', '22h.mp4', days=42)
        recent = place('front_door', '2026-11-30', '09h.mp4', days=6)
        edge = place('front_door', '2026-11-07', '09h.mp4', days=29)

        self.assertEqual(self.backup().run_cycle(now), [])
        self.assertFalse(os.path.exists(old))
        self.assertFalse(os.path.exists(older))
        self.assertFalse(os.path.exists(os.path.dirname(old)))
        self.assertTrue(os.path.exists(recent))
        self.assertTrue(os.path.exists(edge))
        self.assertIn('Retention deleted 2 file(s)', self.output.getvalue())

        # Later the same day it does not run again.
        place('front_door', '2026-10-28', '09h.mp4', days=39)
        self.backup().run_cycle(now + dt.timedelta(hours=5))
        self.assertTrue(os.path.exists(self.remote('front_door', '2026-10-28', '09h.mp4')))
        # The next day it does.
        self.backup().run_cycle(now + dt.timedelta(days=1))
        self.assertFalse(os.path.exists(self.remote('front_door', '2026-10-28', '09h.mp4')))

    def test_it_honours_retention_days(self):
        now = at('2026-12-06T13:00:00')
        path = self.place('front_door', '2026-11-26', '09h.mp4')
        newest = self.place('front_door', '2026-12-06', '09h.mp4')
        self.backup(retention_days=7).run_cycle(now)
        self.assertFalse(os.path.exists(path))
        self.assertTrue(os.path.exists(newest))

    def test_files_outside_the_layout_are_left_alone(self):
        now = at('2026-12-06T13:00:00')
        old = now - dt.timedelta(days=400)
        self.place('front_door', '2026-12-05', '09h.mp4', when=old)
        doomed = [
            self.place('front_door', '2026-09-01', '09h.mp4', when=old),
            self.place('front_door', '2026-09-01', '10h.mp4.partial', when=old),
            self.place('segments', '2026-09-01', '12', 'front_door', '00.00.mp4', when=old),
            self.place('segments', '2026-09-02', '03', 'garage', '00.10.mp4', when=old),
        ]
        kept = [
            self.place('notes.txt', when=old),
            self.place('Photos', 'old.mp4', when=old),
            self.place('Photos', '2026-09-01', 'holiday.jpg', when=old),
            self.place('front_door', '2026-09-01', 'notes.txt', when=old),
            self.place('front_door', 'clip.mp4', when=old),
            self.place('segments', '2026-09-01', 'readme.txt', when=old),
            self.place('segments', '2026-09-01', '13', 'front_door', 'thumb.jpg', when=old),
            self.place('front_door', '2026-09-01', 'nine.mp4', when=old),
        ]
        os.makedirs(self.remote('Empty'))

        self.assertEqual(self.backup().run_cycle(now), [])
        for path in doomed:
            self.assertFalse(os.path.exists(path), path)
        for path in kept:
            self.assertTrue(os.path.exists(path), path)
        self.assertTrue(os.path.isdir(self.remote('Empty')))
        # The folders it emptied go, inside its own trees only.
        self.assertFalse(os.path.exists(self.remote('segments', '2026-09-01', '12')))
        self.assertFalse(os.path.exists(self.remote('segments', '2026-09-02')))
        self.assertTrue(os.path.isdir(self.remote('segments', '2026-09-01', '13')))
        self.assertIn('Retention deleted 4 file(s)', self.output.getvalue())

    def test_a_clock_jumping_forward_deletes_nothing_more(self):
        # Uploaded long ago by their mtimes, which no longer count.
        old = at('2025-01-01T00:00:00')
        recent = self.place('front_door', '2026-12-01', '09h.mp4', when=old)
        earlier = self.place('front_door', '2026-11-20', '09h.mp4', when=old)
        segments = self.place('segments', '2026-11-20', '12', 'front_door', '00.00.mp4', when=old)

        # A year ahead: counted from the newest hour in the remote, nothing
        # is past 30 days.
        self.assertEqual(self.backup().run_cycle(at('2027-12-06T13:00:00')), [])
        for path in (recent, earlier, segments):
            self.assertTrue(os.path.exists(path), path)
        self.assertIn('Retention deleted 0 file(s)', self.output.getvalue())

        # A lower retention_days still counts from there.
        self.backup(retention_days=7).run_cycle(at('2027-12-07T13:00:00'))
        self.assertTrue(os.path.exists(recent))
        self.assertFalse(os.path.exists(earlier))
        self.assertFalse(os.path.exists(segments))

    def test_the_cutoff_is_right_outside_utc(self):
        # Home Assistant is in São Paulo, UTC-3. The newest video, 10h on 6
        # December, is 13:00 UTC, so a day's retention keeps the hours that
        # end after 13:00 UTC on 5 December: 10h there and later.
        now = at('2026-12-06T15:00:00')
        self.place('front_door', '2026-12-06', '10h.mp4', when=now)
        nine = self.place('front_door', '2026-12-05', '09h.mp4', when=now)
        ten = self.place('front_door', '2026-12-05', '10h.mp4', when=now)
        eleven = self.place('front_door', '2026-12-05', '11h.mp4', when=now)
        # The segments' folders are in UTC.
        twelve_utc = self.place('segments', '2026-12-05', '12', 'garage', '00.00.mp4', when=now)
        thirteen_utc = self.place('segments', '2026-12-05', '13', 'garage', '00.00.mp4', when=now)

        self.backup(retention_days=1).run_cycle(now)
        self.assertFalse(os.path.exists(nine))
        self.assertFalse(os.path.exists(twelve_utc))
        for path in (ten, eleven, thirteen_utc):
            self.assertTrue(os.path.exists(path), path)

    def test_layout_hours(self):
        sao_paulo = zoneinfo.ZoneInfo(ZONE)
        new_york = zoneinfo.ZoneInfo('America/New_York')
        self.assertEqual(
            fb.layout_hour('front_door/2026-12-06/10h.mp4', sao_paulo),
            ('front_door', at('2026-12-06T13:00:00')),
        )
        self.assertEqual(
            fb.layout_hour('front_door/2026-11-01/01h-2.mp4', new_york),
            ('front_door', at('2026-11-01T06:00:00')),
        )
        self.assertEqual(
            fb.layout_hour('front_door/2026-12-06/10h-2026-12-06T14Z.mp4', sao_paulo),
            ('front_door', at('2026-12-06T14:00:00')),
        )
        self.assertEqual(
            fb.layout_hour('segments/2026-12-06/14/garage/05.10.mp4', sao_paulo),
            ('garage', at('2026-12-06T14:00:00')),
        )
        for path in (
            'notes.txt',
            'front_door/2026-12-06/notes.txt',
            'front_door/2026-13-06/10h.mp4',
            'front_door/2026-12-06/25h.mp4',
            'segments/2026-12-06/10h.mp4',
            'segments/2026-12-06/14/garage/thumb.jpg',
            'a/front_door/2026-12-06/10h.mp4',
        ):
            self.assertIsNone(fb.layout_hour(path, sao_paulo), path)


class Secrets(BackupTest):
    def assert_no_secret(self, text, where):
        for secret in SECRETS:
            self.assertNotIn(secret, text, f'a secret reached {where}')

    def test_an_rclone_error_carrying_the_token_never_prints_it(self):
        # An rclone that fails by echoing back everything it was configured
        # with, the worst a failing tool could do.
        fake = os.path.join(self.root, 'rclone')
        with open(fake, 'w', encoding='utf-8') as file:
            file.write(
                '#!/bin/sh\n'
                f'echo "Failed to copy: couldn\'t fetch token: oauth2: \\"refresh_token\\": \\"{REFRESH_TOKEN}\\"" >&2\n'
                f'echo "Authorization: Bearer {ACCESS_TOKEN} client_secret={CLIENT_SECRET}" >&2\n'
                'cat "$2" >&2\n'
                'exit 1\n'
            )
        os.chmod(fake, 0o755)
        self.environ['FRIGATE_BACKUP_RCLONE'] = fake
        self.minutes(at('2026-12-06T13:00:00'), 3)
        errors = self.backup().run_cycle(at('2026-12-06T13:05:00'))
        self.assertTrue(errors)
        self.assertIn('[redacted]', errors[0])
        self.assert_no_secret('\n'.join(errors), 'the errors')
        self.assert_no_secret(self.output.getvalue(), 'the log')
        with open(os.path.join(self.data, 'state.json'), encoding='utf-8') as file:
            self.assert_no_secret(file.read(), 'state.json')
        self.assert_no_secret(json.dumps(self.supervisor.calls), 'Home Assistant')

    def test_a_frigate_error_carrying_the_token_never_prints_it(self):
        self.minutes(at('2026-12-06T13:00:00'), 3)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.frigate.mode = 'fail'
        for minute in (10, 20, 45):
            self.backup().run_cycle(at(f'2026-12-06T14:{minute}:00'))
        self.assertIn('Frigate answered 500', self.output.getvalue())
        self.assert_no_secret(self.output.getvalue(), 'the log')
        self.assert_no_secret(json.dumps(self.supervisor.calls), 'Home Assistant')

    def test_the_redactor(self):
        redact = fb.Redactor.from_rclone_config(self.config)
        for text in (
            f'token = {{"access_token":"{ACCESS_TOKEN}","refresh_token":"{REFRESH_TOKEN}"}}',
            f'Authorization: Bearer {ACCESS_TOKEN}',
            'a fresh token ya29.NEVERSEENBEFORE_xyz and 1//0gNEVERSEENBEFORE123',
            f'"client_secret": "{CLIENT_SECRET}"',
        ):
            cleaned = redact(text)
            self.assertIn('[redacted]', cleaned)
            for secret in SECRETS + ['ya29.NEVERSEENBEFORE_xyz', '1//0gNEVERSEENBEFORE123']:
                self.assertNotIn(secret, cleaned)
        self.assertEqual(redact('Copied 3 segment(s)'), 'Copied 3 segment(s)')


class RootRemote(BackupTest):
    def test_a_remote_root_is_refused(self):
        for remote in ('gdrive:', 'gdrive:/', 'gdrive://', 'gdrive: ', 'gdrive', ':Frigate'):
            with self.assertRaises(ValueError, msg=remote):
                fb.Settings({**self.options, 'remote': remote}, self.environ)
        for remote in ('gdrive:Frigate', 'gdrive:/backup/Frigate', 's3:bucket/frigate'):
            self.assertEqual(fb.Settings({**self.options, 'remote': remote}, self.environ).remote, remote)

    def test_it_will_not_start_on_one(self):
        options = os.path.join(self.root, 'options.json')
        with open(options, 'w', encoding='utf-8') as file:
            json.dump({**self.options, 'remote': 'gdrive:/'}, file)
        result = subprocess.run(
            [sys.executable, fb.__file__],
            env={**os.environ, **self.environ, 'FRIGATE_BACKUP_OPTIONS': options},
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn('FATAL: The remote gdrive:/ is the root of gdrive remote', result.stdout)


class Interrupted(BackupTest):
    cameras = ['front_door', 'garage']

    def test_a_stream_cut_mid_transfer_fails_that_hour_and_the_cycle_goes_on(self):
        thirteen = at('2026-12-06T13:00:00')
        for camera in self.cameras:
            for i in range(30):
                self.segment(thirteen + dt.timedelta(seconds=10 * i), camera, size=100_000)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))

        self.frigate.cut = {'front_door'}
        errors = self.backup().run_cycle(at('2026-12-06T14:10:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('front_door 2026-12-06T13', errors[0])
        self.assertIn('IncompleteRead', errors[0])
        # Nothing of the cut clip is left, under either name, and the hour
        # keeps its segments.
        folder = os.path.dirname(self.video(thirteen, 'front_door'))
        self.assertEqual(os.listdir(folder) if os.path.isdir(folder) else [], [])
        self.assertEqual(len(self.remote_segments(thirteen, 'front_door')), 30)
        self.assertEqual(self.state()['hours']['front_door 2026-12-06T13']['status'], 'pending')
        # The other camera's hour was done in the same cycle, and the cycle
        # reported.
        self.assertTrue(os.path.exists(self.video(thirteen, 'garage')))
        self.assertEqual(self.remote_segments(thirteen, 'garage'), [])
        self.assertIn('IncompleteRead', self.sensor()['attributes']['last_error'])

        self.frigate.cut = set()
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:12:00')), [])
        self.assertTrue(os.path.exists(self.video(thirteen, 'front_door')))
        self.assertEqual(self.remote_segments(thirteen, 'front_door'), [])

    def test_an_unexpected_error_fails_that_hour_only(self):
        thirteen = at('2026-12-06T13:00:00')
        for camera in self.cameras:
            self.minutes(thirteen, 6, camera)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        backup = self.backup()
        real = backup.stream_clip

        def stream_clip(hour, camera, destination):
            if camera == 'front_door':
                raise KeyError('something nobody expected')
            return real(hour, camera, destination)

        backup.stream_clip = stream_clip
        errors = backup.run_cycle(at('2026-12-06T14:10:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('KeyError', errors[0])
        self.assertTrue(os.path.exists(self.video(thirteen, 'garage')))
        self.assertIn('KeyError', self.sensor()['attributes']['last_error'])
        # A failure nobody expected is logged with where it came from.
        self.assertIn('Traceback (most recent call last)', self.output.getvalue())
        self.assertIn('in stream_clip', self.output.getvalue())

    def test_an_unexpected_error_raises_the_video_notification_until_videos_work(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 6, 'front_door')
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        backup = self.backup()

        def stream_clip(hour, camera, destination):
            raise TypeError('a clip nobody expected')

        backup.stream_clip = stream_clip
        backup.run_cycle(at('2026-12-06T14:10:00'))
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertEqual([c['notification_id'] for c in created], [fb.VIDEO_NOTIFICATION_ID])
        self.assertEqual(created[0]['title'], 'Frigate Backup is not making hourly videos')
        self.assertIn('front_door at 2026-12-06 10:00 (TypeError', created[0]['message'])
        self.assertIn('segments are safe in', created[0]['message'])
        self.assertIsNone(self.sensor()['attributes']['failing_since'])

        # Not raised again while it applies, after a restart either.
        self.backup().run_cycle(at('2026-12-06T14:11:00'))
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertEqual(len(created), 1)
        self.assertEqual(self.supervisor.posts('/core/api/services/persistent_notification/dismiss'), [])

        # The retry makes the video, and the notification is dismissed.
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:12:00')), [])
        self.assertTrue(os.path.exists(self.video(thirteen, 'front_door')))
        dismissed = self.supervisor.posts('/core/api/services/persistent_notification/dismiss')
        self.assertEqual(dismissed, [{'notification_id': fb.VIDEO_NOTIFICATION_ID}])
        self.assertEqual(self.state()['video_trouble'], {})

    def test_turning_consolidation_off_dismisses_the_video_notification(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 6, 'front_door')
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        backup = self.backup()

        def stream_clip(hour, camera, destination):
            raise RuntimeError('parser bug')

        backup.stream_clip = stream_clip
        backup.run_cycle(at('2026-12-06T14:10:00'))
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertEqual([c['notification_id'] for c in created], [fb.VIDEO_NOTIFICATION_ID])

        # Told videos are failing, the user turns them off, as the
        # documentation says to keep segments only.
        for minute in range(12, 22, 2):
            self.assertEqual(
                self.backup(consolidate_hourly=False).run_cycle(at(f'2026-12-06T14:{minute}:00')),
                [],
            )
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertEqual(len(created), 1)
        dismissed = self.supervisor.posts('/core/api/services/persistent_notification/dismiss')
        self.assertEqual(dismissed, [{'notification_id': fb.VIDEO_NOTIFICATION_ID}])
        self.assertEqual(self.state()['video_trouble'], {})
        self.assertIn('consolidate_hourly is off; dismissed the notification', self.output.getvalue())
        self.assertNotIn('Hourly videos work again', self.output.getvalue())

    def test_one_cameras_video_leaves_another_cameras_notification(self):
        # The reviewer's probe: garage gave up on an hour yesterday, and its
        # videos now fail in a way nobody expected, while front_door's work.
        self.frigate.cameras = ['front_door', 'garage']
        thirteen = at('2026-12-06T13:00:00')
        for camera in self.frigate.cameras:
            self.minutes(thirteen, 6, camera)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        refused = {'front_door'}

        def backup():
            instance = self.backup()
            real = instance.stream_clip

            def stream_clip(hour, camera, destination):
                if camera == 'garage':
                    raise TypeError('a clip nobody expected')
                if camera in refused:
                    raise fb.BackupError('Frigate is busy')
                return real(hour, camera, destination)

            instance.stream_clip = stream_clip
            instance.state.setdefault('video_trouble', {}).setdefault(
                'garage 2026-12-05T10', fb.GAVE_UP
            )
            return instance

        first = backup()
        first.state['videos_notified'] = True
        self.assertEqual(len(first.run_cycle(at('2026-12-06T14:10:00'))), 2)
        trouble = {
            'garage 2026-12-05T10': fb.GAVE_UP,
            'garage 2026-12-06T13': 'TypeError: a clip nobody expected',
        }
        self.assertEqual(self.state()['video_trouble'], trouble)

        # front_door's video is made, and garage's trouble stays named.
        refused.clear()
        self.assertEqual(len(backup().run_cycle(at('2026-12-06T14:12:00'))), 1)
        self.assertTrue(os.path.exists(self.video(thirteen, 'front_door')))
        self.assertFalse(os.path.exists(self.video(thirteen, 'garage')))
        self.assertEqual(self.state()['video_trouble'], trouble)
        self.assertEqual(
            self.supervisor.posts('/core/api/services/persistent_notification/dismiss'), []
        )
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertIn('garage at 2026-12-05 07:00 (gave up', created[-1]['message'])
        self.assertIn('garage at 2026-12-06 10:00 (TypeError', created[-1]['message'])

        # garage's own video clears its own failure, while the hour it gave up
        # on is named until its segments are past the retention.
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:30:00')), [])
        self.assertTrue(os.path.exists(self.video(thirteen, 'garage')))
        self.assertEqual(self.state()['video_trouble'], {'garage 2026-12-05T10': fb.GAVE_UP})
        self.assertIn('Hourly videos of garage are being made again', self.output.getvalue())
        self.assertEqual(
            self.supervisor.posts('/core/api/services/persistent_notification/dismiss'), []
        )

    def test_the_video_notification_forgets_hours_and_cameras_that_are_gone(self):
        now = at('2026-12-06T14:10:00')
        backup = self.backup()
        backup.state['video_trouble'] = {
            # Given up on, its segments past the retention: deleted with them.
            'front_door 2026-10-20T13': fb.GAVE_UP,
            # Given up on, its segments still in the remote: named.
            'front_door 2026-12-04T13': fb.GAVE_UP,
            # Failed unexpectedly, and no longer being tried.
            'front_door 2026-12-06T12': 'TypeError: gone',
            # A camera Frigate no longer has.
            'old_camera 2026-12-05T13': fb.GAVE_UP,
        }
        backup.state['videos_notified'] = True
        self.assertEqual(backup.run_cycle(now), [])
        self.assertEqual(
            self.state()['video_trouble'], {'front_door 2026-12-04T13': fb.GAVE_UP}
        )
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertEqual(len(created), 1)
        self.assertIn('front_door at 2026-12-04 10:00 (gave up', created[0]['message'])
        self.assertNotIn('old_camera', created[0]['message'])
        self.assertNotIn('2026-10-20', created[0]['message'])

        # Once the last of them is past the retention, the notification goes.
        backup.run_cycle(at('2027-01-04T14:10:00'))
        self.assertEqual(self.state()['video_trouble'], {})
        dismissed = self.supervisor.posts('/core/api/services/persistent_notification/dismiss')
        self.assertEqual(dismissed, [{'notification_id': fb.VIDEO_NOTIFICATION_ID}])

    def test_rclone_dying_before_the_clip_is_sent_says_why(self):
        thirteen = at('2026-12-06T13:00:00')
        for i in range(30):
            self.segment(thirteen + dt.timedelta(seconds=10 * i), 'front_door', size=100_000)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        # An rclone whose upload is refused at once, before it reads a byte.
        fake = os.path.join(self.root, 'rclone')
        with open(fake, 'w', encoding='utf-8') as file:
            file.write(
                '#!/bin/sh\n'
                'if [ "$3" = rcat ]; then\n'
                '  echo "Failed to rcat: drive: invalid_grant, the grant was revoked" >&2\n'
                '  exit 1\n'
                'fi\n'
                'exec rclone "$@"\n'
            )
        os.chmod(fake, 0o755)
        self.environ['FRIGATE_BACKUP_RCLONE'] = fake
        errors = self.backup().run_cycle(at('2026-12-06T14:10:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('rclone exited with code 1', errors[0])
        self.assertIn('invalid_grant, the grant was revoked', errors[0])
        self.assertEqual(len(self.remote_segments(thirteen, 'front_door')), 30)


    def test_a_killed_rclone_is_named_by_its_signal(self):
        self.assertEqual(fb.ended(1), 'exited with code 1')
        self.assertEqual(fb.ended(-9), 'was killed by SIGKILL')
        thirteen = at('2026-12-06T13:00:00')
        for i in range(30):
            self.segment(thirteen + dt.timedelta(seconds=10 * i), 'front_door', size=100_000)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        # An rclone killed by the system part way through the upload.
        fake = os.path.join(self.root, 'rclone')
        with open(fake, 'w', encoding='utf-8') as file:
            file.write(
                '#!/bin/sh\n'
                'if [ "$3" = rcat ]; then\n'
                '  echo "about to be killed" >&2\n'
                '  kill -9 $$\n'
                'fi\n'
                'exec rclone "$@"\n'
            )
        os.chmod(fake, 0o755)
        self.environ['FRIGATE_BACKUP_RCLONE'] = fake
        errors = self.backup().run_cycle(at('2026-12-06T14:10:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('was killed by SIGKILL', errors[0])
        self.assertNotIn('-9', errors[0])
        self.assertEqual(len(self.remote_segments(thirteen, 'front_door')), 30)


class Backoff(BackupTest):
    def test_a_failing_video_backs_off_and_raises_no_notification(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 6)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.frigate.mode = 'fail'

        # Tried at 14:10, then 2, 4, 8 and 16 minutes later, never between.
        tried = []
        minute = at('2026-12-06T14:10:00')
        while minute <= at('2026-12-06T14:50:00'):
            before = len(self.frigate.requests)
            self.backup().run_cycle(minute)
            if len(self.frigate.requests) > before:
                tried.append(f'{minute:%H:%M}')
            minute += dt.timedelta(minutes=1)
        self.assertEqual(tried, ['14:10', '14:12', '14:16', '14:24', '14:40'])
        entry = self.state()['hours']['front_door 2026-12-06T13']
        self.assertEqual(entry['attempts'], 5)
        self.assertEqual(entry['next_try'], '2026-12-06T15:12:00+00:00')

        # Never more than an hour apart.
        backup = self.backup()
        backup.state['hours']['front_door 2026-12-06T13'].update(
            attempts=9, next_try='2026-12-06T15:12:00+00:00'
        )
        backup.run_cycle(at('2026-12-06T15:12:00'))
        self.assertEqual(
            self.state()['hours']['front_door 2026-12-06T13']['next_try'],
            '2026-12-06T16:12:00+00:00',
        )

        # The segments are safe in the remote all along, so the backup is not
        # failing: the error shows, the notification does not.
        sensor = self.sensor()
        self.assertIn('Frigate answered 500', sensor['attributes']['last_error'])
        self.assertIsNone(sensor['attributes']['failing_since'])
        self.assertEqual(
            self.supervisor.posts('/core/api/services/persistent_notification/create'), []
        )
        self.assertEqual(len(self.remote_segments(thirteen)), 6)

        # Once it works, the count starts over.
        self.frigate.mode = 'ok'
        self.backup().run_cycle(at('2026-12-06T16:12:00'))
        self.assertTrue(os.path.exists(self.video(thirteen)))


class Outage(BackupTest):
    def test_without_consolidation_an_hour_that_never_copied_is_not_lost(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 4)
        self.options['remote'] = 'missing:Frigate'
        for when in ('13:20', '14:20', '15:20'):
            errors = self.backup(consolidate_hourly=False).run_cycle(at(f'2026-12-06T{when}:00'))
            self.assertTrue(errors, when)
        self.assertEqual(self.state()['cursor'], '2026-12-06T13')

        self.options['remote'] = f'test:{self.remote_root}/Frigate'
        self.assertEqual(self.backup(consolidate_hourly=False).run_cycle(at('2026-12-06T15:40:00')), [])
        self.assertEqual(len(self.remote_segments(thirteen)), 4)
        self.assertEqual(self.frigate.requests, [])


class Videos(BackupTest):
    def test_a_refused_video_leaves_nothing_under_any_name(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 30)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.frigate.mode = 'short'
        self.backup().run_cycle(at('2026-12-06T14:10:00'))
        folder = os.path.dirname(self.video(thirteen))
        self.assertEqual(os.listdir(folder) if os.path.isdir(folder) else [], [])

    def test_a_video_never_replaces_another_hours(self):
        thirteen = at('2026-12-06T13:00:00')
        # Already there under the name 13:00 UTC takes in São Paulo, as if
        # left by an hour named before the time zone changed.
        theirs = self.place('front_door', '2026-12-06', '10h.mp4', body=b'another hour')
        self.minutes(thirteen, 6)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])

        with open(theirs, 'rb') as file:
            self.assertEqual(file.read(), b'another hour')
        ours = self.remote('front_door', '2026-12-06', '10h-2026-12-06T13Z.mp4')
        self.assertGreater(os.path.getsize(ours), 6 * SEGMENT_SIZE * 0.9)
        self.assertEqual(self.remote_segments(thirteen), [])

    def test_a_failed_move_never_costs_another_hours_video(self):
        thirteen = at('2026-12-06T13:00:00')
        self.minutes(thirteen, 6)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))

        # The video is checked and its name saved, then the move fails.
        failing = self.backup()
        real = failing.rclone

        def rclone(*args, **kwargs):
            if args[0] == 'moveto':
                raise fb.BackupError('the move failed')
            return real(*args, **kwargs)

        failing.rclone = rclone
        self.assertEqual(len(failing.run_cycle(at('2026-12-06T14:10:00'))), 1)
        entry = self.state()['hours']['front_door 2026-12-06T13']
        self.assertEqual(entry['status'], 'pending')
        self.assertTrue(entry['video'].endswith('/front_door/2026-12-06/10h.mp4'))

        # Meanwhile another hour takes that name, as it can after Home
        # Assistant's time zone changes, and its segments are gone: this file
        # is its only copy.
        theirs = self.place('front_door', '2026-12-06', '10h.mp4', body=b'another hour')

        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:12:00')), [])
        with open(theirs, 'rb') as file:
            self.assertEqual(file.read(), b'another hour')
        folder = os.path.dirname(theirs)
        self.assertEqual(sorted(os.listdir(folder)), ['10h-2026-12-06T13Z.mp4', '10h.mp4'])
        self.assertEqual(self.remote_segments(thirteen), [])
        self.assertEqual(self.state()['hours']['front_door 2026-12-06T13']['status'], 'done')

    def test_the_open_hours_are_copied_between_videos(self):
        self.minutes(at('2026-12-06T13:00:00'), 6)
        self.backup().run_cycle(at('2026-12-06T13:20:00'))
        for hour in ('14', '15', '16'):
            self.minutes(at(f'2026-12-06T{hour}:00:00'), 3)

        backup = self.backup()
        steps = []
        copy, stream = backup.copy_segments, backup.stream_clip

        def copy_segments(hour, camera, now):
            steps.append(f'copy {hour:%H}')
            return copy(hour, camera, now)

        def stream_clip(hour, camera, destination):
            steps.append(f'clip {hour:%H}')
            return stream(hour, camera, destination)

        backup.copy_segments, backup.stream_clip = copy_segments, stream_clip
        self.assertEqual(backup.run_cycle(at('2026-12-06T16:15:00')), [])
        clips = [i for i, step in enumerate(steps) if step.startswith('clip')]
        self.assertEqual(len(clips), 3)
        for this, following in zip(clips, clips[1:]):
            self.assertIn('copy 16', steps[this:following], steps)


class Stop(BackupTest):
    def test_a_stop_ends_the_cycle_between_hours(self):
        self.minutes(at('2026-12-06T13:00:00'), 6)
        self.backup().run_cycle(at('2026-12-06T13:20:00'))
        for hour in ('14', '15'):
            self.minutes(at(f'2026-12-06T{hour}:00:00'), 3)

        backup = self.backup()
        stream = backup.stream_clip

        def stream_clip(hour, camera, destination):
            result = stream(hour, camera, destination)
            backup.stop()  # SIGTERM, as the first video finishes
            return result

        backup.stream_clip = stream_clip
        backup.run_cycle(at('2026-12-06T16:15:00'))
        self.assertEqual(len(self.frigate.requests), 1)
        self.assertIn('Stopping part way through the cycle', self.output.getvalue())

        # The next start picks up from there, and does every hour once.
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T16:20:00')), [])
        for hour in ('13', '14', '15'):
            self.assertTrue(os.path.exists(self.video(at(f'2026-12-06T{hour}:00:00'))), hour)

    def test_a_stop_ends_the_rclone_running(self):
        slow = os.path.join(self.root, 'rclone')
        with open(slow, 'w', encoding='utf-8') as file:
            file.write('#!/bin/sh\nexec sleep 60\n')
        os.chmod(slow, 0o755)
        self.environ['FRIGATE_BACKUP_RCLONE'] = slow
        self.minutes(at('2026-12-06T13:00:00'), 3)
        backup = self.backup()
        cycle = threading.Thread(target=backup.run_cycle, args=(at('2026-12-06T13:05:00'),))
        started = time.monotonic()
        cycle.start()
        while backup.child is None and time.monotonic() - started < 10:
            time.sleep(0.05)
        backup.stop()
        cycle.join(15)
        self.assertFalse(cycle.is_alive())
        self.assertLess(time.monotonic() - started, 15)


CONTINUOUS = {'record': {'continuous': {'days': 7}, 'enabled': True}}


class StoppedRecording(BackupTest):
    cameras = ['front_door', 'events_only', 'off_in_config', 'switched_off']

    def test_a_camera_that_stops_writing_raises_the_footage_notification(self):
        self.frigate.configs = {'front_door': CONTINUOUS}
        self.minutes(at('2026-12-06T13:00:00'), 6)  # the last written at 13:01

        # First seen recording at 13:02, which is where the watch starts. One
        # process throughout, since only the time it watched counts.
        backup = self.backup()
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:02:00')), [])
        self.assertEqual(
            self.sensor()['attributes']['newest_segment'],
            {'front_door': '2026-12-06T13:01:00+00:00'},
        )
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:32:00')), [])

        # Frigate dies: nothing new is written, so nothing is copied and
        # nothing fails, but the footage has stopped.
        errors = backup.run_cycle(at('2026-12-06T13:33:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('has written no segment of it', errors[0])
        sensor = self.sensor()
        self.assertIn('front_door', sensor['attributes']['last_error'])
        # Failing since the footage stopped, so the notification is at once.
        self.assertEqual(sensor['attributes']['failing_since'], '2026-12-06T13:02:00+00:00')
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertEqual([c['notification_id'] for c in created], [fb.NOTIFICATION_ID])
        self.assertIn('has written no segment', created[0]['message'])

        # A Frigate that no longer answers is held to what it last reported.
        self.frigate.mode = 'down'
        self.assertEqual(len(backup.run_cycle(at('2026-12-06T13:40:00'))), 1)
        self.assertEqual(
            len(self.supervisor.posts('/core/api/services/persistent_notification/create')), 2
        )

        # Recording again: the error and the notification go.
        self.frigate.mode = 'ok'
        self.segment(at('2026-12-06T13:41:00'))
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:42:00')), [])
        dismissed = self.supervisor.posts('/core/api/services/persistent_notification/dismiss')
        self.assertEqual(dismissed, [{'notification_id': fb.NOTIFICATION_ID}])
        self.assertEqual(
            self.sensor()['attributes']['newest_segment']['front_door'],
            '2026-12-06T13:41:10+00:00',
        )

    def test_a_camera_not_recording_continuously_raises_nothing(self):
        self.frigate.configs = {
            'front_door': CONTINUOUS,
            # Keeping only what has motion in it: an empty scene writes nothing.
            'events_only': {'record': {'continuous': {'days': 0}, 'enabled': True, 'motion': {'days': 7}}},
            'off_in_config': {'record': {'continuous': {'days': 7}, 'enabled': False}},
            # The camera's own switch, turned off at runtime.
            'switched_off': {'enabled': False, 'record': {'continuous': {'days': 7}, 'enabled': True}},
        }
        for camera in self.cameras:
            self.minutes(at('2026-12-06T13:00:00'), 2, camera)
        backup = self.backup()
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:05:00')), [])

        # front_door's recording is switched off at runtime, which /api/config
        # then says.
        self.frigate.configs['front_door'] = {'record': {'continuous': {'days': 7}, 'enabled': False}}
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:50:00')), [])
        self.assertEqual(
            self.supervisor.posts('/core/api/services/persistent_notification/create'), []
        )
        self.assertIsNone(self.sensor()['attributes']['failing_since'])

        # Switched on again, it is watched from then, not from its last
        # segment.
        self.frigate.configs['front_door'] = CONTINUOUS
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:52:00')), [])
        self.assertEqual(len(backup.run_cycle(at('2026-12-06T14:23:00'))), 1)

    def test_the_time_the_host_was_off_raises_nothing(self):
        self.frigate.configs = {'front_door': CONTINUOUS}
        self.minutes(at('2026-12-06T13:00:00'), 6)  # the last written at 13:01
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:02:00')), [])

        # The host is off for an hour. The first cycle after it comes before
        # Frigate has finished a segment, and says nothing of the hour it was
        # not there to watch.
        backup = self.backup()
        self.assertEqual(backup.run_cycle(at('2026-12-06T14:05:00')), [])
        self.assertEqual(
            self.supervisor.posts('/core/api/services/persistent_notification/create'), []
        )
        self.assertIsNone(self.sensor()['attributes']['failing_since'])

        # Should Frigate not write again, the watch counts from that first
        # cycle, and the notification follows half an hour after it.
        self.assertEqual(backup.run_cycle(at('2026-12-06T14:35:00')), [])
        errors = backup.run_cycle(at('2026-12-06T14:36:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('for 31 minutes, since 2026-12-06 14:05', errors[0])
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertEqual([c['notification_id'] for c in created], [fb.NOTIFICATION_ID])

    def test_a_restart_during_a_real_stop_keeps_the_notification(self):
        # The reviewer's probe: Frigate stops at 13:02, the notification is
        # up, and the application restarts 40 minutes in, as for an update.
        self.frigate.configs = {'front_door': CONTINUOUS}
        self.minutes(at('2026-12-06T13:00:00'), 6)  # the last written at 13:01
        backup = self.backup()
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:02:00')), [])
        for minute in range(4, 36, 2):
            backup.run_cycle(at(f'2026-12-06T13:{minute:02}:00'))
        self.assertEqual(self.sensor()['attributes']['failing_since'], '2026-12-06T13:02:00+00:00')
        self.assertEqual(
            len(self.supervisor.posts('/core/api/services/persistent_notification/create')), 1
        )
        for minute in range(36, 42, 2):
            backup.run_cycle(at(f'2026-12-06T13:{minute}:00'))

        # The restart: the last cycle was two minutes before it, so this is
        # no gap, and the stop is still reported from when it began.
        restarted = self.backup()
        errors = restarted.run_cycle(at('2026-12-06T13:42:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('for 40 minutes, since 2026-12-06 13:02', errors[0])
        self.assertEqual(self.sensor()['attributes']['failing_since'], '2026-12-06T13:02:00+00:00')
        self.assertEqual(
            self.supervisor.posts('/core/api/services/persistent_notification/dismiss'), []
        )
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertEqual(len(created), 5)
        self.assertIn('since 2026-12-06 10:02.', created[-1]['message'])

    def test_a_short_time_away_raises_nothing(self):
        # The reviewer's probe: segments up to 12:59, the host off from 13:00
        # to 13:25, less than STALE_AFTER, and Frigate slow to write again.
        self.frigate.configs = {'front_door': CONTINUOUS}
        self.minutes(at('2026-12-06T12:50:00'), 54)  # the last written at 12:59
        before = self.backup()
        for minute in range(52, 60, 2):
            self.assertEqual(before.run_cycle(at(f'2026-12-06T12:{minute}:00')), [])
        self.assertEqual(before.run_cycle(at('2026-12-06T13:00:00')), [])

        # The 25 minutes away do not count, so the 32 since the last segment
        # are 7 the application watched.
        backup = self.backup()
        for minute in range(25, 55, 2):
            self.assertEqual(backup.run_cycle(at(f'2026-12-06T13:{minute}:00')), [], minute)
        self.assertEqual(
            self.supervisor.posts('/core/api/services/persistent_notification/create'), []
        )
        self.assertIsNone(self.sensor()['attributes']['failing_since'])

        # Half an hour watched without a segment is a stop, reported from the
        # last segment moved on by the time away.
        errors = backup.run_cycle(at('2026-12-06T13:55:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('for 31 minutes, since 2026-12-06 13:24', errors[0])

    def away_twice(self, cycles):
        """Segments up to 12:59, watched until 13:00, then each process of
        `cycles` in turn, with the host off between them."""
        self.frigate.configs = {'front_door': CONTINUOUS}
        self.minutes(at('2026-12-06T12:50:00'), 54)  # the last written at 12:59
        before = self.backup()
        for minute in range(52, 60, 2):
            self.assertEqual(before.run_cycle(at(f'2026-12-06T12:{minute}:00')), [])
        self.assertEqual(before.run_cycle(at('2026-12-06T13:00:00')), [])
        for times in cycles:
            backup = self.backup()
            for when in times:
                self.assertEqual(backup.run_cycle(at(f'2026-12-06T{when}:00')), [], when)
        return backup

    def test_two_short_times_away_in_a_row_raise_nothing(self):
        # The re-check's probe P1: off from 13:00 to 13:20, back until 13:24
        # with Frigate not writing yet, then off again until 13:44. Only 13:20
        # to 13:24 and what follows 13:44 were watched.
        backup = self.away_twice(
            [
                ['13:20', '13:22', '13:24'],
                ['13:44', '13:49', '13:54', '13:59', '14:04', '14:09'],
            ]
        )
        self.assertEqual(
            self.supervisor.posts('/core/api/services/persistent_notification/create'), []
        )
        self.assertEqual(
            self.state()['stale_from']['front_door'],
            {'newest': '2026-12-06T12:59:00+00:00', 'since': '2026-12-06T13:39:00+00:00'},
        )
        # 30 watched minutes without a segment: a stop, from the last segment
        # moved on by both times away.
        errors = backup.run_cycle(at('2026-12-06T14:10:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('for 31 minutes, since 2026-12-06 13:39', errors[0])

    def test_a_restart_soon_after_a_long_time_away_counts_it_once(self):
        # The re-check's probe P2: off from 13:00 to 14:00, and an update
        # restart at 14:10, before Frigate has written again.
        backup = self.away_twice(
            [['14:00', '14:04', '14:08'], ['14:10', '14:15', '14:20', '14:25', '14:30']]
        )
        self.assertEqual(
            self.supervisor.posts('/core/api/services/persistent_notification/create'), []
        )
        errors = backup.run_cycle(at('2026-12-06T14:32:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('for 31 minutes, since 2026-12-06 14:01', errors[0])

        # Frigate writes again: the moved "since" is forgotten.
        self.segment(at('2026-12-06T14:32:00'))
        self.assertEqual(backup.run_cycle(at('2026-12-06T14:34:00')), [])
        self.assertEqual(self.state()['stale_from'], {})

    def test_a_long_catch_up_moves_the_heartbeat_with_each_hour(self):
        # Five hours to copy after a stop, each taking ten minutes by the
        # clock: the heartbeat follows the clock, so a restart part way
        # through is not taken for time away.
        for hour in range(9, 14):
            self.minutes(at(f'2026-12-06T{hour:02}:00:00'), 3)
        self.assertEqual(
            self.backup(consolidate_hourly=False).run_cycle(at('2026-12-06T10:05:00')), []
        )
        readings = []

        def clock():
            readings.append(at('2026-12-06T13:05:00') + dt.timedelta(minutes=10 * len(readings)))
            return readings[-1]

        backup = self.backup(consolidate_hourly=False)
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:05:00'), clock=clock), [])
        self.assertEqual(len(readings), 5)
        self.assertEqual(self.state()['watched_until'], readings[-1].isoformat())

    def test_cameras_that_are_gone_leave_newest_segment(self):
        self.frigate.cameras = ['front_door', 'garage']
        for camera in self.frigate.cameras:
            self.minutes(at('2026-12-06T13:00:00'), 2, camera)
        backup = self.backup()
        backup.run_cycle(at('2026-12-06T13:05:00'))
        self.assertEqual(
            sorted(self.sensor()['attributes']['newest_segment']), ['front_door', 'garage']
        )
        # garage is removed from Frigate, its folder still on disk.
        self.frigate.cameras = ['front_door']
        backup.run_cycle(at('2026-12-06T13:07:00'))
        self.assertEqual(sorted(self.sensor()['attributes']['newest_segment']), ['front_door'])
        # While Frigate does not answer, nothing is forgotten.
        self.frigate.mode = 'down'
        backup.state['newest_segment']['garage'] = '2026-12-06T13:00:10+00:00'
        backup.run_cycle(at('2026-12-06T13:09:00'))
        self.assertEqual(
            sorted(self.sensor()['attributes']['newest_segment']), ['front_door', 'garage']
        )


class HomeAssistantErrors(BackupTest):
    def test_an_answer_that_breaks_off_does_not_end_the_cycle(self):
        self.minutes(at('2026-12-06T13:00:00'), 3)
        backup = self.backup()
        backup.state.update(notified=True, videos_notified=True)

        def home_assistant(method, path, body=None):
            raise http.client.IncompleteRead(b'')

        backup.home_assistant = home_assistant
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:05:00')), [])
        log = self.output.getvalue()
        self.assertIn(f'Could not dismiss the notification {fb.NOTIFICATION_ID}', log)
        self.assertIn(f'Could not dismiss the notification {fb.VIDEO_NOTIFICATION_ID}', log)
        self.assertIn(f'Could not update {fb.ENTITY_ID}', log)
        # The cycle got as far as saving what it did.
        state = self.state()
        self.assertEqual(state['last_upload'], '2026-12-06T13:05:00+00:00')
        self.assertTrue(state['notified'])


class RetentionRuns(BackupTest):
    def test_a_failed_run_is_tried_again_hourly_not_every_cycle(self):
        old = self.place('front_door', '2026-10-01', '09h.mp4')
        self.place('front_door', '2026-12-06', '09h.mp4')
        listings = []

        def backup(fail):
            instance = self.backup()
            real = instance.rclone

            def rclone(*args, **kwargs):
                # The whole layout listed, not what was left of a failed run.
                if args[:2] == ('lsjson', '-R') and '--include' in args:
                    listings.append(args)
                if args[0] == 'delete' and fail:
                    raise fb.BackupError('the delete failed')
                return real(*args, **kwargs)

            instance.rclone = rclone
            return instance

        errors = backup(True).run_cycle(at('2026-12-06T13:00:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('Applying the retention', errors[0])
        self.assertEqual(self.state()['retention_tried_at'], '2026-12-06T13:00:00+00:00')
        for minute in ('13:02', '13:30', '13:59'):
            self.assertEqual(backup(True).run_cycle(at(f'2026-12-06T{minute}:00')), [], minute)
        self.assertEqual(len(listings), 1)

        self.assertEqual(len(backup(True).run_cycle(at('2026-12-06T14:00:00'))), 1)
        self.assertEqual(len(listings), 2)
        self.assertTrue(os.path.exists(old))

        self.assertEqual(backup(False).run_cycle(at('2026-12-06T15:00:00')), [])
        self.assertFalse(os.path.exists(old))
        state = self.state()
        self.assertEqual(state['last_retention'], '2026-12-06')
        self.assertNotIn('retention_tried_at', state)

    def test_one_run_deletes_at_most_the_oldest_seven_days(self):
        self.place('front_door', '2026-12-06', '10h.mp4')
        doomed = {
            day: self.place('front_door', f'2026-11-{day}', '09h.mp4') for day in range(20, 30)
        }
        self.assertEqual(self.backup(retention_days=1).run_cycle(at('2026-12-06T13:00:00')), [])
        for day, path in doomed.items():
            self.assertEqual(os.path.exists(path), day >= 27, day)
        self.assertIn('Retention deleted 7 file(s)', self.output.getvalue())
        self.assertIn('and the other 3 in the next runs', self.output.getvalue())

        # The rest goes the next day.
        self.assertEqual(self.backup(retention_days=1).run_cycle(at('2026-12-07T13:00:00')), [])
        for path in doomed.values():
            self.assertFalse(os.path.exists(path), path)


    def test_a_file_that_cannot_be_deleted_holds_nothing_back(self):
        # The reviewer's case: 60 days of hourly videos past the retention,
        # the oldest of which the remote refuses to delete, and six days of
        # cycles an hour apart.
        self.place('front_door', '2026-12-06', '10h.mp4')
        first = dt.date(2026, 10, 1)
        days = [first + dt.timedelta(days=i) for i in range(60)]
        paths = {day: self.place('front_door', f'{day}', '09h.mp4') for day in days}
        stuck = f'front_door/{first}/09h.mp4'
        refuse = [True]
        listings = []
        backup = self.backup(retention_days=1)
        real = backup.rclone

        def rclone(*args, **kwargs):
            if args[:2] == ('lsjson', '-R') and '--include' in args:
                listings.append(args)
            if args[0] != 'delete' or not refuse[0]:
                return real(*args, **kwargs)
            # rclone goes on past a file it cannot delete, and fails at the end.
            at_list = args.index('--files-from-raw') + 1
            with open(args[at_list], encoding='utf-8') as file:
                wanted = file.read().split()
            deletable = os.path.join(self.root, 'deletable.txt')
            with open(deletable, 'w', encoding='utf-8') as file:
                file.write('\n'.join(p for p in wanted if p != stuck) + '\n')
            real(*args[:at_list], deletable, *args[at_list + 1 :], **kwargs)
            if stuck in wanted:
                raise fb.BackupError(
                    f"rclone delete failed: it exited with code 1: ERROR : {stuck}: "
                    "Couldn't delete: permission denied"
                )
            return None

        backup.rclone = rclone
        now = at('2026-12-06T13:00:00')
        errors = []
        while now < at('2026-12-12T00:00:00'):
            errors += [(now, e) for e in backup.run_cycle(now)]
            now += fb.HOUR

        # Three runs an hour apart on the first day, the third of which sets
        # the file aside, then one a day.
        self.assertEqual(len(listings), 8)
        self.assertEqual(
            [when for when, _ in errors],
            [at(f'2026-12-06T{hour}:00:00') for hour in (13, 14, 15)],
        )
        self.assertNotIn('left out', errors[1][1])
        self.assertIn(
            '1 file(s) past the retention could not be deleted, and are left out of the '
            'next runs until they are tried again after 2026-12-13 15:00 UTC: ' + stuck,
            errors[2][1],
        )
        self.assertIn('Leaving out 1 file(s) past the retention', self.output.getvalue())
        # The first run took the six days it could of its window, each after
        # it seven: 41 gone, the stuck file and the 18 newest left.
        for i, day in enumerate(days):
            self.assertEqual(os.path.exists(paths[day]), i == 0 or i >= 42, day)

        # A week after it failed it is tried again, still in vain, and the
        # window moves on regardless.
        errors = backup.run_cycle(at('2026-12-13T15:00:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('after 2026-12-20 15:00 UTC', errors[0])
        self.assertIn('Trying again to delete 1 file(s)', self.output.getvalue())
        self.assertFalse(os.path.exists(paths[days[48]]))

        # Deletable at last, it goes at its next try.
        refuse[0] = False
        self.assertEqual(backup.run_cycle(at('2026-12-20T15:00:00')), [])
        self.assertFalse(os.path.exists(paths[first]))
        self.assertEqual(self.state()['retention_stuck'], {})

    def refusing(self, backup, refused):
        """Makes `backup`'s deletes skip the paths `refused` says, as rclone
        goes on past a file it cannot delete, and fail at the end."""
        real = backup.rclone

        def rclone(*args, **kwargs):
            if args[0] != 'delete':
                return real(*args, **kwargs)
            at_list = args.index('--files-from-raw') + 1
            with open(args[at_list], encoding='utf-8') as file:
                wanted = file.read().split()
            kept = [p for p in wanted if refused(p)]
            deletable = os.path.join(self.root, 'deletable.txt')
            with open(deletable, 'w', encoding='utf-8') as file:
                file.write('\n'.join(p for p in wanted if p not in kept) + '\n')
            real(*args[:at_list], deletable, *args[at_list + 1 :], **kwargs)
            if kept:
                raise fb.BackupError(f'rclone delete failed: {len(kept)} not deleted')
            return None

        backup.rclone = rclone
        return backup

    def test_a_window_nothing_can_be_deleted_from(self):
        # Every delete refused, as when rclone may only touch what it made:
        # two runs an hour apart fail and are tried again, the third sets
        # the files aside, and the runs after it are quiet.
        self.place('front_door', '2026-12-06', '10h.mp4')
        paths = [self.place('front_door', f'2026-11-{day}', '09h.mp4') for day in (20, 21, 22)]
        backup = self.refusing(self.backup(retention_days=1), lambda path: True)
        with unittest.mock.patch.object(fb, 'RETENTION_STUCK_WARN', 3):
            first = backup.run_cycle(at('2026-12-06T13:00:00'))
            self.assertEqual(len(first), 1)
            self.assertIn('3 not deleted', first[0])
            self.assertNotIn('left out', first[0])
            self.assertEqual(backup.run_cycle(at('2026-12-06T13:30:00')), [])
            self.assertEqual(len(backup.run_cycle(at('2026-12-06T14:00:00'))), 1)
            self.assertEqual(set(self.state()['retention_strikes'].values()), {2})
            self.assertEqual(self.state()['retention_stuck'], {})

            third = backup.run_cycle(at('2026-12-06T15:00:00'))
            self.assertEqual(len(third), 1)
            self.assertIn(
                '3 file(s) past the retention could not be deleted, and are left out',
                third[0],
            )
            # Three are the most this test lets be set aside before it says the
            # remote refuses every delete.
            self.assertIn('3 file(s) past the retention are set aside', third[0])
            state = self.state()
            self.assertEqual(len(state['retention_stuck']), 3)
            self.assertEqual(state['retention_strikes'], {})
            self.assertEqual(state['last_retention'], '2026-12-06')

            # Quiet for the rest of the day, and the next day leaves them out,
            # saying in last_error how many are held.
            for hour in range(16, 24):
                self.assertEqual(backup.run_cycle(at(f'2026-12-06T{hour}:00:00')), [])
            nextday = backup.run_cycle(at('2026-12-07T13:00:00'))
            self.assertEqual(len(nextday), 1)
            self.assertNotIn('could not be deleted,', nextday[0])
            self.assertIn('3 file(s) past the retention are set aside', nextday[0])
        self.assertIn('Leaving out 3 file(s) past the retention', self.output.getvalue())
        for path in paths:
            self.assertTrue(os.path.exists(path), path)

    def rmdirs(self, backup):
        """Counts `backup`'s rmdirs calls."""
        calls = []
        real = backup.rclone

        def rclone(*args, **kwargs):
            if args[0] == 'rmdirs':
                calls.append(args[1])
            return real(*args, **kwargs)

        backup.rclone = rclone
        return calls

    def test_a_run_that_deletes_nothing_removes_no_folders(self):
        # The re-check's probe P3: every delete refused, in six date folders.
        self.place('front_door', '2026-12-06', '10h.mp4')
        for day in range(20, 26):
            self.place('front_door', f'2026-11-{day}', '09h.mp4')
        backup = self.refusing(self.backup(retention_days=1), lambda path: True)
        calls = self.rmdirs(backup)
        self.assertEqual(len(backup.run_cycle(at('2026-12-06T13:00:00'))), 1)
        self.assertEqual(calls, [])

    def test_once_enough_is_set_aside_a_run_that_deletes_nothing_waits_a_day(self):
        # One file is set aside already, which is as many as this test lets be
        # before the remote is said to refuse every delete. Then three more
        # come due, and every delete is refused.
        self.place('front_door', '2026-12-06', '10h.mp4')
        self.place('front_door', '2026-11-19', '09h.mp4')
        paths = [self.place('front_door', f'2026-11-{day}', '09h.mp4') for day in (20, 21, 22)]
        refuse = [True]
        backup = self.refusing(self.backup(retention_days=1), lambda path: refuse[0])
        backup.state['retention_stuck'] = {
            'front_door/2026-11-19/09h.mp4': '2026-12-10T00:00:00+00:00'
        }
        calls = self.rmdirs(backup)
        with unittest.mock.patch.object(fb, 'RETENTION_STUCK_WARN', 1):
            errors = backup.run_cycle(at('2026-12-06T13:00:00'))
            self.assertEqual(len(errors), 1)
            self.assertIn('3 not deleted', errors[0])
            self.assertIn('1 file(s) past the retention are set aside', errors[0])
            # Nothing struck or set aside, so the state does not grow, and the
            # run is done for the day rather than failing every hour.
            state = self.state()
            self.assertEqual(state['retention_strikes'], {})
            self.assertEqual(list(state['retention_stuck']), ['front_door/2026-11-19/09h.mp4'])
            self.assertEqual(state['last_retention'], '2026-12-06')
            self.assertEqual(backup.run_cycle(at('2026-12-06T14:00:00')), [])
            self.assertEqual(calls, [])
            for path in paths:
                self.assertTrue(os.path.exists(path), path)

            # The next day tries again, and once deletes work, they go. The
            # file set aside waits for its retry, and the warning stays.
            refuse[0] = False
            errors = backup.run_cycle(at('2026-12-07T13:00:00'))
            self.assertEqual(len(errors), 1)
            self.assertNotIn('not deleted', errors[0])
        for path in paths:
            self.assertFalse(os.path.exists(path), path)

    def test_a_delete_that_fails_part_way_sets_nothing_aside_at_once(self):
        # The reviewer's probe: half of a run's files fail for a passing
        # reason. They are tried again an hour later, not a week later.
        self.place('front_door', '2026-12-06', '10h.mp4')
        paths = {
            day: self.place('front_door', f'2026-11-{day}', '09h.mp4') for day in range(20, 26)
        }
        flaky = [True]
        backup = self.refusing(
            self.backup(retention_days=1), lambda path: flaky[0] and path >= 'front_door/2026-11-23'
        )
        errors = backup.run_cycle(at('2026-12-06T13:00:00'))
        self.assertEqual(len(errors), 1)
        self.assertNotIn('left out', errors[0])
        for day, path in paths.items():
            self.assertEqual(os.path.exists(path), day >= 23, day)
        self.assertEqual(self.state()['retention_stuck'], {})
        self.assertEqual(len(self.state()['retention_strikes']), 3)

        flaky[0] = False
        self.assertEqual(backup.run_cycle(at('2026-12-06T14:00:00')), [])
        for path in paths.values():
            self.assertFalse(os.path.exists(path), path)
        state = self.state()
        self.assertEqual(state['retention_stuck'], {})
        self.assertEqual(state['retention_strikes'], {})

    def test_a_retry_the_same_day_keeps_the_window_of_the_first_attempt(self):
        # The first attempt deletes nothing at all, and fixes the window at
        # seven days from the oldest hour then due. By the retry, hours later,
        # that oldest file has gone by hand, and the cutoff has moved: the
        # retry deletes nothing past the first attempt's window all the same.
        self.place('front_door', '2026-12-06', '10h.mp4')
        doomed = {
            day: self.place('front_door', f'2026-11-{day}', '09h.mp4') for day in range(20, 30)
        }
        fail = [True]
        backup = self.backup(retention_days=1)
        real = backup.rclone

        def rclone(*args, **kwargs):
            if args[0] == 'delete' and fail[0]:
                raise fb.BackupError('rclone delete failed: the remote is away')
            return real(*args, **kwargs)

        backup.rclone = rclone
        self.assertEqual(len(backup.run_cycle(at('2026-12-06T13:00:00'))), 1)
        window = self.state()['retention_window']
        # Seven days from the oldest due, 2026-11-20 09:00 in São Paulo.
        self.assertEqual(window, {'day': '2026-12-06', 'limit': '2026-11-27T12:00:00+00:00'})
        for path in doomed.values():
            self.assertTrue(os.path.exists(path), path)

        os.remove(doomed[20])
        fail[0] = False
        self.assertEqual(backup.run_cycle(at('2026-12-06T20:00:00')), [])
        self.assertEqual(self.state()['retention_window'], window)
        for day, path in doomed.items():
            self.assertEqual(os.path.exists(path), day >= 27, day)
        self.assertIn('Retention deleted 6 file(s)', self.output.getvalue())


    def test_a_delete_that_fails_part_way_removes_the_folders_it_emptied(self):
        # The reviewer's probe: a run deletes 2026-11-20 to -22 and fails on
        # -23 to -25. The folders it emptied go now, since no later run has a
        # file in them to come back for.
        self.place('front_door', '2026-12-06', '10h.mp4')
        paths = {
            day: self.place('front_door', f'2026-11-{day}', '09h.mp4') for day in range(20, 26)
        }
        backup = self.refusing(
            self.backup(retention_days=1), lambda path: path >= 'front_door/2026-11-23'
        )
        errors = backup.run_cycle(at('2026-12-06T13:00:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('3 not deleted', errors[0])
        for day, path in paths.items():
            self.assertEqual(os.path.isdir(os.path.dirname(path)), day >= 23, day)

    def test_a_failed_rmdirs_does_not_hide_the_failed_delete(self):
        self.place('front_door', '2026-12-06', '10h.mp4')
        for day in range(20, 26):
            self.place('front_door', f'2026-11-{day}', '09h.mp4')
        backup = self.refusing(
            self.backup(retention_days=1), lambda path: path >= 'front_door/2026-11-23'
        )
        real = backup.rclone

        def rclone(*args, **kwargs):
            if args[0] == 'rmdirs':
                raise fb.BackupError('rclone rmdirs failed: the remote is away')
            return real(*args, **kwargs)

        backup.rclone = rclone
        errors = backup.run_cycle(at('2026-12-06T13:00:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('3 not deleted', errors[0])
        self.assertNotIn('rmdirs', errors[0])
        self.assertIn('Could not remove the empty folders of front_door/2026-11-20', self.output.getvalue())

    def test_a_run_that_sets_some_aside_and_strikes_others_names_those_set_aside(self):
        # Every delete refused. 2026-11-20 is set aside on the first day's
        # third run. A week later its retry fails again, in the same run as
        # 2026-11-21's first strike: that run names the one set aside, and is
        # still tried again in an hour for the other.
        self.place('front_door', '2026-12-06', '10h.mp4')
        first = self.place('front_door', '2026-11-20', '09h.mp4')
        backup = self.refusing(self.backup(retention_days=1), lambda path: True)
        for hour in (13, 14, 15):
            self.assertEqual(len(backup.run_cycle(at(f'2026-12-06T{hour}:00:00'))), 1)
        second = self.place('front_door', '2026-11-21', '09h.mp4')

        errors = backup.run_cycle(at('2026-12-13T15:00:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn(
            '1 file(s) past the retention could not be deleted, and are left out of the '
            'next runs until they are tried again after 2026-12-20 15:00 UTC: '
            'front_door/2026-11-20/09h.mp4. 1 other(s) are tried again in an hour. '
            'rclone delete failed: 2 not deleted',
            errors[0],
        )
        state = self.state()
        self.assertEqual(list(state['retention_stuck']), ['front_door/2026-11-20/09h.mp4'])
        self.assertEqual(state['retention_strikes'], {'front_door/2026-11-21/09h.mp4': 1})
        self.assertEqual(state['last_retention'], '2026-12-06')
        self.assertTrue(os.path.exists(first))
        self.assertTrue(os.path.exists(second))

    def test_a_footage_error_is_the_last_error_over_a_retention_one(self):
        # Frigate stops at 23:39, and the next day's retention fails in the
        # same cycle that first reports it: the notification quotes the stop.
        self.frigate.configs = {'front_door': CONTINUOUS}
        self.minutes(at('2026-12-06T23:38:00'), 6)
        backup = self.refusing(self.backup(retention_days=1), lambda path: True)
        self.assertEqual(backup.run_cycle(at('2026-12-06T23:40:00')), [])
        self.place('front_door', '2026-11-20', '09h.mp4')

        errors = backup.run_cycle(at('2026-12-07T00:15:00'))
        self.assertEqual(len(errors), 2)
        self.assertIn('rclone delete failed', errors[-1])
        last_error = self.sensor()['attributes']['last_error']
        self.assertIn('has written no segment', last_error)
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertIn('has written no segment', created[-1]['message'])


class Backfill(BackupTest):
    """The hours Frigate held from before the first hour the application
    watched. Every test starts the application at 13:05, so its first watched
    hour is 12:00, and puts older recordings at 09:00, 10:00 and 11:00."""

    START = at('2026-12-06T13:05:00')

    def setUp(self):
        super().setUp()
        self.options['backfill'] = True
        for hour in ('09', '10', '11', '12', '13'):
            self.minutes(at(f'2026-12-06T{hour}:00:00'), 3)

    def requested(self):
        return [dt.datetime.fromtimestamp(start, UTC).strftime('%H') for _, start in self.frigate.requests]

    def progress(self):
        return self.state()['backfill']

    def finished(self):
        return [
            body for body in self.supervisor.posts('/core/api/services/persistent_notification/create')
            if body['notification_id'] == fb.BACKFILL_NOTIFICATION_ID
        ]

    def test_the_oldest_hour_goes_first_one_a_cycle(self):
        self.assertEqual(self.backup().run_cycle(self.START), [])
        # Only the hours before the first watched one, and one a cycle.
        self.assertEqual(self.progress()['before'], '2026-12-06T12')
        self.assertEqual(self.requested(), ['09'])
        self.assertEqual(self.progress()['queue'], ['front_door 2026-12-06T10', 'front_door 2026-12-06T11'])
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:07:00')), [])
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:09:00')), [])
        self.assertEqual(self.requested(), ['09', '10', '11'])
        for hour in ('09', '10', '11'):
            # Named and placed as the live backup names them: 09:00 UTC is
            # 06h in São Paulo.
            video = self.video(at(f'2026-12-06T{hour}:00:00'))
            self.assertTrue(os.path.exists(video), hour)
            self.assertGreater(os.path.getsize(video), 0.9 * 3 * SEGMENT_SIZE)
            # Straight to the video: no segment of the hour went up.
            self.assertEqual(self.remote_segments(at(f'2026-12-06T{hour}:00:00')), [])
        self.assertTrue(self.video(at('2026-12-06T09:00:00')).endswith('/front_door/2026-12-06/06h.mp4'))
        log = self.output.getvalue()
        self.assertEqual(log.count('Backfill: uploaded'), 3)
        self.assertIn('2 hour(s) left', log)
        # The live hours are the live backup's: 12:00 went up as segments,
        # and becomes its video on its own schedule.
        self.assertEqual(len(self.remote_segments(at('2026-12-06T12:00:00'))), 3)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:10:00')), [])
        self.assertEqual(self.requested(), ['09', '10', '11', '12'])

    def test_an_hour_whose_video_is_already_in_the_remote_is_skipped(self):
        self.place(*os.path.relpath(self.video(at('2026-12-06T10:00:00')), self.remote()).split('/'))
        backup = self.backup()
        backup.run_cycle(self.START)
        # Skipping costs no upload, so the cycle's hour is the next one.
        backup.run_cycle(at('2026-12-06T13:07:00'))
        self.assertEqual(self.requested(), ['09', '11'])
        self.assertEqual(self.progress()['skipped'], {'in_remote': 1})
        self.assertIn(
            'Backfill: skipped front_door 2026-12-06T10, its video is already in the remote',
            self.output.getvalue(),
        )
        with open(self.video(at('2026-12-06T10:00:00')), 'rb') as file:
            self.assertEqual(file.read(), b'video')

    def test_a_restart_goes_on_from_where_it_stopped(self):
        self.backup().run_cycle(self.START)

        # Stopped as 10:00's video streams: nothing of it is kept.
        stopping = self.backup()
        stream = stopping.stream_clip

        def stream_clip(*args, **kwargs):
            result = stream(*args, **kwargs)
            stopping.stop()
            return result

        stopping.stream_clip = stream_clip
        stopping.run_cycle(at('2026-12-06T13:07:00'))
        self.assertIn('Stopping part way through the cycle', self.output.getvalue())
        self.assertEqual(self.progress()['queue'][0], 'front_door 2026-12-06T10')

        # Stopped after 10:00's video was moved into place, before the state
        # said so: it is found whole, counted as uploaded, and not made again.
        moved = self.backup()
        upload = moved.upload_video

        def upload_video(*args, **kwargs):
            upload(*args, **kwargs)
            raise fb.Stopped()

        moved.upload_video = upload_video
        moved.run_cycle(at('2026-12-06T13:09:00'))
        self.assertEqual(self.requested(), ['09', '10', '10'])

        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:11:00')), [])
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:13:00')), [])
        # 12:00, the live backup's, came due at 13:10.
        self.assertEqual(self.requested(), ['09', '10', '10', '12', '11'])
        self.assertEqual(self.progress()['done'], 3)
        self.assertEqual(self.progress()['skipped'], {})
        self.assertEqual(self.progress()['status'], 'finished')
        self.assertEqual([p for p in os.listdir(self.remote('front_door', '2026-12-06')) if 'partial' in p], [])

    def test_it_remembers_it_has_finished(self):
        for minute in ('05', '07', '09'):
            self.backup().run_cycle(at(f'2026-12-06T13:{minute}:00'))
        self.assertEqual(self.progress()['status'], 'finished')
        self.assertEqual(len(self.finished()), 1)
        message = self.finished()[0]['message']
        self.assertIn('3 hours went up', message)
        self.assertIn('0 were skipped', message)
        self.assertIn('None failed', message)

        # Recordings Frigate had all along that it never listed, and the
        # option left on: nothing more is done, and nothing said again.
        self.minutes(at('2026-12-06T08:00:00'), 3)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:11:00')), [])
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:13:00')), [])
        self.assertEqual(self.requested(), ['09', '10', '11', '12'])
        self.assertEqual(len(self.finished()), 1)
        self.assertEqual(self.sensor()['attributes']['backfill_status'], 'finished')

    def test_a_video_that_cannot_be_made_sends_its_segments_instead(self):
        self.frigate.mode = 'fail'
        first = self.backup().run_cycle(self.START)
        self.assertEqual(len(first), 1)
        self.assertIn('Backfilling the video of front_door 2026-12-06T09 (attempt 1 of 3', first[0])
        self.assertIn('Frigate answered 500', first[0])
        self.assertEqual(self.remote_segments(at('2026-12-06T09:00:00')), [])
        self.backup().run_cycle(at('2026-12-06T13:07:00'))
        third = self.backup().run_cycle(at('2026-12-06T13:09:00'))
        self.assertIn('attempt 3 of 3; its segments go up instead', third[0])
        self.assertEqual(self.requested(), ['09', '09', '09'])
        # Nothing is lost: the segments are where the live backup keeps them.
        self.assertEqual(len(self.remote_segments(at('2026-12-06T09:00:00'))), 3)
        self.assertFalse(os.path.exists(self.video(at('2026-12-06T09:00:00'))))
        self.assertIn('Backfill: no video could be made of front_door 2026-12-06T09', self.output.getvalue())
        # Reported as an hour given up on is.
        videos = [
            body for body in self.supervisor.posts('/core/api/services/persistent_notification/create')
            if body['notification_id'] == fb.VIDEO_NOTIFICATION_ID
        ]
        self.assertIn('front_door at 2026-12-06 06:00 (the backfill could not make its video)', videos[-1]['message'])
        # And the sensor's state is still the live backup's last upload.
        self.assertNotIn('2026-12-06/09', self.sensor()['attributes']['last_upload_file'] or '')

        self.frigate.mode = 'ok'
        self.backup().run_cycle(at('2026-12-06T13:11:00'))
        self.backup().run_cycle(at('2026-12-06T13:13:00'))
        self.assertEqual(self.progress()['status'], 'finished')
        message = self.finished()[0]['message']
        self.assertIn('2 hours went up', message)
        self.assertIn('No video could be made of 1 hour,', message)
        self.assertIn('front_door at 2026-12-06 06:00', message)
        self.assertEqual(self.sensor()['attributes']['backfill_hours_failed'], 1)
        # Still named while its segments are all there is of it.
        videos = [
            body for body in self.supervisor.posts('/core/api/services/persistent_notification/create')
            if body['notification_id'] == fb.VIDEO_NOTIFICATION_ID
        ]
        self.assertIn('front_door at 2026-12-06 06:00', videos[-1]['message'])

    def thinning(self, backup, hours, keep):
        """Has Frigate delete segments of each of `hours` as its video
        streams, leaving the newest `keep` of them."""
        stream = backup.stream_clip

        def stream_clip(hour, camera, destination, **kwargs):
            if f'{hour:%H}' in hours:
                folder = backup.local_dir(hour, camera)
                names = sorted(os.listdir(folder))
                for name in names[: len(names) - keep]:
                    os.unlink(os.path.join(folder, name))
            return stream(hour, camera, destination, **kwargs)

        backup.stream_clip = stream_clip
        return backup

    def partials(self):
        folder = self.remote('front_door', '2026-12-06')
        return [p for p in os.listdir(folder) if 'partial' in p] if os.path.isdir(folder) else []

    def test_frigate_deleting_an_hour_skips_it(self):
        # Stopped part way through 09:00's video, which leaves its start.
        stopping = self.backup()
        stream = stopping.stream_clip

        def stream_clip(*args, **kwargs):
            stream(*args, **kwargs)
            raise fb.Stopped()

        stopping.stream_clip = stream_clip
        stopping.run_cycle(self.START)
        self.assertEqual(len(self.partials()), 1)
        # Before its turn, both the hour stopped part way and the next.
        shutil.rmtree(os.path.join(self.recordings, '2026-12-06', '09'))
        shutil.rmtree(os.path.join(self.recordings, '2026-12-06', '10'))
        # And the whole of the one after, while its video is made.
        backup = self.thinning(self.backup(), ('11',), keep=0)
        # None is an error, and none holds the rest back.
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:07:00')), [])
        log = self.output.getvalue()
        self.assertIn('skipped front_door 2026-12-06T09, Frigate deleted it before its turn', log)
        self.assertIn('skipped front_door 2026-12-06T10, Frigate deleted it before its turn', log)
        self.assertIn('skipped front_door 2026-12-06T11, Frigate deleted it while its video was being made', log)
        self.assertEqual(self.progress()['skipped'], {'deleted': 3})
        self.assertEqual(self.progress()['status'], 'finished')
        self.assertFalse(os.path.exists(self.video(at('2026-12-06T11:00:00'))))
        self.assertEqual(self.remote_segments(at('2026-12-06T11:00:00')), [])
        # What the stop left of 09:00 went with it.
        self.assertEqual(self.partials(), [])
        self.assertIn('3 deleted by Frigate before they could be uploaded', self.finished()[0]['message'])

    def test_frigate_deleting_part_of_an_hour_sends_it_to_the_end(self):
        # Frigate's retention deletes segment by segment: past its continuous
        # days, those without motion go, and those with motion stay.
        self.thinning(self.backup(), ('09',), keep=2).run_cycle(self.START)
        self.assertEqual(self.progress()['skipped'], {})
        self.assertEqual(
            self.progress()['queue'],
            ['front_door 2026-12-06T10', 'front_door 2026-12-06T11', 'front_door 2026-12-06T09'],
        )
        self.assertIn(
            'Backfill: Frigate deleted part of front_door 2026-12-06T09 while its video was '
            'being made, so it goes again after the other 2 hour(s)',
            self.output.getvalue(),
        )
        self.assertEqual(self.partials(), [])
        self.assertEqual(self.sensor()['attributes']['backfill_hours_left'], 3)
        for minute in ('07', '09', '11'):
            self.assertEqual(self.backup().run_cycle(at(f'2026-12-06T13:{minute}:00')), [])
        # 12:00, the live backup's, came due at 13:10.
        self.assertEqual(self.requested(), ['09', '10', '11', '12', '09'])
        # What Frigate kept of 09:00 is its video.
        video = self.video(at('2026-12-06T09:00:00'))
        self.assertGreater(os.path.getsize(video), 0.9 * 2 * SEGMENT_SIZE)
        self.assertEqual(self.remote_segments(at('2026-12-06T09:00:00')), [])
        self.assertEqual(self.progress()['status'], 'finished')
        self.assertEqual(self.progress()['done'], 3)
        self.assertNotIn('requeued', {k for k, v in self.progress().items() if v})
        message = self.finished()[0]['message']
        self.assertIn('3 hours went up', message)
        self.assertIn('0 were skipped', message)
        self.assertIn('None failed', message)

    def test_frigate_deleting_part_of_an_hour_twice_sends_what_is_left_as_segments(self):
        self.thinning(self.backup(), ('09',), keep=2).run_cycle(self.START)
        for minute in ('07', '09'):
            self.backup().run_cycle(at(f'2026-12-06T13:{minute}:00'))
        # Its turn again, and Frigate deletes more of it.
        errors = self.thinning(self.backup(), ('09',), keep=1).run_cycle(at('2026-12-06T13:11:00'))
        self.assertEqual(errors, [])
        self.assertIn(
            'Frigate deleted part of front_door 2026-12-06T09 again while its video was being '
            'made, so what it still holds goes up as segments',
            self.output.getvalue(),
        )
        self.assertFalse(os.path.exists(self.video(at('2026-12-06T09:00:00'))))
        self.assertEqual(len(self.remote_segments(at('2026-12-06T09:00:00'))), 1)
        self.assertEqual(self.progress()['status'], 'finished')
        self.assertEqual(self.progress()['skipped'], {})
        self.assertEqual(self.progress()['done'], 2)
        # Nothing is wrong with making videos, so nothing raises that alarm.
        self.assertEqual(self.state().get('video_trouble') or {}, {})
        created = self.supervisor.posts('/core/api/services/persistent_notification/create')
        self.assertNotIn(fb.VIDEO_NOTIFICATION_ID, [c['notification_id'] for c in created])
        self.assertEqual(self.sensor()['attributes']['backfill_hours_failed'], 0)
        self.assertEqual(self.sensor()['attributes']['backfill_hours_thinned'], 1)
        self.assertEqual(self.sensor()['attributes']['backfill_hours_skipped'], 0)
        self.assertIn(
            'Backfill: Frigate deleted part of front_door 2026-12-06T09 twice, so the 1 '
            'segment(s) it still held went up to',
            self.output.getvalue(),
        )
        self.assertIn('2 hour(s) uploaded, 1 uploaded in part, 0 skipped, 0 failed',
                      self.output.getvalue())
        message = self.finished()[0]['message']
        self.assertIn('0 were skipped.', message)
        self.assertNotIn('No video could be made', message)
        self.assertIn('Frigate deleted part of 1 hour while it was going up', message)
        self.assertIn('front_door at 2026-12-06 06:00', message)
        self.assertIn('None failed.', message)

    def test_an_hour_sent_to_the_end_keeps_its_video_attempts(self):
        key = 'front_door 2026-12-06T09'
        self.frigate.mode = 'fail'
        self.backup().run_cycle(self.START)
        self.assertEqual(self.progress()['attempts'], 1)
        # Its video fails again, this time because Frigate deleted part of it.
        self.thinning(self.backup(), ('09',), keep=2).run_cycle(at('2026-12-06T13:07:00'))
        self.assertEqual(self.progress()['queue'][-1], key)
        self.assertEqual(self.progress()['held_attempts'], {key: 1})
        self.assertNotIn('attempts', self.progress())
        self.frigate.mode = 'ok'
        for minute in ('09', '11'):
            self.assertEqual(self.backup().run_cycle(at(f'2026-12-06T13:{minute}:00')), [])
            # The hours in between start from nothing.
            self.assertNotIn('attempts', self.progress())
        self.frigate.mode = 'fail'
        errors = self.backup().run_cycle(at('2026-12-06T13:13:00'))
        self.assertIn(f'Backfilling the video of {key} (attempt 2 of 3', errors[0])
        self.assertNotIn('held_attempts', self.progress())

    def test_a_stopped_camera_does_not_hold_the_backfill_back(self):
        self.frigate.configs['front_door'] = CONTINUOUS
        backup = self.backup(backfill=False)
        self.assertEqual(backup.run_cycle(self.START), [])
        # Off since 13:05, and the backfill turned on 38 minutes later.
        backup.settings.backfill = True
        errors = backup.run_cycle(at('2026-12-06T13:43:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('has written no segment of it', errors[0])
        self.assertIn('09', self.requested())
        self.assertTrue(os.path.exists(self.video(at('2026-12-06T09:00:00'))))
        self.assertNotIn('The backfill waits', self.output.getvalue())

    def failing_segments(self, backup, hour):
        copy = backup.copy_segments

        def copy_segments(when, camera, now):
            if f'{when:%H}' == hour:
                raise fb.BackupError('the remote refused it')
            return copy(when, camera, now)

        backup.copy_segments = copy_segments
        return backup

    def test_without_hourly_videos_the_segments_go_up(self):
        for minute in ('05', '07', '09'):
            self.assertEqual(self.backup(consolidate_hourly=False).run_cycle(at(f'2026-12-06T13:{minute}:00')), [])
        self.assertEqual(self.requested(), [])
        for hour in ('09', '10', '11'):
            self.assertEqual(len(self.remote_segments(at(f'2026-12-06T{hour}:00:00'))), 3, hour)
            self.assertFalse(os.path.exists(self.video(at(f'2026-12-06T{hour}:00:00'))), hour)
        self.assertEqual(self.output.getvalue().count('Backfill: copied the 3 segment(s)'), 3)
        self.assertEqual(self.progress()['status'], 'finished')
        self.assertEqual(self.progress()['done'], 3)
        self.assertIn('None failed', self.finished()[0]['message'])

    def test_segments_that_will_not_copy_are_given_up_on(self):
        for attempt, minute in enumerate(('05', '07', '09'), 1):
            errors = self.failing_segments(self.backup(consolidate_hourly=False), '09').run_cycle(
                at(f'2026-12-06T13:{minute}:00')
            )
            self.assertEqual(len(errors), 1)
            self.assertIn(f'Backfilling the segments of front_door 2026-12-06T09 (attempt {attempt} of 3', errors[0])
        self.assertIn('given up on', errors[0])
        self.assertIn('Backfill: gave up on front_door 2026-12-06T09', self.output.getvalue())
        self.assertEqual(self.progress()['queue'], ['front_door 2026-12-06T10', 'front_door 2026-12-06T11'])
        self.assertEqual(self.sensor()['attributes']['backfill_hours_failed'], 1)
        # The hours behind it go on.
        for minute in ('11', '13'):
            self.assertEqual(self.backup(consolidate_hourly=False).run_cycle(at(f'2026-12-06T13:{minute}:00')), [])
        self.assertEqual(self.progress()['status'], 'finished')
        self.assertEqual(self.progress()['done'], 2)
        message = self.finished()[0]['message']
        self.assertIn('1 hour could not be uploaded at all', message)
        self.assertIn('front_door at 2026-12-06 06:00', message)
        self.assertNotIn('None failed', message)

    def test_a_long_run_of_hours_already_in_the_remote_keeps_to_the_budget(self):
        # After a state that could not be read: hours already up, each found
        # with a listing of the remote, which takes 20 s here.
        for hour in range(9):
            when = at(f'2026-12-06T{hour:02d}:00:00')
            self.minutes(when, 3)
            self.place(*os.path.relpath(self.video(when), self.remote()).split('/'))
        ticks = [self.START]
        backup = self.backup()
        listing, take = backup.list_remote, backup._backfill_hour
        skipping = [False]

        def list_remote(*args, **kwargs):
            if skipping[0]:
                ticks[0] += dt.timedelta(seconds=20)
            return listing(*args, **kwargs)

        def backfill_hour(*args, **kwargs):
            skipping[0] = True
            return take(*args, **kwargs)

        backup.list_remote, backup._backfill_hour = list_remote, backfill_hour
        self.assertEqual(backup.run_cycle(self.START, clock=lambda: ticks[0]), [])
        # Three skips take the minute the interval leaves, and the cycle ends.
        self.assertEqual(self.progress()['skipped'], {'in_remote': 3})
        self.assertEqual(len(self.progress()['queue']), 9)
        self.assertEqual(self.requested(), [])
        self.assertIn('The backfill stops for this cycle after 60 s; 9 hour(s) left', self.output.getvalue())

        # The next cycle copies the open hour first, and goes on from there.
        self.minutes(at('2026-12-06T13:10:00'), 3)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:13:00')), [])
        self.assertEqual(len(self.remote_segments(at('2026-12-06T13:00:00'))), 6)
        self.assertEqual(self.progress()['skipped'], {'in_remote': 9})
        self.assertEqual(self.requested(), ['12', '09'])

    def test_the_live_backup_comes_first(self):
        backup = self.backup()
        # A cycle whose live work took past half its interval leaves none.
        backup.run_cycle(self.START, clock=lambda: self.START + dt.timedelta(seconds=61))
        self.assertEqual(self.requested(), [])
        self.assertIn('The backfill waits: this cycle has already taken 61 s', self.output.getvalue())

        # A copy that fails leaves none either.
        failing = self.backup()
        copy = failing.copy_segments

        def copy_segments(hour, camera, now):
            if hour == at('2026-12-06T13:00:00'):
                raise fb.BackupError('the remote is full')
            return copy(hour, camera, now)

        failing.copy_segments = copy_segments
        self.assertEqual(len(failing.run_cycle(at('2026-12-06T13:07:00'))), 1)
        self.assertEqual(self.requested(), [])

        # Nor does a Frigate that is not answering.
        self.frigate.mode = 'down'
        self.backup().run_cycle(at('2026-12-06T13:09:00'))
        self.assertEqual(self.requested(), [])
        self.frigate.mode = 'ok'

        # A live video that is due goes first, and the backfill gets the time
        # it leaves.
        self.backup().run_cycle(at('2026-12-06T13:11:00'))
        self.assertEqual(self.requested(), ['12', '09'])

        # While a backfilled video streams, the open hour's new segments are
        # copied every interval, so the live backup keeps its pace. The clock
        # stands still until the video starts, and then moves two minutes each
        # time it is asked.
        self.minutes(at('2026-12-06T10:30:00'), 360)  # over a megabyte of clip
        self.minutes(at('2026-12-06T13:10:00'), 3)
        start = at('2026-12-06T13:13:00')
        ticks = [start]
        streaming = [False]
        during = []

        def clock():
            if streaming[0]:
                ticks[0] += dt.timedelta(minutes=2)
            return ticks[0]

        backup = self.backup()
        stream, copy = backup.stream_clip, backup.copy_segments

        def stream_clip(*args, **kwargs):
            streaming[0] = True
            try:
                return stream(*args, **kwargs)
            finally:
                streaming[0] = False

        def copy_segments(hour, camera, now):
            if streaming[0]:
                during.append(f'{hour:%H}')
            return copy(hour, camera, now)

        backup.stream_clip, backup.copy_segments = stream_clip, copy_segments
        self.assertEqual(backup.run_cycle(start, clock=clock), [])
        self.assertEqual(self.requested(), ['12', '09', '10'])
        self.assertIn('13', during)
        self.assertEqual(len(self.remote_segments(at('2026-12-06T13:00:00'))), 6)
        # The live backup never fell behind, so nothing was raised about it.
        self.assertEqual(self.sensor()['attributes']['lag_minutes'], 0)
        self.assertIsNone(self.sensor()['attributes']['failing_since'])
        notified = {
            body['notification_id']
            for body in self.supervisor.posts('/core/api/services/persistent_notification/create')
        }
        self.assertNotIn(fb.NOTIFICATION_ID, notified)

    def test_hours_past_the_retention_are_skipped_and_the_rest_kept_as_long_as_any(self):
        self.minutes(at('2026-12-04T09:00:00'), 3)
        self.minutes(at('2026-12-05T20:00:00'), 3)
        backup = self.backup(retention_days=1)
        backup.run_cycle(self.START)
        # 2026-12-04 09:00 ended more than a day before 13:00: never uploaded.
        self.assertIn(
            'Backfill: skipped front_door 2026-12-04T09, past the retention of 1 days',
            self.output.getvalue(),
        )
        self.assertEqual(self.requested(), ['20'])
        self.assertFalse(os.path.exists(self.video(at('2026-12-04T09:00:00'))))
        self.assertTrue(os.path.exists(self.video(at('2026-12-05T20:00:00'))))
        self.assertEqual(self.progress()['skipped'], {'expired': 1})

        # The backfilled video is in the layout, so the retention deletes it
        # once it is a day older than the newest hour, like any other.
        self.minutes(at('2026-12-07T21:00:00'), 3)
        self.backup(retention_days=1).run_cycle(at('2026-12-07T21:30:00'))
        self.assertFalse(os.path.exists(self.video(at('2026-12-05T20:00:00'))))

    def videos(self):
        return [
            body for body in self.supervisor.posts('/core/api/services/persistent_notification/create')
            if body['notification_id'] == fb.VIDEO_NOTIFICATION_ID
        ]

    def test_an_hour_frigate_no_longer_tracks_goes_up_as_segments_at_once(self):
        self.frigate.untracked.add(('front_door', '2026-12-06T09'))
        self.assertEqual(self.backup().run_cycle(self.START), [])
        # No video is tried, and its segments go up in the same cycle.
        self.assertEqual(self.requested(), [])
        self.assertEqual(len(self.remote_segments(at('2026-12-06T09:00:00'))), 3)
        self.assertEqual(self.progress()['untracked'], ['front_door 2026-12-06T09'])
        self.assertEqual(self.progress()['failed'], [])
        self.assertIn(
            'Backfill: copied the 3 segment(s) of front_door 2026-12-06T09, which Frigate '
            'no longer tracks',
            self.output.getvalue(),
        )
        self.backup().run_cycle(at('2026-12-06T13:07:00'))
        self.backup().run_cycle(at('2026-12-06T13:09:00'))
        self.assertEqual(self.progress()['status'], 'finished')
        self.assertEqual(self.videos(), [])
        attributes = self.sensor()['attributes']
        self.assertEqual(attributes['backfill_hours_untracked'], 1)
        self.assertEqual(attributes['backfill_hours_failed'], 0)
        message = self.finished()[0]['message']
        self.assertIn('2 hours went up', message)
        self.assertIn(
            'Frigate no longer tracks 1 hour whose files were still on its disk', message
        )
        self.assertIn('front_door at 2026-12-06 06:00', message)
        self.assertIn('None failed.', message)

    def as_left_by_0_3_0(self, hours=('09', '10')):
        """A finished backfill as version 0.3.0 left it: `hours` in its
        failures, and named in the notification about hourly videos."""
        for minute in ('13:05', '13:07', '13:09'):
            self.backup().run_cycle(at(f'2026-12-06T{minute}:00'))
        path = os.path.join(self.data, 'state.json')
        state = self.state()
        progress = state['backfill']
        self.assertEqual(progress['status'], 'finished')
        failed = [f'front_door 2026-12-06T{hour}' for hour in hours]
        # Version 0.3.0 never wrote either.
        progress.pop('rechecked', None)
        state.pop('videos_told', None)
        progress.update(done=3 - len(failed), failed=failed, notified=True)
        state['video_trouble'] = {key: fb.BACKFILL_FAILED for key in failed}
        state['videos_notified'] = True
        with open(path, 'w', encoding='utf-8') as file:
            json.dump(state, file)
        self.supervisor.calls.clear()
        self.frigate.asked.clear()

    def test_after_the_update_hours_frigate_no_longer_tracks_are_no_failure(self):
        self.as_left_by_0_3_0(('09', '10', '11'))
        self.frigate.untracked.add(('front_door', '2026-12-06T09'))
        # Frigate has since deleted 11:00, files and all, so nothing says why
        # its video failed.
        shutil.rmtree(os.path.join(self.recordings, '2026-12-06', '11'))
        self.backup().run_cycle(at('2026-12-06T13:11:00'))
        progress = self.progress()
        self.assertEqual(progress['untracked'], ['front_door 2026-12-06T09'])
        # 10:00 is one Frigate does hold: its video really failed.
        self.assertEqual(progress['failed'], ['front_door 2026-12-06T10', 'front_door 2026-12-06T11'])
        self.assertEqual(
            self.state()['video_trouble'],
            {f'front_door 2026-12-06T{hour}': fb.BACKFILL_FAILED for hour in ('10', '11')},
        )
        # The hours left were told of before the update.
        self.assertEqual(self.videos(), [])
        # The backfill's notification is raised again, in place, as it is now.
        message = self.finished()[-1]['message']
        self.assertIn('No video could be made of 2 hours,', message)
        self.assertIn('Frigate no longer tracks 1 hour ', message)
        self.assertEqual(self.sensor()['attributes']['backfill_hours_untracked'], 1)
        self.assertEqual(self.sensor()['attributes']['backfill_hours_failed'], 2)
        # Done once.
        asked = len(self.frigate.asked)
        self.backup().run_cycle(at('2026-12-06T13:13:00'))
        self.assertEqual(len(self.frigate.asked), asked)
        self.assertEqual(len(self.finished()), 1)

    def test_after_the_update_the_video_notification_clears_by_itself(self):
        self.as_left_by_0_3_0()
        self.frigate.untracked |= {('front_door', '2026-12-06T09'), ('front_door', '2026-12-06T10')}
        # Frigate cannot answer at first, so nothing moves yet.
        self.frigate.mode = 'down'
        self.backup().run_cycle(at('2026-12-06T13:11:00'))
        self.assertEqual(len(self.progress()['failed']), 2)
        self.assertNotIn('rechecked', self.progress())
        self.frigate.mode = 'ok'
        self.backup().run_cycle(at('2026-12-06T13:13:00'))
        self.assertEqual(self.progress()['failed'], [])
        self.assertEqual(self.state()['video_trouble'], {})
        dismissed = self.supervisor.posts('/core/api/services/persistent_notification/dismiss')
        self.assertEqual(dismissed, [{'notification_id': fb.VIDEO_NOTIFICATION_ID}])
        self.assertIn('None failed.', self.finished()[-1]['message'])

    def test_after_the_update_an_hour_whose_files_are_gone_clears_by_retention(self):
        self.as_left_by_0_3_0(('09',))
        shutil.rmtree(os.path.join(self.recordings, '2026-12-06', '09'))
        self.backup().run_cycle(at('2026-12-06T13:11:00'))
        self.assertEqual(self.progress()['failed'], ['front_door 2026-12-06T09'])
        self.assertIn('front_door 2026-12-06T09', self.state()['video_trouble'])
        self.backup().run_cycle(at('2027-01-05T10:10:00'))
        self.assertEqual(self.state()['video_trouble'], {})
        self.assertIn(
            {'notification_id': fb.VIDEO_NOTIFICATION_ID},
            self.supervisor.posts('/core/api/services/persistent_notification/dismiss'),
        )

    def test_after_the_update_the_corrected_notification_does_not_wait_for_the_option(self):
        self.as_left_by_0_3_0(('09',))
        self.frigate.untracked.add(('front_door', '2026-12-06T09'))
        self.backup(backfill=False).run_cycle(at('2026-12-06T13:11:00'))
        self.assertEqual(self.progress()['untracked'], ['front_door 2026-12-06T09'])
        message = self.finished()[-1]['message']
        self.assertIn('Frigate no longer tracks 1 hour ', message)
        self.assertIn('None failed.', message)
        self.assertTrue(self.progress()['notified'])

    def test_state_from_before_the_backfill_loads(self):
        # Version 0.2.x wrote no backfill key at all.
        self.backup(backfill=False).run_cycle(self.START)
        self.assertNotIn('backfill', self.state())
        self.assertEqual(self.backup(backfill=False).run_cycle(at('2026-12-06T13:07:00')), [])
        self.assertNotIn('backfill', self.state())
        self.assertEqual(self.frigate.asked, [])

    def test_the_final_notification_in_brazilian_portuguese(self):
        self.supervisor.language = 'pt-BR'
        self.place(*os.path.relpath(self.video(at('2026-12-06T10:00:00')), self.remote()).split('/'))
        self.frigate.untracked.add(('front_door', '2026-12-06T11'))
        for minute in ('13:05', '13:07'):
            self.backup().run_cycle(at(f'2026-12-06T{minute}:00'))
        self.assertEqual(self.progress()['status'], 'finished')
        finished = self.finished()
        self.assertEqual(len(finished), 1)
        self.assertEqual(
            finished[0]['title'], 'O Frigate Backup terminou de copiar as gravações anteriores'
        )
        remote = f'test:{self.remote_root}/Frigate'
        self.assertEqual(
            finished[0]['message'],
            'O Frigate Backup terminou de copiar as gravações que o Frigate tinha de antes de '
            f'06/12/2026 às 09h. 1 hora foi enviada para {remote}, e 1 foi pulada: 1 já estava '
            'no destino. O Frigate não registra mais 1 hora cujos arquivos ainda estavam no '
            'disco. Como não dá para gerar o vídeo dela, os segmentos de 10 segundos foram '
            f'enviados para {remote}/segments: front_door em 06/12/2026 às 08h. Nenhuma falhou.',
        )

    def test_an_unexpected_error_announcing_it_does_not_end_the_cycle(self):
        self.place(*os.path.relpath(self.video(at('2026-12-06T10:00:00')), self.remote()).split('/'))
        self.frigate.untracked.add(('front_door', '2026-12-06T11'))
        for minute in ('13:05', '13:07'):
            self.backup().run_cycle(at(f'2026-12-06T{minute}:00'))
        self.assertEqual(self.progress()['status'], 'finished')
        state = self.state()
        state['backfill']['notified'] = False
        with open(os.path.join(self.data, 'state.json'), 'w', encoding='utf-8') as file:
            json.dump(state, file)
        self.minutes(at('2026-12-06T13:00:00'), 3)
        with unittest.mock.patch.object(
            fb.Backup, '_announce_backfill', side_effect=KeyError('before')
        ):
            errors = self.backup().run_cycle(at('2026-12-07T14:10:00'))
        self.assertEqual(errors, ["Rechecking and announcing the backfill: KeyError: 'before'"])
        # The steps after it ran: the retention, and the report.
        state = self.state()
        self.assertEqual(state['last_retention'], '2026-12-07')
        self.assertEqual(state['last_error'], errors[0])
        self.assertFalse(state['backfill']['notified'])
        # And the next cycle announces it.
        self.backup().run_cycle(at('2026-12-07T14:12:00'))
        self.assertTrue(self.progress()['notified'])

    def test_the_sensor_attributes(self):
        self.backup(backfill=False).run_cycle(self.START)
        self.assertEqual(
            {k: v for k, v in self.sensor()['attributes'].items() if k.startswith('backfill')},
            {
                'backfill_hours_done': None,
                'backfill_hours_failed': None,
                'backfill_hours_left': None,
                'backfill_hours_skipped': None,
                'backfill_hours_thinned': None,
                'backfill_hours_untracked': None,
                'backfill_status': 'off',
            },
        )
        self.frigate.mode = 'down'
        self.backup().run_cycle(at('2026-12-06T13:07:00'))
        self.assertEqual(self.sensor()['attributes']['backfill_status'], 'waiting')
        self.frigate.mode = 'ok'

        self.place(*os.path.relpath(self.video(at('2026-12-06T09:00:00')), self.remote()).split('/'))
        self.backup().run_cycle(at('2026-12-06T13:09:00'))
        attributes = self.sensor()['attributes']
        self.assertEqual(attributes['backfill_status'], 'running')
        self.assertEqual(attributes['backfill_hours_done'], 1)
        self.assertEqual(attributes['backfill_hours_left'], 1)
        self.assertEqual(attributes['backfill_hours_skipped'], 1)
        self.assertEqual(attributes['backfill_hours_failed'], 0)

        self.backup(backfill=False).run_cycle(at('2026-12-06T13:11:00'))
        self.assertEqual(self.sensor()['attributes']['backfill_status'], 'paused')
        self.assertEqual(self.sensor()['attributes']['backfill_hours_left'], 1)

        self.backup().run_cycle(at('2026-12-06T13:13:00'))
        attributes = self.sensor()['attributes']
        self.assertEqual(attributes['backfill_status'], 'finished')
        self.assertEqual(attributes['backfill_hours_done'], 2)
        self.assertEqual(attributes['backfill_hours_left'], 0)

    def test_an_install_from_before_takes_its_first_hour_from_the_remote(self):
        # Running since 11:00, from a version whose state did not keep it.
        self.place(*os.path.relpath(self.video(at('2026-12-06T11:00:00')), self.remote()).split('/'))
        with open(os.path.join(self.data, 'state.json'), 'w', encoding='utf-8') as file:
            json.dump({'cursor': '2026-12-06T12', 'hours': {}}, file)
        self.backup().run_cycle(self.START)
        self.assertEqual(self.state()['first_hour'], '2026-12-06T11')
        self.assertEqual(self.progress()['before'], '2026-12-06T11')
        self.assertEqual(self.progress()['queue'], ['front_door 2026-12-06T10'])
        self.assertEqual(self.requested(), ['09'])

    def test_a_first_start_remembers_its_first_hour(self):
        self.backup(backfill=False).run_cycle(self.START)
        self.assertEqual(self.state()['first_hour'], '2026-12-06T12')
        self.backup(backfill=False).run_cycle(at('2026-12-06T15:05:00'))
        self.assertEqual(self.state()['first_hour'], '2026-12-06T12')

    def old_state(self):
        # From a version whose state did not keep the first hour.
        with open(os.path.join(self.data, 'state.json'), 'w', encoding='utf-8') as file:
            json.dump({'cursor': '2026-12-06T12', 'hours': {}}, file)

    def test_an_install_from_before_keeps_its_first_hour_across_cycles(self):
        self.place(*os.path.relpath(self.video(at('2026-12-06T11:00:00')), self.remote()).split('/'))
        self.old_state()
        self.backup().run_cycle(self.START)
        self.assertTrue(os.path.exists(self.video(at('2026-12-06T09:00:00'))))
        # 09:00's video is now the oldest in the remote, and the progress is
        # lost: the first hour is still the one taken at the start.
        state = self.state()
        del state['backfill']
        with open(os.path.join(self.data, 'state.json'), 'w', encoding='utf-8') as file:
            json.dump(state, file)
        self.backup().run_cycle(at('2026-12-06T13:07:00'))
        self.assertEqual(self.state()['first_hour'], '2026-12-06T11')
        self.assertEqual(self.progress()['before'], '2026-12-06T11')
        self.assertEqual(self.progress()['skipped'], {'in_remote': 1})
        self.assertEqual(self.requested(), ['09', '10'])
        self.assertEqual(self.progress()['status'], 'finished')

    def test_an_install_from_before_with_nothing_in_the_remote_starts_at_its_cursor(self):
        self.place('notes.txt')  # not of the application's layout
        self.old_state()
        self.backup().run_cycle(self.START)
        self.assertEqual(self.state()['first_hour'], '2026-12-06T12')
        self.assertEqual(self.progress()['before'], '2026-12-06T12')
        self.assertEqual(self.progress()['queue'], ['front_door 2026-12-06T10', 'front_door 2026-12-06T11'])
        self.assertEqual(self.requested(), ['09'])

    def test_hours_across_local_midnight_take_their_local_date(self):
        # 01:00, 02:00 and 03:00 UTC are 22h and 23h of the day before in
        # São Paulo, and 00h of the day itself.
        for hour in ('01', '02', '03'):
            self.minutes(at(f'2026-12-06T{hour}:00:00'), 3)
        for minute in range(5, 17, 2):
            self.assertEqual(self.backup().run_cycle(at(f'2026-12-06T13:{minute:02d}:00')), [])
        self.assertEqual(self.progress()['status'], 'finished')
        for parts in (('2026-12-05', '22h.mp4'), ('2026-12-05', '23h.mp4'), ('2026-12-06', '00h.mp4')):
            self.assertTrue(os.path.exists(self.remote('front_door', *parts)), parts)


class RealSegments(BackupTest):
    """An hour of segments ffmpeg made, as Frigate records them."""

    THIRTEEN = at('2026-12-06T13:00:00')

    def setUp(self):
        super().setUp()
        for name in ('FRIGATE_BACKUP_FONT', 'FRIGATE_BACKUP_FFPROBE'):
            if name in os.environ:
                self.environ[name] = os.environ[name]

    @classmethod
    def setUpClass(cls):
        """One real segment, as Frigate records one."""
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, 'segment.mp4')
            subprocess.run(
                [
                    'ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc=size=640x360:rate=10',
                    '-t', '10', '-c:v', 'libx264', '-g', '10', '-pix_fmt', 'yuv420p',
                    '-movflags', '+faststart', path,
                ],
                check=True,
            )
            with open(path, 'rb') as file:
                cls.real = file.read()

    def recorded(self, hour, count, empty=(), camera='front_door'):
        """`count` segments from the start of an hour, those whose place is in
        `empty` holding nothing."""
        for i in range(count):
            when = hour + dt.timedelta(seconds=10 * i)
            path = self.segment(when, camera, size=0)
            if i not in empty:
                with open(path, 'wb') as file:
                    file.write(self.real)
                stamp = (when + dt.timedelta(seconds=10)).timestamp()
                os.utime(path, (stamp, stamp))

    def seconds(self, path):
        parser = fb.Mp4Duration()
        with open(path, 'rb') as file:
            parser.feed(file.read())
        return parser.seconds()

    def refused(self, message, kept):
        """Runs the cycle that makes the video of 13:00, which has to refuse it
        and leave every segment in the remote."""
        errors = self.backup().run_cycle(at('2026-12-06T14:10:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn(message, errors[0])
        self.assertFalse(os.path.exists(self.video(self.THIRTEEN)))
        self.assertFalse(os.path.exists(self.video(self.THIRTEEN) + fb.PARTIAL))
        self.assertEqual(len(self.remote_segments(self.THIRTEEN)), kept)

    def local(self, name):
        return os.path.join(self.recordings, '2026-12-06', '13', 'front_door', name)

    def gut(self, path):
        """Cuts a segment off after its header, which still tells its length."""
        stat = os.stat(path)
        with open(path, 'rb') as file:
            start = file.read().index(b'mdat') + 4
        os.truncate(path, start)
        os.utime(path, (stat.st_mtime, stat.st_mtime))


class EmptySegments(RealSegments):
    """Frigate or the host stopping abruptly leaves segments of 0 bytes, which
    Frigate's clip ends at."""

    KEY = 'front_door 2026-12-06T13'

    def left_by_0_4_1(self, why=fb.GAVE_UP):
        """The hour as version 0.4.1 left it: its segments in the remote, the
        empty ones too, given up on."""
        for name, size in self.frigate.sizes('front_door', self.THIRTEEN):
            self.place(
                'segments', '2026-12-06', '13', 'front_door', name,
                body=self.real if size else b'',
            )
        with open(os.path.join(self.data, 'state.json'), 'w', encoding='utf-8') as file:
            json.dump(
                {
                    'cursor': '2026-12-08T09',
                    'hours': {},
                    'video_trouble': {self.KEY: why},
                    'videos_notified': True,
                },
                file,
            )

    def test_an_hour_with_empty_segments_gets_a_video_of_the_rest(self):
        self.recorded(self.THIRTEEN, 30, empty=(10, 11, 12, 20))
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:30:00')), [])
        # The empty ones do not go up.
        self.assertEqual(len(self.remote_segments(self.THIRTEEN)), 26)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 260, delta=3)
        self.assertEqual(self.remote_segments(self.THIRTEEN), [])
        # Made here, not by Frigate, whose clip would have stopped at 100 s.
        self.assertEqual(self.frigate.requests, [])
        self.assertIn('joined here from the 26 that hold footage', self.output.getvalue())

    def test_an_hour_without_empty_segments_is_still_frigates_clip(self):
        self.recorded(self.THIRTEEN, 12)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertEqual(len(self.frigate.requests), 1)
        self.assertNotIn('joined here', self.output.getvalue())

    def test_an_empty_segment_at_the_end_of_the_hour_before(self):
        # Frigate's clip of 13:00 starts with it, and is empty.
        self.segment(at('2026-12-06T12:59:55'), size=0)
        self.recorded(self.THIRTEEN, 12)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 120, delta=2)
        self.assertEqual(self.frigate.requests, [])

    def test_an_hour_of_nothing_but_empty_segments_is_no_footage(self):
        self.recorded(self.THIRTEEN, 3, empty=(0, 1, 2))
        for now in ('2026-12-06T13:30:00', '2026-12-06T14:10:00'):
            self.assertEqual(self.backup().run_cycle(at(now)), [])
        self.assertEqual(self.remote_segments(self.THIRTEEN), [])
        self.assertEqual(self.state()['hours'], {})
        self.assertEqual(self.sensor()['attributes']['newest_segment'], {})

    def test_empty_segments_already_in_the_remote_do_not_count(self):
        # Copied by 0.4.1 while the hour was open.
        self.recorded(self.THIRTEEN, 12, empty=(5,))
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.place('segments', '2026-12-06', '13', 'front_door', '00.50.mp4', body=b'')
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 110, delta=2)
        self.assertEqual(self.remote_segments(self.THIRTEEN), [])

    def test_a_segment_that_cannot_be_read_costs_no_segments(self):
        # Not empty, but no video either, and the last, so that what comes
        # before it is long and big enough to pass the checks.
        self.recorded(self.THIRTEEN, 30, empty=(10,))
        self.segment(self.THIRTEEN + dt.timedelta(seconds=300), size=100)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        errors = self.backup().run_cycle(at('2026-12-06T14:10:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('1 segment(s) of front_door 2026-12-06T13 cannot be read', errors[0])
        self.assertFalse(os.path.exists(self.video(self.THIRTEEN)))
        self.assertFalse(os.path.exists(self.video(self.THIRTEEN) + fb.PARTIAL))
        self.assertEqual(len(self.remote_segments(self.THIRTEEN)), 30)

    def test_a_skipped_segment_is_refused_whatever_ffmpeg_says(self):
        # One in 59, so every other check passes.
        self.recorded(self.THIRTEEN, 60, empty=(10,))
        self.gut(self.local('09.50.mp4'))
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        # A version of ffmpeg whose errors look like nothing known.
        with unittest.mock.patch.object(fb.JoinedSegments, 'HARMLESS', re.compile('')):
            self.refused('it lasts 580 s, against about 590 s', kept=59)

    def test_a_segment_cut_short_is_refused(self):
        self.recorded(self.THIRTEEN, 60, empty=(10,))
        self.gut(self.local('09.50.mp4'))
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.refused('ffmpeg could not join the segments: it exited with code 0', kept=59)

    def test_segments_emptied_after_they_were_copied_are_kept(self):
        self.recorded(self.THIRTEEN, 60)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.recorded(self.THIRTEEN, 60, empty=(20, 21, 22, 23))
        self.refused('4 segment(s) of front_door 2026-12-06T13 are no longer', kept=60)
        # And for good once the hour is given up on.
        self.backup().run_cycle(at('2026-12-07T14:10:00'))
        self.assertEqual(self.state()['video_trouble'], {self.KEY: fb.GAVE_UP})
        self.assertEqual(len(self.remote_segments(self.THIRTEEN)), 60)

    def test_segments_deleted_after_they_were_copied_are_left_out(self):
        self.recorded(self.THIRTEEN, 60, empty=(10,))
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        for name in ('00.00.mp4', '00.10.mp4', '03.00.mp4', '04.00.mp4', '05.00.mp4'):
            os.unlink(self.local(name))
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 540, delta=1)
        self.assertEqual(
            self.remote_segments(self.THIRTEEN),
            ['00.00.mp4', '00.10.mp4', '03.00.mp4', '04.00.mp4', '05.00.mp4'],
        )

    def test_a_segment_that_runs_into_the_hour_is_in_its_video(self):
        # Frigate's clip of 12:00 ends at the hour, 4 s into this one.
        self.recorded(at('2026-12-06T12:59:56'), 1)
        self.recorded(at('2026-12-06T13:00:06'), 12, empty=(5,))
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 116, delta=1.5)
        self.assertEqual(self.frigate.requests, [])

    def test_a_segment_that_ends_with_the_hour_before_is_not(self):
        self.recorded(at('2026-12-06T12:59:50'), 1)
        self.recorded(self.THIRTEEN, 12, empty=(5,))
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 110, delta=0.5)

    def test_what_ffmpeg_gets_wrong_is_an_error(self):
        """Against the ffmpeg of the image, whose messages these are."""
        folder = os.path.join(self.root, 'pieces')
        os.mkdir(folder)
        for codec, options in (
            ('libx264', ['-bf', '3']),
            # Each segment's first timestamp comes before the last of the one
            # before it, which ffmpeg puts right.
            ('libx265', ['-x265-params', 'log-level=none:bframes=3:keyint=20']),
        ):
            source = os.path.join(folder, codec + '-%d.mp4')
            subprocess.run(
                [
                    'ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc=size=320x180:rate=10',
                    '-t', '12', '-c:v', codec, '-preset', 'ultrafast', '-g', '20', *options,
                    '-pix_fmt', 'yuv420p', '-f', 'segment', '-segment_time', '4',
                    '-segment_format', 'mp4', '-segment_format_options', 'movflags=+faststart',
                    '-reset_timestamps', '1', source,
                ],
                check=True,
            )
            paths = [source % i for i in range(3)]

            pieces = [fb.Piece.of(path) for path in paths]

            def joined():
                data = b''
                with fb.JoinedSegments('ffmpeg', pieces) as clip:
                    while chunk := clip.read(1 << 16):
                        data += chunk
                parser = fb.Mp4Duration()
                parser.feed(data)
                return parser.seconds()

            with self.subTest(codec=codec, segments='whole'):
                length, margin = fb.joined_seconds(pieces)
                self.assertAlmostEqual(joined(), length, delta=0.4)
                self.assertGreater(margin, 1)
            with open(paths[1], 'rb') as file:
                whole = file.read()
            media = whole.index(b'mdat') + 4
            for kind, body in (
                ('empty', b''),
                ('half', whole[: (media + len(whole)) // 2]),
                ('header', whole[:media]),
                ('random', os.urandom(2000)),
                ('absent', None),
            ):
                if body is None:
                    os.unlink(paths[1])
                else:
                    with open(paths[1], 'wb') as file:
                        file.write(body)
                with self.subTest(codec=codec, segments=kind):
                    self.assertRaisesRegex(fb.BackupError, 'could not join', joined)

    def test_the_length_of_a_joined_video(self):
        path = os.path.join(self.root, 'piece.mp4')
        with open(path, 'wb') as file:
            file.write(self.real)
        piece = fb.Piece.of(path)
        self.assertAlmostEqual(piece.seconds, 10, delta=0.1)
        self.assertIsNone(fb.Piece.of(os.path.join(self.root, 'absent.mp4')))
        with open(path, 'wb') as file:
            file.write(os.urandom(500))
        self.assertIsNone(fb.Piece.of(path))
        pieces = [piece._replace(inpoint=6), piece, piece._replace(seconds=2.0, video=1.9)]
        length, margin = fb.joined_seconds(pieces)
        self.assertAlmostEqual(length, 4 + 10 + 1.9, delta=0.2)
        # Less than any of the three.
        self.assertAlmostEqual(margin, 0.95)

    def test_without_ffmpeg_the_segments_are_kept(self):
        self.environ['FRIGATE_BACKUP_FFMPEG'] = os.path.join(self.root, 'missing')
        self.recorded(self.THIRTEEN, 12, empty=(5,))
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        errors = self.backup().run_cycle(at('2026-12-06T14:10:00'))
        self.assertIn('Could not run ffmpeg', errors[0])
        self.assertEqual(len(self.remote_segments(self.THIRTEEN)), 11)

    def test_a_backfilled_hour_with_empty_segments(self):
        nine, ten = at('2026-12-06T09:00:00'), at('2026-12-06T10:00:00')
        self.recorded(nine, 12, empty=(4, 5))
        # Nothing but empty ones, so there is no hour to back up.
        self.recorded(ten, 2, empty=(0, 1))
        self.assertEqual(self.backup(backfill=True).run_cycle(at('2026-12-06T13:05:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(nine)), 100, delta=2)
        progress = self.state()['backfill']
        self.assertEqual((progress['status'], progress['done']), ('finished', 1))
        self.assertEqual(progress['skipped'], {})

    def test_an_hour_given_up_on_before_the_update_is_tried_again(self):
        self.recorded(self.THIRTEEN, 30, empty=(10, 11))
        self.left_by_0_4_1()
        self.assertEqual(self.backup().run_cycle(at('2026-12-08T10:05:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 280, delta=3)
        self.assertEqual(self.remote_segments(self.THIRTEEN), [])
        state = self.state()
        self.assertEqual((state['video_trouble'], state['rejoin']), ({}, {}))
        # The live backup's place is untouched.
        self.assertEqual(state['cursor'], '2026-12-08T09')
        dismissed = self.supervisor.posts('/core/api/services/persistent_notification/dismiss')
        self.assertEqual(dismissed, [{'notification_id': fb.VIDEO_NOTIFICATION_ID}])

    def test_a_stop_during_that_try_picks_up_from_there(self):
        self.recorded(self.THIRTEEN, 12, empty=(5,))
        # An hour since, whose video was made long ago.
        self.recorded(at('2026-12-06T15:00:00'), 3)
        self.left_by_0_4_1()
        backup = self.backup()

        def stream_clip(*args, **kwargs):
            backup.stopping = True
            raise fb.Stopped()

        backup.stream_clip = stream_clip
        backup.run_cycle(at('2026-12-08T10:05:00'))
        self.assertEqual(self.backup().run_cycle(at('2026-12-08T10:07:00')), [])
        self.assertTrue(os.path.exists(self.video(self.THIRTEEN)))
        self.assertFalse(os.path.exists(self.video(at('2026-12-06T15:00:00'))))

    def test_an_hour_frigate_thinned_since_gets_a_video_of_the_rest(self):
        self.recorded(self.THIRTEEN, 30, empty=(10,))
        self.left_by_0_4_1()
        os.unlink(self.local('00.30.mp4'))
        self.assertEqual(self.backup().run_cycle(at('2026-12-08T10:05:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 280, delta=1)
        self.assertEqual(self.remote_segments(self.THIRTEEN), ['00.30.mp4'])
        self.assertEqual(self.state()['video_trouble'], {})
        self.assertEqual(self.state()['rejoin'], {})

    def test_that_try_ends_after_three_failures(self):
        self.recorded(self.THIRTEEN, 12, empty=(5,))
        self.left_by_0_4_1()
        self.environ['FRIGATE_BACKUP_FFMPEG'] = os.path.join(self.root, 'missing')
        # Six hours apart, so that a remote out of reach for a while does not
        # use them up.
        errors = [
            len(self.backup().run_cycle(at(f'2026-12-08T{time_}:00')))
            for time_ in ('10:01', '10:03', '15:59', '16:02', '16:04', '22:03', '23:59')
        ]
        self.assertEqual(errors, [1, 0, 0, 1, 0, 1, 0])
        self.assertEqual(len(self.remote_segments(self.THIRTEEN)), 12)
        self.assertEqual(self.state()['video_trouble'], {self.KEY: fb.GAVE_UP})

    def test_an_hour_given_up_on_for_another_reason_is_not_tried(self):
        self.recorded(self.THIRTEEN, 12)
        self.left_by_0_4_1()
        self.assertEqual(self.backup().run_cycle(at('2026-12-08T10:05:00')), [])
        self.assertEqual(self.frigate.requests, [])
        self.assertEqual(len(self.remote_segments(self.THIRTEEN)), 12)


class MissingFootage(RealSegments):
    """A stretch with no footage, of a camera that records all the time, shows
    as a card, so that the video keeps the clock."""

    CONTINUOUS = {'record': {'enabled': True, 'continuous': {'days': 7}}}

    def setUp(self):
        super().setUp()
        self.frigate.configs = {'front_door': self.CONTINUOUS}

    def between(self, start, end, hour=None):
        """Segments from one minute of an hour to another."""
        begin = (hour or self.THIRTEEN) + dt.timedelta(minutes=start)
        self.recorded(begin, round((end - start) * 6))

    def recording_on(self):
        """The camera is recording again once the hour is over."""
        self.between(0, 5, self.THIRTEEN + dt.timedelta(hours=1))

    def brightness(self, path, second):
        """How bright the picture is on average, from 0 to 255: the footage is
        a test pattern, and a card is nearly all black."""
        frame = subprocess.run(
            [
                'ffmpeg', '-v', 'error', '-ss', str(second), '-i', path, '-frames:v', '1',
                '-vf', 'scale=64:36', '-pix_fmt', 'gray', '-f', 'rawvideo', '-',
            ],
            check=True, capture_output=True,
        )
        self.assertEqual(frame.stderr, b'')
        return sum(frame.stdout) / len(frame.stdout)

    def assert_shows(self, footage=(), cards=()):
        """What the video of 13:00 shows at some seconds of the hour."""
        video = self.video(self.THIRTEEN)
        for second in footage:
            self.assertGreater(self.brightness(video, second), 60, second)
        for second in cards:
            light = self.brightness(video, second)
            self.assertLess(light, 10, second)
            # The text.
            self.assertGreater(light, 0.3, second)

    def assert_plays(self, path):
        played = subprocess.run(
            [
                'ffmpeg', '-v', 'error', '-i', path, '-fps_mode', 'passthrough',
                # Its own times, and not those of the rate ffmpeg guesses, which
                # is the card's when it comes first.
                '-enc_time_base', 'demux', '-f', 'null', '-',
            ],
            capture_output=True, text=True,
        )
        self.assertEqual((played.returncode, played.stderr), (0, ''))

    def run_at(self, *times, errors=0):
        for time_ in times:
            found = self.backup().run_cycle(at(time_))
            self.assertEqual(len(found), errors, found)

    def test_a_gap_in_the_hour_is_a_card(self):
        # Nothing at all from 13:33 to 13:35, and empty segments for a minute.
        self.between(0, 33)
        self.between(35, 60)
        for i in range(6):
            self.segment(self.THIRTEEN + dt.timedelta(minutes=50, seconds=10 * i), size=0)
        self.recording_on()
        self.run_at('2026-12-06T14:10:00')
        video = self.video(self.THIRTEEN)
        self.assertAlmostEqual(self.seconds(video), 3600, delta=2)
        self.assert_shows(
            footage=(5, 33 * 60 - 5, 35 * 60 + 2, 50 * 60 - 5, 51 * 60 + 2, 3590),
            cards=(33 * 60 + 5, 34 * 60, 35 * 60 - 3, 50 * 60 + 30),
        )
        self.assert_plays(video)
        self.assertEqual(self.frigate.requests, [])
        self.assertEqual(self.remote_segments(self.THIRTEEN), [])
        self.assertIn('has 2 gap(s) without footage, 180 s in all', self.output.getvalue())

    def test_the_start_and_the_end_of_an_hour_are_cards(self):
        self.between(10, 50)
        self.recording_on()
        self.run_at('2026-12-06T14:10:00')
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 3600, delta=2)
        self.assert_shows(footage=(605, 2990), cards=(5, 590, 3010, 3590))

    def test_an_hour_without_a_gap_is_frigates_clip(self):
        # Every segment late by up to a few seconds.
        for i in range(360):
            self.recorded(self.THIRTEEN + dt.timedelta(seconds=10 * i + i % 6), 1)
        self.recording_on()
        backup = self.backup()
        with unittest.mock.patch.object(backup, 'run_tool', side_effect=AssertionError):
            self.assertEqual(backup.run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertEqual(self.frigate.requests, [('front_door', int(self.THIRTEEN.timestamp()))])
        self.assertEqual(self.remote_segments(self.THIRTEEN), [])

    def test_an_hour_without_footage_has_no_video(self):
        self.recorded(self.THIRTEEN, 3, empty=(0, 1, 2))
        self.recording_on()
        self.run_at('2026-12-06T14:10:00')
        self.assertFalse(os.path.exists(self.video(self.THIRTEEN)))

    def test_a_camera_that_records_on_motion_has_no_cards(self):
        self.frigate.configs = {
            'front_door': {'record': {'enabled': True, 'motion': {'days': 7}}}
        }
        self.between(0, 5)
        self.between(20, 22)
        self.run_at('2026-12-06T14:10:00')
        self.assertEqual(len(self.frigate.requests), 1)

    def test_an_hour_frigate_has_begun_to_delete_has_no_cards(self):
        backup = self.backup()
        backup.load_frigate_cameras(at('2026-12-13T14:10:00'))
        for hour, expected in (('T14:00:00', False), ('T16:00:00', False), ('T17:00:00', True)):
            self.assertEqual(
                backup.expects_footage(
                    at('2026-12-06' + hour), 'front_door', at('2026-12-13T14:10:00')
                ),
                expected,
            )

    def test_segments_that_arrive_late_are_waited_for(self):
        self.between(0, 33)
        self.between(35, 60)
        self.recording_on()
        # One of them only now.
        late = self.THIRTEEN + dt.timedelta(minutes=59, seconds=50)
        self.segment(late, written=at('2026-12-06T14:08:00'), size=0)
        with open(self.local('59.50.mp4'), 'wb') as file:
            file.write(self.real)
        stamp = at('2026-12-06T14:08:00').timestamp()
        os.utime(self.local('59.50.mp4'), (stamp, stamp))
        self.run_at('2026-12-06T14:10:00')
        self.assertFalse(os.path.exists(self.video(self.THIRTEEN)))
        self.assertIn('segments of it are still arriving', self.output.getvalue())
        # The rest come, and there is no gap after all.
        self.between(33, 35)
        self.run_at('2026-12-06T14:20:00')
        self.assertEqual(len(self.frigate.requests), 1)

    def test_a_frigate_that_has_just_started_is_waited_for(self):
        self.between(0, 33)
        self.recording_on()
        for uptime, why in ((None, 'Frigate is not answering'), (60, 'Frigate has only just')):
            self.frigate.uptime = uptime
            self.run_at('2026-12-06T14:10:00')
            self.assertFalse(os.path.exists(self.video(self.THIRTEEN)))
            self.assertIn(why, self.output.getvalue())
        self.assertEqual(self.state()['hours'][EmptySegments.KEY]['status'], 'pending')
        self.frigate.uptime = 700
        self.run_at('2026-12-06T14:21:00')
        self.assert_shows(footage=(5,), cards=(3000,))

    def test_that_wait_ends_without_a_card(self):
        self.between(0, 33)
        self.recording_on()
        self.frigate.uptime = None
        self.run_at('2026-12-06T14:10:00', '2026-12-06T20:08:00')
        self.assertFalse(os.path.exists(self.video(self.THIRTEEN)))
        self.run_at('2026-12-06T20:12:00')
        self.assertTrue(os.path.exists(self.video(self.THIRTEEN)))
        self.assertIn('are left out of its video, as Frigate is not', self.output.getvalue())

    def test_an_outage_of_many_hours_is_a_card(self):
        # Everything goes off at 13:30 and comes back at 20:40.
        self.between(0, 30)
        self.run_at('2026-12-06T13:30:20')
        self.between(40, 60, at('2026-12-06T20:00:00'))
        self.frigate.uptime = 60
        self.run_at('2026-12-06T20:41:00')
        self.assertFalse(os.path.exists(self.video(self.THIRTEEN)))
        self.frigate.uptime = 720
        self.run_at('2026-12-06T20:52:00')
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 3600, delta=2)
        self.assert_shows(footage=(5, 1790), cards=(1810, 3590))

    def test_a_full_disk_costs_the_cards_and_not_the_video(self):
        full = OSError(errno.ENOSPC, 'No space left on device')

        def no_text(path, mode='r', *args, **kwargs):
            if 'cards-' in str(path) and 'w' in mode:
                raise full
            return open(path, mode, *args, **kwargs)

        for name, patch in (
            ('the text', unittest.mock.patch.object(fb, 'open', no_text, create=True)),
            ('the folder', unittest.mock.patch.object(
                fb.tempfile, 'TemporaryDirectory', side_effect=full
            )),
            ('the wait', unittest.mock.patch.object(fb.Backup, 'gaps', side_effect=full)),
        ):
            with self.subTest(name):
                self.setUp()
                self.between(0, 33)
                self.between(35, 60)
                self.recording_on()
                with patch:
                    self.run_at('2026-12-06T14:10:00')
                self.assertTrue(os.path.exists(self.video(self.THIRTEEN)))
                self.assertEqual(len(self.frigate.requests), 1)
                self.assertEqual(self.remote_segments(self.THIRTEEN), [])
                self.assertIn('No space left on device', self.output.getvalue())

    def test_an_hour_without_a_gap_needs_no_folder(self):
        self.between(0, 60)
        self.recording_on()
        with unittest.mock.patch.object(
            fb.tempfile, 'TemporaryDirectory', side_effect=AssertionError
        ):
            self.run_at('2026-12-06T14:10:00')
        self.assertTrue(os.path.exists(self.video(self.THIRTEEN)))
        self.assertNotIn('left out', self.output.getvalue())

    def test_a_remote_that_fails_costs_no_cards(self):
        self.between(0, 33)
        self.recording_on()
        with unittest.mock.patch.object(
            fb.Backup, 'try_video', side_effect=fb.BackupError('rclone rcat failed')
        ) as tried:
            self.run_at('2026-12-06T14:10:00', errors=1)
        self.assertEqual(tried.call_count, 1)
        self.run_at('2026-12-06T14:13:00')
        self.assert_shows(footage=(5,), cards=(3000,))

    def test_new_segments_are_copied_between_cards(self):
        for minute in range(0, 60, 10):
            self.between(minute, minute + 5)
        self.recording_on()
        backup = self.backup()
        clock = [at('2026-12-06T14:10:00')]
        make, seen = backup.make_card, []

        def slow(*args):
            # Each takes three minutes, and a segment is recorded meanwhile.
            self.segment(clock[0], size=1000)
            clock[0] += dt.timedelta(minutes=3)
            seen.append(len(self.remote_segments(at('2026-12-06T14:00:00'))))
            return make(*args)

        backup.make_card = slow
        self.assertEqual(backup.run_cycle(clock[0], lambda: clock[0]), [])
        # The 30 of the first five minutes, and one more after each card.
        self.assertEqual(seen, [30, 31, 32, 33, 34, 35])
        self.assert_shows(footage=(5, 605), cards=(305, 3590))

    def test_what_the_cards_take_up_is_no_footage(self):
        backup = self.backup()
        pieces = []
        for name, size, seconds, card in (('one', 1000, 10, ''), ('two', 500, 50, 'h264')):
            path = os.path.join(self.root, name)
            with open(path, 'wb') as file:
                file.write(b'x' * size)
            pieces.append(fb.Piece(path, seconds, seconds, card=card))
        # As long as it should be, with 700 of the 1000 bytes of footage.
        backup.stream_clip = lambda *args, **kwargs: (1200, 60)
        backup.list_remote = lambda folder: {'13h.mp4.partial': 1200}
        backup.discard = lambda path: None
        with self.assertRaisesRegex(fb.Unfit, 'it is 700 bytes, against 1000'):
            backup.try_video(
                self.THIRTEEN, 'front_door', 'gdrive:a/13h.mp4.partial', {'00.00.mp4': 1000},
                (), None, pieces,
            )

    def test_a_card_that_cannot_be_made_leaves_the_gap_out(self):
        self.environ['FRIGATE_BACKUP_FFPROBE'] = os.path.join(self.root, 'missing')
        self.recorded(self.THIRTEEN, 200, empty=(10, 11, 12))
        self.recording_on()
        self.run_at('2026-12-06T14:10:00')
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 1970, delta=2)
        self.assertIn('no card could be made for it', self.output.getvalue())

    def test_a_video_that_cards_break_is_made_without_them(self):
        self.recorded(self.THIRTEEN, 200, empty=(10, 11, 12))
        self.recording_on()
        real = fb.JoinedSegments

        def broken(ffmpeg, pieces):
            # As when ffmpeg cannot read what it was given.
            if any(piece.card for piece in pieces):
                pieces = [*pieces, pieces[0]._replace(path=os.path.join(self.root, 'absent'))]
            return real(ffmpeg, pieces)

        with unittest.mock.patch.object(fb, 'JoinedSegments', broken):
            self.run_at('2026-12-06T14:10:00')
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 1970, delta=2)
        self.assertIn('with its gaps as cards did not work', self.output.getvalue())

    def test_a_card_does_not_make_up_for_missing_footage(self):
        # A segment without its footage, in half an hour that a card pads out.
        self.recorded(self.THIRTEEN, 180, empty=(10,))
        self.gut(self.local('29.50.mp4'))
        self.recording_on()
        self.backup().run_cycle(at('2026-12-06T14:01:00'))
        with unittest.mock.patch.object(fb.JoinedSegments, 'HARMLESS', re.compile('')):
            errors = self.backup().run_cycle(at('2026-12-06T14:10:00'))
        self.assertEqual(len(errors), 1)
        self.assertIn('was not accepted', errors[0])
        self.assertIn('with its gaps as cards did not work', self.output.getvalue())
        self.assertFalse(os.path.exists(self.video(self.THIRTEEN)))
        self.assertEqual(len(self.remote_segments(self.THIRTEEN)), 179)

    def test_no_card_when_the_remote_has_the_footage(self):
        self.between(0, 60)
        self.run_at('2026-12-06T14:01:00')
        for i in range(12):
            os.unlink(self.local(f'{33 + i // 6}.{i % 6}0.mp4'))
        self.recording_on()
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 3480, delta=2)
        self.assertEqual(len(self.remote_segments(self.THIRTEEN)), 12)
        self.assertNotIn('without footage', self.output.getvalue())

    def test_a_card_never_stands_where_the_hour_before_reaches(self):
        before = at('2026-12-06T12:59:56')
        self.recorded(before, 1)
        self.between(5, 60)
        backup = self.backup()
        now = at('2026-12-06T14:10:00')
        backup.load_frigate_cameras(now)

        def gaps():
            held = {n: s for n, (s, _) in backup.local_segments(self.THIRTEEN, 'front_door', now).items()}
            pieces = backup.pieces(self.THIRTEEN, 'front_door', held, held, now)
            return backup.gaps(self.THIRTEEN, 'front_door', now, pieces)

        self.assertEqual(gaps(), [(6, 300)])
        # One that cannot be read may have reached as far as 20 s in.
        path = os.path.join(self.recordings, '2026-12-06', '12', 'front_door', '59.56.mp4')
        with open(path, 'wb') as file:
            file.write(b'x' * 100)
        os.utime(path, (before.timestamp(), before.timestamp()))
        self.assertEqual(gaps(), [(20, 300)])
        # So may one emptied after it was copied, but not one that never held
        # anything.
        self.segment(before, size=0)
        self.assertEqual(gaps(), [(0, 300)])
        self.place('segments', '2026-12-06', '12', 'front_door', '59.56.mp4', body=b'x' * 100)
        self.assertEqual(gaps(), [(20, 300)])

    def test_a_backfilled_hour_has_cards_too(self):
        nine = at('2026-12-06T09:00:00')
        self.between(0, 20, nine)
        self.between(30, 60, nine)
        self.between(0, 5, self.THIRTEEN)
        backup = self.backup(backfill=True)
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:05:30')), [])
        self.assertAlmostEqual(self.seconds(self.video(nine)), 3600, delta=2)
        self.assertLess(self.brightness(self.video(nine), 1500), 10)

    def test_the_text_follows_home_assistants_language(self):
        zone = zoneinfo.ZoneInfo(ZONE)
        # ffmpeg takes any other font when this one is not there.
        self.assertTrue(os.path.isfile(self.backup().settings.font))
        for language, what in (('en', 'Missing footage'), ('pt-BR', 'Sem gravação')):
            self.supervisor.language = language
            backup = self.backup()
            for ends, when in (
                ((1980, 2100), '10:33–10:35'),
                ((3000, 3600), '10:50–11:00'),
                ((1980, 2000), '10:33:00–10:33:20'),
            ):
                self.assertEqual(backup.card_text(self.THIRTEEN, *ends, zone), (what, when))

    # H.265 whose parameter sets are in the header of each file alone.
    HEADER_ONLY = [
        '-c:v', 'libx265', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p',
        '-x265-params', 'log-level=none:open-gop=0:bframes=0',
    ]

    def starts_with_a_gap(self):
        """The first ten minutes of 13:00 missing, in H.265."""
        path = os.path.join(self.root, 'h265.mp4')
        subprocess.run(
            [
                'ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc=size=640x360:rate=10',
                '-t', '10', '-g', '10', *self.HEADER_ONLY, '-movflags', '+faststart', path,
            ],
            check=True,
        )
        with open(path, 'rb') as file:
            self.real = file.read()
        self.between(10, 60)
        self.recording_on()

    def test_footage_after_a_card_at_the_start_is_not_lost(self):
        self.starts_with_a_gap()
        self.run_at('2026-12-06T14:10:00')
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 3600, delta=2)
        self.assert_shows(footage=(601, 1200, 3590), cards=(5, 590))
        self.assert_plays(self.video(self.THIRTEEN))

    def test_a_card_that_would_cost_the_footage_after_it_is_left_out(self):
        self.starts_with_a_gap()
        with unittest.mock.patch.object(fb.JoinedSegments, 'header', staticmethod(lambda pieces: '')):
            self.run_at('2026-12-06T14:10:00')
        self.assertIn('the footage after it could not be decoded', self.output.getvalue())
        # Without its only card, the hour is Frigate's own clip.
        self.assertEqual(len(self.frigate.requests), 1)
        self.assertTrue(os.path.exists(self.video(self.THIRTEEN)))

    def test_cards_join_footage_of_every_kind(self):
        x264 = ['-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p']
        x265 = ['-c:v', 'libx265', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', '-x265-params']
        # Its parameter sets are in the header of each file alone.
        closed = 'log-level=none:open-gop=0:bframes=0'
        aac = ['-c:a', 'aac', '-ac', '1']
        backup = self.backup()
        for name, size, options, refused in (
            ('H.264, no sound', '640x480', [*x264, '-an'], None),
            ('H.264 with B-frames and sound', '706x578', [*x264, '-bf', '3', *aac], None),
            ('H.264, full range', '640x360', [*x264, '-pix_fmt', 'yuvj420p', *aac], None),
            ('H.264, upright', '360x640', [*x264, *aac], None),
            # Only its very first keyframe, which is cut off below, is an IDR.
            ('H.264 without IDR keyframes', '640x360',
             [*x264, '-x264-params', 'open-gop=1:bframes=2', '-an'], None),
            ('H.265 with sound', '640x360', [*self.HEADER_ONLY, *aac], None),
            ('H.265 with its parameters in the stream', '640x360',
             [*x265, closed + ':repeat-headers=1', '-an'], None),
            ('H.265 for Apple', '640x360', [*x265, closed, '-tag:v', 'hvc1', '-an'], 'hvc1'),
            ('other sound', '640x360', [*x264, '-c:a', 'libopus'], 'its sound is opus'),
            ('other colours', '640x360', [*x264, '-pix_fmt', 'yuv422p', '-an'], 'High 4:2:2'),
        ):
            with self.subTest(name):
                source = os.path.join(self.root, 'kind%d.mp4')
                subprocess.run(
                    [
                        'ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i',
                        f'testsrc=size={size}:rate=10', '-f', 'lavfi', '-i', 'sine=r=16000',
                        '-t', '12', '-g', '10', *options, '-f', 'segment', '-segment_time', '4',
                        '-segment_format', 'mp4', '-segment_format_options', 'movflags=+faststart',
                        '-reset_timestamps', '1', source,
                    ],
                    check=True,
                )
                one, two = fb.Piece.of(source % 1), fb.Piece.of(source % 2)
                path = os.path.join(self.root, 'card.mp4')

                def card():
                    codec = backup.make_card(one, two, path, 31.5, ('Missing footage', '13:33–13:35'))
                    return fb.Piece(path, 31.5, 31.5, card=codec)

                if refused:
                    self.assertRaisesRegex(fb.BackupError, refused, card)
                    continue
                footage = {what for piece in (one, two) for _, what in backup.pictures(piece.path)}
                for first in (False, True):
                    pieces = [card(), one, two] if first else [one, card(), two]
                    backup.check_card(None if first else one, *pieces[0 if first else 1:][:2])
                    video = os.path.join(self.root, 'joined.mp4')
                    with fb.JoinedSegments('ffmpeg', pieces) as clip, open(video, 'wb') as file:
                        while chunk := clip.read(1 << 16):
                            file.write(chunk)
                    self.assertAlmostEqual(
                        self.seconds(video), fb.joined_seconds(pieces)[0], delta=0.3
                    )
                    shown = {what for _, what in backup.pictures(video)}
                    if 'without IDR' in name:
                        # ffmpeg drops up to two pictures at the end of a card.
                        self.assertLessEqual(len(footage - shown), 2)
                        continue
                    self.assertEqual(footage - shown, set())
                    self.assert_plays(video)
                    after = sum(piece.seconds for piece in pieces[:2])
                    self.assertLess(self.brightness(video, 20), 10)
                    # The last segment is at its time, but for the fraction of a
                    # second ffmpeg moves it all by when it starts with
                    # B-frames, and its sound with its picture.
                    late = self.last(video, 'v') - after - self.last(two.path, 'v')
                    self.assertLess(abs(late), 0.25)
                    if '-an' not in options:
                        self.assertAlmostEqual(
                            self.last(video, 'a') - after - self.last(two.path, 'a'),
                            late, delta=0.03,
                        )

    def last(self, path, kind):
        """When the last packet of a file's picture or sound is shown."""
        times = subprocess.run(
            [
                'ffprobe', '-v', 'error', '-select_streams', kind, '-show_entries',
                'packet=pts_time', '-of', 'csv=p=0', path,
            ],
            check=True, capture_output=True, text=True,
        ).stdout.replace(',', ' ').split()
        return max(float(time_) for time_ in times)

    def test_footage_that_changes_size_within_the_hour(self):
        self.between(0, 1)
        folder = os.path.join(self.root, 'other.mp4')
        subprocess.run(
            [
                'ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc=size=1280x720:rate=10',
                '-t', '10', '-c:v', 'libx264', '-g', '10', '-pix_fmt', 'yuv420p',
                '-movflags', '+faststart', folder,
            ],
            check=True,
        )
        with open(folder, 'rb') as file:
            small, self.real = self.real, file.read()
        self.assertNotEqual(small, self.real)
        self.between(5, 7)
        self.recording_on()
        self.run_at('2026-12-06T14:10:00')
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 3600, delta=2)
        self.assert_shows(footage=(5, 302, 415), cards=(65, 290, 425, 3500))
        self.assert_plays(self.video(self.THIRTEEN))


class FootageLoss(RealSegments):
    """Segments are deleted from the remote once their hour has its video, so
    whatever that video lacks has to stay there. Frigate's clips are made here
    the way it makes them."""

    TWELVE = at('2026-12-06T12:00:00')
    KEY = EmptySegments.KEY

    def setUp(self):
        super().setUp()
        self.frigate.joins = True

    def encode(self, *options, source='testsrc=size=640x360:rate=10', seconds=10):
        """A segment ffmpeg makes."""
        path = os.path.join(self.root, 'encoded.mp4')
        subprocess.run(
            [
                'ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', source, '-t', str(seconds),
                *options, '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path,
            ],
            check=True,
        )
        with open(path, 'rb') as file:
            return file.read()

    def crossing(self):
        """Ten minutes of 12:00, the last four seconds of 12:59:56 included,
        and with them the first six of 13:00."""
        self.recorded(at('2026-12-06T12:50:06'), 60)

    # The end of an hour whose last segment runs into the next.

    def test_the_end_of_an_hour_before_one_without_footage(self):
        for empty in (False, True):
            with self.subTest(empty=empty):
                self.setUp()
                self.crossing()
                if empty:
                    self.segment(at('2026-12-06T13:00:06'), size=0)
                self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:01:00')), [])
                self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:10:00')), [])
                self.assertEqual(self.remote_segments(self.TWELVE), [])
                self.assertAlmostEqual(self.seconds(self.video(self.TWELVE)), 600, delta=0.3)

    def test_the_end_of_an_ordinary_hour_is_in_the_next_video_alone(self):
        self.crossing()
        self.recorded(at('2026-12-06T13:00:06'), 60)
        for now in ('2026-12-06T13:10:00', '2026-12-06T14:10:00'):
            self.assertEqual(self.backup().run_cycle(at(now)), [])
        self.assertEqual(
            self.frigate.ends, [int(self.THIRTEEN.timestamp()), int(self.THIRTEEN.timestamp()) + 3600]
        )
        self.assertAlmostEqual(self.seconds(self.video(self.TWELVE)), 594, delta=0.3)
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 606, delta=0.3)
        self.assertEqual(self.remote_segments(self.TWELVE), [])

    def test_the_end_of_an_hour_before_one_whose_video_fails(self):
        self.crossing()
        self.recorded(at('2026-12-06T13:00:06'), 60)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:10:00')), [])
        self.assertEqual(self.remote_segments(self.TWELVE), [])
        self.frigate.mode = 'fail'
        self.assertEqual(len(self.backup().run_cycle(at('2026-12-06T14:10:00'))), 1)
        self.assertEqual(self.remote_segments(self.TWELVE), ['59.56.mp4'])
        # And for good, once the hour is given up on.
        self.backup().run_cycle(at('2026-12-07T14:10:00'))
        self.assertEqual(self.state()['video_trouble'], {self.KEY: fb.GAVE_UP})
        self.assertEqual(self.remote_segments(self.TWELVE), ['59.56.mp4'])

    def fails_once(self):
        self.crossing()
        self.recorded(at('2026-12-06T13:00:06'), 60)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:10:00')), [])
        self.frigate.mode = 'fail'
        self.assertEqual(len(self.backup().run_cycle(at('2026-12-06T14:10:00'))), 1)
        self.frigate.mode = 'ok'
        self.assertEqual(self.remote_segments(self.TWELVE), ['59.56.mp4'])

    def test_the_segment_put_back_goes_once_the_next_video_is_made(self):
        self.fails_once()
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:12:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 606, delta=0.3)
        self.assertFalse(os.path.exists(self.remote('segments', '2026-12-06', '12')))

    def test_the_segment_put_back_stays_when_a_video_lacks_it(self):
        before = os.path.join(self.recordings, '2026-12-06', '12', 'front_door', '59.56.mp4')
        for lacking in ('its own hour', 'the next hour'):
            with self.subTest(lacking):
                self.setUp()
                self.fails_once()
                if lacking == 'its own hour':
                    os.unlink(self.video(self.TWELVE))
                else:
                    before = before.replace(before.split('/recordings/')[0], self.root)
                    os.unlink(before)
                self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:12:00')), [])
                self.assertTrue(os.path.exists(self.video(self.THIRTEEN)))
                self.assertEqual(self.remote_segments(self.TWELVE), ['59.56.mp4'])

    def test_the_end_of_an_hour_before_one_already_given_up_on(self):
        self.crossing()
        self.recorded(at('2026-12-06T13:00:06'), 60)
        backup = self.backup()
        self.assertEqual(backup.past_the_hour(self.TWELVE, 'front_door'), 0)
        for status, past in (('pending', 0), ('done', 0), ('kept', 7), ('untracked', 7)):
            backup.state['hours'][self.KEY] = {'status': status}
            self.assertEqual(backup.past_the_hour(self.TWELVE, 'front_door'), past, status)

    def test_the_end_of_a_backfilled_hour_before_one_whose_video_fails(self):
        nine, ten = at('2026-12-06T09:00:00'), at('2026-12-06T10:00:00')
        self.recorded(at('2026-12-06T09:50:06'), 60)
        self.recorded(at('2026-12-06T10:00:06'), 12)
        backup = self.backup(backfill=True)
        self.assertEqual(backup.run_cycle(at('2026-12-06T13:02:00')), [])
        self.assertTrue(os.path.exists(self.video(nine)))
        self.frigate.mode = 'fail'
        for minute in (4, 6, 8):
            backup.run_cycle(at(f'2026-12-06T13:0{minute}:00'))
        self.assertEqual(len(self.remote_segments(ten)), 12)
        self.assertEqual(self.remote_segments(nine), ['59.56.mp4'])

    # Segments that changed on Frigate's disk after they were copied.

    def deleted_by_frigate(self, *reviews):
        """What the hourly cleanup of Frigate 0.18.4 does to the segments on
        disk of a camera that records alerts and detections alone: those that
        overlap none of `reviews`, as (start, end) in seconds of 13:00, with 5 s
        more at each end, go. record/cleanup.py deletes each file as it finds
        it, oldest first, and all their rows after that. Returns their names."""
        gone = []
        for name, _ in self.frigate.sizes('front_door', self.THIRTEEN):
            begins = int(name[:2]) * 60 + int(name[3:5])
            if not any(begins <= end + 5 and begins + 10 >= start - 5 for start, end in reviews):
                os.unlink(self.local(name))
                gone.append(name)
        return gone

    def alerts(self):
        """Two alerts, copied while they were open. record/maintainer.py keeps
        what overlaps one until 40 s after its last activity, which is when it
        closes, with that activity as its end."""
        reviews = ((300, 480), (1200, 1330))
        for start, end in reviews:
            self.recorded(self.THIRTEEN + dt.timedelta(seconds=start - 10), (end + 50 - start) // 10)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:30:00')), [])
        return self.deleted_by_frigate(*reviews)

    def test_a_camera_that_records_only_alerts_gets_its_videos(self):
        copied = 23 + 18
        gone = self.alerts()
        self.assertEqual(
            gone, ['08.10.mp4', '08.20.mp4', '08.30.mp4', '22.20.mp4', '22.30.mp4', '22.40.mp4']
        )
        for now in ('2026-12-06T14:10:00', '2026-12-06T14:12:00', '2026-12-07T14:12:00'):
            self.assertEqual(self.backup().run_cycle(at(now)), [])
        self.assertAlmostEqual(
            self.seconds(self.video(self.THIRTEEN)), (copied - len(gone)) * 10, delta=1
        )
        # What the video has not stays, with no notice.
        self.assertEqual(self.remote_segments(self.THIRTEEN), gone)
        self.assertEqual(
            self.supervisor.posts('/core/api/services/persistent_notification/create'), []
        )
        # The checks of Frigate's clip would let some of it be missing.
        self.assertEqual(self.frigate.requests, [])

    def test_an_hour_an_alert_only_ran_into_has_no_video_and_no_notice(self):
        self.recorded(self.THIRTEEN, 3)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:10:00')), [])
        gone = self.deleted_by_frigate()
        self.assertEqual(len(gone), 3)
        for now in ('2026-12-06T14:10:00', '2026-12-07T14:12:00'):
            self.assertEqual(self.backup().run_cycle(at(now)), [])
        self.assertEqual(self.remote_segments(self.THIRTEEN), gone)
        self.assertFalse(os.path.exists(self.video(self.THIRTEEN)))
        self.assertEqual(self.state()['video_trouble'], {})

    def test_the_segment_that_runs_into_an_hour_frigate_deleted_is_put_back(self):
        # An alert that ends as the hour does. The 12:00 video is made while
        # 13:00 still has footage, so it ends at the hour.
        self.crossing()
        self.recorded(at('2026-12-06T13:00:06'), 4)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:10:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.TWELVE)), 594, delta=0.3)
        self.assertEqual(self.remote_segments(self.TWELVE), [])
        self.assertEqual(len(self.deleted_by_frigate()), 4)
        for now in ('2026-12-06T14:10:00', '2026-12-07T14:12:00'):
            self.assertEqual(self.backup().run_cycle(at(now)), [])
        self.assertEqual(self.remote_segments(self.TWELVE), ['59.56.mp4'])
        self.assertEqual(self.state()['video_trouble'], {})

    def test_an_hour_gone_from_disk_that_frigate_still_lists_is_a_failure(self):
        # As when its disk is not mounted, or the camera records everything.
        for continuous in (False, True):
            with self.subTest(continuous=continuous):
                self.setUp()
                self.recorded(self.THIRTEEN, 3)
                self.backup().run_cycle(at('2026-12-06T13:10:00'))
                self.deleted_by_frigate()
                if continuous:
                    self.frigate.configs = {'front_door': MissingFootage.CONTINUOUS}
                else:
                    self.frigate.ghosts = {int(self.THIRTEEN.timestamp())}
                self.refused('3 segment(s) of front_door 2026-12-06T13 are no longer', kept=3)

    def test_an_alert_with_a_segment_cut_short_is_refused(self):
        self.alerts()
        stat = os.stat(self.local('06.00.mp4'))
        os.truncate(self.local('06.00.mp4'), stat.st_size // 2)
        os.utime(self.local('06.00.mp4'), (stat.st_mtime, stat.st_mtime))
        self.refused('1 segment(s) of front_door 2026-12-06T13 are no longer', kept=41)

    def test_a_stop_before_the_deletion_still_leaves_what_the_video_has_not(self):
        gone = self.alerts()
        backup = self.backup()
        rclone = backup.rclone

        def stopping(*args, **kwargs):
            if args[0] in ('delete', 'purge'):
                raise fb.Stopped
            return rclone(*args, **kwargs)

        backup.rclone = stopping
        backup.run_cycle(at('2026-12-06T14:10:00'))
        self.assertTrue(os.path.exists(self.video(self.THIRTEEN)))
        self.assertEqual(len(self.remote_segments(self.THIRTEEN)), 41)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:12:00')), [])
        self.assertEqual(self.remote_segments(self.THIRTEEN), gone)

    def test_an_hour_refused_before_the_update_gets_its_video(self):
        """By 0.5.0, whose checks a short alert fails, or by a version that
        wanted every segment, and still being tried or given up on."""
        waiting = {
            'hours': {self.KEY: {
                'status': 'pending', 'attempts': 9, 'next_try': '2026-12-06T22:00:00+00:00',
            }},
        }
        given_up = {
            'cursor': '2026-12-08T09', 'hours': {}, 'rejoin': {}, 'videos_notified': True,
            'video_trouble': {self.KEY: fb.GAVE_UP},
        }
        for left, now in ((waiting, '2026-12-06T22:01:00'), (given_up, '2026-12-08T10:05:00')):
            with self.subTest(left):
                self.setUp()
                gone = self.alerts()
                with open(os.path.join(self.data, 'state.json'), encoding='utf-8') as file:
                    state = {**json.load(file), **left}
                # Which those versions did not write.
                state.pop('rejoin_listed')
                if left is waiting:
                    state['cursor'] = '2026-12-06T13'
                with open(os.path.join(self.data, 'state.json'), 'w', encoding='utf-8') as file:
                    json.dump(state, file)
                self.assertEqual(self.backup().run_cycle(at(now)), [])
                self.assertTrue(os.path.exists(self.video(self.THIRTEEN)))
                self.assertEqual(self.remote_segments(self.THIRTEEN), gone)
                self.assertEqual(self.state()['video_trouble'], {})

    def test_an_hour_given_up_on_for_another_reason_is_left_alone(self):
        self.recorded(self.THIRTEEN, 12)
        EmptySegments.left_by_0_4_1(self)
        self.assertEqual(self.backup().run_cycle(at('2026-12-08T10:05:00')), [])
        self.assertEqual(self.frigate.requests, [])
        self.assertEqual(self.state()['rejoin'], {})
        self.assertEqual(self.state()['video_trouble'], {self.KEY: fb.GAVE_UP})

    def test_a_segment_frigate_deletes_while_the_video_is_made_is_kept(self):
        self.recorded(self.THIRTEEN, 60)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        join = self.frigate.join

        def thinning(*args):
            os.unlink(self.local('02.00.mp4'))
            return join(*args)

        self.frigate.join = thinning
        self.refused('1 segment(s) of front_door 2026-12-06T13 are no longer', kept=60)
        # The next try knows of it.
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:12:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 590, delta=1)
        self.assertEqual(self.remote_segments(self.THIRTEEN), ['02.00.mp4'])

    # Frigate's database and its disk do not agree.

    def test_segments_frigates_database_lacks_are_in_the_video(self):
        self.recorded(self.THIRTEEN, 60)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        start = int(self.THIRTEEN.timestamp())
        self.frigate.unlisted = {start + 300, start + 310}
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 600, delta=1)
        self.assertEqual(self.remote_segments(self.THIRTEEN), [])

    def test_the_segment_that_runs_into_an_hour_and_the_database_lacks(self):
        self.crossing()
        self.recorded(at('2026-12-06T13:00:06'), 60)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:10:00')), [])
        self.frigate.unlisted = {int(self.THIRTEEN.timestamp()) - 4}
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 606, delta=0.3)

    def test_a_recording_with_no_file_does_not_end_the_video(self):
        # Never copied, as Frigate deleted it before this application started.
        # Up to a tenth of an hour after it would not be missed.
        self.recorded(self.THIRTEEN, 60)
        os.unlink(self.local('09.10.mp4'))
        self.frigate.ghosts = {int(self.THIRTEEN.timestamp()) + 550}
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 590, delta=1)

    def test_an_ordinary_hour_does_not_depend_on_frigates_list(self):
        for answer in (
            None, (500, b'{}'), (200, b'[]'), (200, b'{}'), (200, b'['), (200, b'[1]'),
            (200, b'[{"start_time": null}]'),
        ):
            with self.subTest(answer):
                self.setUp()
                self.recorded(self.THIRTEEN, 12)
                self.backup().run_cycle(at('2026-12-06T13:30:00'))
                self.frigate.recordings_answer = answer
                self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
                self.assertEqual(len(self.frigate.requests), 1)
                self.assertTrue(os.path.exists(self.video(self.THIRTEEN)))
                self.assertEqual(self.remote_segments(self.THIRTEEN), [])

    def test_a_segment_cut_short_does_not_replace_the_whole_one(self):
        self.recorded(self.THIRTEEN, 60)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        stat = os.stat(self.local('05.00.mp4'))
        os.truncate(self.local('05.00.mp4'), stat.st_size // 2)
        os.utime(self.local('05.00.mp4'), (stat.st_mtime, stat.st_mtime))
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:32:00')), [])
        copy = self.remote('segments', '2026-12-06', '13', 'front_door', '05.00.mp4')
        self.assertEqual(os.path.getsize(copy), stat.st_size)
        self.refused('1 segment(s) of front_door 2026-12-06T13 are no longer', kept=60)
        self.assertEqual(os.path.getsize(copy), stat.st_size)

    def test_a_segment_that_has_grown_is_copied_again(self):
        self.recorded(self.THIRTEEN, 3)
        self.place('segments', '2026-12-06', '13', 'front_door', '00.10.mp4', body=b'part')
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:30:00')), [])
        copy = self.remote('segments', '2026-12-06', '13', 'front_door', '00.10.mp4')
        self.assertEqual(os.path.getsize(copy), len(self.real))

    def test_a_segment_that_cannot_be_read_ends_frigates_clip(self):
        # The last tenth of the hour is less than the checks allow for.
        self.recorded(self.THIRTEEN, 60)
        self.segment(self.THIRTEEN + dt.timedelta(minutes=9, seconds=30), size=100)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.refused('1 segment(s) of front_door 2026-12-06T13 cannot be read', kept=60)

    # A camera whose settings change within the hour.

    def changes(self, first, second, at_minute=5):
        self.real = first
        self.recorded(self.THIRTEEN, 6 * at_minute)
        self.real = second
        self.recorded(self.THIRTEEN + dt.timedelta(minutes=at_minute), 30)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))

    def test_h265_that_one_header_cannot_decode_is_kept(self):
        one = self.encode('-g', '10', *MissingFootage.HEADER_ONLY)
        # Two pictures of reference instead of one, and another block size.
        other = self.encode(
            '-g', '10', '-c:v', 'libx265', '-preset', 'medium', '-x265-params',
            'log-level=none:open-gop=0:bframes=0',
        )
        self.changes(one, other)
        self.refused('changed 5 min 0 s into 2026-12-06T13', kept=60)
        # Without a change it is one video.
        self.setUp()
        self.changes(one, one)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertEqual(self.remote_segments(self.THIRTEEN), [])

    def test_a_camera_that_switches_codec_is_kept(self):
        h265 = self.encode(
            '-g', '10', '-c:v', 'libx265', '-preset', 'ultrafast', '-x265-params',
            'log-level=none:repeat-headers=1', source='testsrc2=size=640x360:rate=10',
        )
        for first, second in ((self.real, h265), (h265, self.real)):
            with self.subTest(h265_first=first is h265):
                self.setUp()
                self.changes(first, second)
                self.refused('changed 5 min 0 s into 2026-12-06T13', kept=60)

    def test_a_change_back_to_the_first_header_is_checked(self):
        """The settings in between are in the stream, where they take the place
        of those in the header of the video, which are not said again."""
        one = self.encode('-g', '10', *MissingFootage.HEADER_ONLY)
        other = self.encode(
            '-g', '10', '-c:v', 'libx265', '-preset', 'medium', '-x265-params',
            'log-level=none:open-gop=0:bframes=0:repeat-headers=1',
        )
        self.changes(one, other)
        self.real = one
        self.recorded(self.THIRTEEN + dt.timedelta(minutes=10), 6)
        self.backup().run_cycle(at('2026-12-06T13:32:00'))
        self.refused('changed 10 min 0 s into 2026-12-06T13', kept=66)

    def test_h265_that_ends_the_hour_before_with_another_header_is_kept(self):
        self.real = self.encode('-g', '10', *MissingFootage.HEADER_ONLY)
        self.crossing()
        self.real = self.encode(
            '-g', '10', '-c:v', 'libx265', '-preset', 'medium', '-x265-params',
            'log-level=none:open-gop=0:bframes=0',
        )
        self.recorded(at('2026-12-06T13:00:06'), 12)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        self.refused('changed 0 min 6 s into 2026-12-06T13', kept=12)
        self.assertEqual(self.remote_segments(self.TWELVE), ['59.56.mp4'])

    def test_h265_with_its_parameters_in_the_stream_can_change(self):
        params = 'log-level=none:open-gop=0:bframes=0:repeat-headers=1'
        self.changes(*(
            self.encode('-g', '10', '-c:v', 'libx265', '-preset', preset, '-x265-params', params)
            for preset in ('ultrafast', 'medium')
        ))
        with unittest.mock.patch.object(
            fb.Backup, 'decodes_after', autospec=True, side_effect=fb.Backup.decodes_after
        ) as checked:
            self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:10:00')), [])
        self.assertEqual(checked.call_count, 1)
        self.assertTrue(os.path.exists(self.video(self.THIRTEEN)))
        self.assertEqual(self.remote_segments(self.THIRTEEN), [])

    def test_h265_that_changes_in_the_dark_is_kept(self):
        """Every picture is the same black, before the change and after it."""
        dark = 'color=black:size=640x360:rate=10'
        self.changes(
            self.encode('-g', '10', *MissingFootage.HEADER_ONLY, source=dark),
            self.encode(
                '-g', '10', '-c:v', 'libx265', '-preset', 'medium', '-x265-params',
                'log-level=none:open-gop=0:bframes=0', source=dark,
            ),
        )
        self.refused('changed 5 min 0 s into 2026-12-06T13', kept=60)

    def test_a_picture_from_before_a_card_does_not_pass_for_one_after_it(self):
        one = os.path.join(self.root, 'one.mp4')
        with open(one, 'wb') as file:
            file.write(self.real)
        backup = self.backup()
        piece = fb.Piece.of(one)
        path = os.path.join(self.root, 'card.mp4')
        codec = backup.make_card(piece, piece, path, 30, ('Missing footage', '13:33–13:35'))
        card = fb.Piece(path, 30, 30, card=codec)
        backup.check_card(piece, card, piece)
        # The footage after the card is lost, and the same pictures are before.
        join = backup.join_segments
        backup.join_segments = lambda pieces: join(pieces[:-1])
        with self.assertRaisesRegex(fb.BackupError, 'could not be decoded'):
            backup.check_card(piece, card, piece)

    # Time.

    def test_a_segment_that_arrives_while_the_video_is_made_is_not_lost(self):
        self.recorded(self.THIRTEEN, 60)
        self.recorded(at('2026-12-06T14:00:00'), 30)
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T14:08:00')), [])
        late = self.THIRTEEN + dt.timedelta(minutes=30)
        backup = self.backup()
        clock = [at('2026-12-06T14:10:00')]
        upload, seen = backup.upload_video, []

        def slow(*args, **kwargs):
            # It lands, and the open hours are copied while cards are made.
            if not seen:
                self.recorded(late, 1)
                clock[0] += dt.timedelta(minutes=3)
                kwargs['between_cards']()
                seen.append(len(self.remote_segments(self.THIRTEEN)))
            return upload(*args, **kwargs)

        backup.upload_video = slow
        errors = backup.run_cycle(clock[0], lambda: clock[0])
        # Not copied then, as the video's list of segments was made before.
        self.assertEqual(seen, [60])
        self.assertEqual(len(errors), 1)
        self.assertIn('1 segment(s) of front_door 2026-12-06T13 arrived while', errors[0])
        self.assertFalse(os.path.exists(self.video(self.THIRTEEN) + fb.PARTIAL))
        self.assertEqual(backup.run_cycle(at('2026-12-06T14:16:00')), [])
        self.assertAlmostEqual(self.seconds(self.video(self.THIRTEEN)), 610, delta=1)
        self.assertEqual(self.remote_segments(self.THIRTEEN), [])

    def test_a_segment_that_has_only_just_arrived_is_not_lost(self):
        self.recorded(self.THIRTEEN, 60)
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        join = self.frigate.join
        now = at('2026-12-06T14:10:00')

        def arriving(*args):
            # Its file is seconds old, too young to be copied.
            path = self.segment(self.THIRTEEN + dt.timedelta(minutes=30), written=now, size=0)
            with open(path, 'wb') as file:
                file.write(self.real)
            os.utime(path, (now.timestamp(), now.timestamp()))
            return join(*args)

        self.frigate.join = arriving
        self.refused('1 segment(s) of front_door 2026-12-06T13 arrived while', kept=60)

    def test_a_wait_begun_under_a_clock_set_ahead_begins_again(self):
        self.frigate.configs = {'front_door': MissingFootage.CONTINUOUS}
        self.recorded(self.THIRTEEN, 60)
        self.frigate.uptime = None
        self.backup().run_cycle(at('2026-12-06T14:10:00'))
        state = self.state()
        state['hours'][self.KEY]['waiting_since'] = at('2027-01-05T14:10:00').isoformat()
        with open(os.path.join(self.data, 'state.json'), 'w', encoding='utf-8') as file:
            json.dump(state, file)
        self.backup().run_cycle(at('2026-12-06T14:15:00'))
        self.assertEqual(
            self.state()['hours'][self.KEY]['waiting_since'], at('2026-12-06T14:15:00').isoformat()
        )
        self.assertFalse(os.path.exists(self.video(self.THIRTEEN)))
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T20:20:00')), [])
        self.assertTrue(os.path.exists(self.video(self.THIRTEEN)))

    # The videos joined here.

    def test_a_long_first_piece_does_not_hide_a_missing_one(self):
        # One keyframe in 20 s, so that all of it is in the video, and not the
        # 8 s that are of this hour.
        self.recorded(at('2026-12-06T12:57:48'), 12)
        real = self.real
        self.real = self.encode('-c:v', 'libx264', '-g', '1000', seconds=20)
        self.recorded(at('2026-12-06T12:59:48'), 1)
        self.real = real
        self.recorded(at('2026-12-06T13:00:08'), 60, empty=(10,))
        self.gut(self.local('09.58.mp4'))
        self.backup().run_cycle(at('2026-12-06T13:30:00'))
        # As if ffmpeg had said nothing of the one it left out.
        with unittest.mock.patch.object(fb.JoinedSegments, 'HARMLESS', re.compile('')):
            self.refused('it lasts 600 s, against about 610 s', kept=59)

    def test_the_length_from_a_keyframe(self):
        path = os.path.join(self.root, 'long.mp4')
        with open(path, 'wb') as file:
            file.write(self.encode('-c:v', 'libx264', '-g', '50', seconds=20))
        backup = self.backup()
        for inpoint, length in ((12, 10), (4, 20), (0, 20)):
            (piece,) = backup.from_keyframe([fb.Piece.of(path, inpoint)])
            self.assertAlmostEqual(piece.length, length, delta=0.3)
            # It covers no more of the hour for that.
            self.assertEqual(
                fb.missing_stretches([piece])[0][0], round(piece.seconds) - inpoint
            )

    # The hours given up on before empty segments were left out.

    def given_up_on(self):
        self.recorded(self.THIRTEEN, 12, empty=(5,))
        EmptySegments.left_by_0_4_1(self)

    def test_they_are_listed_once_frigates_recordings_are_there(self):
        self.given_up_on()
        # An empty folder where the disk is not mounted yet.
        os.rename(self.recordings, self.recordings + '-away')
        os.mkdir(self.recordings)
        self.backup().run_cycle(at('2026-12-08T10:05:00'))
        self.assertFalse(os.path.exists(self.video(self.THIRTEEN)))
        os.rmdir(self.recordings)
        os.rename(self.recordings + '-away', self.recordings)
        self.backup().run_cycle(at('2026-12-08T10:07:00'))
        self.assertTrue(os.path.exists(self.video(self.THIRTEEN)))

    def test_the_open_hours_are_copied_during_and_after_their_upload(self):
        self.given_up_on()
        now = at('2026-12-08T10:05:00')
        backup = self.backup()
        clock, seen = [now], []
        stream = backup.stream_clip

        def recorded():
            self.segment(clock[0], size=1000)
            clock[0] += dt.timedelta(minutes=3)

        def slow(*args, between=None, **kwargs):
            recorded()
            if between:
                between()
            seen.append(len(self.remote_segments(at('2026-12-08T10:00:00'))))
            sent = stream(*args, **kwargs)
            recorded()
            return sent

        backup.stream_clip = slow
        self.assertEqual(backup.run_cycle(now, lambda: clock[0]), [])
        self.assertEqual(seen, [1])
        self.assertEqual(len(self.remote_segments(at('2026-12-08T10:00:00'))), 2)


class Pieces(unittest.TestCase):
    def test_missing_stretches(self):
        def pieces(*spans):
            return [fb.Piece('', end - start, end - start, start=start) for start, end in spans]

        self.assertEqual(fb.missing_stretches(pieces((0, 3600))), [])
        # A gap of 5 s or less is none, wherever it is.
        self.assertEqual(fb.missing_stretches(pieces((5, 100), (105, 3595))), [])
        self.assertEqual(
            fb.missing_stretches(pieces((6, 100), (106, 3594))), [(0, 6), (100, 106), (3594, 3600)]
        )
        # Footage that overlaps the next, or runs past the hour.
        self.assertEqual(fb.missing_stretches(pieces((0, 200), (100, 110), (190, 3610))), [])
        # What the hour before has of this one is not known.
        self.assertEqual(fb.missing_stretches(pieces((18, 3600)), whole=False), [])
        self.assertEqual(fb.missing_stretches(pieces((60, 3600)), whole=False), [(20, 60)])

    def test_duration_of_a_fragmented_mp4_fed_in_odd_pieces(self):
        for durations_in_trun in (False, True):
            data = fragmented_mp4(37, durations_in_trun=durations_in_trun)
            parser = fb.Mp4Duration()
            for i in range(0, len(data), 977):
                parser.feed(data[i : i + 977])
            self.assertAlmostEqual(parser.seconds(), 37.0)

    def test_video_names(self):
        sao_paulo = zoneinfo.ZoneInfo('America/Sao_Paulo')
        self.assertEqual(fb.video_name(at('2026-12-06T13:00:00'), sao_paulo), ('2026-12-06', '10h.mp4'))
        # Past midnight UTC, still the day before in São Paulo.
        self.assertEqual(fb.video_name(at('2026-12-07T01:00:00'), sao_paulo), ('2026-12-06', '22h.mp4'))
        # The clocks go back in New York at 2:00 on 1 November 2026, so 1:00
        # comes twice.
        new_york = zoneinfo.ZoneInfo('America/New_York')
        self.assertEqual(fb.video_name(at('2026-11-01T05:00:00'), new_york), ('2026-11-01', '01h.mp4'))
        self.assertEqual(fb.video_name(at('2026-11-01T06:00:00'), new_york), ('2026-11-01', '01h-2.mp4'))
        kolkata = zoneinfo.ZoneInfo('Asia/Kolkata')
        self.assertEqual(fb.video_name(at('2026-12-06T13:00:00'), kolkata), ('2026-12-06', '18h30.mp4'))

    def test_segment_seconds(self):
        names = [f'{m:02}.{s:02}.mp4' for m in range(2) for s in range(0, 60, 10)]
        self.assertEqual(fb.segment_seconds(names), 120)
        # A camera off for ten minutes in between counts as one segment.
        self.assertEqual(fb.segment_seconds(['00.00.mp4', '00.10.mp4', '10.10.mp4']), 30)

    def test_empty_segments_hold_no_seconds(self):
        def names(*starts):
            return [f'{s // 60:02}.{s % 60:02}.mp4' for s in starts]

        # Every other one empty: half the time is footage.
        self.assertEqual(
            fb.segment_seconds(names(*range(0, 600, 20)), names(*range(10, 600, 20))), 300
        )
        # The last one, and the first, empty.
        self.assertEqual(fb.segment_seconds(names(0, 10), names(20)), 20)
        self.assertEqual(fb.segment_seconds(names(10, 20), names(0)), 20)
        self.assertEqual(fb.segment_seconds([], names(0, 10)), 0)

    def test_join(self):
        self.assertEqual(fb.join('gdrive:Frigate', 'a', 'b'), 'gdrive:Frigate/a/b')
        self.assertEqual(fb.join('gdrive:', 'a'), 'gdrive:a')
        self.assertEqual(fb.join('gdrive:/x/', 'a'), 'gdrive:/x/a')


if __name__ == '__main__':
    unittest.main()
