# Home Assistant Application: ConvertX

[ConvertX](https://github.com/C4illin/ConvertX) is a file converter you run
yourself. Upload files in the browser, pick the format you want, and it converts
them with FFmpeg, LibreOffice, ImageMagick, GraphicsMagick, Calibre, Pandoc,
Inkscape, TeX Live or another of its converters, between hundreds of formats of
documents, ebooks, images, audio, video and 3D models.

**This application is at 0.x** until it has run on a real Home Assistant. It is
built on the image ConvertX publishes, but has not yet been booted under
Supervisor, served through ingress by a real Home Assistant, or restored from a
Home Assistant backup.

## Installation

1. Add this repository to your Home Assistant instance.
2. Install the "ConvertX" application.
3. Start it, then select **Open Web UI**, or open port 3000.
4. Create your account. The first one is always allowed, and it is the only one
   unless **Account registration** is turned on.

Port 3000 is published on your network, so create the account straight after the
first start, whether through ingress or the port.

## Configuration

### Option: `account_registration`

Lets anyone who reaches ConvertX create an account, from the link on its sign-in
page. Off by default. The first account is always created, whatever this says,
so leave it off if that account is the only one you want.

### Option: `allow_unauthenticated`

Lets anyone who reaches ConvertX convert files without signing in. Off by
default. Ingress stays behind Home Assistant's own sign-in either way, but port
3000 does not, so turn this on only when the people who can reach that port are
people you trust. Each visitor gets a conversion history of their own, kept in a
cookie.

### Option: `auto_delete_every_n_hours`

How long ConvertX keeps uploads and the files it converts them into, in hours.
Every that many hours it deletes the jobs older than that, files and history
together. `24` is the default; `0` keeps everything until it is deleted by hand,
and everything kept is in every Home Assistant backup.

### Option: `max_convert_process`

The most conversions ConvertX runs at once. Unset by default, which is no limit.
A batch of files converts in parallel, so on a small machine a low number, such
as `2`, keeps a large batch from taking every core away from Home Assistant.

### Watchdog

Turn on **Watchdog** on the application's Info tab to have Home Assistant
restart ConvertX when it stops answering, not only when it exits. The image asks
ConvertX's `/healthcheck` every 30 seconds, which answers without signing in,
and three failures in a row count as a hang. It is off by default.

## Ingress

ConvertX is served through Home Assistant's ingress, so it opens inside Home
Assistant and comes along wherever Home Assistant does, Home Assistant Cloud
included. Turn on **Show in sidebar** on the application's page to keep it a
click away. Ingress is authenticated by Home Assistant, which lets only
administrators in.

The published port, 3000, keeps working alongside it, for a browser on your
network and for a reverse proxy such as Traefik.

Ingress puts an application under a path of Supervisor's choosing,
`/api/hassio_ingress/<token>`, and strips that path before passing a request on.
ConvertX cannot be served that way: it writes every address in its pages, its
redirects and its scripts in full, from the root. What it can do is serve under
a fixed path of its own, so it serves under the ingress path itself, which
Supervisor keeps for as long as the application is installed. nginx answers
ingress on port 3001, inside the application only, and puts the path back on
each request. Nothing ingress serves is rewritten.

Three things follow from that:

- **The published port serves ConvertX at its root**, as
  `http://homeassistant.local:3000/`, and a reverse proxy in front of it serves
  it at the root of its own address. nginx adds the ingress path to each request
  on the way to ConvertX and takes it out of the pages and redirects that come
  back, so the path never shows on the port. A bookmark from 0.2.0 and before,
  when the port served under the ingress path, is sent to the same page at the
  root.
- **ConvertX's own sign-in still applies inside ingress**, after Home
  Assistant's. Its session cookies are kept to the ingress path rather than the
  whole of Home Assistant's site, and nginx forwards only ConvertX's own cookies
  to it, so Home Assistant's stay behind.
- **Ingress and the published port keep separate sessions.** Signing in or out
  through one leaves the other as it was, and with `allow_unauthenticated` on,
  each has a conversion history of its own. When Home Assistant and the
  published port share a hostname, as `homeassistant.local:8123` and `:3000` do,
  a browser sends the port's cookies to ingress too, and nginx keeps ingress to
  its own.

ConvertX marks its session cookie as HTTPS-only exactly when the browser reached
it over HTTPS, as Home Assistant and a reverse proxy in front of port 3000
report, so a Home Assistant without HTTPS keeps you signed in too.

## Converters

The image is upstream's, so every converter ConvertX lists on its **Converters**
page is installed on both `amd64` and `aarch64`, from Debian's packages and from
VTracer's own builds for each architecture. A conversion runs on this machine's
processor alone: no GPU or video device is mapped, so FFmpeg encodes in
software, and a long video on a small machine takes a while.

## Storage

| Path                | Access     | Holds                                                     |
| ------------------- | ---------- | --------------------------------------------------------- |
| `/data/mydb.sqlite` | read/write | Accounts and the history of every conversion              |
| `/data/uploads`     | read/write | The files uploaded for conversion, until they are deleted |
| `/data/output`      | read/write | The converted files, until they are deleted               |
| `/data/jwt_secret`  | read/write | The key sessions are signed with, made on the first start |

ConvertX keeps all of it in `data/` under its working directory, which is linked
to `/data`, where it survives updates. Nothing else is mapped: files reach
ConvertX by upload and leave it by download, so it never needs `/media` or
`/share`.

The session key is made once and kept, so that updating or restarting the
application does not sign everyone out. It is readable by root alone; ConvertX
itself runs as the `convertx` user its image creates.

## Backups

Backups are taken cold, so Home Assistant stops ConvertX for the duration. It
keeps its state in SQLite, and copying a database that is being written to can
produce a backup that will not restore.

A backup holds whatever uploads and converted files ConvertX still has, so a
long `auto_delete_every_n_hours`, or `0`, can make it large.

## Updates

Updates arrive by updating this application. Only ConvertX's releases are
offered; its `main` builds never are.

Updating from 0.2.0 signs everyone out once, through ingress and on the
published port alike. The port's sessions from then were kept to the ingress
path, which the port no longer serves, and ingress's carry none of the marker it
now looks for. Sign in again on each. With `allow_unauthenticated` on, each
starts as a new guest, and the conversion history of the guest before is no
longer shown.

## Support

Open an issue on the
[issue tracker](https://github.com/kanso-labs/home-assistant-applications/issues).

For questions about ConvertX itself rather than this packaging, see its
[repository](https://github.com/C4illin/ConvertX).

## Credits

[jdeath's repository](https://github.com/jdeath/homeassistant-addons/tree/main/convertx)
carries a Home Assistant application of ConvertX that runs upstream's image
unchanged, without ingress or options. This packaging is new rather than a port
of it, since there was little to port: its shape follows the other applications
in this repository.

ConvertX itself is developed by [C4illin](https://github.com/C4illin/ConvertX)
and is licensed under AGPL-3.0. Its image carries the converters it drives, and
this application adds [nginx](https://nginx.org/) for ingress. Each has a
licence of its own. The icon is ConvertX's own, from its repository, and the
logo sets that icon beside ConvertX's name in
[Open Sans](https://fonts.google.com/specimen/Open+Sans), the typeface of its
own logo.
