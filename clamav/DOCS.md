# Home Assistant Application: ClamAV

[ClamAV](https://www.clamav.net/) is an open-source virus scanner. This
application runs its scanning daemon, clamd, for Questarr to send each finished
download to before importing it, and freshclam beside it, which keeps the
signatures clamd scans with up to date.

clamd answers on Home Assistant's internal network alone. It has no web
interface, no ingress and no published port, so nothing outside Home Assistant
can reach it.

**This application is new and has not yet run on a real Home Assistant.** What
it still has to show there is that Questarr reaches clamd at
`2dd33fbd-clamav:3310`, that clamd's memory fits the machine alongside
everything else, and that a scan of a real game download finishes within
Questarr's limits, described under Large downloads below.

**With Questarr 1.6.0, ClamAV holds back most game downloads without making them
much safer.** Questarr scans a download as it arrived, before extracting it.
Nearly every repack and GOG installer has a data file over clamd's limit, so
nearly every one is held for you to review by hand. A scene release, split into
RAR volumes, passes as clean without the game's executable inside having been
scanned, since ClamAV cannot read a file split across volumes and Questarr never
scans what it extracts. Until Questarr scans after extracting, tracked in
[Doezer/Questarr#1473](https://github.com/Doezer/Questarr/issues/1473), leaving
ClamAV off in Questarr is reasonable. Large downloads below has the details.

## Installation

1. Add this repository to your Home Assistant instance.
2. Install the "ClamAV" application.
3. Start it. There is nothing to configure first.
4. Point Questarr at it, as described below.

**The first start takes a few minutes.** clamd will not start without
signatures, so the application downloads them first, about 110 MB from ClamAV's
mirror, and then clamd loads them, which takes up to a minute. Later starts use
the signatures already downloaded. The log shows each step, and the application
shows as started once clamd answers.

**clamd needs about 1.1 GB of memory** once the signatures are loaded, and holds
it for as long as it runs, whether or not anything is being scanned. Check that
the machine has that much to spare before installing it. See Memory below.

## Configuration

### `checks_per_day`

How many times a day freshclam asks ClamAV's mirror for new signatures, from 1
to 50. The default, 12, is freshclam's own, and checks every two hours. ClamAV
publishes new signatures a few times a day, so checking more often gains little,
and the mirror rate-limits addresses that ask too often.

freshclam checks once as the application starts, then spreads the rest over the
day. After each update it tells clamd to load the new signatures.

### Watchdog

Turn on **Watchdog** on the application's Info tab to have Home Assistant
restart ClamAV when clamd stops answering, not only when it exits. The image
sends clamd a `PING` every 30 seconds, which clamd answers with `PONG`, and six
failures in a row, three minutes, count as a hang. That is longer than clamd
takes to reload its signatures after an update, during which it answers nothing.
It is off by default.

## Ports

None. clamd listens on port 3310 inside Home Assistant's internal network, where
the other applications reach it, and `config.yaml` declares no port, so it
cannot be opened from the **Network** tab either. clamd has no login, and
anything that reached it could have it scan whatever it sent, at the cost of its
CPU and memory.

That also means there is nothing to put behind Traefik or Authentik: clamd
speaks its own protocol rather than HTTP, and serves no page to sign in to.

## Connecting Questarr

In Questarr, go to **Settings → Security**, and under ClamAV set:

| Setting | Value             |
| ------- | ----------------- |
| Host    | `2dd33fbd-clamav` |
| Port    | `3310`            |

Then turn ClamAV on and save.

`2dd33fbd` is Home Assistant's name for this repository when it was added by the
address in the README. One added with a trailing slash or `.git` gets another
prefix, shown as **Hostname** on the application's **Info** tab. The name
resolves only while ClamAV is running.

From then on, Questarr sends every file of a finished download to clamd, one at
a time, before importing it:

- **A detection blocks the import.** Questarr names the signature and the file
  it was found in.
- **When every file scans clean**, the import goes ahead.
- **Anything less than a full scan holds the download for you to review** in
  Questarr rather than importing it or blocking it. The cases are below.

If ClamAV is stopped, or still loading its signatures, Questarr cannot reach it
and holds every download for review until it can.

## Large downloads

Game downloads are large, and Questarr and ClamAV each set limits that a large
one can reach. None of them lets a file through unscanned without saying so,
with the one exception of an archive's contents, below. But Questarr scans a
download as it arrived, before extracting anything, and for a game the archive's
contents are the game.

**A file over 1000 MB is not scanned.** clamd refuses a stream past 1000 MB with
`INSTREAM size limit exceeded`. Questarr goes on scanning the download's other
files, so a detection in any of them still blocks it, and then holds the
download for review, saying how many files it could not scan. Its message
suggests raising `StreamMaxLength`, `MaxFileSize` and `MaxScanSize`, but that
would help only up to 2 GB, which ClamAV cannot scan past at all, a limit of its
design rather than of its configuration.

In practice that means:

- **Repacks and GOG installers are held.** They carry a small installer beside
  data parts (`.bin`, `.esd`) of several gigabytes each, so nearly every one is
  held. That says nothing about the download being suspect: its installer was
  scanned, and releasing it from review is routine.
- **Pre-installed folders are held** too, whenever one asset file (`.pak`,
  `.pck`) is over the limit.
- **Scene releases pass.** Their RAR volumes are well under the limit, so each
  is scanned and the download is imported as clean. ClamAV cannot read a file
  split across volumes, though, and Questarr never scans what it extracts, so
  the game's executable inside was not examined.

[Doezer/Questarr#1473](https://github.com/Doezer/Questarr/issues/1473) asks
Questarr to scan after extracting, which would settle both.

**Each refused file still costs its first 1000 MB.** clamd only refuses once it
has received that much, and writes it to `/tmp/clamav` as it arrives, on Home
Assistant's data disk. A repack with ten large parts writes about 10 GB per
scan, which is slow on an SD card or eMMC and wears it. When you then confirm
the import, Questarr scans the whole download again. The limit is 1000 MB rather
than the 2000 MB ClamAV could take, to halve that cost.

**Questarr gives each file five minutes**, sending included. A file that takes
longer counts as clamd having stopped responding: Questarr stops scanning and
holds the download for review.

**Questarr gives each download 30 minutes** in all, and holds one that takes
longer for review. How much that covers depends on the machine's disk and CPU,
so a download of tens of gigabytes may run out before the last file. Questarr
takes the files in no particular order, so the one that ran out may be the
installer.

**A download of more than 10,000 files** is not scanned at all, and is held for
review.

**An archive is scanned only as far as 4000 MB of contents**, and a ZIP only for
four minutes, and clamd answers for what it saw. ClamAV's defaults also stop at
10,000 files inside one archive and 17 archives nested in one another. Whatever
is past a limit is left unscanned, and the file still counts as clean. clamd can
be made to report reaching a limit, but Questarr would read that report as a
detection and block a download that holds nothing.

Those limits are in `/etc/clamav/clamd.conf` in the image, with the reasons for
each.

## Memory

clamd keeps every signature in memory, which came to about 1.1 GB with ClamAV
1.5.5 and the signatures of November 2026. That grows slowly as ClamAV adds
signatures.

By default clamd loads each new set of signatures beside the one in use and then
swaps them, which for a moment needs twice the memory. That is turned off here,
with `ConcurrentDatabaseReload no`: clamd frees the old set first, so its memory
never goes above one set. The cost is that clamd answers nothing while it loads
the new one, for up to a minute, a few times a day after freshclam updates. A
scan Questarr starts then waits for it, well within its five minutes for each
file.

If memory runs out, what happens depends on how. When clamd's own allocation
fails, it exits rather than going on answering scans it cannot finish, and the
application stops; with Watchdog on, Home Assistant starts it again. More often
the kernel's out-of-memory killer ends it first, and then clamd is started again
inside the application, which stays running. Either way, scans that arrive
meanwhile find clamd unreachable, and Questarr holds the download for review.

## Storage

| Path             | Access     | Holds                                        |
| ---------------- | ---------- | -------------------------------------------- |
| `/data/database` | read/write | The signatures freshclam downloaded last     |
| `/tmp/clamav`    | read/write | Each file being scanned, while it is scanned |

No folder is mapped. Questarr sends each file to clamd over the network, so
ClamAV never needs to see `/media` or `/share`.

The signatures live in `/data`, so a restart, an update or a reboot loads them
rather than downloading them again.

clamd writes each file it receives to `/tmp/clamav` before scanning it, and
unpacks archives there while scanning them, then deletes them. That is inside
the container, on Home Assistant's data disk rather than in memory, so a scan
can take up to a few gigabytes of disk while it runs, and a download with many
large files writes about 1000 MB to it for each one. See Large downloads.

## Backups

There is nothing worth backing up. The signatures are excluded, since they are a
public download that comes back on the first start after a restore, and nothing
else is stored.

## Checking it works

The Terminal & SSH application runs on the same network as Questarr, so clamd
can be asked from there. Asked for `PING`, it answers `PONG`:

```shell
echo PING | nc 2dd33fbd-clamav 3310
```

To check a detection, send it the
[EICAR test file](https://www.eicar.org/download-anti-malware-testfile/), a
harmless string every scanner reports as a virus:

```shell
{
  printf 'zINSTREAM\0'
  printf '\0\0\0\104'
  printf '%s' 'X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*'
  printf '\0\0\0\0'
} | nc 2dd33fbd-clamav 3310
```

That sends the 68 bytes of the test file the way Questarr sends a file, and
clamd answers `stream: Eicar-Test-Signature FOUND`.

## Updates

Version bumps arrive as pull requests against the repository and reach you as an
application update once released. Signatures are not part of that: freshclam
keeps them up to date on its own, as Configuration describes.

## Support

Open an issue on the
[issue tracker](https://github.com/kanso-labs/home-assistant-applications/issues).

For questions about ClamAV itself rather than this packaging, see
[its documentation](https://docs.clamav.net/) and
[its repository](https://github.com/Cisco-Talos/clamav).

## Credits

This packaging is new, and its shape follows the Byparr application in this
repository, which also starts from the image its upstream publishes.

ClamAV is developed by [Cisco Talos](https://github.com/Cisco-Talos/clamav) and
is licensed under the GNU General Public License v2.0. The icon is ClamAV's own
logo, from its repository, without the trademark sign, and the logo is built
from it. ClamAV and its logo are trademarks of Cisco Systems.

## A note on the base image

Most applications here start from a Home Assistant base image, which supplies
s6-overlay and bashio. ClamAV starts from the official image its project
publishes instead, the Debian 13 build tagged `_base`, which carries ClamAV
without signatures. Alpine packages only ClamAV's long-term 1.4 series, and the
official image built on Alpine is published for amd64 alone, while the Debian
one covers amd64 and arm64 at the current release. s6-overlay and bashio are
installed on top, and clamd and freshclam drop to the unprivileged `clamav` user
the upstream image defines.

The upstream image's own start script, which ran freshclam and clamd itself, is
replaced by s6-overlay's, and its configuration by the one in this application.
Its health check, which sends clamd a `PING` as this one does, is set again here
with a longer start period, to cover a first download of the signatures.
