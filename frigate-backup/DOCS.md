# Home Assistant Application: Frigate Backup

Frigate Backup copies [Frigate](https://frigate.video/)'s recordings to Google
Drive, or to any other remote [rclone](https://rclone.org/) can write to, a few
minutes after they are recorded. If the server is stolen or breaks, the remote
is only minutes behind it.

Frigate records in 10-second segments, and a remote full of them is hard to
watch. So once an hour is over, the application asks Frigate for that whole hour
as one video, uploads it, checks it, and only then deletes the hour's segments
from the remote. Once a day, it deletes the videos and segments older than the
days you keep, and nothing else in the remote.

It has no web interface. It reports to Home Assistant through a sensor, and
raises a notification when recordings have not reached the remote for half an
hour, and another when the hourly videos stop being made.

**This application is new and has not yet run on a real Home Assistant.** What
it still has to show there is that it reaches Frigate's API at
`ccab4aaf-frigate:5000`, that uploads to Google Drive keep up with a day of
recordings, that the hourly videos play in Drive, and that the sensor and the
notification appear in Home Assistant.

## Installation

1. Make an `rclone.conf`, as described below, on a computer with a web browser.
2. Add this repository to your Home Assistant instance.
3. Install the "Frigate Backup" application.
4. Copy `rclone.conf` into this application's configuration folder,
   `2dd33fbd_frigate-backup`. Its name carries the same prefix as the
   application's **Hostname** on the **Info** tab. Where that folder is depends
   on the application you reach it from:
   - **Terminal & SSH**, the official application:
     `/app_configs/2dd33fbd_frigate-backup`.
   - **Samba share**: the `app_configs` share, which is on unless it was removed
     from the shares the Samba application offers.
   - **Advanced SSH & Web Terminal**, the community application:
     `/addon_configs/2dd33fbd_frigate-backup`.
   - **Studio Code Server**: drag `rclone.conf` onto
     `addon_configs/2dd33fbd_frigate-backup` in its Explorer, or select
     **Upload...** from that folder's menu. Do not open the file there, since
     the editor shows the token. Copy and Paste in the Explorer fail when Home
     Assistant is reached over plain `http`.
5. If the remote in `rclone.conf` is not called `gdrive`, set **Remote** on the
   **Configuration** tab to its name.
6. Start it, and check the log. Within a few minutes it says it copied the first
   segments.

### Making `rclone.conf` for Google Drive

rclone reaches Google Drive through an OAuth client, and the client has to be
your own. rclone's own page,
[Making your own client_id](https://rclone.org/drive/#making-your-own-client-id),
says its shared client "is being retired and will stop working during 2026", so
that making your own is now required rather than merely recommended, and that a
client of your own also escapes the rate limit every user of the shared one
shares. Making one takes a few minutes in the Google Cloud console, and that
page walks through it. In short:

1. In the [Google Cloud console](https://console.cloud.google.com/), create a
   project and enable the **Google Drive API** in it.
2. Configure the consent screen with the audience **External**, and add the
   scope `https://www.googleapis.com/auth/drive.file`. That scope lets rclone
   see and change only the files it creates itself, and none of the rest of your
   Drive.
3. Create an OAuth client of the type **Desktop app**, and note its client ID
   and secret.
4. Under **Audience**, select **Publish app**. A client left in **Testing** has
   its sign-in expire after seven days, and the backup stops with it. An app for
   your own use needs no verification by Google; you click through a warning
   that it is unverified when you sign in.

Then, on a computer with a browser,
[install rclone](https://rclone.org/install/) and run `rclone config`:

- **n** for a new remote, and call it `gdrive`;
- **drive** as the storage;
- your client ID and client secret;
- `drive.file` as the scope;
- nothing for the service account file, and **n** for the advanced settings;
- **y** to sign in with the web browser, then sign in with the Google account
  whose Drive should hold the recordings;
- **n** for a shared drive, and **y** to keep the remote.

`rclone config file` says where it wrote `rclone.conf`. The file holds a token
that gives access to your Drive, so copy it the way you would a password, and
delete the copy on the computer once the application runs. Its section looks
like this, with your own values:

```ini
[gdrive]
type = drive
client_id = 1234567890-example.apps.googleusercontent.com
client_secret = …
scope = drive.file
token = {"access_token":"…","refresh_token":"…",…}
```

Under `drive.file`, rclone cannot see a file or folder it did not create,
[as rclone says](https://rclone.org/drive/). So do not make the `Frigate` folder
in Drive by hand: the application would not see it, and would create a second
folder with the same name beside it. Let the first upload make it.

Any other rclone remote works the same way: make it with `rclone config`, copy
the file, and name it in **Remote**. Only Google Drive has been tried.

The application never prints, logs or reports what `rclone.conf` holds. Every
log line, error, sensor attribute and notification has the file's secrets, and
anything shaped like an OAuth token, taken out first.

## Configuration

```yaml
remote: gdrive:Frigate
frigate_url: http://ccab4aaf-frigate:5000
cameras: []
interval_minutes: 2
consolidate_hourly: true
retention_days: 30
backfill: false
log_level: info
```

### Option: `remote`

The rclone remote and the folder in it to back up to, written as rclone writes
them: the remote's name from `rclone.conf`, a colon, and a path. The default,
`gdrive:Frigate`, is a folder called Frigate at the top of the Drive the remote
signs in to, created on the first upload.

It has to be a folder. The root of a remote, such as `gdrive:` or `gdrive:/`, is
refused on the Configuration tab, and the application will not start with one.
Give the application a folder of its own, and keep nothing else in it.

### Option: `frigate_url`

Where Frigate's API answers on Home Assistant's internal network. The default is
the Frigate application from Frigate's own repository, on its internal port
5000, which needs no login. The **Full Access** and **Beta** variants of Frigate
have hostnames of their own, shown as **Hostname** on Frigate's **Info** tab;
use that with `:5000`.

### Option: `cameras`

The cameras to back up, by the names Frigate gives them, such as `front_door`.
Empty, the default, backs up every camera Frigate has, including ones added
later.

A camera called `segments` is never backed up, and the log says so once at each
start: the remote's `segments` folder holds every camera's segments, and that
camera's videos would land in it. Rename the camera in Frigate to back it up.

### Option: `interval_minutes`

How often new segments are copied, from 1 to 60 minutes. The default is 2. A
segment is copied once it is 30 seconds old, so the remote is never further
behind than the interval and half a minute.

### Option: `consolidate_hourly`

On, the default, each finished hour becomes one video per camera, and its
segments are deleted from the remote once the video is checked. Off, the
segments stay as they are, until the retention deletes them.

### Option: `retention_days`

How many days of recordings the remote keeps, from 1 to 3650. The default is 30.
Once a day, the videos and segments older than that go to the remote's trash.
The days are counted back from the newest hour in the remote; see
[Retention](#retention).

### Option: `backfill`

Off by default. On, the application backs up, once, the recordings Frigate
already held from before the first hour it watched, which it would otherwise
never copy: on its first start it begins at the hour before. See
[Backfilling older recordings](#backfilling-older-recordings) for how.

It runs once. When it has finished, the application remembers it, raises a
notification saying so, and leaving the option on does nothing more. Turned off
part way, it pauses, and turned on again it goes on from where it stopped.

How much the log says. `info`, the default, says what was copied and uploaded,
and why anything failed. `debug` adds what each cycle found, and `trace` the
rclone commands it ran.

### Watchdog

Turn on **Watchdog** on the application's Info tab to have Home Assistant
restart Frigate Backup when its loop stops turning, not only when it exits. The
loop writes a heartbeat after each cycle and after each hourly video, and the
check fails when the heartbeat is an hour old. It is off by default.

## What lands where

With the default remote, `gdrive:Frigate`, and a camera called `front_door`:

| In the remote                                         | What it is                                           |
| ----------------------------------------------------- | ---------------------------------------------------- |
| `Frigate/segments/2026-12-06/14/front_door/05.10.mp4` | A 10-second segment of the hour still being recorded |
| `Frigate/front_door/2026-12-06/11h.mp4`               | One finished hour of `front_door`, as one video      |

The segments keep Frigate's own layout: the date and hour in UTC, then the
camera, then the minute and second the segment starts at. They stay only until
their hour has its video.

The hourly videos are named in Home Assistant's time zone, so `11h.mp4` in the
folder `2026-12-06` is the hour that started at 11:00 on that day, local time.
When the clocks go back, the second of the two hours with the same name gets
`-2` after it, such as `01h-2.mp4`.

### How an hour becomes one video

Every cycle, the application copies the segments of the hours still open, the
current one and the one before, and lists only those hours' folders in the
remote, never the whole tree. Ten minutes after an hour ends, it:

1. asks Frigate for the hour, at
   `/api/<camera>/start/<start>/end/<end>/clip.mp4`, which Frigate builds from
   its own recordings without re-encoding them, unless the application has to
   [make the video itself](#empty-segments);
2. streams it straight to the remote, without writing it to disk;
3. checks that the remote holds every byte sent, that the video is at least 90%
   the size of the hour's segments, and that it lasts at least 80% as long as
   they do, reading the duration from the video as it streams;
4. only then deletes from the remote the segments the video holds, permanently,
   skipping Google Drive's trash, since the video holds the same footage.

The video is uploaded as `11h.mp4.partial`, and moved to `11h.mp4` only once it
has passed every check, so a file without `.partial` is always a whole hour. A
video that fails a check, or whose stream from Frigate breaks off, is deleted
again. A name already taken by a file another hour left, as can happen after
Home Assistant's time zone changes, is never overwritten: the hour is named
after its UTC hour instead, such as `11h-2026-12-06T14Z.mp4`.

When Frigate cannot make the clip, or the video fails a check, the segments stay
and the hour is tried again: after 2 minutes, then 4, 8 and so on, but at least
once an hour, so a stuck hour is not downloaded and uploaded again every cycle.
An hour that still has no video a day after it ended keeps its segments, and the
log says so; they stay until the retention deletes them.

The size and the duration would not show a few segments missing, so an hour also
keeps its segments, and gets no video, when:

- one of them is not on Frigate's disk as it was copied, because a power cut
  emptied it or cut it short. The remote then has the only whole copy. This is
  checked before the video is made and again before it is accepted;
- one of them cannot be read, since Frigate's clip would end there;
- the camera's encoding settings changed within the hour, and what it recorded
  after that cannot be decoded in one video with what came before. That happens
  when the camera is switched between H.264 and H.265, and with H.265 from a
  camera that leaves its parameters out of the stream. The application decodes
  the start of the footage after such a change to know.

A segment that arrives while its hour's video is being made is not lost either:
the video is refused, and made again with it.

Segments that Frigate, or you, deleted since they were copied do not keep the
hour from its video. With a camera that records only alerts and detections, as
Frigate does by default, that is most hours: Frigate keeps up to 40 seconds more
than it needs until an alert is over, and deletes them within the hour. The
video is made of the segments still on Frigate's disk, and only those are
deleted from the remote. The others stay under `segments/` until the retention
deletes them, and nothing is raised. An hour Frigate deleted all of in that way
has no video.

The last segment of an hour usually runs a few seconds into the next, and those
seconds are at the start of the next hour's video. When the next hour has no
footage, they are at the end of this one's instead. When the next hour's video
fails, that segment goes back up to the folder of its own hour under
`segments/`, and is deleted again once that video is made. If it never is, the
segment stays there until the retention deletes it. If Frigate deletes that
segment before the next hour's video is made, those seconds are left out.

While an hour is open, a segment that is shorter on Frigate's disk than in the
remote, as a power cut can leave it, is not copied over the whole one.

### Missing footage

When a camera that Frigate records continuously has nothing for part of an hour,
because the camera, Frigate or the server was off, that part of the video is a
black picture that says **Missing footage** and when, such as 13:33–13:35. The
text is in Portuguese when Home Assistant is set to Brazilian Portuguese, and in
English otherwise. The video is then an hour long and keeps the clock: what
happened at 13:40 is 40 minutes into `13h.mp4`, to within a few seconds. This
covers the start and the end of an hour too. An hour with no footage at all has
no video.

- A gap counts when it is longer than 5 seconds. Below that it is only how
  Frigate names its segments, to the second.
- A camera that records only on motion, alerts or detections has gaps by design,
  so its videos hold what it recorded, one stretch after the other. So does an
  hour older than the days Frigate keeps everything for,
  `record.continuous.days` in its configuration.
- An hour that Frigate has deleted segments of since they were copied gets no
  cards, as the remote still has that footage.
- An hour with a gap waits until Frigate has been up for ten minutes and no
  segment of the hour is less than ten minutes old, so that none still on its
  way is taken for missing. Six hours after the gap was first found it stops
  waiting, and the gap is left out. An outage of any length can show.
- Whether a camera records continuously is read when the video is made. An hour
  in which you switched it from motion to continuous shows cards for the part
  that recorded on motion.
- Making the card for a 4K H.265 camera can take about 500 MB of memory.

The application makes such a video itself, as for
[empty segments](#empty-segments) below. Only the black picture is encoded, for
ten seconds that are then repeated. The footage is copied as it is, and the
checks count only the footage. Before a card is used, the start of the footage
after it is decoded behind the card, and has to come out as it does by itself.
New segments go on being copied while the cards of an hour are made.

The picture has to match the camera's stream. Where it cannot, or a card cannot
be made for any other reason, such as a full disk, the gap is left out, the log
says why, and the video is made without it. The picture never matches:

- H.265 recorded with Frigate's `apple_compatibility`;
- sound that is not AAC, or has more than two channels;
- a video that is neither H.264 nor H.265, or is in one of their rarer formats.

### Empty segments

When Frigate or the server stops abruptly, as in a power cut, Frigate can be
left with segments of 0 bytes. Frigate still counts them as recordings, and its
clip of the hour ends at the first one, whatever comes after it.

So when an hour has an empty segment, or the hour before ends with one, the
application makes the video itself. ffmpeg joins the segments that hold footage,
read from Frigate's recordings folder, the same way Frigate does: without
re-encoding them. The gap shows as [missing footage](#missing-footage), or is
left out when the camera does not record continuously. The video starts with the
end of the last segment of the hour before, when that one runs into the hour, as
Frigate's own clip does.

It makes the video the same way when Frigate has deleted some of the hour's
segments since they were copied, and when Frigate's database and its disk do not
hold the same segments of the hour, as after a crash or a restored database.
Frigate's clip lacks a segment its database does not know, and ends at one that
is not on the disk. When Frigate does not answer what its database holds, its
clip is used as usual.

The segments in the remote are deleted only once that video is known to hold
them all, so besides the reasons [above](#how-an-hour-becomes-one-video), they
are kept when:

- ffmpeg reports any error;
- the video is shorter than the segments it was joined from, by more than half
  of the shortest one.

It is tried again for a day, like any other video, and then the segments stay in
the remote until the retention deletes them.

An empty segment is not footage: it is not copied to the remote, by the ordinary
backup or the backfill, and does not count in the checks or in the sensor's
`newest_segment`. Any that version 0.4.1 or an earlier one copied go with their
hour's segments.

Those versions gave up on such hours, and versions up to 0.5.0 on some that
Frigate had deleted segments of. After the update, each one still named in the
notification **Frigate Backup is not making hourly videos** is tried again, one
a cycle, if Frigate still has segments of it. One that fails is tried again six
hours later, and one that fails three times stays as it was.

### Catching up, and restarts

A catch-up after downtime can mean many videos in one cycle. The segments of the
hours still being recorded are copied again after each one, so the remote stays
minutes behind while the videos are made.

What has been done is kept in `/data/state.json`. After a restart, the
application picks up from the oldest hour it still owes, so an hour is neither
done twice nor skipped. An hour that ended while it was stopped goes straight
into its video, without its segments being uploaded first.

### Retention

Once a day, the application deletes from the remote the files of its own layout
that are older than `retention_days`, and nothing else:

- the hourly videos, `<camera>/<date>/<HH>h….mp4`;
- the segments, `segments/<date>/<HH>/<camera>/<MM.SS>.mp4`.

A file of any other name, or in any other folder, is left alone, and so is every
folder outside those date folders. Inside them, folders left empty are removed.
Only segments named the way Frigate names them, `<MM.SS>.mp4`, are copied in the
first place, so nothing goes up that the retention would never delete.

A file's age is the hour its folder and name give, not when it was uploaded, and
the days are counted back from the newest hour in the remote, or from now if
that is earlier. So a clock that jumps forward deletes nothing more, and after a
long outage the remote still holds the last `retention_days` of footage there
is. The segments of an hour that never got its video are deleted with the rest
of their day.

One run deletes at most the oldest 7 days of hours that are due, and the log
says how many files it left for the next runs. A run in step with the clock
deletes one day, so the limit only matters after an outage, after lowering
`retention_days`, or after a clock that jumped forward, and then the backlog
clears at 7 days a day, while a mistake costs at most a week a day. A run that
fails is tried again an hour later, not every cycle, and never reaches past the
days its first attempt that day chose.

A file the remote will not delete, such as one in a shared folder that belongs
to someone else, never holds the rest back for long. It is taken as one after
three runs that failed to delete it, an hour apart, whether or not other files
went beside it, since a delete can also fail part way for a passing reason. It
is then left out of the runs after it, which go on to the next days, and tried
again a week later. The run that sets it aside, and each that fails to delete it
after that, name it in the log, and in the sensor's `last_error` unless a later
error in the same cycle, such as the backfill's, or one about footage, takes its
place. The log also says how many such files each run leaves out. Once 100 files
are left out, which most likely means the remote refuses every delete, each run
says so too, in the same way. From then on, a run that can delete none of its
files sets none of them aside, and waits for the next day rather than trying
again every hour.

That is the only time the application lists the whole remote. These deletions go
through Google Drive's trash, so a mistake can be undone for as long as Drive
keeps the trash, which is 30 days.

### Backfilling older recordings

With [`backfill`](#option-backfill) on, the application lists, once, every hour
of every camera it backs up that Frigate holds from before the first hour the
application watched. That first hour is kept since the backfill was added; an
install from before then takes the oldest hour of its own layout in the remote.
From that hour on, the hours belong to the ordinary backup.

It then takes the hours oldest first, since Frigate deletes the oldest first,
and turns each straight into its hourly video, named and placed like any other,
`<camera>/<local date>/<HH>h.mp4`, and made and checked the same way. Its
10-second segments are not uploaded. An hour is skipped, and counted, when:

- its video is already in the remote;
- Frigate deleted all of it, before its turn or while it was being uploaded;
- it is already older than [`retention_days`](#option-retention_days), which
  would delete it the next day;
- its camera is no longer backed up.

Frigate deletes an hour a segment at a time, not all at once: past the days it
keeps continuous recording, the segments without motion go and those with motion
stay. When it deletes part of an hour while that hour is being uploaded, the
hour goes to the end of the list, by which time Frigate is done with it, and its
video is made of what is left. If Frigate deletes part of it again then, what it
still holds goes up as segments to `segments/<date>/<hour>/<camera>/`, so
nothing Frigate kept is lost. That hour is counted as uploaded in part, not as
failed, since nothing is wrong with making videos. Segments a first try copied
stay where they are, since they can hold footage Frigate has deleted since.

Frigate's files can outlive its database. After a crash or a reset of its
database, an hour's segments can stay on disk while Frigate no longer knows
them, until its retention clears them away, and Frigate cannot make a video of
such an hour. Before making a video, the backfill asks Frigate whether it still
tracks the hour, and when it does not, the hour's segments go up to
`segments/<date>/<hour>/<camera>/` at once. That hour is counted as one Frigate
no longer tracks, not as failed, since nothing is wrong with making videos, and
it raises no notification. An install that ran version 0.3.0, which counted such
hours as failed, has them counted again on the first cycle after the update, and
the notification about hourly videos goes once no real failure is left to name.
An hour whose files are gone from Frigate's disk too stays a failure, since
nothing then tells why its video failed. The backfill's final notification is
raised again, in place, with the hours counted as they now are, whether
[`backfill`](#option-backfill) is still on or not.

An hour whose video cannot be made is tried in the next cycle, and again in the
one after. If the third attempt fails too, its segments go up to
`segments/<date>/<hour>/<camera>/` instead, as the ordinary backup leaves an
hour it gave up on, so nothing is lost. The hour is named in the notification
**Frigate Backup is not making hourly videos** until those segments are past the
retention. With `consolidate_hourly` off, the backfill copies segments, as the
ordinary backup does. An hour whose segments fail to copy three times is given
up on, so that it does not hold back the older hours Frigate is about to delete,
and the final notification names it.

**The ordinary backup comes first.** The backfill uploads at most one hour each
cycle, after everything else the cycle had to do, and only when the ordinary
backup is caught up: every copy of the cycle made, no footage failing, no hourly
video waiting to be made, and the cycle still inside half its interval. A camera
that has stopped recording does not count as footage failing here: the ordinary
backup has nothing of it to copy, and Frigate goes on deleting the oldest hours
all the same. Hours skipped because their video is already in the remote are
held to the same half interval, so a long run of them never delays the next
copy. While the backfilled hour's video streams, which can take several minutes,
the new segments of the hours being recorded are copied every interval, as the
cycle would have, so the remote falls no further behind than usual. A backfill
of 14 days of one camera is about 340 hours, so it takes at least half a day at
the default interval, and longer while the ordinary backup is busy.

Backfilled hours follow the same retention as every other, by the hour in their
names. Progress is kept in `/data/state.json`, so a restart goes on from the
hour it stopped at. The log has one line per hour, and the sensor's `backfill_`
fields count the hours. When the last hour is done, a notification, **Frigate
Backup finished the backfill**, says how many hours went up, how many were
skipped and why, which hours went up in part, which had no video made, and which
could not be uploaded at all.

## Getting footage back

Everything in the remote plays on its own, as ordinary MP4 files: the hourly
videos, and the 10-second segments of the hours that have none yet.

- **In a browser:** open Google Drive, go to the `Frigate` folder, then the
  camera and the date, and download the hour, or play it in Drive's own viewer.
  The hours are in Home Assistant's time zone. The most recent footage is under
  `segments/`, by UTC date and hour.
- **With rclone,** on any computer with the same `rclone.conf`:

  ```sh
  rclone copy gdrive:Frigate/front_door/2026-12-06 ./front_door-2026-12-06
  rclone copy gdrive:Frigate/segments/2026-12-06/14/front_door ./segments-14
  ```

  The first copies a day of hourly videos, the second an hour of segments.
  `rclone ls gdrive:Frigate` lists what there is.

Footage deleted by the retention is in Drive's trash for 30 days, where Drive's
web interface can restore it.

## Status in Home Assistant

The application keeps a sensor up to date after every cycle:
`sensor.frigate_backup`.

| Field                         | What it says                                                             |
| ----------------------------- | ------------------------------------------------------------------------ |
| State                         | When something was last uploaded, segment or hourly video                |
| `lag_minutes`                 | How long since every finished segment was last in the remote             |
| `last_error`, `last_error_at` | The last thing that failed, footage first, and when; kept after recovery |
| `failing_since`               | When copies to the remote began failing, or empty when they work         |
| `last_upload_file`            | The last file uploaded                                                   |
| `newest_segment`              | Each camera's newest finished segment in Frigate's recordings            |
| `open_hours`                  | Hours copied but not yet turned into a video                             |
| `backfill_status`             | `off`, `waiting`, `running`, `paused` or `finished`; see the backfill    |
| `backfill_hours_done`         | Hours the backfill has uploaded                                          |
| `backfill_hours_left`         | Hours the backfill still has to look at                                  |
| `backfill_hours_skipped`      | Hours the backfill skipped: already there, deleted or too old            |
| `backfill_hours_failed`       | Hours whose video the backfill could not make, or that it gave up on     |
| `backfill_hours_thinned`      | Hours Frigate deleted part of twice, whose remaining segments went up    |
| `backfill_hours_untracked`    | Hours Frigate no longer tracks, whose segments went up as they were      |

`lag_minutes` stays at 0 while every cycle copies what it finds, and grows by
the minute while they fail, so it is what to build an automation on. The sensor
is written through Home Assistant's API rather than defined by an integration,
so it has no unique ID and cannot be edited in the UI, and it is gone after Home
Assistant restarts until the next cycle writes it again, a few minutes later.

When recordings have not reached the remote for more than 30 minutes, the
application raises a persistent notification, **Frigate Backup is failing**,
with the last error about footage. That is when every copy of segments has
failed, or when Frigate has stopped writing them: a camera that Frigate records
continuously that has written no segment for 30 minutes, as when Frigate has
stopped or lost the camera. The application raises it again every cycle while
that lasts, so it comes back after Home Assistant restarts, and dismisses it
once copies succeed and every such camera is writing again.

Which cameras record continuously is read from Frigate's `/api/config`, which
reflects the switches Frigate offers at runtime, from Home Assistant or MQTT, as
well as its configuration. A camera counts when it is on, its recording is on,
and `record.continuous.days` is above 0. A camera whose recording is off, or
that keeps only what has motion, alerts or detections in it, can rightly write
nothing for hours, so it raises nothing. When Frigate stops answering, the
cameras it last reported are still watched. Only time the application was
running to watch counts, so after the host was off, however briefly, the time it
was off raises nothing. That holds across restarts too: two times away in a row
are both left out, and an update soon after a long time away does not count it
again. A camera already reported as stopped before then is still reported from
when it stopped. `newest_segment` shows, for every camera Frigate has, when it
last wrote a segment, for an automation of your own on the others.

An hourly video that fails, and is retried, shows in `last_error` alone, since
its segments are safe in the remote. An hour that Frigate no longer tracks,
although its files are still on its disk, is not a failure: its segments go up,
if they are not there already, and stay until the retention deletes them, and
the hour is not tried again. One whose files Frigate has deleted too stays a
failure, since nothing then tells why its video failed. When an hour is given up
on a day after it ended, or a video fails in a way the application does not
recognize, which the log then shows with a traceback, it raises a second
notification, **Frigate Backup is not making hourly videos**. It names the hours
and says their 10-second segments are safe in the remote. Unlike the first, it
is raised once for each hour, not every cycle: dismissed, it stays dismissed
until another hour is lost, and then names every hour still without its video.
Home Assistant forgets its notifications when it restarts, and this one does not
come back for that either. The log says when an hour was given up on, and why
its video failed. An hour that failed in a way the application does not
recognize stops being named once a video of that camera is made again, or once
the hour is no longer being tried. An hour given up on stops being named about
when its segments are past the retention. A camera stops being named when it is
no longer backed up. The notification is dismissed when no hour is left to name,
or once `consolidate_hourly` is turned off.

`backfill_status` is `off` while the option is off and the backfill has not
begun, `waiting` once it is on and before the first cycle that leaves it time,
`running` while it has hours left, `paused` when the option is turned off part
way, and `finished` for good once it is done. The counts are empty until it
begins.

### The notifications' language

Home Assistant shows a persistent notification exactly as it was sent, so the
application writes its notifications in Home Assistant's own language, the one
set under **Settings** > **System** > **General**. Brazilian Portuguese and
English are written so far, and any other language gets English. The language is
read when the application starts, and again in every cycle that raises a
notification, so a change reaches the next one without a restart. The
notification that the backup is failing is replaced in place, in the new
language, while the one about hourly videos stays as it was until it names
another hour. When Home Assistant does not answer, the last language it gave is
kept, and English is used until it has given one. An answer that names no
language gets English.

Dates and times are in Home Assistant's time zone, the one the hourly videos are
named in, so an hour a notification names is the file you will find in the
remote. They are written the way the language writes them, `2026-12-06 13:00` in
English and `06/12/2026 às 13h` in Brazilian Portuguese, and to the minute where
the minute matters, as in when the backup started failing. Until Home Assistant
has given a time zone, they are in UTC, and say so.

What the notifications quote from the log, such as the last error, stays in
English, as the log does. The names of the bold notifications above are their
English titles.

## Storage

| Path                        | Access     | Holds                                                               |
| --------------------------- | ---------- | ------------------------------------------------------------------- |
| `/config/rclone.conf`       | read/write | The remote and its credentials; rclone writes refreshed tokens back |
| `/media/frigate/recordings` | read-only  | Frigate's recordings, which are only ever read                      |
| `/data/state.json`          | read/write | Which hours are copied, which have their video, and the status      |

`/config` is this application's own configuration folder, and `/media` is Home
Assistant's media folder, where the Frigate application keeps its recordings.
The application cannot write to `/media`, so it can never delete a recording
from the server.

## Security

The application asks for no more than it uses:

- `/media` read-only, and its own configuration folder;
- Home Assistant's API, for the sensor and the notification;
- no privileges, no host network, and Home Assistant's default AppArmor profile;
- no web interface, no ingress and no published port.

rclone is the official build, at a pinned version. The image is built only if
the release's list of checksums carries a good signature from rclone's signing
key, and the download matches its line in that list.

## Backups

Backups are taken hot. The state is a small file written whole each time, so
there is nothing to catch part way through a write. A backup includes
`rclone.conf`, and with it the token to your Drive, so keep backups as safe as
the file itself.

## Updates

Version bumps of rclone arrive as pull requests against the repository and reach
you as an application update once released.

## Support

Open an issue on the
[issue tracker](https://github.com/kanso-labs/home-assistant-applications/issues).

For questions about rclone itself, see [its documentation](https://rclone.org/)
and [its forum](https://forum.rclone.org/). For Frigate, see
[its documentation](https://docs.frigate.video/).

## Credits

This application is new rather than a port. Its shape follows the other
applications in this repository.

[FFmpeg](https://ffmpeg.org/), as Alpine Linux packages it, joins the segments
of the hours that have a gap or empty ones, and encodes the picture shown for a
gap. That build is licensed under the GPL and the LGPL. The picture's text is
set in [Cantarell](https://cantarell.gnome.org/), licensed under the OFL-1.1.

rclone is developed by
[Nick Craig-Wood and its contributors](https://github.com/rclone/rclone) and is
licensed under the MIT licence. Frigate is developed by
[Blake Blackshear and its contributors](https://github.com/blakeblackshear/frigate).

The icon is the [`cctv`](https://pictogrammers.com/library/mdi/icon/cctv/)
symbol from Material Design Icons, licensed under the Apache-2.0, on a rounded
square, and the logo sets that icon beside the application's name.
