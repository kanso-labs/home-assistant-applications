"""Tests Frigate Backup's logic against stand-ins, inside the application image.

    python3 -m unittest discover -s .github/scripts/test-frigate-backup

The image brings the rclone the application runs. Everything else is a
stand-in: Frigate is a small HTTP server that serves a camera list and a
fragmented MP4 shaped the way Frigate's clip endpoint writes one, Home
Assistant is another that records what it is sent, and the remote is a local
folder behind rclone's local backend. Nothing here reaches Google Drive, Home
Assistant or Frigate. The clock is passed in, so an hour can be crossed in a
test without waiting for one.
"""

from __future__ import annotations

import datetime as dt
import io
import json
import os
import shutil
import struct
import sys
import tempfile
import threading
import unittest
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
            cameras = {name: {} for name in frigate.cameras}
            return self.reply(200, json.dumps({'cameras': cameras}).encode())
        parts = self.path.split('/')
        # /api/<camera>/start/<start>/end/<end>/clip.mp4
        if len(parts) == 8 and parts[-1] == 'clip.mp4':
            camera, start = parts[2], int(float(parts[4]))
            frigate.requests.append((camera, start))
            if frigate.mode == 'fail':
                # An error that happens to carry a secret, which must not
                # come out the other end.
                body = f'ffmpeg failed, Authorization: Bearer {ACCESS_TOKEN}'.encode()
                return self.reply(500, body, 'text/plain')
            seconds, size = frigate.clip_for(camera, start)
            if frigate.mode == 'short':
                seconds = max(1, seconds // 10)
            return self.reply(200, fragmented_mp4(seconds, size), 'video/mp4')
        self.reply(404, b'{}')


class FakeFrigate(Server):
    def __init__(self, recordings, cameras):
        self.recordings = recordings
        self.cameras = cameras
        self.mode = 'ok'
        self.requests = []
        super().__init__(FrigateHandler)

    def clip_for(self, camera, start):
        """As long, and about as big, as the segments the hour has on disk."""
        hour = dt.datetime.fromtimestamp(start, UTC)
        folder = os.path.join(self.recordings, f'{hour:%Y-%m-%d}', f'{hour:%H}', camera)
        names = os.listdir(folder) if os.path.isdir(folder) else []
        size = sum(os.path.getsize(os.path.join(folder, n)) for n in names)
        return fb.segment_seconds(names), size


class SupervisorHandler(Quiet):
    def do_GET(self):
        self.server.owner.calls.append(('GET', self.path, None))
        if self.path == '/core/api/config':
            return self.reply(200, json.dumps({'time_zone': ZONE}).encode())
        self.reply(404, b'{}')

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = json.loads(self.rfile.read(length) or b'null')
        self.server.owner.calls.append(('POST', self.path, body))
        self.server.owner.headers.append(self.headers.get('Authorization'))
        self.reply(200, b'[]')


class FakeSupervisor(Server):
    def __init__(self):
        self.calls = []
        self.headers = []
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
        # And it is left alone from then on.
        self.frigate.mode = 'ok'
        self.backup().run_cycle(at('2026-12-07T14:12:00'))
        self.assertEqual(len(self.frigate.requests), 1)
        self.assertEqual(len(self.remote_segments(thirteen)), 3)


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

        # Still failing: told once only.
        self.backup().run_cycle(at('2026-12-06T13:50:00'))
        self.assertEqual(
            len(self.supervisor.posts('/core/api/services/persistent_notification/create')), 1
        )

        # Back: the notification is dismissed and the lag drops.
        self.options['remote'] = f'test:{self.remote_root}/Frigate'
        self.assertEqual(self.backup().run_cycle(at('2026-12-06T13:52:00')), [])
        dismissed = self.supervisor.posts('/core/api/services/persistent_notification/dismiss')
        self.assertEqual(dismissed, [{'notification_id': fb.NOTIFICATION_ID}])
        sensor = self.sensor()
        self.assertEqual(sensor['attributes']['lag_minutes'], 0)
        self.assertIsNone(sensor['attributes']['failing_since'])
        self.assertIn('missing', sensor['attributes']['last_error'])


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
        older = place('front_door', '2026-10-01', '22h.mp4', days=66)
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
        path = self.remote('front_door', '2026-11-26', '09h.mp4')
        os.makedirs(os.path.dirname(path))
        with open(path, 'wb') as file:
            file.write(b'video')
        stamp = (now - dt.timedelta(days=10)).timestamp()
        os.utime(path, (stamp, stamp))
        self.backup(retention_days=7).run_cycle(now)
        self.assertFalse(os.path.exists(path))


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


class Pieces(unittest.TestCase):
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

    def test_join(self):
        self.assertEqual(fb.join('gdrive:Frigate', 'a', 'b'), 'gdrive:Frigate/a/b')
        self.assertEqual(fb.join('gdrive:', 'a'), 'gdrive:a')
        self.assertEqual(fb.join('gdrive:/x/', 'a'), 'gdrive:/x/a')


if __name__ == '__main__':
    unittest.main()
