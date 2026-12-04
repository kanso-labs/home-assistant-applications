# Home Assistant Application: Muxarr

## Installation

1. Add this repository to your Home Assistant instance.
2. Install the "Muxarr" application.
3. Start it, then select **Open Web UI**, or open port 8183.
4. Work through the setup wizard: a username and password, then Sonarr and
   Radarr, then your first profile.

The wizard lets you skip the username and password. Port 8183 is published on
your network unless you close it, so skipping it leaves anyone who can reach
that port able to queue changes to your library. With the port closed, the other
applications on this Home Assistant can still reach it; see Ingress.

## Configuration

### Option: `umask`

The permissions Muxarr gives the files it rewrites. `022` is the default and
leaves them writable by their owner alone. `002` makes them group-writable,
which is what a library shared with other applications or users needs.

This is the only application option. Everything else — profiles, language rules,
the Sonarr and Radarr connections — is configured from Muxarr's own interface
and kept in its database.

### Setting the rest up

Connect Sonarr and Radarr under **Settings → Integrations**. Muxarr uses them
for original-language detection, and they can call its webhook so new imports
are cleaned up as they arrive. Reach them over the internal network by their
hostnames inside Home Assistant rather than `localhost` —
`http://2dd33fbd-sonarr:8989` for Sonarr and `http://2dd33fbd-radarr:7878` for
Radarr.

`2dd33fbd` is Home Assistant's name for this repository when it was added by the
address in the README. A Sonarr or Radarr installed any other way has another
prefix, shown as **Hostname** on its Info page.

Muxarr asks for its own address too, as **Muxarr URL** in the setup wizard and
under **Settings → Integrations**, and Sonarr and Radarr call its webhook at
that address. Use `http://2dd33fbd-muxarr:8183`, which reaches Muxarr over the
internal network whether port 8183 is open or closed. The wizard fills in the
address you opened it at, which through ingress is a Home Assistant address
Sonarr and Radarr cannot use, so replace it. The `http://muxarr:8183` its hint
suggests is a Docker Compose name and resolves to nothing here.

Then create a profile naming the directories to watch and the languages to keep.
Scan, preview what would change, and queue the files.

**Preview before you queue the first run.** Muxarr rewrites files in place, and
a profile that keeps fewer languages than you meant is applied to the whole
library at once.

[Tdarr](https://github.com/kanso-labs/home-assistant-applications/tree/main/tdarr),
also in this store, rewrites files in place too, so do not point the two at the
same library folders, or one can pick up a file the other is still rewriting.

### Watchdog

Turn on **Watchdog** on the application's Info tab to have Home Assistant
restart Muxarr when it stops answering, not only when it exits. The image asks
for Muxarr's login page every 30 seconds, which Muxarr serves to anyone, before
setup and after it, without asking Sonarr or Radarr anything, so neither of them
being down counts against it. After a start, failures count only once Muxarr has
answered or five minutes have passed, because after an update it updates its
database before it answers. It is off by default.

## Ingress

Muxarr is served through Home Assistant's ingress, so it opens inside Home
Assistant and comes along wherever Home Assistant does, Home Assistant Cloud
included. Turn on **Show in sidebar** on the application's page to keep it a
click away. Ingress is authenticated by Home Assistant, which lets only
administrators in.

Ingress needs port 8183 neither open nor closed. Where it is open, it keeps
working alongside ingress, for the browser at home and a reverse proxy in front
of Muxarr. Sonarr and Radarr call the webhook on port 8183 over Home Assistant's
internal network, at `http://2dd33fbd-muxarr:8183`, which works whether the port
is open on the host or closed, so closing it changes nothing for them.

Muxarr has no setting for serving it under a path, which is what ingress does:
it puts Muxarr at `/api/hassio_ingress/<token>`, and Muxarr writes its links,
its redirects and the pages it moves to from the root of the host. So nginx
answers ingress on port 8184, inside the application only. It writes the ingress
path into the page as its base, and into Muxarr's redirects and its sign-in
cookie, and adds a short script to the page that puts the path in front of every
link and page change Muxarr makes from the root. Muxarr itself still serves at
the root on 8183, which is why the published port sees no difference.

Three things follow from that:

- **Muxarr's own sign-in comes on top of Home Assistant's** when a username and
  password were set in the wizard. Ingress shows Muxarr's sign-in page the first
  time, and the browser keeps the session for 30 days after that, separately for
  each address Home Assistant is opened at. Through ingress, Muxarr cannot tell
  one browser from another, so five wrong passwords in 15 minutes lock everyone
  out of signing in there for that long, while the published port is unaffected.
- **"Trust local network" lets ingress in without Muxarr's sign-in**, because
  ingress reaches Muxarr from inside Home Assistant. Home Assistant already let
  only administrators in, so that saves a step without opening anything there.
  The setting lets in every local address on the published port too, so it is a
  choice about your network as well, not only about ingress.
- **A link Muxarr's script misses leaves ingress**, and Home Assistant answers
  it with a page of its own. Should that happen after an update, go back with
  the browser and use Muxarr's menu, or open port 8183, and open an issue.

Phone apps and other tools cannot use ingress, because it needs a Home Assistant
session in a browser. They still work on the published port.

## Ports

| Port | What it is                                                                                     |
| ---- | ---------------------------------------------------------------------------------------------- |
| 8183 | The web interface, and the webhook Sonarr and Radarr call. Ingress does not need it to be open |

## What it does to a file

Muxarr remuxes rather than re-encodes: the video and the tracks you keep are
copied bit for bit into a new container, and the tracks you do not are left out.
Nothing is transcoded, so there is no quality loss and a 4GB file takes about a
minute rather than hours.

Matroska is handled with `mkvmerge`, and the MP4 family with `ffmpeg` stream
copy. Both ship inside the image along with `ffprobe`, so nothing is downloaded
at run time.

Supported containers are `.mkv`, `.webm`, `.mp4` and `.m4v`. Anything else is
left alone.

## Storage

| Path      | Access     | Holds                                         |
| --------- | ---------- | --------------------------------------------- |
| `/config` | read/write | The Muxarr database and its settings          |
| `/media`  | read/write | Your library, where files are rewritten       |
| `/share`  | read/write | Shared storage, when your library lives there |

`/media` and `/share` are writable because rewriting the file in place is the
whole job. Read-only mappings would let Muxarr scan a library and show you what
it would strip, then fail at the point of doing it.

Older versions of Muxarr kept the database in `/data`, and the image still
declares that path. Nothing here writes to it, so an installation that started
on this application never has one.

## Backups

Backups are taken cold, so Home Assistant stops Muxarr for the duration. It
keeps its state in SQLite, and copying a database that is being written to can
produce a backup that will not restore.

Stopping Muxarr part way through a conversion is worth avoiding regardless, so
prefer a backup window when the queue is empty.

## Updates

Updates arrive by updating this application.

**Muxarr has never cut a stable release.** Every one of its releases is marked
as a prerelease and the project is pre-1.0, so treat an update the way you would
treat any pre-1.0 software: read what changed, and take a backup first.

## Support

Open an issue on the
[issue tracker](https://github.com/kanso-labs/home-assistant-applications/issues).

For questions about Muxarr itself rather than this packaging, see
[muxarr.app](https://muxarr.app) or its
[repository](https://github.com/KirovAir/muxarr).

## Credits

Nobody had packaged Muxarr for Home Assistant, so this packaging is new rather
than a port. Its shape follows the other applications in this repository.

Muxarr itself is developed by [KirovAir](https://github.com/KirovAir/muxarr) and
is licensed under GPL-3.0. It builds on [FFmpeg](https://ffmpeg.org/) and
[MKVToolNix](https://mkvtoolnix.download/), which carry their own licences. The
icon is Muxarr's own, from its repository, and the logo sets it beside Muxarr's
name.
