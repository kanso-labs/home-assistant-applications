"""Backs up Frigate's recordings to an rclone remote.

Every cycle, a few minutes apart, this:

1. copies the new segments of the hours still open to `<remote>/segments/`,
   listing only the remote folders of those hours;
2. turns each finished hour into one video, fetched from Frigate's own clip
   endpoint and streamed to a temporary name beside
   `<remote>/<camera>/<date>/<HH>h.mp4`, checks it, moves it into place, and
   only then deletes that hour's segments from the remote, copying the open
   hours' new segments again between one video and the next. Frigate's clip
   stops at the first empty segment, so an hour with one is joined here, by
   ffmpeg, from the segments on Frigate's disk that hold anything. So is one
   with a stretch that a camera recording all the time has nothing of, which
   shows as a card that says so, and keeps the video on the clock;
3. once a day, deletes through the remote's trash the videos and segments of
   its own layout that are past the retention, judged by the dates in their
   names and counted back from the newest hour the remote holds;
4. when the backfill option is on, once and in the time the live backup leaves
   over, turns the hours Frigate already held before the application's first
   watched hour into videos in the same layout, the oldest first and at most
   one a cycle;
5. reports what it did to Home Assistant, as a sensor, and raises a persistent
   notification when footage has not reached the remote for half an hour,
   whether copies fail or Frigate has stopped writing it, and another when
   hourly videos have stopped being made.

What it has done is kept in /data/state.json, so a restart neither does an hour
twice nor skips one. Nothing it logs or reports carries a secret out of
rclone.conf: every message passes through the Redactor first.
"""

from __future__ import annotations

import contextlib
import datetime as dt
import http.client
import json
import math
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
import typing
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
# A video that fails is tried again after 2 minutes, then 4, 8 and so on, but
# never less often than hourly, so a stuck hour does not upload itself again
# every cycle.
RETRY_FIRST = dt.timedelta(minutes=2)
RETRY_MAX = dt.timedelta(minutes=60)
# How long footage has to keep failing to reach the remote before Home
# Assistant is told.
NOTIFY_AFTER = dt.timedelta(minutes=30)
# A gap in the recordings of a camera that Frigate records continuously shows as
# a card when it is longer than this many seconds. Segments are named to the
# second, so one that starts where the last one ended can seem up to a second
# late, and one lost segment is a gap of 10.
CARD_LEAST = 5
# A card's picture never changes, so one frame a second is enough, and one that
# stands alone every so many lets a player start anywhere near.
CARD_KEYFRAMES = 10
# How long the video of an hour waits, when it would have a card, for Frigate to
# answer and for its segments to stop arriving. After that it is made without
# cards. It counts from when this application first finds the gap, not from the
# end of the hour, which an outage can put days back.
CARD_WAIT = dt.timedelta(hours=6)
# How long a card can take to make before it is left out.
CARD_TIMEOUT = 600
# How long a camera Frigate records continuously can go without a new segment
# before the recordings themselves count as having stopped.
STALE_AFTER = dt.timedelta(minutes=30)
# A retention run that failed is tried again after this long, not every cycle.
RETENTION_RETRY = dt.timedelta(hours=1)
# The most days of hours one retention run deletes, the oldest first. A run in
# step with the clock deletes one day, so this only bites after an outage, a
# lower retention_days, or a clock that jumped forward, and then it gives
# whoever reads the log days to notice before a week more goes.
RETENTION_CAP = dt.timedelta(days=7)
# A file past the retention that a run could not delete, such as one the
# remote refuses to remove, is left out of the runs after it, so that it never
# holds the rest back, and tried again this long after.
RETENTION_STUCK_RETRY = dt.timedelta(days=7)
# A file is taken as one that cannot be deleted after this many failed runs,
# which are an hour apart, RETENTION_RETRY, or at once when it fails at its
# weekly retry. Other files going beside it prove nothing, since a delete can
# fail part way for a passing reason, so a problem has to outlast two hours
# before it sets anything aside.
RETENTION_STRIKES = 3
# Once this many files are set aside, the remote is most likely refusing every
# delete, as when rclone may only touch files it made itself, and each run says
# so in last_error rather than only in the log.
RETENTION_STUCK_WARN = 100
# The suffix of a video while it is uploaded and checked, before it is moved to
# its own name.
PARTIAL = '.partial'
# The hourly video holds the same frames as the segments, remuxed rather than
# re-encoded, so its size and duration come out close to theirs. These are the
# least of each it has to show before the segments are deleted.
SIZE_RATIO = 0.9
DURATION_RATIO = 0.8

ENTITY_ID = 'sensor.frigate_backup'
NOTIFICATION_ID = 'frigate_backup_failing'
VIDEO_NOTIFICATION_ID = 'frigate_backup_videos'
BACKFILL_NOTIFICATION_ID = 'frigate_backup_backfill'
# Why the video notification names an hour that was given up on.
GAVE_UP = 'gave up a day after the hour ended'
# Why it names an hour of the backfill whose video could not be made.
BACKFILL_FAILED = 'the backfill could not make its video'
# Hours whose segments are all there is of them in the remote: the video
# notification names them until the retention deletes those segments.
KEPT = (GAVE_UP, BACKFILL_FAILED)
# How many cycles try a backfilled hour's video before its segments go up
# instead, and then its segments before the hour is given up on. One failure
# may be Frigate or the remote passing through a bad moment, and the hour waits
# for the next cycle; three are not.
BACKFILL_ATTEMPTS = 3
# How many cycles try again an hour given up on before empty segments were left
# out of the videos.
REJOIN_ATTEMPTS = 3
# How long after one of those the next is made, so that a remote that is out of
# reach for a while does not use them all up.
REJOIN_RETRY = dt.timedelta(hours=6)
# Why a backfilled hour was skipped, in the order the notification names them.
# NOTIFICATIONS says each in words.
BACKFILL_SKIPS = ('in_remote', 'deleted', 'expired', 'unselected')
# The notifications, and the text of a card, in each language they are written
# in. Home Assistant shows
# a persistent notification exactly as it was sent, so they are written in the
# language Home Assistant is set to, and in English for any other. The log stays
# in English. Each language has every key the English has, and adding one is
# adding its texts here.
#
# A text that carries a count has a whole sentence for each form, 'one' for a
# count of 1 and 'other' for any other, since the words around a count change
# with it. PLURAL_BY names the count a text's form follows; a text with two
# counts has a form for each pair. 'date', 'time', 'minutes' and 'seconds' are
# strftime formats for the dates and times they name.
NOTIFICATIONS = {
    'en': {
        'date': '%Y-%m-%d',
        'time': '%H:00',
        'minutes': '%H:%M',
        'seconds': '%H:%M:%S',
        'when': '{date} {time}',
        'utc': '{time} UTC',
        'failing_title': 'Frigate Backup is failing',
        'failing': (
            'Recordings have not reached {remote} since {since}. '
            'The last error was: {error}'
        ),
        'videos_title': 'Frigate Backup is not making hourly videos',
        'videos': {
            'one': (
                'No hourly video could be made for {hours}. Its 10-second segments are '
                'safe in {remote}/segments, and stay there until the retention deletes '
                'them. The application log says why.'
            ),
            'other': (
                'No hourly video could be made for {hours}. Their 10-second segments are '
                'safe in {remote}/segments, and stay there until the retention deletes '
                'them. The application log says why.'
            ),
        },
        'hour': '{camera} at {when}',
        'hour_why': '{hour} ({why})',
        GAVE_UP: GAVE_UP,
        BACKFILL_FAILED: BACKFILL_FAILED,
        'backfill_title': 'Frigate Backup finished the backfill',
        'backfill': (
            'Frigate Backup has finished backing up the recordings Frigate held from '
            'before {when}.'
        ),
        'backfill_sent': {
            ('one', 'one'): '{done} hour went up to {remote}, and {skipped} was skipped',
            ('one', 'other'): '{done} hour went up to {remote}, and {skipped} were skipped',
            ('other', 'one'): '{done} hours went up to {remote}, and {skipped} was skipped',
            ('other', 'other'): (
                '{done} hours went up to {remote}, and {skipped} were skipped'
            ),
        },
        'in_remote': {
            'one': '{count} already in the remote',
            'other': '{count} already in the remote',
        },
        'deleted': {
            'one': '{count} deleted by Frigate before it could be uploaded',
            'other': '{count} deleted by Frigate before they could be uploaded',
        },
        'expired': {
            'one': '{count} past the retention',
            'other': '{count} past the retention',
        },
        'unselected': {
            'one': '{count} of a camera no longer backed up',
            'other': '{count} of cameras no longer backed up',
        },
        'backfill_failed': {
            'one': (
                'No video could be made of {count} hour, whose 10-second segments went '
                'up to {remote}/segments instead: {hours}.'
            ),
            'other': (
                'No video could be made of {count} hours, whose 10-second segments went '
                'up to {remote}/segments instead: {hours}.'
            ),
        },
        'backfill_uncopied': {
            'one': (
                '{count} hour could not be uploaded at all, as its segments failed to '
                'copy {attempts} times: {hours}.'
            ),
            'other': (
                '{count} hours could not be uploaded at all, as their segments failed to '
                'copy {attempts} times: {hours}.'
            ),
        },
        'backfill_thinned': {
            'one': (
                'Frigate deleted part of {count} hour while it was going up, so the '
                '10-second segments it still held of it went up to {remote}/segments: '
                '{hours}.'
            ),
            'other': (
                'Frigate deleted part of {count} hours while they were going up, so the '
                '10-second segments it still held of them went up to {remote}/segments: '
                '{hours}.'
            ),
        },
        'backfill_untracked': {
            'one': (
                'Frigate no longer tracks {count} hour whose files were still on its '
                'disk, so no video can be made of it, and its 10-second segments went up '
                'to {remote}/segments: {hours}.'
            ),
            'other': (
                'Frigate no longer tracks {count} hours whose files were still on its '
                'disk, so no video can be made of them, and their 10-second segments went '
                'up to {remote}/segments: {hours}.'
            ),
        },
        'backfill_none_failed': 'None failed.',
        'card': 'Missing footage',
        'card_when': '{start}–{end}',
    },
    'pt-BR': {
        'date': '%d/%m/%Y',
        'time': '%Hh',
        'minutes': '%H:%M',
        'seconds': '%H:%M:%S',
        'when': '{date} às {time}',
        'utc': '{time} UTC',
        'failing_title': 'O Frigate Backup está falhando',
        'failing': 'Nenhuma gravação chegou a {remote} desde {since}. Último erro: {error}',
        'videos_title': 'O Frigate Backup não está gerando os vídeos de cada hora',
        'videos': {
            'one': (
                'Não foi possível gerar o vídeo de {hours}. Os segmentos de 10 segundos '
                'estão guardados em {remote}/segments até a retenção apagá-los. O motivo '
                'está no log do aplicativo.'
            ),
            'other': (
                'Não foi possível gerar os vídeos de {hours}. Os segmentos de 10 segundos '
                'estão guardados em {remote}/segments até a retenção apagá-los. O motivo '
                'está no log do aplicativo.'
            ),
        },
        'hour': '{camera} em {when}',
        'hour_why': '{hour} ({why})',
        GAVE_UP: 'tentativas encerradas um dia depois do fim da hora',
        BACKFILL_FAILED: 'a cópia das gravações anteriores não conseguiu gerar o vídeo',
        'backfill_title': 'O Frigate Backup terminou de copiar as gravações anteriores',
        'backfill': (
            'O Frigate Backup terminou de copiar as gravações que o Frigate tinha de '
            'antes de {when}.'
        ),
        'backfill_sent': {
            ('one', 'one'): '{done} hora foi enviada para {remote}, e {skipped} foi pulada',
            ('one', 'other'): (
                '{done} hora foi enviada para {remote}, e {skipped} foram puladas'
            ),
            ('other', 'one'): (
                '{done} horas foram enviadas para {remote}, e {skipped} foi pulada'
            ),
            ('other', 'other'): (
                '{done} horas foram enviadas para {remote}, e {skipped} foram puladas'
            ),
        },
        'in_remote': {
            'one': '{count} já estava no destino',
            'other': '{count} já estavam no destino',
        },
        'deleted': {
            'one': '{count} apagada pelo Frigate antes de ser enviada',
            'other': '{count} apagadas pelo Frigate antes de serem enviadas',
        },
        'expired': {
            'one': '{count} já tinha passado da retenção',
            'other': '{count} já tinham passado da retenção',
        },
        'unselected': {
            'one': '{count} de uma câmera que não é mais copiada',
            'other': '{count} de câmeras que não são mais copiadas',
        },
        'backfill_failed': {
            'one': (
                'Não foi possível gerar o vídeo de {count} hora. No lugar dele, os '
                'segmentos de 10 segundos foram enviados para {remote}/segments: {hours}.'
            ),
            'other': (
                'Não foi possível gerar os vídeos de {count} horas. No lugar deles, os '
                'segmentos de 10 segundos foram enviados para {remote}/segments: {hours}.'
            ),
        },
        'backfill_uncopied': {
            'one': (
                'Não foi possível enviar {count} hora, porque a cópia dos segmentos '
                'falhou {attempts} vezes: {hours}.'
            ),
            'other': (
                'Não foi possível enviar {count} horas, porque a cópia dos segmentos '
                'falhou {attempts} vezes: {hours}.'
            ),
        },
        'backfill_thinned': {
            'one': (
                'O Frigate apagou parte de {count} hora enquanto ela era enviada, então '
                'os segmentos de 10 segundos que restavam foram enviados para '
                '{remote}/segments: {hours}.'
            ),
            'other': (
                'O Frigate apagou parte de {count} horas enquanto elas eram enviadas, '
                'então os segmentos de 10 segundos que restavam foram enviados para '
                '{remote}/segments: {hours}.'
            ),
        },
        'backfill_untracked': {
            'one': (
                'O Frigate não registra mais {count} hora cujos arquivos ainda estavam '
                'no disco. Como não dá para gerar o vídeo dela, os segmentos de 10 '
                'segundos foram enviados para {remote}/segments: {hours}.'
            ),
            'other': (
                'O Frigate não registra mais {count} horas cujos arquivos ainda estavam '
                'no disco. Como não dá para gerar o vídeo delas, os segmentos de 10 '
                'segundos foram enviados para {remote}/segments: {hours}.'
            ),
        },
        'backfill_none_failed': 'Nenhuma falhou.',
        'card': 'Sem gravação',
        'card_when': '{start}–{end}',
    },
}
# The count each text with forms follows, when it is not `count`.
PLURAL_BY = {'backfill_sent': ('done', 'skipped')}


def plural(count):
    """The form a count takes: 'one' for 1, 'other' for any other count.

    The rule English and Brazilian Portuguese share. A language with another
    rule would pick its form here.
    """
    return 'one' if count == 1 else 'other'


# What a call to Home Assistant can raise: no answer, an answer that is not
# JSON, or one that breaks off part way.
HA_ERRORS = (OSError, ValueError, http.client.HTTPException)
# Frigate's own folders are named by date, and segments/ is this
# application's, so a camera of that name could never be told apart from it.
RESERVED_CAMERA = 'segments'

LOG_LEVELS = ['trace', 'debug', 'info', 'notice', 'warning', 'error', 'fatal']


def backfill_failed(progress):
    """How many hours of the backfill failed: those whose video could not be
    made, and those that could not be uploaded at all."""
    return len(progress['failed']) + len(progress.get('uncopied') or [])


def ended(code):
    """How a process ended, from its return code: 'exited with code 1', or
    'was killed by SIGKILL' for the negative code Python gives a signal."""
    if code is not None and code < 0:
        try:
            return f'was killed by {signal.Signals(-code).name}'
        except ValueError:
            return f'was killed by signal {-code}'
    return f'exited with code {code}'


class BackupError(Exception):
    """A step failed in a way the next cycle may get past."""


class Unfit(BackupError):
    """The video itself is not what it should be, whatever became of the
    upload, so one made in another way may be."""


class Unknown(BackupError):
    """Not one segment of an hour can be read, so what is wrong is most likely
    this application's reading of them."""


class Stopped(Exception):
    """The application is being stopped, so the cycle ends where it is."""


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
        # The video's format and, for H.265, the parameter sets in the header.
        self.config = None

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

    def read(self, path):
        """Reads the header of a file on disk, wherever in it the header is,
        and returns itself. A file that is no MP4 leaves it with nothing."""
        with open(path, 'rb') as file:
            while True:
                head = file.read(16)
                header = self._header(head, 0)
                if header is None or header[1] < header[2]:
                    return self
                kind, size, offset = header
                file.seek(offset - len(head), os.SEEK_CUR)
                if kind == b'moov':
                    body = file.read(size - offset)
                    if len(body) == size - offset:
                        self._parse_top(kind, body)
                    return self
                file.seek(size - offset, os.SEEK_CUR)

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
                    elif child == b'minf':
                        track['config'] = self._parse_config(mdia)
        config = track.pop('config', None)
        if track.get('handler') == b'vide':
            self.config = config
        if track_id is not None:
            self.tracks.setdefault(track_id, {}).update(track)

    def _parse_config(self, body):
        """The format a track is in, from its minf, such as avc1 for H.264, and
        the parameter sets of an H.265 one. None when it cannot be read."""
        try:
            for name in (b'stbl', b'stsd'):
                body = next(data for kind, data in self._children(body) if kind == name)
            # After its flags and its count, the first entry, whose own boxes
            # come after the 78 bytes every kind of video has.
            codec, entry = next(self._children(body[8:]))
            for kind, data in self._children(entry[78:]):
                if kind == b'hvcC':
                    return (codec, *self._parameter_sets(data))
            return (codec,)
        except (StopIteration, struct.error, IndexError, TypeError):
            return None

    @staticmethod
    def _parameter_sets(data):
        """The VPS, SPS and PPS in an hvcC box."""
        found = []
        at = 23
        for _ in range(data[22]):
            kind = data[at] & 0x3F
            (count,) = struct.unpack_from('>H', data, at + 1)
            at += 3
            for _ in range(count):
                (size,) = struct.unpack_from('>H', data, at)
                if kind in (32, 33, 34):
                    found.append(data[at + 2 : at + 2 + size])
                at += 2 + size
        return tuple(found)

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


DATE = re.compile(r'\d{4}-\d{2}-\d{2}')
SEGMENT_NAME = re.compile(r'\d{2}\.\d{2}\.mp4')
# 10h.mp4, 18h30.mp4, 01h-2.mp4, 10h-2026-12-06T13Z.mp4, and any of them while
# it is still being uploaded.
VIDEO_NAME = re.compile(
    r'(\d{2})h(\d{2})?(-2)?(?:-(\d{4}-\d{2}-\d{2}T\d{2})Z)?\.mp4(?:'
    + re.escape(PARTIAL)
    + ')?'
)


def layout_hour(path, zone):
    """The camera and UTC hour of a file in the application's own layout.

    Returns None for anything else, which retention then never touches:
    `segments/<date>/<HH>/<camera>/<MM.SS>.mp4`, in UTC, and
    `<camera>/<date>/<name>.mp4`, named in Home Assistant's zone.
    """
    parts = path.split('/')
    try:
        if len(parts) == 5 and parts[0] == 'segments':
            _, date, hour, camera, name = parts
            if not (DATE.fullmatch(date) and re.fullmatch(r'\d{2}', hour)):
                return None
            if not SEGMENT_NAME.fullmatch(name):
                return None
            return camera, dt.datetime.strptime(f'{date}T{hour}', '%Y-%m-%dT%H').replace(
                tzinfo=UTC
            )
        if len(parts) == 3 and parts[0] != 'segments':
            camera, date, name = parts
            match = VIDEO_NAME.fullmatch(name)
            if not (DATE.fullmatch(date) and match):
                return None
            if match[4]:
                return camera, parse_hour(match[4])
            local = dt.datetime.strptime(
                f'{date}T{match[1]}{match[2] or "00"}', '%Y-%m-%dT%H%M'
            ).replace(tzinfo=zone, fold=1 if match[3] else 0)
            return camera, local.astimezone(UTC)
    except ValueError:
        return None
    return None


def segment_seconds(names, empty=()):
    """Estimates how much footage segments named MM.SS.mp4 within an hour hold.

    Each segment lasts until the next one starts. The last one, and any gap
    longer than twice the usual, where the camera was off, counts as one usual
    segment. The usual length is the commonest gap, the shortest of them on a
    tie. The segments in `empty` hold nothing, so they count for nothing, and
    only mark where the one before them ends.
    """
    starts = {}
    for name in [*names, *empty]:
        match = re.fullmatch(r'(\d{2})\.(\d{2})\.mp4', name)
        if match:
            starts[int(match[1]) * 60 + int(match[2])] = name not in empty
    if not any(starts.values()):
        return 0
    ordered = sorted(starts)
    gaps = [(b - a, starts[a]) for a, b in zip(ordered, ordered[1:])]
    usual = min(statistics.multimode(g for g, _ in gaps)) if gaps else 10
    held = sum(g if g <= 2 * usual else usual for g, holds in gaps if holds)
    return held + (usual if starts[ordered[-1]] else 0)


def records_continuously(camera):
    """Whether Frigate's /api/config says a camera keeps every segment.

    The config Frigate serves is the one it runs with, so a camera or its
    recording turned off at runtime, from Home Assistant or MQTT, reads as off
    here too. A camera that keeps only the segments with motion, or with an
    alert or a detection in them, can rightly write none for hours, so only one
    that keeps them all is expected to write one every few seconds.
    """
    return continuous_days(camera) > 0


def continuous_days(camera):
    """For how many days Frigate keeps every segment of a camera, 0 for one it
    does not record continuously. Older ones it may keep in part, such as those
    with motion."""
    if not isinstance(camera, dict) or camera.get('enabled', True) is False:
        return 0
    record = camera.get('record') or {}
    if not record.get('enabled'):
        return 0
    try:
        return max(0, float((record.get('continuous') or {}).get('days') or 0))
    except (TypeError, ValueError):
        return 0


# --------------------------------------------------------------------------
# Joining segments


class Piece(typing.NamedTuple):
    """One segment of a video made here."""

    path: str
    # How long the file lasts, which is how far on ffmpeg starts the next.
    seconds: float
    # How long its video track says it lasts, which can end before the audio.
    video: float
    # Where in the file to start, in seconds.
    inpoint: int = 0
    # How far into the hour it starts, in seconds.
    start: int = 0
    # The codec of a card, which is no footage.
    card: str = ''
    # Where in the file to stop, in seconds, or None for its end. `seconds` is
    # then the same.
    outpoint: float | None = None
    # How much of it before the inpoint is in the video all the same, since
    # ffmpeg starts from the keyframe before; see Backup.from_keyframe.
    lead: float = 0
    # The format of its video, and the parameter sets in its header for H.265.
    config: tuple | None = None

    @classmethod
    def of(cls, path, inpoint=0, start=0):
        """The piece a segment on disk is, or None when it cannot be read."""
        try:
            parser = Mp4Duration().read(path)
            video = parser.seconds()
        except (OSError, struct.error, IndexError):
            return None
        if not video:
            return None
        duration, timescale = parser.movie or (0, 0)
        seconds = duration / timescale if duration and timescale else video
        return cls(path, seconds, video, inpoint, start, config=parser.config)

    @property
    def length(self):
        """How long it lasts in the video."""
        return self.seconds - self.inpoint + self.lead

    def cut(self, seconds):
        """Its first seconds alone."""
        return self._replace(seconds=seconds, video=seconds, inpoint=0, outpoint=seconds)


def joined_seconds(pieces):
    """How long the video joined from some pieces lasts, and by how much less
    it can be told apart from one with a piece missing.

    ffmpeg starts each piece where the one before it ends, so the length is
    known to within a frame or two, and half the shortest segment is a wide
    margin that still shows any one that was skipped. The cards count in the
    length and not in the margin, so none makes up for footage that is missing.
    """
    lengths = [piece.length for piece in pieces[:-1]]
    last = pieces[-1]
    lengths.append(last.length - max(0, last.seconds - last.video))
    footage = [length for length, piece in zip(lengths, pieces) if not piece.card]
    return sum(lengths), max(0.5, min(footage) / 2)


def missing_stretches(pieces, whole=True):
    """The stretches of an hour, as (start, end) in seconds, longer than
    CARD_LEAST that none of its pieces covers.

    `whole` is False when the last segment of the hour before may have run into
    this one with footage that is not here. The first seconds, as many as that
    can be, are then in no gap.
    """
    found = []
    covered = 0 if whole else min(20, pieces[0].start)
    for piece in pieces:
        if piece.start - covered > CARD_LEAST:
            found.append((round(covered), piece.start))
        covered = max(covered, piece.start + piece.seconds - piece.inpoint)
    if 3600 - covered > CARD_LEAST:
        found.append((round(covered), 3600))
    return found


def fraction(text, default=None):
    """A pair such as 1:1 or 1/90000 of ffprobe's, as two whole numbers, or
    `default` when it is not one or has a 0."""
    match = re.fullmatch(r'(\d+)[:/](\d+)', str(text))
    if not match or not int(match[1]) or not int(match[2]):
        return default
    return int(match[1]), int(match[2])


class JoinedSegments:
    """One video of an hour's segments, read as it is made.

    It is made by the command Frigate's clip endpoint runs, the segments
    copied as they are into a fragmented MP4 written to a pipe, so it reads as
    Frigate's clip does, and nothing touches the disk.

    ffmpeg stops at a segment it cannot open, or leaves out what it cannot
    read of one, and still exits with 0, so any error it writes counts as a
    failure. The one exception is a segment whose first timestamp comes before
    the last of the segment before it, as in H.265 with B-frames, which ffmpeg
    puts right by itself. `-xerror` would fail on that one too.
    """

    HARMLESS = re.compile(r'Non-monotonic DTS|^\s*Last message repeated \d+ times')

    def __init__(self, ffmpeg, pieces):
        self.errors = tempfile.TemporaryFile()
        # A card has parameter sets of its own. For H.264 ffmpeg writes each
        # file's into the stream, before each keyframe. For H.265 it has to be
        # asked to, or the footage after a card would be read with the card's.
        parameters = (
            ['-bsf:v', 'hevc_mp4toannexb'] if any(p.card == 'hevc' for p in pieces) else []
        )
        try:
            self.process = subprocess.Popen(
                [
                    ffmpeg, '-hide_banner', '-nostats', '-v', 'error',
                    '-protocol_whitelist', 'pipe,file', '-f', 'concat', '-safe', '0',
                    '-i', 'pipe:0', '-c', 'copy', *parameters,
                    '-movflags', 'frag_keyframe+empty_moov', '-f', 'mp4', 'pipe:1',
                ],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=self.errors,
            )
        except BaseException:
            self.errors.close()
            raise
        # A path in a list read from a pipe is taken as relative to the pipe,
        # unless it names its protocol.
        listing = self.header(pieces) + ''.join(
            self._file(piece)
            + (f'inpoint {piece.inpoint}\n' if piece.inpoint else '')
            + (f'outpoint {piece.outpoint:.3f}\n' if piece.outpoint else '')
            + (f'duration {piece.seconds:.3f}\n' if piece.card or piece.outpoint else '')
            for piece in pieces
        )
        try:
            with self.process.stdin as stdin:
                stdin.write(listing.encode())
        except OSError:
            # ffmpeg is gone already, and read says why.
            pass

    @staticmethod
    def _file(piece):
        return "file 'file:{}'\n".format(piece.path.replace("'", "'\\''"))

    @classmethod
    def header(cls, pieces):
        """What goes before the pieces in the list, for a video that starts
        with a card.

        The video's header is the first file's, and footage that carries no
        parameter sets of its own is read with the ones there. So the first
        file is always footage: a segment that stops before its first frame,
        and gives its header and nothing else.
        """
        footage = next((piece for piece in pieces if not piece.card), None)
        if not pieces[0].card or footage is None:
            return ''
        # Its first frames can come before 0, by as much as B-frames reorder.
        return cls._file(footage) + 'outpoint -60\nduration 0\n'

    def __enter__(self):
        return self

    def __exit__(self, *_):
        if self.process.poll() is None:
            self.process.kill()
        self.process.stdout.close()
        self.process.wait()
        self.errors.close()

    def read(self, size):
        data = self.process.stdout.read(size)
        if len(data) < size:
            code = self.process.wait()
            self.errors.seek(0)
            output = '\n'.join(
                line
                for line in self.errors.read().decode(errors='replace').splitlines()
                if line.strip() and not self.HARMLESS.search(line)
            )
            if code != 0 or output:
                raise Unfit(
                    f'ffmpeg could not join the segments: it {ended(code)}: '
                    + Backup._tail(output)
                )
        return data


# --------------------------------------------------------------------------
# The backup


class Settings:
    def __init__(self, options, environ=None):
        environ = os.environ if environ is None else environ
        self.remote = str(options.get('remote') or 'gdrive:Frigate')
        name, colon, path = self.remote.partition(':')
        if not name or not colon or not path.strip().strip('/').strip():
            raise ValueError(
                f'The remote {self.remote} is the root of {name or "a"} remote. '
                f'Frigate Backup needs a folder of its own there, such as '
                f'{name or "gdrive"}:Frigate, and will not write to the root of one.'
            )
        self.interval = max(1, int(options.get('interval_minutes', 2)))
        self.retention_days = max(1, int(options.get('retention_days', 30)))
        self.frigate_url = str(
            options.get('frigate_url') or 'http://ccab4aaf-frigate:5000'
        ).rstrip('/')
        self.cameras = [str(c) for c in options.get('cameras') or []]
        self.consolidate = bool(options.get('consolidate_hourly', True))
        self.backfill = bool(options.get('backfill', False))
        self.log_level = str(options.get('log_level') or 'info')
        self.recordings = environ.get(
            'FRIGATE_BACKUP_RECORDINGS', '/media/frigate/recordings'
        )
        self.data = environ.get('FRIGATE_BACKUP_DATA', '/data')
        self.rclone_config = environ.get(
            'FRIGATE_BACKUP_RCLONE_CONFIG', '/config/rclone.conf'
        )
        self.rclone = environ.get('FRIGATE_BACKUP_RCLONE', 'rclone')
        self.ffmpeg = environ.get('FRIGATE_BACKUP_FFMPEG', 'ffmpeg')
        self.ffprobe = environ.get('FRIGATE_BACKUP_FFPROBE', 'ffprobe')
        self.font = environ.get(
            'FRIGATE_BACKUP_FONT', '/usr/share/fonts/cantarell/Cantarell-VF.otf'
        )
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
        # The language the notifications are written in: None until it is
        # asked for in a cycle, and the last one Home Assistant gave.
        self._language = None
        self.known_language = None
        # Home Assistant's configuration, read at most once a cycle: False
        # until it is asked for.
        self._config = False
        self.frigate_cameras = None
        # For how many days Frigate keeps every segment of each camera it
        # records continuously, as of the last time it answered.
        self.continuous = {}
        self.heartbeat = os.environ.get(
            'FRIGATE_BACKUP_HEARTBEAT', '/tmp/frigate-backup-heartbeat'
        )
        self.stopping = False
        self.child = None
        self.warned = set()
        # The time of this process's first cycle.
        self.started_at = None
        # The time before this process's first cycle that nobody watched the
        # recordings: from the last heartbeat, or from the beginning when
        # there is none, to the first cycle. Footage is only counted as
        # stopped for time the application itself was there to watch. None
        # when there was no such time.
        self.unwatched = None
        # Each camera's "since" as the processes before this one left it, by
        # its newest segment then; see watch_recordings. Read on the first
        # cycle.
        self.stale_from = None
        # The hour, by its state key, whose video is being made.
        self.making = None

    def stop(self):
        """Asks the cycle to end between two hours, and ends rclone's run.

        Called from the signal handler, so it only sets a flag and signals the
        child: whatever was interrupted is redone on the next start.
        """
        self.stopping = True
        child = self.child
        if child is not None and child.poll() is None:
            child.terminate()

    def _check_stop(self):
        if self.stopping:
            raise Stopped()

    def _start(self, command, **kwargs):
        process = subprocess.Popen(command, **kwargs)
        self.child = process
        # A stop that came between the Popen and the line above.
        if self.stopping:
            process.terminate()
        return process

    @staticmethod
    def _kill(process):
        if process.poll() is None:
            process.kill()
        process.wait()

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
        if 'videos_told' not in state:
            # Up to 0.4.1 the notification about hourly videos was raised every
            # cycle, with every hour it had to name, so those are told already.
            state['videos_told'] = {
                key: 'named' for key in state.get('video_trouble') or {}
                if state.get('videos_notified')
            }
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
        self._check_stop()
        process = self._start(
            command,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        try:
            stdout, stderr = process.communicate()
        finally:
            self.child = None
        if process.returncode not in ok_codes:
            self._check_stop()
            raise BackupError(
                f'rclone {args[0]} failed: it {ended(process.returncode)}: '
                + self.redact(self._tail(stderr))
            )
        return subprocess.CompletedProcess(command, process.returncode, stdout, stderr)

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

    def ha_config(self):
        """Home Assistant's configuration, read at most once a cycle.

        It holds both the time zone and the language, so the two share one
        request. None when Home Assistant did not answer, and an empty
        configuration when it answered with something that is not one.
        """
        if self._config is not False:
            return self._config
        try:
            config = self.home_assistant('GET', 'config')
        except HA_ERRORS as error:
            if isinstance(error, urllib.error.HTTPError):
                error.close()
            self.log.debug(f'Could not read the configuration of Home Assistant: {error}')
            config = None
        else:
            if not isinstance(config, dict):
                config = {}
        self._config = config
        return config

    def time_zone(self, quiet=False):
        """Home Assistant's time zone, which names the hourly videos.

        `quiet` leaves out the warnings, for a notification that only falls
        back to UTC without one.
        """
        if self.zone:
            return self.zone
        names = [(self.ha_config() or {}).get('time_zone'), self.settings.timezone]
        for name in names:
            if not name or not isinstance(name, str):
                continue
            try:
                self.zone = zoneinfo.ZoneInfo(name)
                self.log.info(f'Naming the hourly videos in {name} time')
                return self.zone
            except (zoneinfo.ZoneInfoNotFoundError, ValueError):
                if not quiet:
                    self.log.warning(f'Unknown time zone {name}')
        # Not remembered, so the next cycle asks again.
        if not quiet:
            self.log.warning('No time zone known yet, so hourly videos wait for one')
        return None

    def language(self):
        """The language the notifications are written in, from Home
        Assistant's own.

        Asked when the application starts, and then once a cycle, the first
        time a notification is written, so that a change of language reaches
        the next notification without a restart. When Home Assistant does not
        answer, the last language it gave is kept. An answer that names no
        language is English, as any language not written here is.
        """
        if self._language:
            return self._language
        config = self.ha_config()
        if config is None:
            language = self.known_language or 'en'
        else:
            answer = config.get('language')
            # Any other language, Portugal's Portuguese included, gets English.
            language = next(
                (name for name in NOTIFICATIONS if name.lower() == str(answer).lower()), 'en'
            )
            if language != self.known_language:
                named = (
                    f"Home Assistant's {answer}" if answer else 'Home Assistant, which named none'
                )
                self.log.info(f'Writing the notifications in {language}, for {named}')
            self.known_language = language
        self._language = language
        return language

    def text(self, key, **values):
        """One piece of a notification, in the language it is written in.

        A text with a singular and a plural takes the form its count asks
        for: `count`, or the counts PLURAL_BY names for it.
        """
        text = NOTIFICATIONS[self.language()][key]
        if isinstance(text, dict):
            forms = tuple(plural(values[name]) for name in PLURAL_BY.get(key, ('count',)))
            text = text[forms if len(forms) > 1 else forms[0]]
        return text.format(**values)

    def when(self, moment, minutes=False):
        """A date and time as a notification names it, in Home Assistant's time
        zone and the way its language writes them, or in UTC, said so, while no
        zone is known.

        An hour is named by its hour alone, unless the zone is not a whole
        number of hours from UTC; `minutes` names a moment to the minute.
        """
        texts = NOTIFICATIONS[self.language()]
        zone = self.time_zone(quiet=True)
        local = moment.astimezone(zone or UTC)
        time = local.strftime(texts['minutes' if minutes or local.minute else 'time'])
        if zone is None:
            time = self.text('utc', time=time)
        return self.text('when', date=local.strftime(texts['date']), time=time)

    def hour_text(self, key):
        """An hour as a notification names it, by its state key."""
        camera, text = key.rsplit(' ', 1)
        return self.text('hour', camera=camera, when=self.when(parse_hour(text)))

    def load_frigate_cameras(self, now):
        url = f'{self.settings.frigate_url}/api/config'
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                config = json.loads(response.read())
            configs = config.get('cameras') or {}
            cameras = sorted(configs.keys())
            continuous = {c: continuous_days(configs[c]) for c in cameras}
            recording = {c for c in cameras if records_continuously(configs[c])}
        except (OSError, ValueError, AttributeError, http.client.HTTPException) as error:
            if isinstance(error, urllib.error.HTTPError):
                error.close()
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
        self.continuous = {c: days for c, days in continuous.items() if days}
        # Since when each camera has been recording continuously, as far as
        # this application has seen. Kept in the state, so that a Frigate that
        # stops answering is still held to the cameras it last reported.
        since = self.state.setdefault('recording_since', {})
        for camera in list(since):
            if camera not in recording:
                del since[camera]
        for camera in sorted(recording):
            since.setdefault(camera, now.isoformat())

    def frigate_tracks(self, hour, camera):
        """Whether Frigate's database holds recordings of one camera's hour:
        True or False, or None when Frigate could not say.

        Frigate's files can outlive its database. After a crash or a database
        reset, an hour's segments can stay on disk while Frigate knows nothing
        of them, and it answers 400 to a clip of that hour, every time. Its
        segments are then all that can be backed up. The second at each end is
        left out, so the segments either side of the hour do not count.
        """
        start = int(hour.timestamp())
        recordings = self.frigate_recordings(camera, start + 1, start + 3599)
        return None if recordings is None else bool(recordings)

    def frigate_recordings(self, camera, start, end):
        """What Frigate's database has of one camera between two times, or None
        when Frigate could not say."""
        url = (
            f'{self.settings.frigate_url}/api/{urllib.parse.quote(camera)}'
            f'/recordings?after={start}&before={end}'
        )
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                recordings = json.loads(response.read())
        except (OSError, ValueError, http.client.HTTPException) as error:
            if isinstance(error, urllib.error.HTTPError):
                error.close()
            self.log.debug(f'Could not ask Frigate for the recordings of {camera}: {error}')
            return None
        return recordings if isinstance(recordings, list) else None

    def recorded_starts(self, hour, camera):
        """When each recording Frigate's database has of one camera's hour
        starts, in whole seconds since 1970, as its file is named, or None when
        Frigate could not say. The one that runs into the hour is among them."""
        start = int(hour.timestamp())
        recordings = self.frigate_recordings(camera, start, start + 3599)
        try:
            return None if recordings is None else {int(r['start_time']) for r in recordings}
        except (TypeError, KeyError, ValueError, OverflowError):
            return None

    def frigate_uptime(self):
        """How long Frigate has been running, or None when it does not say."""
        url = f'{self.settings.frigate_url}/api/stats'
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                return dt.timedelta(seconds=json.loads(response.read())['service']['uptime'])
        except (
            OSError, ValueError, TypeError, KeyError, OverflowError, http.client.HTTPException
        ) as error:
            if isinstance(error, urllib.error.HTTPError):
                error.close()
            return None

    def selected(self, camera):
        if camera == RESERVED_CAMERA:
            if camera not in self.warned:
                self.warned.add(camera)
                self.log.warning(
                    f'A camera called {camera} is not backed up: {self.settings.remote}/'
                    f'{camera}/ holds the segments of every camera. Rename it in Frigate '
                    'to back it up.'
                )
            return False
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
        """Each finished segment of an hour, by name, with its size and mtime.

        Empty ones are left out: Frigate or the host stopping abruptly can
        leave a segment with nothing in it, which is no footage, so it is
        neither copied nor counted.
        """
        return {k: v for k, v in self._finished(hour, camera, now).items() if v[0]}

    def empty_segments(self, hour, camera, now):
        """The names of an hour's finished segments that hold nothing."""
        return {k for k, v in self._finished(hour, camera, now).items() if not v[0]}

    def breaks_clip(self, hour, camera, now):
        """Whether an empty segment would cut Frigate's clip of an hour short.

        Frigate's clip endpoint has ffmpeg join every segment its database has
        for the hour, and ffmpeg ends the video at the first it cannot open,
        without a word. The first can be the last of the hour before, which
        Frigate includes when it runs into this one, and then there is no
        video at all.
        """
        if self.empty_segments(hour, camera, now):
            return True
        before = self._finished(hour - HOUR, camera, now)
        return bool(before) and not before[max(before)][0]

    def _finished(self, hour, camera, now=None):
        """Each segment of an hour, by name, with its size and mtime: those
        finished by `now`, or every one that is there when it is None."""
        found = {}
        try:
            entries = list(os.scandir(self.local_dir(hour, camera)))
        except FileNotFoundError:
            return found
        cutoff = (now - MIN_AGE).timestamp() if now else float('inf')
        for entry in entries:
            # Only what retention would know for a segment, so nothing goes
            # up that it would never delete.
            if not entry.is_file() or not SEGMENT_NAME.fullmatch(entry.name):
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

    def watch_recordings(self, now):
        """Notes each camera's newest finished segment, and which have stopped.

        Returns, for each camera Frigate records continuously that has written
        nothing for STALE_AFTER, when its footage stopped: its newest segment,
        or when it was first seen recording if it has written none since. A
        Frigate that is down writes nothing, so nothing is copied and nothing
        fails, and this is the only way that shows.

        Only the time the application was there to watch counts, so the time
        it was away, from its last heartbeat to this process's first cycle,
        moves "when" forward by as much. After the host was off, that cycle can
        come before Frigate has finished a segment, and the time the host was
        off is not the application's to report, however short. A camera that
        was already reported stopped when the application went away, as for a
        restart in the middle of a real stop, is still reported from when it
        stopped.

        Each camera's "since", once moved, is kept in the state with the newest
        segment it was moved from, so that the process after this one starts
        from it rather than from that segment, while the camera has written
        nothing newer. Two times away in a row are then both left out, and a
        restart soon after a long time away does not count that time again.
        """
        newest = self.state.setdefault('newest_segment', {})
        if self.frigate_cameras is not None:
            # Cameras Frigate no longer has, or that are no longer backed up.
            for camera in [c for c in newest if not self.selected(c)]:
                del newest[camera]
        current = floor_hour(now)
        for hour in (current - HOUR, current):
            for camera in self.local_cameras(hour):
                if not self.selected(camera):
                    continue
                found = self.local_segments(hour, camera, now)
                if not found:
                    continue
                written = dt.datetime.fromtimestamp(max(m for _, m in found.values()), UTC)
                known = newest.get(camera)
                if not known or written > dt.datetime.fromisoformat(known):
                    newest[camera] = written.isoformat()
        stopped = {}
        recording = self.state.get('recording_since', {})
        moved = self.state.setdefault('stale_from', {})
        if self.stale_from is None:
            self.stale_from = dict(moved)
        for camera in [c for c in moved if c not in recording or not self.selected(c)]:
            del moved[camera]
        for camera, since in sorted(recording.items()):
            if not self.selected(camera):
                continue
            last = dt.datetime.fromisoformat(since)
            if newest.get(camera):
                last = max(last, dt.datetime.fromisoformat(newest[camera]))
            raw = last
            before = self.stale_from.get(camera)
            if before and before['newest'] == raw.isoformat():
                last = dt.datetime.fromisoformat(before['since'])
            if self.unwatched:
                away, back = self.unwatched
                reported = away is not None and away - last > STALE_AFTER
                if not reported and last < back:
                    last += back - (last if away is None else max(last, away))
            if last != raw:
                moved[camera] = {'newest': raw.isoformat(), 'since': last.isoformat()}
            else:
                moved.pop(camera, None)
            if now - last > STALE_AFTER:
                stopped[camera] = last
        return stopped

    # -- step 1: segments ------------------------------------------------------

    @contextlib.contextmanager
    def names_file(self, names):
        """The path of a file with these names, for --files-from-raw."""
        with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as listing:
            listing.write('\n'.join(names) + '\n')
        try:
            yield listing.name
        finally:
            os.unlink(listing.name)

    def copy_segments(self, hour, camera, now):
        """Copies the segments of one camera's hour that the remote lacks.

        One the remote has more of is left alone: a power cut can cut short a
        segment that was copied whole, and then the remote has the only copy.

        Returns how many finished segments the hour has locally.
        """
        local = self.local_segments(hour, camera, now)
        if not local:
            return 0
        destination = self.segments_path(hour, camera)
        remote = self.list_remote(destination)
        missing = sorted(
            name for name, (size, _) in local.items() if remote.get(name, -1) < size
        )
        shorter = {
            f'{destination}/{name}' for name, (size, _) in local.items()
            if remote.get(name, -1) > size
        }
        for path in sorted(shorter - self.warned):
            self.warned.add(path)
            self.log.warning(
                f"{path} is longer than what is left of it on Frigate's disk, so it is kept"
            )
        if missing:
            with self.names_file(missing) as listing:
                self.rclone(
                    'copy',
                    self.local_dir(hour, camera),
                    destination,
                    '--files-from-raw',
                    listing,
                    '--no-traverse',
                )
            self.state['last_upload'] = now.isoformat()
            self.state['last_upload_file'] = f'{destination}/{missing[-1]}'
            self.log.info(
                f'Copied {len(missing)} segment(s) of {camera} for '
                f'{hour:%Y-%m-%d %H}:00 UTC'
            )
        return len(local)

    # -- step 2: hourly videos -------------------------------------------------

    def open_clip(self, hour, camera, past=0):
        """Frigate's own clip of one hour, and of `past` seconds after it, to
        be read."""
        start = int(hour.timestamp())
        end = int((hour + HOUR).timestamp()) + past
        url = (
            f'{self.settings.frigate_url}/api/{urllib.parse.quote(camera)}'
            f'/start/{start}/end/{end}/clip.mp4'
        )
        try:
            return urllib.request.urlopen(url, timeout=600)
        except urllib.error.HTTPError as error:
            with error:
                detail = error.read(500).decode(errors='replace').strip()
            raise BackupError(
                f'Frigate answered {error.code} for {camera} at {hour:%Y-%m-%d %H}:00 UTC: '
                + self.redact(detail)
            )
        except (OSError, http.client.HTTPException) as error:
            raise BackupError(f'Could not reach Frigate at {url}: {error!r}')

    def runs_past(self, hour, camera):
        """How many seconds the last segment of an hour runs into the next, up
        to a whole one, and its name, or 0 and None."""
        held = [name for name, (size, _) in self._finished(hour, camera).items() if size]
        if not held:
            return 0, None
        name = max(held)
        piece = Piece.of(os.path.join(self.local_dir(hour, camera), name))
        past = int(name[:2]) * 60 + int(name[3:5]) + piece.seconds - 3600 if piece else 0
        return (math.ceil(past), name) if past > 0 else (0, None)

    def past_the_hour(self, hour, camera):
        """How many seconds after an hour its clip has to go on for.

        Frigate cuts a clip at the hour, in the middle of its last segment, and
        what is left of that is at the start of the next hour's video. When no
        video is to come of the next hour, as when the camera went off, it is in
        none, and the segment goes with its own hour. So it is asked for here.
        Should footage of the next hour still come, both videos have those few
        seconds.
        """
        after = hour + HOUR
        entry = self.state['hours'].get(f'{camera} {hour_id(after)}') or {}
        if self._has_segments(after, camera) and entry.get('status') not in ('kept', 'untracked'):
            return 0
        past, _ = self.runs_past(hour, camera)
        # A second more, as Frigate drops the fraction of a second where it cuts,
        # and may take the segment to be a little longer.
        return past + 1 if past else 0

    def keep_start(self, hour, camera):
        """Copies the segment that runs into an hour whose video failed to the
        remote, where the video of the hour before, which ends at the hour, took
        it from.

        Until this hour has its video, that segment is the only copy of its
        first seconds. Returns its name and size when this put it there, so that
        drop_start can take it away again.
        """
        before = hour - HOUR
        try:
            past, name = self.runs_past(before, camera)
            if not past:
                return None
            folder = self.segments_path(before, camera)
            path = os.path.join(self.local_dir(before, camera), name)
            size = os.path.getsize(path)
            there = self.list_remote(folder).get(name)
            if there is not None and there >= size:
                return None
            self.rclone('copyto', path, f'{folder}/{name}')
        except (BackupError, OSError) as error:
            self.log.warning(
                f'Could not copy the segment that runs into {camera} {hour_id(hour)}: {error}'
            )
            return None
        self.log.info(
            f'Copied {name} of {camera} {hour_id(before)} again, as it runs into '
            f'{hour_id(hour)}, which has no video yet'
        )
        return [name, size] if there is None else None

    def holds_start(self, hour, camera, start):
        """Whether the video just made of an hour has the segment keep_start put
        back: it is still on Frigate's disk, as it was copied."""
        name, size = start
        path = os.path.join(self.local_dir(hour - HOUR, camera), name)
        try:
            return self.runs_past(hour - HOUR, camera)[1] == name and os.path.getsize(path) == size
        except OSError:
            return False

    def drop_start(self, hour, camera, start):
        """Deletes the segment keep_start put back, now that the hour it runs
        into has its video.

        Only once the hour before has its own video too, which holds the rest
        of that segment. When it has none, as when it was given up on or the
        backfill sent its segments, the segment stays with them.
        """
        before = hour - HOUR
        zone = self.time_zone()
        if zone is None:
            return
        folder, video = video_name(before, zone)
        videos = self.list_remote(join(self.settings.remote, camera, folder))
        if not {video, f'{video[: -len(".mp4")]}-{hour_id(before)}Z.mp4'} & set(videos):
            return
        name, size = start
        folder = self.segments_path(before, camera)
        if self.list_remote(folder).get(name) == size:
            self.discard(f'{folder}/{name}')
            self.remove_empty(folder)

    def remove_empty(self, folder):
        """Removes a camera's folder of an hour's segments, and the hour's and
        the day's, each if it is empty."""
        for _ in range(3):
            # rmdir refuses a folder that still holds anything, such as
            # another camera's segments, which is all that is wanted.
            self.rclone('rmdir', '--retries', '1', folder, ok_codes=(0, 1, 3))
            folder = folder.rsplit('/', 1)[0]

    def check_copied(self, hour, camera, reference, held):
        """Raises BackupError unless every segment a video has to account for
        is on Frigate's disk as it was copied.

        They are deleted from the remote once the video is accepted. One that a
        disk that lost power has emptied or cut short is whole in the remote
        alone, and the size and the length of the video would not show a few of
        them missing. The hour's segments then stay there. Those Frigate had
        deleted before the video was begun are not in `reference`; see
        consolidate. One it deletes since then refuses the video, and the next
        try is made without it.
        """
        gone = [name for name, size in reference.items() if held.get(name) != size]
        if gone:
            raise BackupError(
                f'{len(gone)} segment(s) of {camera} {hour_id(hour)} are no longer on '
                f"Frigate's disk as they were copied, starting with {min(gone)}, so no "
                'video of the whole hour can be made here. Its segments are kept.'
            )

    def pieces(self, hour, camera, reference, held, now):
        """What to join an hour's video from: its segments, after the end of
        the last one of the hour before when it runs into this hour.

        Frigate cuts the clip of the hour before at the hour, so that end is in
        no other video.
        """
        self.check_copied(hour, camera, reference, held)
        folder = self.local_dir(hour, camera)
        pieces = {
            name: Piece.of(
                os.path.join(folder, name), start=int(name[:2]) * 60 + int(name[3:5])
            )
            for name in sorted(held)
        }
        unread = [name for name, piece in pieces.items() if piece is None]
        if unread:
            raise (Unknown if len(unread) == len(pieces) else BackupError)(
                f'{len(unread)} segment(s) of {camera} {hour_id(hour)} cannot be read, '
                f'starting with {unread[0]}. Its segments are kept.'
            )
        found = list(pieces.values())
        before = self._finished(hour - HOUR, camera, now)
        if before and before[max(before)][0]:
            name = max(before)
            into = 3600 - int(name[:2]) * 60 - int(name[3:5])
            piece = Piece.of(os.path.join(self.local_dir(hour - HOUR, camera), name), into)
            if piece is None:
                self.log.warning(
                    f'The last segment of {camera} {hour_id(hour - HOUR)} cannot be read, so '
                    f'whatever it holds of {hour_id(hour)} is not in its video'
                )
            elif piece.video > into:
                found.insert(0, piece)
        return found

    def unlike_database(self, hour, camera, held, pieces):
        """Whether Frigate's database has other segments of an hour than the
        ones on its disk.

        Its clip is made of those the database has. One on the disk alone, as
        after a crash or a restored database, is not in it, and one in the
        database alone ends it. When Frigate does not say, or knows nothing of
        the hour, this is False and its clip is asked for as ever.
        """
        recorded = self.recorded_starts(hour, camera)
        if not recorded:
            return False
        start = int(hour.timestamp())
        files = {start + int(name[:2]) * 60 + int(name[3:5]) for name in held}
        if pieces and pieces[0].inpoint:
            files.add(start - pieces[0].inpoint)
        return files != {s for s in recorded if s >= start or s in files}

    def from_keyframe(self, pieces):
        """The same pieces, the first with its real length in the video.

        ffmpeg can start a segment only at a keyframe, so one that is to start
        part way in starts at the keyframe before. That can be seconds earlier,
        enough to make up for a segment that is missing, so it is measured.
        """
        first = pieces[0]
        if not first.inpoint:
            return pieces
        parser = Mp4Duration()
        with self.join_segments([first]) as clip:
            while chunk := clip.read(1 << 20):
                parser.feed(chunk)
        lead = (parser.seconds() or 0) - joined_seconds([first._replace(lead=0)])[0]
        return [first._replace(lead=max(0, lead)), *pieces[1:]]

    def expects_footage(self, hour, camera, now):
        """Whether Frigate should have every second of an hour.

        A camera that keeps only the segments with motion has gaps by design,
        and naming each one missing footage would be a false alarm, and would
        turn a video of minutes into an hour of black. So has the oldest hour
        of any camera, once Frigate has begun to delete from it or from the one
        before.
        """
        days = self.continuous.get(camera)
        if days is None:
            # Only while Frigate has not answered since this process started.
            return self.frigate_cameras is None and camera in self.state.get(
                'recording_since', {}
            )
        try:
            return hour >= now - dt.timedelta(days=days) + 2 * HOUR
        except OverflowError:
            return True

    def gaps(self, hour, camera, now, pieces):
        """The stretches of an hour to show as cards, from its pieces."""
        if not pieces or not self.expects_footage(hour, camera, now):
            return []
        return missing_stretches(pieces, self.knows_hour_before(hour, camera, now))

    def knows_hour_before(self, hour, camera, now):
        """Whether whatever the hour before has of this one is among its
        pieces: its last segment can be read, or never held anything.

        One that a power cut emptied after it was copied is in the remote.
        """
        before = self._finished(hour - HOUR, camera, now)
        if not before:
            return True
        name = max(before)
        if before[name][0]:
            path = os.path.join(self.local_dir(hour - HOUR, camera), name)
            return Piece.of(path) is not None
        try:
            return not self.list_remote(self.segments_path(hour - HOUR, camera)).get(name)
        except BackupError:
            return False

    def unsettled(self, hour, camera, now):
        """Why footage of an hour may still arrive, or None.

        Frigate keeps a segment in memory until it has decided to keep it, and
        moves it to its place late when it is busy or has just started. Its
        file is then new, however old its name.
        """
        newest = None
        try:
            for entry in os.scandir(self.local_dir(hour, camera)):
                stamp = entry.stat().st_mtime
                newest = stamp if newest is None else max(newest, stamp)
        except FileNotFoundError:
            pass
        if newest is not None and now.timestamp() - newest < SETTLE.total_seconds():
            return 'segments of it are still arriving'
        uptime = self.frigate_uptime()
        if uptime is None:
            return 'Frigate is not answering'
        if uptime < SETTLE:
            return 'Frigate has only just started'
        return None

    def waits_for_footage(self, hour, camera, reference, now):
        """Why the video of an hour with a gap waits for a later cycle, or
        None. An hour without one never does."""
        if not self.expects_footage(hour, camera, now):
            return None
        held = {n: size for n, (size, _) in self.local_segments(hour, camera, now).items()}
        try:
            pieces = self.pieces(hour, camera, reference, held, now)
        except BackupError:
            return None
        if not self.gaps(hour, camera, now, pieces):
            return None
        return self.unsettled(hour, camera, now)

    def add_cards(self, hour, camera, reference, held, pieces, zone, now, stack, between=None):
        """The pieces of an hour's video with a card for each gap, or None when
        the hour has none or none could be made.

        `pieces` is the hour's segments, or None when they are not known yet. A
        card is as long as it takes for the footage after it to start at its own
        time, so that the video keeps the clock. `stack` closes the folder they
        are in once the video is made. `between` is called after each card, as
        many of them can take minutes.
        """
        if not self.expects_footage(hour, camera, now):
            return None
        key = f'{camera} {hour_id(hour)}'
        try:
            pieces = pieces or self.pieces(hour, camera, reference, held, now)
        except BackupError as error:
            self.log.debug(f'No gap of {key} is looked for: {error}')
            return None
        gaps = self.gaps(hour, camera, now, pieces)
        if not gaps:
            return None
        unsettled = self.unsettled(hour, camera, now)
        if unsettled:
            self.log.warning(f'The gaps of {key} are left out of its video, as {unsettled}')
            return None
        pieces = self.from_keyframe(pieces)
        folder = stack.enter_context(
            tempfile.TemporaryDirectory(prefix='cards-', ignore_cleanup_errors=True)
        )
        found = []
        # Where in the hour the video has got to.
        position = min(gaps[0][0], pieces[0].start)
        left = list(pieces)
        for number, (start, end) in enumerate(gaps):
            while left and left[0].start < end:
                position += left[0].length
                found.append(left.pop(0))
            if end - position < 1:
                # The footage before it ran on past its own time.
                continue
            near = found[-1] if found and not found[-1].card else (left or pieces)[0]
            path = os.path.join(folder, f'{number}.mp4')
            try:
                codec = self.make_card(
                    pieces[0], near, path, end - position, self.card_text(hour, start, end, zone)
                )
                card = Piece(path, end - position, end - position, start=start, card=codec)
                if left:
                    self.check_card(pieces[0] if found else None, card, left[0])
            except Stopped:
                raise
            except Exception as error:  # noqa: BLE001 - a full disk, for one
                self.log.warning(
                    f'The gap of {key} from {start} s to {end} s is left out of its video, as '
                    f'no card could be made for it: {error}'
                )
            else:
                found.append(card)
                position = end
            self.beat()
            if between:
                between()
        if not any(piece.card for piece in found):
            return None
        cards = [piece for piece in found if piece.card]
        self.log.info(
            f'{key} has {len(cards)} gap(s) without footage, {sum(c.seconds for c in cards):.0f} s '
            'in all, so its video is joined here, with a card for each'
        )
        return found + left

    def card_text(self, hour, start, end, zone):
        """The two lines of a card: what it is, and when, in Home Assistant's
        time zone, to the second when minutes would not tell its ends apart."""
        ends = [(hour + dt.timedelta(seconds=s)).astimezone(zone) for s in (start, end)]
        texts = NOTIFICATIONS[self.language()]
        key = 'minutes' if end - start >= 60 else 'seconds'
        first, last = (moment.strftime(texts[key]) for moment in ends)
        return self.text('card'), self.text('card_when', start=first, end=last)

    def run_tool(self, *command):
        """Runs ffmpeg or ffprobe and returns what it wrote."""
        self._check_stop()
        try:
            process = self._start(
                command,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                errors='replace',
            )
        except OSError as error:
            raise BackupError(f'Could not run {command[0]}: {error!r}')
        try:
            stdout, stderr = process.communicate(timeout=CARD_TIMEOUT)
        except subprocess.TimeoutExpired:
            self._kill(process)
            process.communicate()
            raise BackupError(f'{command[0]} took over {CARD_TIMEOUT} s')
        finally:
            self.child = None
        if process.returncode != 0:
            self._check_stop()
            raise BackupError(
                f'{command[0]} {ended(process.returncode)}: {self._tail(stderr)}'
            )
        return stdout

    def probe(self, path):
        """What ffprobe says of each stream of a file, in order."""
        output = self.run_tool(
            self.settings.ffprobe, '-v', 'error', '-show_streams', '-of', 'json', path
        )
        try:
            return json.loads(output)['streams']
        except (ValueError, KeyError) as error:
            raise BackupError(f'ffprobe gave no streams of {path}: {error!r}')

    def make_card(self, first, near, path, seconds, lines):
        """Writes a card that can be joined to an hour's footage without
        re-encoding it, and returns its codec.

        Joined files share the first one's streams, so the card has the same
        ones, in the same order and time base, and the picture and sound of the
        segment next to it. ffmpeg reads parameter sets of its own from each
        file; see JoinedSegments. Anything that cannot be matched raises
        BackupError.

        The picture is encoded once, for a few seconds, and then repeated, so a
        long gap costs no more than a short one.
        """
        streams = self.probe(near.path)
        kinds = [stream.get('codec_type') for stream in streams]
        if sorted(kinds) not in (['video'], ['audio', 'video']):
            raise BackupError(f'its segments hold {", ".join(map(str, kinds)) or "nothing"}')
        start = self.probe(first.path)
        shared = ('codec_type', 'codec_name', 'time_base')
        if [[s.get(k) for k in shared] for s in start] != [
            [s.get(k) for k in shared] for s in streams
        ]:
            raise BackupError('its segments are not all alike')
        video = streams[kinds.index('video')]
        audio = streams[kinds.index('audio')] if 'audio' in kinds else None
        base = fraction(video.get('time_base'))
        if base is None or base[0] != 1:
            raise BackupError(f'its time base is {video.get("time_base")}')
        codec, profile = video.get('codec_name'), video.get('profile')
        if codec == 'h264':
            names = {
                'Baseline': 'baseline', 'Constrained Baseline': 'baseline', 'Main': 'main',
                'High': 'high', 'High 10': 'high10',
            }
            # The number its parameter sets go by is one no camera is likely to
            # use, so that they never replace the footage's.
            encoder = [
                '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'zerolatency',
                '-x264-params', f'sps-id=31:keyint={CARD_KEYFRAMES}:scenecut=0',
            ]
            level = int(video.get('level') or 0)
            if level >= 10:
                encoder += ['-level', f'{level // 10}.{level % 10}']
        elif codec == 'hevc':
            if start[kinds.index('video')].get('codec_tag_string') == 'hvc1':
                # As Frigate records with apple_compatibility. A file marked so
                # has one set of parameters for all of it, the footage's, and
                # ffmpeg takes any other out.
                raise BackupError('its video is H.265 marked hvc1, which has room for no other')
            names = {'Main': 'main', 'Main 10': 'main10'}
            encoder = [
                '-c:v', 'libx265', '-preset', 'ultrafast', '-x265-params',
                f'log-level=error:repeat-headers=1:keyint={CARD_KEYFRAMES}'
                f':min-keyint={CARD_KEYFRAMES}:scenecut=0:bframes=0:rc-lookahead=0:ref=1'
                ':pools=none:frame-threads=1',
            ]
        else:
            raise BackupError(f'its video is {codec}')
        if profile not in names:
            raise BackupError(f'its video is {codec} {profile}')
        encoder += ['-profile:v', names[profile], '-pix_fmt', str(video.get('pix_fmt'))]
        for option, key in (
            ('-color_range', 'color_range'),
            ('-colorspace', 'color_space'),
            ('-color_primaries', 'color_primaries'),
            ('-color_trc', 'color_transfer'),
        ):
            if video.get(key) not in (None, 'unknown', 'reserved'):
                encoder += [option, video[key]]
        width, height = video.get('width'), video.get('height')
        shape = fraction(video.get('sample_aspect_ratio'), (1, 1))
        size = min(width // 18, height // 9)
        text = []
        for number, (line, scale, y) in enumerate(
            ((lines[0], 1, 'h/2-0.1*{0}'), (lines[1], 0.7, 'h/2+0.9*{0}'))
        ):
            # In a file, so that nothing in it is read as an option.
            name = f'{path}.{number}.txt'
            with open(name, 'w', encoding='utf-8') as file:
                file.write(line)
            text.append(
                f"drawtext=fontfile='{self.settings.font}':textfile='{name}':expansion=none"
                f':fontcolor=white:fontsize={max(8, round(size * scale))}'
                f':x=(w-text_w)/2:y={y.format(size)}:y_align=baseline'
            )
        still = path + '.still.mp4'
        quiet = (self.settings.ffmpeg, '-hide_banner', '-nostats', '-v', 'error', '-y')
        self.run_tool(
            *quiet, '-f', 'lavfi', '-i',
            f'color=black:s={width}x{height}:r=1:d={CARD_KEYFRAMES}',
            '-vf', ','.join([*text, f'setsar={shape[0]}/{shape[1]}']),
            *encoder, '-video_track_timescale', str(base[1]), still,
        )
        sound, order = [], ['-map', '0:v']
        if audio:
            if audio.get('codec_name') != 'aac' or audio.get('profile') != 'LC':
                raise BackupError(f'its sound is {audio.get("codec_name")} {audio.get("profile")}')
            rate, channels = audio.get('sample_rate'), audio.get('channels')
            if channels not in (1, 2):
                raise BackupError(f'its sound has {channels} channels')
            sound = ['-f', 'lavfi', '-i', f'anullsrc=r={rate}:cl={"mono" if channels == 1 else "stereo"}']
            order = ['-map', '0:v', '-map', '1:a', '-c:a', 'aac']
            if kinds[0] == 'audio':
                order = ['-map', '1:a', '-map', '0:v', '-c:a', 'aac']
        self.run_tool(
            *quiet, '-stream_loop', '-1', '-i', still, *sound, *order, '-c:v', 'copy',
            '-t', f'{seconds:.3f}', '-video_track_timescale', str(base[1]),
            '-use_editlist', '0', path,
        )
        os.unlink(still)
        made = self.probe(path)
        alike = shared + ('width', 'height', 'pix_fmt', 'sample_rate', 'channels')
        for want, got in zip(streams, made, strict=False):
            for key in alike:
                if want.get(key) != got.get(key):
                    raise BackupError(f'its {key} is {want.get(key)}, and the card has {got.get(key)}')
        if len(made) != len(streams):
            raise BackupError('the card has not the same streams')
        return codec

    def pictures(self, path, *options):
        """The pictures ffmpeg decodes from a file, as (seconds, checksum)."""
        output = self.run_tool(
            self.settings.ffmpeg, '-hide_banner', '-nostats', '-v', 'error', '-threads', '1',
            '-i', path, '-map', '0:v:0', '-fps_mode', 'passthrough', '-noautoscale',
            '-enc_time_base', 'demux', *options, '-f', 'framemd5', '-',
        )
        base = fraction((re.search(r'^#tb 0: (\S+)', output, re.M) or [None, ''])[1], (1, 1))
        rows = [line.split(',') for line in output.splitlines() if line and line[0] != '#']
        return [(int(row[2]) * base[0] / base[1], row[-1].strip()) for row in rows]

    def check_card(self, first, card, after):
        """Raises BackupError unless the footage after a card can be decoded.

        Its bytes and its length can be right, and every one of its frames lost
        all the same, when it is read with the parameter sets of the card. So
        the start of the video's first segment, unless the card comes before
        it, the card, and the start of the segment after it are joined as the
        video will be. The tenth picture that segment shows by itself has to be
        there after the card, the same to the last bit, which it is only when
        the keyframe it builds on was decoded too. Not the first, as ffmpeg can
        drop a picture or two where the stream changes. That it is there is
        what counts, and not what ffmpeg says: it complains of a segment that
        leans on the one before, and shows it right.
        """
        lead = [first.cut(1)] if first else []
        # A card repeats its first seconds.
        lead.append(card.cut(min(card.seconds, CARD_KEYFRAMES)))
        if not self.decodes_after(lead, after, card.path + '.check.mp4'):
            raise BackupError('the footage after it could not be decoded')

    def check_changes(self, hour, camera, pieces):
        """Raises BackupError when a change in how the footage of an hour is
        encoded would leave what comes after it unreadable in one video.

        A camera can be switched to another codec, and the header of the video,
        which names one, is the first segment's. H.265 can also have its
        parameter sets in the header of each file alone, and then what a camera
        recorded after its settings changed is there, as long and as big as it
        should be, and cannot be decoded. Frigate's clip is no different. So
        where one segment's header differs from the last one's, the start of
        it is joined behind the other and decoded, as check_card does. H.264
        that stays H.264 needs none of this: ffmpeg puts the header of each file
        in the stream.
        """
        seen = set()
        for before, after in zip(pieces, pieces[1:]):
            change = (before.config, after.config)
            if None in change or change[0] == change[1] or change in seen:
                continue
            seen.add(change)
            # Its first second and then nothing for a while, so that none of its
            # own pictures is taken for one of those after it.
            lead = [before.cut(1)._replace(seconds=5, video=5)]
            if before is not pieces[0]:
                lead.insert(0, pieces[0].cut(1))
            with tempfile.TemporaryDirectory(
                prefix='change-', ignore_cleanup_errors=True
            ) as folder:
                if self.decodes_after(lead, after, os.path.join(folder, 'check.mp4')):
                    continue
            raise BackupError(
                f'The encoding of {camera} changed {after.start // 60} min '
                f'{after.start % 60} s into {hour_id(hour)}, and one video cannot hold '
                'both parts so that they can be decoded. Its segments are kept.'
            )

    def decodes_after(self, lead, after, path):
        """Whether the start of a segment decodes, joined behind the pieces in
        `lead`, to the pictures it shows by itself. `path` is where to join
        them."""
        alone = self.pictures(after.path, '-frames:v', '10')
        if not alone:
            raise BackupError(f'{os.path.basename(after.path)} shows no picture by itself')
        shown, picture = alone[-1]
        pieces = [*lead, after.cut(shown + 1)]
        with self.join_segments(pieces) as clip, open(path, 'wb') as file:
            while chunk := clip.read(1 << 20):
                file.write(chunk)
        # Another segment can show the very same picture, in the dark.
        start = sum(piece.seconds for piece in lead) - lead[-1].seconds / 2
        found = any(when > start and what == picture for when, what in self.pictures(path))
        os.unlink(path)
        return found

    def join_segments(self, pieces):
        """The same clip made here, from the pieces given, to be read."""
        try:
            return JoinedSegments(self.settings.ffmpeg, pieces)
        except OSError as error:
            raise Unfit(f'Could not run ffmpeg: {error!r}')

    def stream_clip(self, hour, camera, destination, between=None, joined=None, past=0):
        """Streams the clip of one hour, and of `past` seconds after it, to
        the remote.

        Returns the bytes sent and the duration read from them. Nothing touches
        the disk: the clip goes from Frigate to rclone through this process,
        or from ffmpeg, when `joined` has the pieces to make it from. When
        the stream breaks off, rclone is killed before its input is closed, so
        it never takes the end of what it has for the end of the clip.

        `between`, when given, is called after each chunk, while rclone waits
        for the next one, and raises nothing but Stopped. The backfill copies
        the open hours' new segments through it.
        """
        if joined:
            response = self.join_segments(joined)
        else:
            response = self.open_clip(hour, camera, past)
        parser = Mp4Duration()
        sent = 0
        with response:
            try:
                first = response.read(1 << 20)
            except (OSError, http.client.HTTPException) as error:
                raise BackupError(f'The clip of {camera} broke off at once: {error!r}')
            if not first:
                if joined:
                    raise Unfit(f'ffmpeg made an empty video for {camera}')
                raise BackupError(f'Frigate sent an empty clip for {camera}')
            with tempfile.TemporaryFile() as errors:
                process = self._start(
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
                        if between:
                            between()
                            # Whatever between ran took its place; a stop
                            # has to reach this rclone again.
                            self.child = process
                        chunk = response.read(1 << 20)
                except Exception as error:  # noqa: BLE001 - IncompleteRead and the like
                    # rclone gone before its input was all written, as when
                    # its token was revoked, is rclone's failure rather than
                    # the stream's, and its own words say why.
                    # Its code before it is killed: after, it would be the
                    # kill's own.
                    code = process.poll()
                    # Killed first: closing its input would tell rclone the
                    # clip had ended, and it would upload what it had.
                    self._kill(process)
                    self.child = None
                    self._check_stop()
                    message = f'The clip of {camera} broke off after {sent} bytes: {error!r}'
                    if code is not None or isinstance(error, BrokenPipeError):
                        errors.seek(0)
                        output = self.redact(self._tail(errors.read().decode(errors='replace')))
                        if code is not None:
                            message += f'. rclone {ended(code)}: {output}'
                        else:
                            message += f'. rclone was still running, and was stopped: {output}'
                    raise (Unfit if isinstance(error, Unfit) else BackupError)(message)
                except BaseException:
                    self._kill(process)
                    self.child = None
                    raise
                finally:
                    try:
                        process.stdin.close()
                    except OSError:
                        pass
                code = process.wait()
                self.child = None
                if code != 0:
                    self._check_stop()
                    errors.seek(0)
                    output = errors.read().decode(errors='replace')
                    raise BackupError(
                        f'rclone rcat failed: it {ended(code)}: '
                        + self.redact(self._tail(output))
                    )
        return sent, parser.seconds()

    def discard(self, path):
        """Deletes a temporary upload, for good, and says so if it cannot."""
        try:
            self.rclone('deletefile', path, '--drive-use-trash=false', ok_codes=(0, 3, 4))
        except BackupError as error:
            self.log.warning(f'Could not delete {path}: {error}')

    def try_video(self, hour, camera, temporary, reference, empty, between, pieces):
        """Uploads one hour's video under its temporary name and checks it,
        from `pieces`, or from Frigate's clip when there are none.

        Returns what its folder held then, its size and its duration. A video
        that is not whole is deleted, and raises Unfit when that is the video's
        own doing.
        """
        try:
            # Passed only when there is one, as tests stand in for stream_clip
            # with the three arguments the live path gives it.
            extra = {'between': between} if between else {}
            if pieces:
                extra['joined'] = pieces
            elif past := self.past_the_hour(hour, camera):
                extra['past'] = past
            sent, seconds = self.stream_clip(hour, camera, temporary, **extra)
        except Stopped:
            raise
        except Exception:
            self.discard(temporary)
            raise
        video_folder, name = temporary.rsplit('/', 1)
        listing = self.list_remote(video_folder)
        uploaded = listing.get(name)
        expected_size = sum(reference.values())
        # What the cards take up is no footage.
        footage = sent
        if pieces:
            footage -= sum(os.path.getsize(piece.path) for piece in pieces if piece.card)
            # What was joined is known file by file, so a single one missing
            # shows, which is a fraction of a percent of the hour.
            expected_seconds, margin = joined_seconds(pieces)
        else:
            expected_seconds = segment_seconds(reference, empty)
            margin = (1 - DURATION_RATIO) * expected_seconds
        problems = []
        if uploaded != sent:
            problems.append(f'the remote holds {uploaded} bytes of the {sent} sent')
        if footage < SIZE_RATIO * expected_size:
            problems.append(
                f'it is {footage} bytes, against {expected_size} in its segments'
            )
        if seconds is None:
            problems.append('its duration could not be read')
        elif seconds < expected_seconds - margin:
            problems.append(
                f'it lasts {seconds:.0f} s, against about {expected_seconds:.0f} s '
                'in its segments'
            )
        if problems:
            self.discard(temporary)
            raise (BackupError if uploaded != sent else Unfit)(
                f'The video {temporary[: -len(PARTIAL)]} was not accepted: '
                + '; '.join(problems)
                + '. Its segments are kept.'
            )
        return listing, sent, seconds

    def upload_video(
        self, hour, camera, reference, zone, now, before_move=None, between=None, empty=(),
        between_cards=None, gone=(),
    ):
        """Makes one hour's video, the same way for the live backup and the
        backfill, and returns its path, its size and its duration.

        `reference` is the segments, by name and size, that the video has to
        account for. `before_move(video, size)` is called once the video is
        checked, before it is moved to its own name, so that a restart can tell
        it is there; a BackupError from it refuses the video. `between` is
        passed on to stream_clip. `empty` names the hour's segments known to
        hold nothing, for its duration. `between_cards` is called after each
        card made for it, `between` when there is none. `gone` names the
        segments Frigate has deleted since they were copied, which the video
        cannot have.
        """
        folder, name = video_name(hour, zone)
        video_folder = join(self.settings.remote, camera, folder)
        # Uploaded under a temporary name and moved into place only once
        # checked, so a name in the remote is always a whole video.
        temporary = join(video_folder, name + PARTIAL)
        held = {n: size for n, (size, _) in self.local_segments(hour, camera, now).items()}
        joined = pieces = unknown = None
        try:
            pieces = self.pieces(hour, camera, reference, held, now)
        except Unknown as error:
            unknown = error
            self.log.warning(
                f'None of the segments of {camera} {hour_id(hour)} can be read, so a change '
                'in how they are encoded would not show'
            )
        else:
            self.check_changes(hour, camera, pieces)
        # Why Frigate's own clip would not do. The checks of a clip allow for a
        # tenth of the hour, and those of a video joined here for no segment.
        if gone:
            why = f'Frigate has deleted {len(gone)} segment(s) of it since they were copied'
        elif self.breaks_clip(hour, camera, now):
            why = 'Frigate left empty segments around it, which would cut its clip short'
        elif self.unlike_database(hour, camera, held, pieces):
            why = "Frigate's database and its disk do not hold the same segments of it"
        else:
            why = None
        if why:
            if unknown:
                raise unknown
            self.log.info(
                f'{camera} {hour_id(hour)}: {why}, so its video is joined here from the '
                f'{len(held)} that hold footage'
            )
            joined = self.from_keyframe(pieces)
        # Whatever goes wrong with the cards costs the cards and never the video.
        with contextlib.ExitStack() as stack:
            try:
                # None where the remote has footage that Frigate no longer does.
                carded = None if gone else self.add_cards(
                    hour, camera, reference, held, pieces, zone, now, stack,
                    between_cards or between,
                )
            except Stopped:
                raise
            except Exception as error:  # noqa: BLE001 - a full disk, for one
                self.log.warning(
                    f'The gaps of {camera} {hour_id(hour)} are left out of its video: {error!r}'
                )
                carded = None
            ways = [carded, joined] if carded else [joined]
            for pieces in ways:
                try:
                    listing, sent, seconds = self.try_video(
                        hour, camera, temporary, reference, empty, between, pieces
                    )
                    break
                except Stopped:
                    raise
                except Exception as error:  # noqa: BLE001 - nor is it always Unfit
                    # A remote that fails has nothing to do with the cards, and
                    # the next try can have them.
                    remote = isinstance(error, BackupError) and not isinstance(error, Unfit)
                    if pieces is not carded or not carded or remote:
                        raise
                    self.log.warning(
                        f'The video of {camera} {hour_id(hour)} with its gaps as cards did '
                        f'not work, so it is made with them left out: {error}'
                    )
        # A file already under the plain name is never this hour's: one
        # this hour moved there whole was found at the top and taken as
        # done. So it belongs to another hour, such as one named before
        # Home Assistant's time zone changed, and is left alone, and this
        # hour takes the name that carries its UTC hour, which no other
        # hour can.
        stamped = f'{name[: -len(".mp4")]}-{hour_id(hour)}Z.mp4'
        if name in listing or stamped in listing:
            if name in listing:
                self.log.warning(
                    f'{join(video_folder, name)} belongs to another hour, so this '
                    f'one is called {stamped}'
                )
            name = stamped
        video = join(video_folder, name)
        if before_move:
            try:
                before_move(video, sent)
            except BackupError:
                self.discard(temporary)
                raise
        if name in listing:
            # Only ever the stamped name, which is this hour's alone: what
            # a run stopped part way left there.
            self.rclone('deletefile', video, ok_codes=(0, 3, 4))
        self.rclone('moveto', temporary, video)
        if self.list_remote(video_folder).get(name) != sent:
            raise BackupError(f'{video} is not in the remote after the move')
        return video, sent, seconds

    def consolidate(self, hour, camera, entry, now, between_cards=None, between=None):
        """Takes one hour as far towards done as it goes. `between_cards` and
        `between` are for upload_video.

        Returns True when a clip was streamed, so the caller can copy the open
        hours' new segments before the next one.
        """
        key = f'{camera} {hour_id(hour)}'
        segments = self.segments_path(hour, camera)
        streamed = False
        if entry['status'] == 'pending' and entry.get('video'):
            # Stopped after the move, before the state said so: the video was
            # checked before it was moved, so finding it whole is enough.
            folder, name = entry['video'].rsplit('/', 1)
            if self.list_remote(folder).get(name) == entry.get('size'):
                entry['status'] = 'uploaded'
        if entry['status'] == 'pending':
            zone = self.time_zone()
            if zone is None:
                return streamed
            listed = self.list_remote(segments)
            local = {
                name: size for name, (size, _) in self.local_segments(hour, camera, now).items()
            }
            missing = [name for name in local if not listed.get(name)]
            if listed and missing:
                raise BackupError(
                    f'{len(missing)} segment(s) of {key} are not in the remote yet'
                )
            # What is about to be deleted is what the video has to account
            # for, or, when nothing was copied, what Frigate holds. The empty
            # segments up to 0.4.1 copied are no footage.
            remote = {name: size for name, size in listed.items() if size}
            empty = self.empty_segments(hour, camera, now) | (set(listed) - set(remote))
            reference = remote or local
            # Frigate keeps no more of an alert or a detection than what is
            # around it, and only once it is over deletes the rest, which has
            # been copied by then. The video is made of what is left, and only
            # that is deleted from the remote. A segment still there, however
            # little is left of it, is not one of these; see check_copied.
            there = self._finished(hour, camera)
            gone = sorted(name for name in remote if name not in there)
            if gone and len(gone) == len(remote):
                if self.deleted_by_design(hour, camera, entry, now):
                    entry['status'] = 'kept'
                    self.keep_start(hour, camera)
                    self.log.info(
                        f'Frigate has deleted all of {key}, so it has no video; its {len(gone)} '
                        f'segment(s) stay in {segments} until the retention deletes them'
                    )
                    return streamed
                gone = []
            reference = {n: size for n, size in reference.items() if n not in gone}
            if not reference:
                self.log.info(f'No recordings of {camera} for {hour:%Y-%m-%d %H}:00 UTC')
                entry['status'] = 'done'
                return streamed
            waits = None
            since = entry.get('waiting_since')
            if since and dt.datetime.fromisoformat(since) > now:
                # Begun under a clock that was ahead, so it begins again.
                del entry['waiting_since']
                since = None
            if not gone and (
                not since or now - dt.datetime.fromisoformat(since) < CARD_WAIT
            ):
                try:
                    waits = self.waits_for_footage(hour, camera, reference, now)
                except Stopped:
                    raise
                except Exception as error:  # noqa: BLE001 - only the cards need it
                    self.log.warning(f'Could not look for gaps in {key}: {error!r}')
            if waits:
                entry.setdefault('waiting_since', now.isoformat())
                self.log.info(f'The video of {key} waits, as it has a gap and {waits}')
                return streamed
            self.log.info(f'Making the video of {camera} for {hour:%Y-%m-%d %H}:00 UTC')
            streamed = True

            def before_move(video, sent):
                # Frigate may have deleted some while the video was made, or
                # moved a late one to its place.
                held = {n: size for n, (size, _) in self._finished(hour, camera).items() if size}
                self.check_copied(hour, camera, reference, held)
                late = sorted(set(held) - set(reference))
                if late:
                    raise BackupError(
                        f'{len(late)} segment(s) of {key} arrived while its video was made, '
                        f'starting with {late[0]}, so it is made again with them'
                    )
                entry.update(video=video, size=sent, left=gone)
                if entry.get('start') and not self.holds_start(hour, camera, entry['start']):
                    del entry['start']
                self.save()

            self.making = key
            try:
                video, sent, seconds = self.upload_video(
                    hour, camera, reference, zone, now, before_move, between,
                    empty=empty - set(reference), between_cards=between_cards, gone=gone,
                )
            finally:
                self.making = None
            entry.update(status='uploaded', seconds=round(seconds, 1))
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
                entry.pop('video', None)
                raise BackupError(f'{folder}/{name} is no longer in the remote as uploaded')
            # Permanently, past the trash, for this step alone: the video
            # holds the same footage, and a trash full of segments would
            # count against the Drive's space for another 30 days.
            listed = self.list_remote(segments)
            left = [name for name in entry.get('left') or () if name in listed]
            if left:
                held = sorted(set(listed) - set(left))
                if held:
                    with self.names_file(held) as listing:
                        self.rclone(
                            'delete', segments, '--files-from-raw', listing,
                            '--drive-use-trash=false',
                        )
            elif listed:
                self.rclone('purge', segments, '--drive-use-trash=false')
            if not left:
                self.remove_empty(segments)
            if entry.get('start'):
                self.drop_start(hour, camera, entry['start'])
            entry['status'] = 'done'
            self.log.info(f'Deleted the segments of {key}, now in {entry["video"]}')
            if left:
                self.log.info(
                    f'{len(left)} segment(s) of {key} that Frigate had deleted are not in its '
                    f'video, and stay in {segments} until the retention deletes them'
                )
        return streamed

    def deleted_by_design(self, hour, camera, entry, now):
        """Whether Frigate deleted a whole hour the way it is set to, as when an
        alert ended just before it: the camera is not recorded continuously,
        its database has none of the hour either, and nothing failed before."""
        if entry.get('attempts') or self.expects_footage(hour, camera, now):
            return False
        recorded = self.recorded_starts(hour, camera)
        return recorded is not None and all(s < hour.timestamp() for s in recorded)

    # -- step 3: retention -----------------------------------------------------

    def retention(self, now):
        """Deletes, once a day, the videos and segments past the retention.

        Only files in the application's own layout are looked at, so nothing
        else under the remote is ever touched, and their age is the hour their
        names and folders give, not when they were uploaded. The days are
        counted back from the newest hour the remote holds, or from now if that
        is earlier, so a clock that jumps forward deletes nothing more, and a
        long outage keeps the last footage there is.

        One run deletes at most RETENTION_CAP of hours, the oldest, and leaves
        the rest to the next day's run. The window is fixed by the day's first
        attempt, so a run tried again the same day never reaches further. A run
        that fails is tried again an hour later, rather than listing the whole
        layout every cycle.

        A file a run could not delete is left out of the runs after it, so it
        never holds the window in place, and tried again a week later.
        """
        today = now.astimezone(UTC).strftime('%Y-%m-%d')
        if self.state.get('last_retention') == today:
            return
        tried = self.state.get('retention_tried_at')
        if tried and now - dt.datetime.fromisoformat(tried) < RETENTION_RETRY:
            return
        zone = self.time_zone()
        if zone is None:
            return
        self.state['retention_tried_at'] = now.isoformat()
        remote = self.settings.remote
        entries = self.list_layout()
        found = []
        for entry in entries:
            parsed = layout_hour(entry['Path'], zone)
            if parsed:
                found.append((parsed[1], parsed[0], entry['Path']))
        # Paths that could not be deleted before, and when each is tried
        # again. One that has gone since, by hand or at its retry, is
        # forgotten.
        stuck = self.state.setdefault('retention_stuck', {})
        strikes = self.state.setdefault('retention_strikes', {})
        present = {path for _, _, path in found}
        for kept in (stuck, strikes):
            for path in [p for p in kept if p not in present]:
                del kept[path]
        if found:
            newest = max(hour for hour, _, _ in found)
            anchor = min(floor_hour(now), newest)
            cutoff = anchor - dt.timedelta(days=self.settings.retention_days)
            open_hours = {
                key for key, e in self.state['hours'].items()
                if e['status'] in ('pending', 'uploaded')
            }
            due = sorted(
                (hour, path) for hour, camera, path in found
                if hour + HOUR <= cutoff and f'{camera} {hour_id(hour)}' not in open_hours
            )
        else:
            cutoff, due = None, []
        fresh = [(hour, path) for hour, path in due if path not in stuck]
        retried = sorted(
            path for _, path in due
            if path in stuck and now >= dt.datetime.fromisoformat(stuck[path])
        )
        waiting = sum(1 for _, path in due if path in stuck) - len(retried)
        if waiting:
            self.log.warning(
                f'Leaving out {waiting} file(s) past the retention that could not be '
                'deleted before; each is tried again a week after it failed'
            )
        doomed = []
        if fresh:
            window = self.state.get('retention_window') or {}
            if window.get('day') == today:
                limit = dt.datetime.fromisoformat(window['limit'])
            else:
                limit = fresh[0][0] + RETENTION_CAP
                self.state['retention_window'] = {'day': today, 'limit': limit.isoformat()}
            doomed = [path for hour, path in fresh if hour < limit]
            left = len(fresh) - len(doomed)
            if left:
                self.log.warning(
                    f'{len(fresh)} file(s) are past the retention, more than '
                    f'{RETENTION_CAP.days} days of hours. Deleting those of hours '
                    f'before {limit:%Y-%m-%d %H}:00 UTC now, and the other {left} '
                    'in the next runs, one a day'
                )
        if retried:
            self.log.info(
                f'Trying again to delete {len(retried)} file(s) past the retention '
                'that could not be deleted before'
            )
        doomed = sorted(doomed + retried)
        failure = None
        # Whether the run is tried again in an hour, rather than done for the
        # day.
        again = False
        remaining = []
        if doomed:
            self.log.info(
                f'Deleting {len(doomed)} file(s) of hours that ended before '
                f'{cutoff:%Y-%m-%d %H}:00 UTC, {self.settings.retention_days} days '
                f'before the newest hour in {remote}'
            )
            with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as listing:
                listing.write('\n'.join(doomed) + '\n')
            try:
                # Through the remote's trash, as rclone's default for Google
                # Drive is: a mistake here can still be undone for as long as
                # Drive keeps it.
                self.rclone('delete', remote, '--files-from-raw', listing.name)
            except BackupError as error:
                # rclone goes on past a file it cannot delete, so what is left
                # of the list is what failed. Listed by name, not again whole.
                left = self.rclone(
                    'lsjson', '-R', '--files-only', '--files-from-raw', listing.name, remote,
                    ok_codes=(0, 3),
                )
                remaining = sorted(entry['Path'] for entry in self._entries(left))
                retry_at = now + RETENTION_STUCK_RETRY
                set_aside = []
                # Nothing went, after enough was set aside to warn of: the
                # remote refuses every delete. Nothing in the window could be
                # deleted, so holding it costs nothing, and the run is done for
                # the day, with the warning, rather than setting files aside
                # one by one into the state, or failing every hour.
                refused = remaining == doomed and len(stuck) >= RETENTION_STUCK_WARN
                for path in [] if refused else remaining:
                    strikes[path] = strikes.get(path, 0) + 1
                    if path in retried or strikes[path] >= RETENTION_STRIKES:
                        stuck[path] = retry_at.isoformat()
                        strikes.pop(path)
                        set_aside.append(path)
                struck = 0 if refused else len(remaining) - len(set_aside)
                # Nothing left, or a file with a strike only, which may be the
                # remote rather than the files, even when others went: tried
                # again in an hour.
                again = not refused and (not remaining or struck > 0)
                failure = error
                if set_aside:
                    failure = BackupError(
                        f'{len(set_aside)} file(s) past the retention could not be deleted, '
                        f'and are left out of the next runs until they are tried again '
                        f'after {retry_at:%Y-%m-%d %H:%M} UTC: '
                        + ', '.join(set_aside[:5])
                        + (f' and {len(set_aside) - 5} more' if len(set_aside) > 5 else '')
                        + '.'
                        + (f' {struck} other(s) are tried again in an hour.' if struck else '')
                        + f' {error}'
                    )
                    self.log.warning(str(failure))
            finally:
                os.unlink(listing.name)
            for path in doomed:
                if path not in remaining:
                    strikes.pop(path, None)
                    stuck.pop(path, None)
            # Then the folders that left empty, inside the date folders the
            # deleted files were in, and those themselves, even when some
            # files failed: a date folder emptied now has no file for a later
            # run to come back to it for. Nothing outside them is looked at,
            # and rmdirs removes only empty folders.
            folders = sorted(
                {'/'.join(path.split('/')[:2]) for path in doomed if path not in remaining}
            )
            for folder in folders:
                try:
                    self.rclone('rmdirs', join(remote, folder), ok_codes=(0, 3))
                except BackupError as error:
                    if not failure:
                        raise
                    # The delete's own failure is what last_error names.
                    self.log.warning(f'Could not remove the empty folders of {folder}: {error}')
            if again:
                raise failure
        self.log.info(
            f'Retention deleted {len(doomed) - len(remaining)} file(s)'
            + (f' of hours that ended before {cutoff:%Y-%m-%d %H}:00 UTC' if cutoff else '')
        )
        self.state['last_retention'] = today
        self.state.pop('retention_tried_at', None)
        if len(stuck) >= RETENTION_STUCK_WARN:
            note = (
                f'{len(stuck)} file(s) past the retention are set aside because '
                f'{remote} would not delete them, so it keeps footage the retention '
                'should have removed. Check that rclone may delete files there.'
            )
            failure = BackupError(f'{failure} {note}' if failure else note)
            self.log.warning(note)
        if failure:
            # Done for the day all the same: what failed waits for its retry,
            # and the sensor's last_error says so.
            raise failure

    def list_layout(self):
        """Every file in the remote whose path could be of the application's
        own layout, which layout_hour then tells apart from the rest."""
        result = self.rclone(
            'lsjson',
            '-R',
            '--files-only',
            '--include',
            '/segments/????-??-??/??/*/*',
            '--include',
            '/*/????-??-??/*',
            self.settings.remote,
            ok_codes=(0, 3),
        )
        return self._entries(result)

    @staticmethod
    def _entries(result):
        if result.returncode != 0:
            return []
        try:
            return json.loads(result.stdout or '[]')
        except ValueError as error:
            raise BackupError(f'rclone lsjson returned something unreadable: {error}')

    # -- the cycle -------------------------------------------------------------

    def copy_hours(self, first, current, now, copy_failed, failed, clock=None):
        """Step 1: copies what is new, hour by hour from `first` to `current`.

        A catch-up can take longer than STALE_AFTER, so the heartbeat moves on
        with each hour, by `clock` when there is one, and a restart part way
        through is not taken for time away.
        """
        hours_state = self.state['hours']
        hour = first
        while hour <= current:
            settled = hour + HOUR + SETTLE <= now
            for camera in self.local_cameras(hour):
                self._check_stop()
                if not self.selected(camera):
                    continue
                key = f'{camera} {hour_id(hour)}'
                entry = hours_state.get(key)
                if entry and entry['status'] != 'pending':
                    continue
                if key == self.making:
                    # What arrives now would be deleted with the rest once the
                    # video, which does not have it, is accepted.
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
                except Stopped:
                    raise
                except Exception as error:  # noqa: BLE001 - one hour must not end the cycle
                    copy_failed.add(key)
                    # Owed until it is copied, so the cursor waits for it.
                    if self.local_segments(hour, camera, now):
                        hours_state.setdefault(key, {'status': 'pending'})
                    failed(f'Copying the segments of {key}', error, footage=True)
            if clock:
                self.state['watched_until'] = max(
                    dt.datetime.fromisoformat(self.state['watched_until']), clock()
                ).isoformat()
            hour += HOUR

    def copy_open_hours(self, now, fresh, first, copy_failed, failed, clock):
        """Copies the new segments of the hours still being recorded, as they
        are at `fresh`, between two videos or during a backfilled one."""
        self.state['watched_until'] = max(now, fresh).isoformat()
        fresh_hour = floor_hour(fresh)
        self.copy_hours(
            max(first, fresh_hour - HOUR), fresh_hour, fresh, copy_failed, failed, clock
        )
        self.save()

    def copier(self, now, first, copy_failed, failed, clock):
        """What long work calls as it goes, so that the open hours' new
        segments are copied every interval, as the loop would have."""
        last = now

        def between():
            nonlocal last
            if not clock:
                return
            fresh = clock()
            if fresh - last < dt.timedelta(minutes=self.settings.interval):
                return
            last = fresh
            self.copy_open_hours(now, fresh, first, copy_failed, failed, clock)
            self.beat()

        return between

    def run_cycle(self, now, clock=None):
        """Runs one cycle and returns its errors.

        `clock`, when given, is asked the time again between two videos, so
        the open hours' segments are copied as they are then.
        """
        # Asked again this cycle, when a notification is written.
        self._language = None
        self._config = False
        if self.started_at is None:
            self.started_at = now
            self.language()
            # A heartbeat, saved every cycle and with every hour copied, says
            # how long the application was away. That time does not count
            # toward a stop in the recordings, and a camera already reported
            # stopped before it is reported as it was, so a restart in the
            # middle of a real stop neither dismisses its notification nor
            # moves its "since". A clock that went back is no time away.
            watched = self.state.get('watched_until')
            away = dt.datetime.fromisoformat(watched) if watched else None
            if away is None or away < now:
                self.unwatched = (away, now)
        self.state['watched_until'] = now.isoformat()
        errors = []
        footage_errors = []
        footage_since = []

        def failed(what, error, footage=False, since=None):
            unexpected = not isinstance(error, BackupError)
            if unexpected:
                error = f'{type(error).__name__}: {error}'
            message = self.redact(f'{what}: {error}')
            errors.append(message)
            if footage:
                footage_errors.append(message)
                if since:
                    footage_since.append(since)
            self.log.error(message)
            if unexpected:
                # Not a failure this application knows, so a bug or something
                # upstream changed: where it came from is what fixes it.
                self.log.error(traceback.format_exc())

        try:
            self._cycle(now, clock, failed, footage_errors)
        except Stopped:
            self.log.info('Stopping part way through the cycle; it picks up from here')
            self.save()
            return errors
        self.report(now, errors, footage_errors, footage_since)
        self.save()
        return errors

    def _cycle(self, now, clock, failed, footage_errors=()):
        current = floor_hour(now)
        cursor = self.state.get('cursor')
        first = parse_hour(cursor) if cursor else current - HOUR
        if first > current:
            first = current - HOUR
        if not cursor and 'first_hour' not in self.state:
            # The first hour this application ever watched, which is where
            # the backfill stops. An install from before it was kept has its
            # own way to find it; see backfill_boundary.
            self.state['first_hour'] = hour_id(first)
        hours_state = self.state['hours']

        self.load_frigate_cameras(now)

        # Step 1: copy what is new, hour by hour from the oldest still open.
        copy_failed = set()
        self.copy_hours(first, current, now, copy_failed, failed, clock)
        self.save()
        if not copy_failed:
            self.state['synced_at'] = now.isoformat()

        # Footage that Frigate is not writing is not reaching the remote either,
        # though nothing above failed.
        watched = len(footage_errors)
        for camera, last in self.watch_recordings(now).items():
            minutes = round((now - last).total_seconds() / 60)
            failed(
                f'Watching the recordings of {camera}',
                BackupError(
                    f'Frigate records {camera} continuously, but has written no '
                    f'segment of it to {self.settings.recordings} for {minutes} '
                    f'minutes, since {last:%Y-%m-%d %H:%M} UTC. Check that Frigate '
                    'is running and can reach the camera.'
                ),
                footage=True,
                since=last,
            )
        # A camera that has stopped recording gives the live backup nothing
        # to copy, so it is no reason for the backfill to wait.
        stopped = set(footage_errors[watched:])
        videos = self.state.setdefault('video_trouble', {})
        if not self.settings.consolidate and videos:
            # No video is tried any more, so none can be said to fail.
            self.log.info('consolidate_hourly is off, so the hourly videos are not watched')
            videos.clear()

        # Step 2: one video for each hour that is over.
        for key in sorted(hours_state, key=lambda k: (k.split(' ')[1], k)):
            self._check_stop()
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
            next_try = entry.get('next_try')
            if next_try and now < dt.datetime.fromisoformat(next_try):
                continue
            streamed = False
            try:
                streamed = self.consolidate(
                    hour, camera, entry, now,
                    self.copier(now, first, copy_failed, failed, clock),
                )
            except Stopped:
                raise
            except Exception as error:  # noqa: BLE001 - one hour must not end the cycle
                streamed = True
                if entry['status'] == 'pending' and (start := self.keep_start(hour, camera)):
                    entry['start'] = start
                if isinstance(error, BackupError) and self.untracked_hour(
                    hour, camera, entry, now, failed
                ):
                    self.save()
                    self.beat()
                    self.copy_open_hours(
                        now, clock() if clock else now, first, copy_failed, failed, clock
                    )
                    continue
                if not isinstance(error, BackupError):
                    videos[key] = f'{type(error).__name__}: {error}'
                attempts = entry.get('attempts', 0) + 1
                delay = min(RETRY_FIRST * 2 ** (attempts - 1), RETRY_MAX)
                entry['attempts'] = attempts
                entry['next_try'] = (now + delay).isoformat()
                failed(
                    f'Making the video of {key} (attempt {attempts}, next after '
                    f'{now + delay:%H:%M} UTC)',
                    error,
                )
                if hour + HOUR + GIVE_UP <= now and entry['status'] == 'pending':
                    try:
                        kept = self.list_remote(self.segments_path(hour, camera))
                    except BackupError:
                        kept = {}
                    if kept:
                        entry['status'] = 'kept'
                        videos[key] = GAVE_UP
                        self.log.warning(
                            f'Gave up on the video of {key}; its segments stay in the '
                            f'remote until the retention deletes them'
                        )
            else:
                entry.pop('attempts', None)
                entry.pop('next_try', None)
                # A video made and checked: that camera's videos work again.
                # Another camera's trouble is its own, and an hour given up on
                # is named until its segments are past the retention, which
                # prune_video_trouble sees to.
                mended = [
                    k for k, why in videos.items()
                    if k.rsplit(' ', 1)[0] == camera and why not in KEPT
                ]
                if streamed and mended:
                    self.log.info(f'Hourly videos of {camera} are being made again')
                    for k in mended:
                        del videos[k]
            self.save()
            self.beat()
            if streamed:
                # A video can take minutes. The hours still being recorded
                # are copied again before the next one, so a catch-up after
                # downtime does not hold the near-real-time copies back.
                self.copy_open_hours(now, clock() if clock else now, first, copy_failed, failed, clock)

        try:
            copier = self.copier(now, first, copy_failed, failed, clock)
            if self.rejoin(now, failed, copier):
                self.copy_open_hours(now, clock() if clock else now, first, copy_failed, failed, clock)
        except Stopped:
            raise
        except Exception as error:  # noqa: BLE001 - the live backup goes on regardless
            failed('Trying the hours given up on again', error)

        try:
            self.recheck_backfill_failures(now)
            progress = self.state.get('backfill')
            if progress and progress['status'] == 'finished':
                # Whether the backfill option is on or not, so that one
                # corrected by recheck_backfill_failures does not wait for it.
                self._announce_backfill(progress)
        except Stopped:
            raise
        except Exception as error:  # noqa: BLE001 - the live backup goes on regardless
            failed('Rechecking and announcing the backfill', error)
        self.prune_video_trouble(now)

        # Step 3: once a day, what is past the retention.
        try:
            self.retention(now)
        except Stopped:
            raise
        except Exception as error:  # noqa: BLE001
            failed('Applying the retention', error)

        # Step 4: in what time is left, one hour of the backfill.
        try:
            self.backfill(
                now, clock, first, copy_failed, failed,
                [error for error in footage_errors if error not in stopped],
            )
        except Stopped:
            raise
        except Exception as error:  # noqa: BLE001 - the live backup goes on regardless
            failed('Backfilling', error)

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

    def untracked_hour(self, hour, camera, entry, now, failed):
        """Deals with an hour of the live backup whose video failed because
        Frigate no longer tracks it, and returns True when it is dealt with.

        Frigate can lose an hour it still has files of, as after a crash or a
        database reset, and then never makes its video. Asking it again would
        fail every time, so the hour's segments go up, if they are not there
        already, and stay until the retention deletes them. Nothing failed:
        they are all of the hour there is.

        An hour whose files are gone too is not one: Frigate's retention
        deletes the files and the recordings together, so Frigate holding none
        says nothing about why its video failed, and it stays a failure.
        """
        if entry['status'] != 'pending' or not self.local_segments(hour, camera, now):
            return False
        if self.frigate_tracks(hour, camera) is not False:
            return False
        key = f'{camera} {hour_id(hour)}'
        try:
            copied = self.copy_segments(hour, camera, now)
        except Stopped:
            raise
        except Exception as error:  # noqa: BLE001
            failed(f'Copying the segments of {key}', error, footage=True)
            return False
        entry.clear()
        entry['status'] = 'untracked'
        self.log.info(
            f'Frigate no longer tracks {key}, so no video can be made of it; its {copied} '
            f'segment(s) stay in {self.segments_path(hour, camera)} until the retention '
            'deletes them'
        )
        return True

    def prune_video_trouble(self, now):
        """Forgets the hours the video notification no longer needs to name.

        An hour that failed in a way nobody expected is named while it is still
        being tried. One given up on is named until the retention deletes its
        segments. Either goes with its camera, when that is no longer backed up.
        """
        videos = self.state.get('video_trouble') or {}
        hours_state = self.state['hours']
        cutoff = floor_hour(now) - dt.timedelta(days=self.settings.retention_days)
        for key, why in list(videos.items()):
            camera, text = key.rsplit(' ', 1)
            if not self.selected(camera):
                gone = True
            elif why in KEPT:
                gone = parse_hour(text) + HOUR <= cutoff
            else:
                entry = hours_state.get(key)
                gone = not entry or entry['status'] not in ('pending', 'uploaded')
            if gone:
                del videos[key]

    def rejoin(self, now, failed, between=None):
        """Tries once more the hours that earlier versions gave up on because of
        an empty segment, up to 0.4.1, or of segments Frigate had deleted, up to
        0.5.0, one a cycle.

        Returns whether it spent time on one, so that the caller can copy the
        open hours' new segments, as `between` does while its video streams.

        They are listed once, on the first cycle after the update that finds
        Frigate's recordings, which may not be mounted yet, and kept apart from
        the hours of the live backup: the cursor goes back to the oldest of
        those, and would have every hour since done again. One is tried only
        while Frigate still has segments of it, each as it was copied, since
        those are deleted once its video is accepted. One that
        fails REJOIN_ATTEMPTS times, REJOIN_RETRY apart, is left as it was.
        """
        videos = self.state.setdefault('video_trouble', {})
        # Version 0.5.0 made the first list. The second has the hours it lacks.
        if self.state.get('rejoin_listed') != 2:
            if videos and not self.local_hours():
                return False
            queue = self.state.setdefault('rejoin', {})
            self.state['rejoin_listed'] = 2
            for key, why in videos.items():
                camera, text = key.rsplit(' ', 1)
                hour = parse_hour(text)
                if why in KEPT and self.breaks_clip(hour, camera, now) or (
                    why == GAVE_UP and self.local_segments(hour, camera, now)
                ):
                    queue.setdefault(key, {'status': 'pending'})
        queue = self.state['rejoin']
        for key in [k for k in queue if k not in videos]:
            # Past the retention, or of a camera no longer backed up.
            del queue[key]

        def due(entry):
            # One further away was set by a clock that was ahead.
            left = dt.datetime.fromisoformat(entry.get('next_try') or now.isoformat()) - now
            return not dt.timedelta(0) < left <= REJOIN_RETRY

        ready = [k for k, entry in queue.items() if due(entry)]
        if not ready:
            return False
        key = min(ready, key=lambda k: (k.rsplit(' ', 1)[1], k))
        entry = queue[key]
        camera, text = key.rsplit(' ', 1)
        hour = parse_hour(text)
        try:
            if entry['status'] == 'pending':
                copied = self.list_remote(self.segments_path(hour, camera))
                held = {name: size for name, size in copied.items() if size}
                there = self._finished(hour, camera)
                same = [name for name in held if name in there]
                if not same or any(there[name][0] != held[name] for name in same):
                    del queue[key]
                    self.log.info(
                        f'Frigate no longer has the segments of {key} as they were copied, '
                        'so they stay in the remote'
                    )
                    return False
                if len(same) == len(held) and not self.breaks_clip(hour, camera, now):
                    # Its video failed for some other reason.
                    del queue[key]
                    return False
            self.consolidate(hour, camera, entry, now, between, between)
        except Stopped:
            raise
        except Exception as error:  # noqa: BLE001 - one hour must not end the cycle
            attempts = entry['attempts'] = entry.get('attempts', 0) + 1
            entry['next_try'] = (now + REJOIN_RETRY).isoformat()
            # Once its video is up, only deleting its segments is left, which
            # is worth trying for as long as they are there.
            if attempts >= REJOIN_ATTEMPTS and entry['status'] == 'pending':
                del queue[key]
            failed(
                f'Trying the video of {key} again (attempt {attempts} of {REJOIN_ATTEMPTS})', error
            )
            return True
        if entry['status'] != 'done':
            # No time zone yet, or a gap whose footage may still come, so it
            # waits for the next cycle.
            return False
        del queue[key]
        del videos[key]
        progress = self.state.get('backfill') or {}
        if key in progress.get('failed', ()):
            progress['failed'].remove(key)
            progress['done'] += 1
        self.log.info(f'{key}, given up on before, has its video now')
        self.save()
        self.beat()
        return True

    # -- step 4: backfill --------------------------------------------------------

    def backfill_boundary(self, zone, now):
        """The first hour the application watched: the backfill takes the hours
        before it, and the live backup has every hour from it on.

        The state keeps it from the first cycle on. An install that began
        before the state kept it has none, so it is taken once from the remote:
        the oldest hour of the application's own layout there, which is where
        the live backup began, or the oldest hour it still owes, when that is
        older or the remote holds nothing yet.
        """
        known = self.state.get('first_hour')
        if known:
            return parse_hour(known)
        cursor = self.state.get('cursor')
        hours = [parse_hour(cursor) if cursor else floor_hour(now) - HOUR]
        for entry in self.list_layout():
            parsed = layout_hour(entry['Path'], zone)
            if parsed:
                hours.append(parsed[1])
        first = min(hours)
        self.state['first_hour'] = hour_id(first)
        self.log.info(
            f'The first hour this application backed up was {first:%Y-%m-%d %H}:00 UTC, '
            f'judged by the oldest in {self.settings.remote}'
        )
        return first

    def local_hours(self):
        """Every hour Frigate has a folder for, the oldest first."""
        hours = []
        try:
            with os.scandir(self.settings.recordings) as entries:
                dates = sorted(e.name for e in entries if e.is_dir() and DATE.fullmatch(e.name))
        except FileNotFoundError:
            return hours
        for date in dates:
            try:
                with os.scandir(os.path.join(self.settings.recordings, date)) as entries:
                    names = sorted(
                        e.name for e in entries if e.is_dir() and re.fullmatch(r'\d{2}', e.name)
                    )
            except FileNotFoundError:
                continue
            for name in names:
                try:
                    hours.append(parse_hour(f'{date}T{name}'))
                except ValueError:
                    continue
        return hours

    def _has_segments(self, hour, camera):
        try:
            with os.scandir(self.local_dir(hour, camera)) as entries:
                return any(
                    e.is_file() and SEGMENT_NAME.fullmatch(e.name) and e.stat().st_size
                    for e in entries
                )
        except FileNotFoundError:
            return False

    def _backfill_waits(self, now, clock, copy_failed, footage_errors):
        """Why the backfill gives this cycle to the live backup, or None.

        It runs only once the live backup has done everything this cycle owes:
        every copy made, no footage failing, no hourly video due and not yet
        made, and the cycle still within half its interval, so that the time
        it takes is time the live backup would otherwise spend waiting. A
        camera that has stopped recording is not among the footage failing:
        the live backup has nothing of it to copy, while Frigate goes on
        deleting the oldest hours the backfill is there to save.
        """
        if self.frigate_cameras is None:
            return 'Frigate is not answering'
        if copy_failed or footage_errors:
            return 'the live backup is failing'
        uptime = self.frigate_uptime()
        if uptime is not None and uptime < SETTLE:
            # It may still have segments to move to their place.
            return 'Frigate has only just started'
        if self.settings.consolidate:
            for key, entry in self.state['hours'].items():
                if entry['status'] not in ('pending', 'uploaded'):
                    continue
                hour = parse_hour(key.rsplit(' ', 1)[1])
                next_try = entry.get('next_try')
                waiting = next_try and now < dt.datetime.fromisoformat(next_try)
                if hour + HOUR + SETTLE <= now and not waiting:
                    return f'the live backup still owes the video of {key}'
        if clock:
            spent = clock() - now
            if spent >= dt.timedelta(minutes=self.settings.interval) / 2:
                return f'this cycle has already taken {spent.total_seconds():.0f} s'
        return None

    def _start_backfill(self, now, zone):
        before = self.backfill_boundary(zone, now)
        queue = []
        for hour in self.local_hours():
            if hour >= before:
                break
            for camera in self.local_cameras(hour):
                if self.selected(camera) and self._has_segments(hour, camera):
                    queue.append(f'{camera} {hour_id(hour)}')
        progress = {
            'before': hour_id(before),
            'done': 0,
            'failed': [],
            'queue': queue,
            # Hours that Frigate no longer tracks are told apart from failures
            # from the start; see recheck_backfill_failures.
            'rechecked': True,
            'skipped': {},
            'started_at': now.isoformat(),
            'status': 'running',
        }
        self.state['backfill'] = progress
        self.save()
        self.log.info(
            f'Backfilling {len(queue)} hour(s) of recordings Frigate holds from before '
            f'{before:%Y-%m-%d %H}:00 UTC, the oldest first, one each cycle the live '
            'backup leaves time for'
        )
        return progress

    def backfill(self, now, clock, first, copy_failed, failed, footage_errors=()):
        """Uploads, once, the hours Frigate held from before the first hour the
        application watched, each as the live backup would have made it.

        The oldest go first, because Frigate deletes the oldest first. At most
        one hour is uploaded a cycle, and only when _backfill_waits finds
        nothing the live backup still needs; an hour skipped costs no upload,
        so the next is looked at at once. While an hour's video streams, the
        open hours' new segments are copied every interval, so the live backup
        keeps its pace through even a long one. The progress is in the state,
        so a restart goes on from the hour it stopped at, and once the last
        hour is done it says so in the state, and nothing is done again.
        """
        if not self.settings.backfill:
            return
        progress = self.state.get('backfill')
        if progress and progress['status'] == 'finished':
            return
        waits = self._backfill_waits(now, clock, copy_failed, footage_errors)
        if waits:
            self.log.debug(f'The backfill waits: {waits}')
            return
        zone = self.time_zone()
        if zone is None:
            return
        if not progress:
            progress = self._start_backfill(now, zone)
        queue = progress['queue']
        between = self.copier(now, first, copy_failed, failed, clock)
        budget = dt.timedelta(minutes=self.settings.interval) / 2
        while queue:
            self._check_stop()
            if self._backfill_hour(progress, now, zone, between, failed):
                break
            # A skip costs no upload, but it can cost a listing of the remote,
            # and a long run of them is held to the same budget as the rest,
            # so the open hours are copied again in good time.
            spent = clock() - now if clock else None
            if queue and spent is not None and spent >= budget:
                self.log.debug(
                    f'The backfill stops for this cycle after {spent.total_seconds():.0f} s; '
                    f'{len(queue)} hour(s) left'
                )
                break
        if not queue:
            progress['status'] = 'finished'
            progress['finished_at'] = now.isoformat()
            progress.pop('current', None)
            progress.pop('attempts', None)
            self.save()
            self.log.info(
                f'The backfill is finished: {progress["done"]} hour(s) uploaded, '
                f'{len(progress.get("thinned") or [])} uploaded in part, '
                f'{sum(progress["skipped"].values())} skipped, {backfill_failed(progress)} '
                f'failed, {len(progress.get("untracked") or [])} that Frigate no longer '
                'tracks sent as segments'
            )
            self._announce_backfill(progress)

    def recheck_backfill_failures(self, now):
        """Takes out of the backfill's failures the hours Frigate no longer
        tracks, which version 0.3.0 counted as failures.

        It tried their videos, which Frigate can never make, and then sent
        their segments, which was right, but it named them in the notification
        about hourly videos until the retention passed them. They are moved to
        the hours Frigate no longer tracks, and the notification goes with
        them. An hour Frigate does track stays: its video really failed. So
        does one whose files are gone too, since Frigate deleting an hour also
        leaves it with no recordings of it, and says nothing about why. Done
        once, after Frigate has answered for every hour, even once the backfill
        is finished, which is when it matters most.
        """
        progress = self.state.get('backfill')
        if not progress or progress.get('rechecked'):
            return
        videos = self.state.setdefault('video_trouble', {})
        moved = []
        for key in list(progress['failed']):
            camera, text = key.rsplit(' ', 1)
            hour = parse_hour(text)
            if not self.local_segments(hour, camera, now):
                continue
            tracked = self.frigate_tracks(hour, camera)
            if tracked is None:
                # Asked again next cycle; what was moved stays moved.
                break
            if tracked:
                continue
            progress['failed'].remove(key)
            progress.setdefault('untracked', []).append(key)
            if videos.get(key) == BACKFILL_FAILED:
                del videos[key]
            moved.append(key)
        else:
            progress['rechecked'] = True
        if moved:
            self.log.info(
                f'Frigate no longer tracks {len(moved)} hour(s) of the backfill, which now '
                f'count among the hours it no longer tracks: {", ".join(moved)}'
            )
            if progress.get('notified'):
                # Its notification named them as failed, so it is raised
                # again, in place, with them where they belong.
                progress['notified'] = False
        self.save()

    @staticmethod
    def _backfill_forget(progress):
        """Forgets what the state keeps about the oldest hour's upload."""
        for name in ('attempts', 'current', 'partial', 'segment_attempts'):
            progress.pop(name, None)

    def _backfill_next(self, progress):
        key = progress['queue'].pop(0)
        if key in progress.get('requeued', ()):
            progress['requeued'].remove(key)
        self._backfill_forget(progress)
        self.save()

    def _backfill_skip(self, progress, key, reason, why, spent=False):
        """Skips the oldest hour, and returns `spent`, whether the cycle's
        upload went on it before it turned out to be skipped."""
        progress['skipped'][reason] = progress['skipped'].get(reason, 0) + 1
        if reason == 'deleted' and progress.get('partial') == key:
            # A stop part way through its video left the start of it, which
            # no resume will now overwrite.
            hour = parse_hour(key.rsplit(' ', 1)[1])
            zone = self.time_zone()
            if zone is not None:
                folder, name = video_name(hour, zone)
                camera = key.rsplit(' ', 1)[0]
                self.discard(join(self.settings.remote, camera, folder, name + PARTIAL))
        self._backfill_next(progress)
        self.log.info(
            f'Backfill: skipped {key}, {why}; {len(progress["queue"])} hour(s) left'
        )
        return spent

    def _backfill_deleted(self, progress, key, hour, camera, now, during):
        """Deals with the oldest hour when Frigate deleted some of its segments
        `during` its upload, and returns True when it is dealt with.

        Frigate's retention deletes segment by segment: past its continuous
        days, the segments without motion go and those with motion stay. An
        hour with nothing left is skipped. One with something left goes to the
        end of the queue, once, since Frigate is done with it by the time its
        turn comes again. The second time, False says that what it still holds
        goes up as segments, so that nothing Frigate kept is lost.
        """
        if not self.local_segments(hour, camera, now):
            return self._backfill_skip(
                progress, key, 'deleted', f'Frigate deleted it while {during}', spent=True
            )
        requeued = progress.setdefault('requeued', [])
        if key in requeued:
            self.log.warning(
                f'Backfill: Frigate deleted part of {key} again while {during}, so what '
                'it still holds goes up as segments'
            )
            return False
        requeued.append(key)
        queue = progress['queue']
        queue.append(queue.pop(0))
        if progress.get('attempts'):
            # Its video's own failures still count when its turn comes again.
            progress.setdefault('held_attempts', {})[key] = progress['attempts']
        self._backfill_forget(progress)
        self.save()
        self.log.info(
            f'Backfill: Frigate deleted part of {key} while {during}, so it goes again '
            f'after the other {len(queue) - 1} hour(s)'
        )
        return True

    def _backfill_hour(self, progress, now, zone, between, failed):
        """Takes the oldest hour of the backfill as far as it goes.

        Returns True when it spent the cycle's upload, whether or not the hour
        is done, and False when the hour was skipped, so the next can be
        looked at at once.
        """
        key = progress['queue'][0]
        held = progress.get('held_attempts') or {}
        if key in held:
            progress['attempts'] = held.pop(key)
            if not held:
                progress.pop('held_attempts')
            self.save()
        camera, text = key.rsplit(' ', 1)
        hour = parse_hour(text)
        cutoff = floor_hour(now) - dt.timedelta(days=self.settings.retention_days)
        if hour + HOUR <= cutoff:
            return self._backfill_skip(
                progress, key, 'expired',
                f'past the retention of {self.settings.retention_days} days',
            )
        if not self.selected(camera):
            return self._backfill_skip(progress, key, 'unselected', 'a camera no longer backed up')
        local = {n: size for n, (size, _) in self.local_segments(hour, camera, now).items()}
        if not local:
            return self._backfill_skip(
                progress, key, 'deleted', 'Frigate deleted it before its turn'
            )

        def gone():
            after = self.local_segments(hour, camera, now)
            return bool(set(local) - set(after))

        # Set when Frigate deleted part of the hour a second time, which says
        # nothing about making videos.
        thinned = False
        attempts = progress.get('attempts', 0)
        # Set when Frigate no longer tracks the hour, so no video can be made
        # of it, which says nothing about making videos either.
        untracked = False
        if self.settings.consolidate and attempts < BACKFILL_ATTEMPTS:
            untracked = self.frigate_tracks(hour, camera) is False
            if untracked:
                self.log.info(
                    f'Backfill: Frigate no longer tracks {key}, whose {len(local)} '
                    'segment(s) are still on disk, so they go up as segments'
                )
        if self.settings.consolidate and attempts < BACKFILL_ATTEMPTS and not untracked:
            folder, name = video_name(hour, zone)
            video_folder = join(self.settings.remote, camera, folder)
            stamped = f'{name[: -len(".mp4")]}-{hour_id(hour)}Z.mp4'
            listing = self.list_remote(video_folder)
            current = progress.get('current') or {}
            if current.get('key') == key:
                # Stopped after the move, before the state said so.
                if listing.get(current['video'].rsplit('/', 1)[1]) == current['size']:
                    progress['done'] += 1
                    self._backfill_next(progress)
                    self.log.info(
                        f'Backfill: uploaded {current["video"]}; '
                        f'{len(progress["queue"])} hour(s) left'
                    )
                    return True
            if name in listing or stamped in listing:
                return self._backfill_skip(
                    progress, key, 'in_remote', 'its video is already in the remote'
                )
            self.log.debug(f'Backfill: making the video of {key}')

            def before_move(video, sent):
                progress['current'] = {'key': key, 'size': sent, 'video': video}
                self.save()

            # Kept, so that a stop part way through can find what it left
            # if Frigate deletes the hour before its turn comes again.
            progress['partial'] = key
            self.save()
            try:
                video, sent, seconds = self.upload_video(
                    hour, camera, local, zone, now, before_move, between,
                    self.empty_segments(hour, camera, now),
                )
            except Stopped:
                raise
            except Exception as error:  # noqa: BLE001 - one hour must not end the backfill
                progress.pop('partial', None)
                if gone():
                    if self._backfill_deleted(
                        progress, key, hour, camera, now, 'its video was being made'
                    ):
                        return True
                    thinned = True
                else:
                    attempts += 1
                    progress['attempts'] = attempts
                    self.save()
                    if attempts < BACKFILL_ATTEMPTS:
                        failed(
                            f'Backfilling the video of {key} (attempt {attempts} of '
                            f'{BACKFILL_ATTEMPTS}, tried again next cycle)',
                            error,
                        )
                        return True
                    failed(
                        f'Backfilling the video of {key} (attempt {attempts} of '
                        f'{BACKFILL_ATTEMPTS}; its segments go up instead)',
                        error,
                    )
            else:
                progress['done'] += 1
                self._backfill_next(progress)
                self.log.info(
                    f'Backfill: uploaded {video}: {sent / 1e6:.1f} MB, '
                    f'{seconds / 60:.1f} minutes, from {len(local)} segment(s); '
                    f'{len(progress["queue"])} hour(s) left'
                )
                return True

        # The segments, where the live backup keeps them: with one video per
        # hour off, as the live backup would, and when its video could not be
        # made, so that nothing of the hour is lost.
        kept = {k: self.state.get(k) for k in ('last_upload', 'last_upload_file')}
        try:
            copied = self.copy_segments(hour, camera, now)
        except Stopped:
            raise
        except Exception as error:  # noqa: BLE001
            if gone() and self._backfill_deleted(
                progress, key, hour, camera, now, 'it was being copied'
            ):
                return True
            tries = progress.get('segment_attempts', 0) + 1
            progress['segment_attempts'] = tries
            self.save()
            if tries < BACKFILL_ATTEMPTS:
                failed(
                    f'Backfilling the segments of {key} (attempt {tries} of '
                    f'{BACKFILL_ATTEMPTS}, tried again next cycle)',
                    error,
                )
                return True
            # One hour that will not go up must not hold back the ones behind
            # it, which Frigate deletes on its own schedule.
            failed(
                f'Backfilling the segments of {key} (attempt {tries} of '
                f'{BACKFILL_ATTEMPTS}; given up on)',
                error,
            )
            progress.setdefault('uncopied', []).append(key)
            self._backfill_next(progress)
            self.log.warning(
                f'Backfill: gave up on {key}, whose segments could not be copied; '
                f'{len(progress["queue"])} hour(s) left'
            )
            return True
        finally:
            # The sensor's state is when the live backup last uploaded.
            self.state.update(kept)
        if not copied:
            return self._backfill_skip(
                progress, key, 'deleted', 'Frigate deleted it before its turn', spent=True
            )
        if self.settings.consolidate:
            self.keep_start(hour, camera)
        if thinned:
            progress.setdefault('thinned', []).append(key)
            self._backfill_next(progress)
            self.log.warning(
                f'Backfill: Frigate deleted part of {key} twice, so the {copied} segment(s) '
                f'it still held went up to {self.segments_path(hour, camera)}; '
                f'{len(progress["queue"])} hour(s) left'
            )
        elif untracked:
            progress.setdefault('untracked', []).append(key)
            self._backfill_next(progress)
            self.log.info(
                f'Backfill: copied the {copied} segment(s) of {key}, which Frigate no '
                f'longer tracks, to {self.segments_path(hour, camera)}; '
                f'{len(progress["queue"])} hour(s) left'
            )
        elif self.settings.consolidate:
            progress['failed'].append(key)
            self.state.setdefault('video_trouble', {})[key] = BACKFILL_FAILED
            self._backfill_next(progress)
            self.log.warning(
                f'Backfill: no video could be made of {key}, so its {copied} segment(s) '
                f'went up to {self.segments_path(hour, camera)} instead; '
                f'{len(progress["queue"])} hour(s) left'
            )
        else:
            progress['done'] += 1
            self._backfill_next(progress)
            self.log.info(
                f'Backfill: copied the {copied} segment(s) of {key}; '
                f'{len(progress["queue"])} hour(s) left'
            )
        return True

    def _announce_backfill(self, progress):
        """Tells Home Assistant, once, that the backfill is finished."""
        if progress.get('notified'):
            return
        skipped = progress['skipped']
        remote = self.settings.remote
        reasons = [
            self.text(reason, count=skipped[reason]) for reason in BACKFILL_SKIPS
            if skipped.get(reason)
        ]
        sentences = [
            self.text('backfill', when=self.when(parse_hour(progress['before']))),
            self.text(
                'backfill_sent', done=progress['done'], remote=remote,
                skipped=sum(skipped.values()),
            ) + (f': {", ".join(reasons)}.' if reasons else '.'),
        ]

        def named(keys):
            return '; '.join(self.hour_text(k) for k in keys)

        uncopied = progress.get('uncopied') or []
        parts = {
            'backfill_failed': progress['failed'],
            'backfill_uncopied': uncopied,
            'backfill_thinned': progress.get('thinned') or [],
            'backfill_untracked': progress.get('untracked') or [],
        }
        for part, keys in parts.items():
            if keys:
                sentences.append(self.text(
                    part, count=len(keys), remote=remote, attempts=BACKFILL_ATTEMPTS,
                    hours=named(keys),
                ))
        if not progress['failed'] and not uncopied:
            sentences.append(self.text('backfill_none_failed'))
        message = ' '.join(sentences)
        try:
            self.home_assistant(
                'POST',
                'services/persistent_notification/create',
                {
                    'message': self.redact(message),
                    'notification_id': BACKFILL_NOTIFICATION_ID,
                    'title': self.text('backfill_title'),
                },
            )
        except HA_ERRORS as error:
            # Tried again next cycle.
            self.log.warning(f'Could not raise the notification {BACKFILL_NOTIFICATION_ID}: {error}')
            return
        progress['notified'] = True
        self.save()
        self.log.info('Told Home Assistant the backfill is finished')

    def backfill_attributes(self):
        """The backfill's progress, as the sensor shows it."""
        progress = self.state.get('backfill')
        if not progress:
            status = 'waiting' if self.settings.backfill else 'off'
            return {
                'backfill_hours_done': None,
                'backfill_hours_failed': None,
                'backfill_hours_left': None,
                'backfill_hours_skipped': None,
                'backfill_hours_thinned': None,
                'backfill_hours_untracked': None,
                'backfill_status': status,
            }
        status = progress['status']
        if status == 'running' and not self.settings.backfill:
            status = 'paused'
        return {
            'backfill_hours_done': progress['done'],
            'backfill_hours_failed': backfill_failed(progress),
            'backfill_hours_left': len(progress['queue']),
            'backfill_hours_skipped': sum(progress['skipped'].values()),
            'backfill_hours_thinned': len(progress.get('thinned') or []),
            'backfill_hours_untracked': len(progress.get('untracked') or []),
            'backfill_status': status,
        }

    # -- step 5: status ----------------------------------------------------------

    def report(self, now, errors, footage_errors=(), footage_since=()):
        """Updates the sensor, and the two notifications.

        The cycle's last error shows in the sensor's last_error, its last
        footage error when it had one. Footage not reaching the
        remote, because copies of segments fail or because Frigate has stopped
        writing them, raises one notification. Hourly videos that have stopped
        being made, while their segments are safe in the remote, raise
        another, of their own, once for each hour: an hour given up on, or a
        failure this application does not know, which waiting will not fix.
        """
        state = self.state
        if errors:
            # Footage not reaching the remote is what the notification is
            # about, so its error is the one it quotes, over any other the
            # same cycle had.
            state['last_error'] = (footage_errors or errors)[-1]
            state['last_error_at'] = now.isoformat()
        if footage_errors:
            since = [dt.datetime.fromisoformat(state.get('failing_since') or now.isoformat())]
            since.extend(footage_since)
            state['failing_since'] = min(since).isoformat()
        else:
            state['failing_since'] = None

        failing_since = state.get('failing_since')
        if failing_since and now - dt.datetime.fromisoformat(failing_since) > NOTIFY_AFTER:
            self._notify(
                NOTIFICATION_ID,
                'notified',
                self.text('failing_title'),
                self.text(
                    'failing', remote=self.settings.remote,
                    since=self.when(dt.datetime.fromisoformat(failing_since), minutes=True),
                    error=state.get('last_error'),
                ),
                'Told Home Assistant the backup is failing',
            )
        elif not failing_since:
            self._dismiss(
                NOTIFICATION_ID,
                'notified',
                'The backup has recovered; dismissed the notification',
            )

        videos = state.get('video_trouble') or {}
        if self.untold_videos(now, videos):
            # An error nobody expected is named as it is, in English, as the
            # log has it.
            hours = '; '.join(
                self.text(
                    'hour_why', hour=self.hour_text(k), why=self.text(why) if why in KEPT else why
                )
                for k, why in sorted(videos.items(), key=lambda i: (i[0].rsplit(' ', 1)[1], i[0]))
            )
            if self._notify(
                VIDEO_NOTIFICATION_ID,
                'videos_notified',
                self.text('videos_title'),
                self.text(
                    'videos', count=len(videos), hours=hours, remote=self.settings.remote
                ),
                'Told Home Assistant the hourly videos are failing',
            ):
                state['videos_told'].update(dict.fromkeys(videos, 'named'))
        elif not videos:
            self._dismiss(
                VIDEO_NOTIFICATION_ID,
                'videos_notified',
                'Hourly videos work again; dismissed their notification'
                if self.settings.consolidate
                else 'consolidate_hourly is off; dismissed the notification about hourly videos',
            )

        synced_at = state.get('synced_at')
        lag = None
        if synced_at:
            lag = max(0, round((now - dt.datetime.fromisoformat(synced_at)).total_seconds() / 60))
        pending = sum(
            1 for e in state['hours'].values() if e['status'] in ('pending', 'uploaded')
        )
        attributes = {
            **self.backfill_attributes(),
            'device_class': 'timestamp',
            'failing_since': failing_since,
            'friendly_name': 'Frigate Backup',
            'icon': 'mdi:cctv',
            'lag_minutes': lag,
            'last_error': state.get('last_error'),
            'last_error_at': state.get('last_error_at'),
            'last_upload_file': state.get('last_upload_file'),
            'newest_segment': dict(sorted((state.get('newest_segment') or {}).items())),
            'open_hours': pending,
            'remote': self.settings.remote,
        }
        body = {
            'state': state.get('last_upload') or 'unknown',
            'attributes': json.loads(self.redact(json.dumps(attributes))),
        }
        try:
            self.home_assistant('POST', f'states/{ENTITY_ID}', body)
        except HA_ERRORS as error:
            self.log.warning(f'Could not update {ENTITY_ID}: {error}')

    def untold_videos(self, now, videos):
        """Whether the notification about hourly videos has an hour to name
        that Home Assistant has not been told of.

        It is raised for each hour once, rather than every cycle: a lost hour
        stays lost, so raising it again says nothing new, and would undo the
        user dismissing it. A restart of Home Assistant clears it too, and it
        is not raised again for that either.

        `videos_told` in the state holds the hours told of: 'named', or
        'withdrawn' once an hour is no longer named. An hour withdrawn while it
        was still being tried can fail again each time another video of its
        camera works, which is not news. It being given up on is, since the
        user last saw it withdrawn.
        """
        told = self.state['videos_told']
        cutoff = floor_hour(now) - dt.timedelta(days=self.settings.retention_days)
        for key in [k for k in told if k not in videos]:
            told[key] = 'withdrawn'
            if parse_hour(key.rsplit(' ', 1)[1]) + HOUR <= cutoff:
                del told[key]
        return any(
            key not in told or (told[key] == 'withdrawn' and why in KEPT)
            for key, why in videos.items()
        )

    def _notify(self, notification_id, flag, title, message, first):
        """Raises a notification, replacing one under the same id, and returns
        whether Home Assistant took it.

        The one about footage is raised again every cycle while it applies, so
        it comes back after Home Assistant restarts. The one about hourly
        videos is raised once for each hour; see untold_videos.
        """
        try:
            self.home_assistant(
                'POST',
                'services/persistent_notification/create',
                {
                    'message': self.redact(message),
                    'notification_id': notification_id,
                    'title': title,
                },
            )
        except HA_ERRORS as error:
            self.log.warning(f'Could not raise the notification {notification_id}: {error}')
            return False
        if not self.state.get(flag):
            self.log.warning(first)
        self.state[flag] = True
        return True

    def _dismiss(self, notification_id, flag, done):
        if not self.state.get(flag):
            return
        try:
            self.home_assistant(
                'POST',
                'services/persistent_notification/dismiss',
                {'notification_id': notification_id},
            )
        except HA_ERRORS as error:
            self.log.warning(f'Could not dismiss the notification {notification_id}: {error}')
            return
        self.state[flag] = False
        self.log.info(done)


# --------------------------------------------------------------------------


def main():
    options_path = os.environ.get('FRIGATE_BACKUP_OPTIONS', '/data/options.json')
    with open(options_path, encoding='utf-8') as file:
        options = json.load(file)
    try:
        settings = Settings(options)
    except ValueError as error:
        stamp = dt.datetime.now().strftime('%H:%M:%S')
        print(f'[{stamp}] FATAL: {error}', flush=True)
        sys.exit(1)
    backup = Backup(settings)
    log = backup.log
    log.info(
        f'Backing up Frigate at {settings.frigate_url} to {settings.remote} '
        f'every {settings.interval} minute(s), keeping {settings.retention_days} days'
    )
    if not settings.consolidate:
        log.info('consolidate_hourly is off, so segments are kept as they are')

    # A stop ends the cycle between two hours, and ends the rclone running.
    signal.signal(signal.SIGTERM, lambda *_: backup.stop())
    signal.signal(signal.SIGINT, lambda *_: backup.stop())

    def clock():
        return dt.datetime.now(UTC)

    while not backup.stopping:
        started = time.monotonic()
        try:
            errors = backup.run_cycle(clock(), clock=clock)
            if not errors and not backup.stopping:
                log.debug('Cycle finished')
        except Exception:  # noqa: BLE001 - one bad cycle must not end the loop
            log.error('The cycle failed: ' + traceback.format_exc(limit=3))
        backup.beat()
        deadline = started + settings.interval * 60
        while not backup.stopping and time.monotonic() < deadline:
            time.sleep(1)
    log.info('Stopped')


if __name__ == '__main__':
    main()
