# Home Assistant Application: Flight Finder

[Flight Finder](https://github.com/affromero/flight-finder) tracks flight, hotel
and car rental prices over time. It searches on a schedule, reads the results
with an AI model you choose, keeps the price history, and alerts you when a
price drops.

Upstream runs it as separate containers for the application, PostgreSQL and
Redis. This application runs all three in one, with Valkey, the open-source fork
of Redis, in Redis's place.

## Installation

1. Add this repository to your Home Assistant instance.
2. Install the "Flight Finder" application.
3. In its Configuration tab, set a shared password of at least 12 characters,
   and rename the Admin profile if you like. See Signing in below.
4. Start it, then select **Open Web UI**, or open port `3003`. Enter the shared
   password, then choose the Admin profile.
5. Choose an AI provider in Flight Finder's admin settings. See AI providers
   below.

The first start creates the database, which takes a moment, and then the Admin
profile. Until that is done, the web interface asks for a command to be run in a
terminal. Reload it instead.

## Configuration

| Option          | What it sets                                                                     |
| --------------- | -------------------------------------------------------------------------------- |
| Admin profile   | The name of the Admin profile the first start creates. Only read then            |
| Shared password | The password everyone enters to open Flight Finder. At least 12 characters       |
| Other addresses | Addresses that reach Flight Finder besides this machine's own, such as a proxy's |

Everything else is set inside Flight Finder, in its admin settings.

Turn on **Watchdog** on the application's Info tab to have Home Assistant
restart Flight Finder when it stops answering, not only when it exits. The image
asks Flight Finder's `/api/health` every 30 seconds, which also fails while
PostgreSQL or Valkey cannot be reached, and five failures in a row count as a
hang. It is off by default.

## Ingress

Flight Finder is served through Home Assistant's ingress, so it opens inside
Home Assistant and comes along wherever Home Assistant does, Home Assistant
Cloud included. Turn on **Show in sidebar** on the application's page to keep it
a click away. Ingress is authenticated by Home Assistant, which lets only
administrators in.

Ingress works with port 3003 open or closed. Where it is open, it keeps working
alongside ingress, for the browser at home, a reverse proxy in front of Flight
Finder, and anything else calling it. Other applications on this Home Assistant
reach it at `http://2dd33fbd-flight-finder:3003` whether the port is open on the
host or closed. That address holds for an install that added this repository at
the address in its README. Another one shows its own prefix as **Hostname** on
the application's **Info** tab.

Flight Finder can be served under a path only if it was built for that path, and
ingress serves it under one of its own, `/api/hassio_ingress/<token>`. The image
Flight Finder publishes is built for the root of a host, and its pages write
their links, their calls to its API and the pages they move to from that root.
So nginx answers ingress on port 3004, inside the application only. It writes
the ingress path into each page as it passes, and into Flight Finder's redirects
and its sign-in cookie, and adds a short script to every page that puts the path
in front of every address the page makes from the root while it runs. Flight
Finder itself still serves at the root on 3003, which is why the published port
sees no difference.

Five things follow from that:

- **Flight Finder's shared password comes on top of Home Assistant's.** Ingress
  shows its sign-in page the first time, and the browser keeps the session for
  12 hours after that, separately for each address Home Assistant is opened at.
- **Ingress needs no address under Other addresses.** nginx presents every
  request from ingress to Flight Finder as coming from one address of its own,
  whichever one Home Assistant was opened at, and the application tells Flight
  Finder that address. Passkeys cannot work through ingress, because they need
  the main address over HTTPS. nginx knows the address the browser is at from
  the host Home Assistant says it was opened at, so a sign-in through ingress
  works only where the two match. A reverse proxy in front of Home Assistant
  that rewrites the host and does not pass on the original as
  `X-Forwarded-Host`, or a chain of proxies that passes on a list of them,
  leaves Flight Finder refusing the sign-in, and adding the address under Other
  addresses does not help. Keep the original host on that proxy, or sign in on
  the published port.
- **Addresses Flight Finder builds from the page's own are wrong in ingress.**
  It writes them from the host and port the browser is at, which in ingress are
  Home Assistant's, and leaves out the ingress path. A tracker link it copies
  opens a page of Home Assistant's, the QR code on the connect page can point at
  an address that leads nowhere, and an invitation's QR code may not be made at
  all. Copy links and scan codes on the main address, at port 3003 or under
  Other addresses, instead.
- **A page Flight Finder sends the browser to itself**, as after signing in,
  stays inside ingress only in a browser with the Navigation API: current
  Chrome, Edge, Firefox and Safari. In an older one, those steps open a page of
  Home Assistant's instead. Go back with the browser and use Flight Finder's
  menu, or open port 3003. The same goes for a link the script misses after an
  update of Flight Finder; should that happen, open an issue.
- **Flight Finder cannot be installed as an app through ingress.** Its service
  worker is left out there, because its address would be Home Assistant's.

Phone apps and other tools cannot use ingress, because it needs a Home Assistant
session in a browser. They still work on the published port.

## Signing in

**Nobody gets in without the shared password.** Flight Finder has one password
for the whole household. Whoever enters it then chooses a profile: the Admin
profile, which reaches the admin pages, or, once multi user mode is on in its
settings, a member profile the Admin creates under Users. A browser stays signed
in for 12 hours, and it all works over plain `http://`.

**A profile is not a lock.** Anyone who knows the shared password can choose the
Admin profile, and with it change Flight Finder's settings, including the API
keys it uses. Member profiles keep their own trackers, and have no password of
their own.

**This application creates the Admin profile.** Upstream has it created by
running `flight-finder access setup` in a terminal, and shows nothing but a page
asking for that command until someone has. Here the first start with a shared
password set runs the same setup with the options instead, a few seconds after
the web interface answers. Without a shared password it creates nothing, and the
log says so on every start.

**Setting a new shared password replaces the old one** on the next start. It
signs everyone out and removes the passkeys saved for the old one, as upstream's
own `flight-finder access reset` does. The password can also be changed inside
Flight Finder, on its App access page at `/access/security`, and a change made
there is kept across restarts until the option changes. To go back to the
password the option already holds, clear the option and restart once before
setting it again.

An installation updated from an earlier version of this application keeps the
access password it had, which becomes the shared password on the first start.
That replaces a shared password created by hand in a terminal, so clear the
option first to keep that one.

### Addresses

**Flight Finder signs people in only at addresses it knows.** At any other, its
sign-in page says "This address is not configured for login". This application
tells it this machine's own, on the port Flight Finder is published on: its
name, as in `http://homeassistant.local:3003` and `http://homeassistant:3003`,
and its IPv4 addresses, as in `http://192.168.1.10:3003`, while port 3003 is
open. The log lists them all on every start. Reading the IPv4 addresses is why
this application asks Supervisor for network information. Ingress needs none of
them; see Ingress.

**Add any other address under Other addresses**, such as a reverse proxy's, like
the Nginx Proxy Manager or Traefik application, or a Tailscale or Cloudflare
address. Give the scheme, the host and the port alone, as in
`https://flights.example.com`, without a path.

The first `https://` address under Other addresses becomes Flight Finder's main
address. Without one, the first address there does, or with none at all, this
machine's `.local` name. Alerts link to the main address, and passkeys work
there alone, and only over HTTPS. Behind a reverse proxy, the main address is
also what lets Flight Finder believe the proxy about which address the browser
asked for, so a proxy's address should be an `https://` one.

A Public URL saved in Flight Finder's own settings takes over as the main
address, and is accepted too. Save it as a scheme, a host and a port alone as
well: while it holds one with a path, Flight Finder cannot sign anyone in at
all.

## AI providers

Flight Finder reads the prices it finds with an AI model. Choose one in its
admin settings:

- **An API key** from Anthropic, OpenAI or Google. Flight Finder stores it in
  its database, encrypted with a secret this application generates once and
  keeps.
- **A local model** served by Ollama, llama.cpp or vLLM, reached at an address
  you give it.

The Claude Code and Codex subscriptions upstream supports are not available
here. Their logins can only be copied in from a computer's home folder, which a
Home Assistant application has no way to reach, and sharing one login between
two places signs one of them out.

## Searching

Flight Finder searches every three hours by default, which its admin settings
can change. It drives a Chromium browser inside the application to do it, so a
search uses more memory than the rest of the time.

## Ports

| Port   | Serves                                                             |
| ------ | ------------------------------------------------------------------ |
| `3003` | The web interface and its API. Ingress does not need it to be open |

PostgreSQL and Valkey listen inside the application alone, and no port is
published for either.

## Storage

| Path               | Access     | Holds                                                                         |
| ------------------ | ---------- | ----------------------------------------------------------------------------- |
| `/data/postgresql` | read/write | The PostgreSQL database: searches, price history, settings and profiles       |
| `/data/secrets`    | read/write | The secrets Flight Finder is started with, and the shared password's checksum |
| `/data/app`        | read/write | Flight Finder's own analytics                                                 |

**Keep `/data/secrets`.** The stored API keys are encrypted with one of those
secrets, and losing it makes them unreadable. It is part of every backup of this
application. The checksum is a salted scrypt hash of the shared password this
application applied last, which is how a restart tells whether the option has
changed. It never holds the password itself.

Valkey keeps nothing on disk. It holds Flight Finder's rate limits and cache,
which expire on their own.

## Backups

Backups are taken cold, so Home Assistant stops Flight Finder for the duration.
Copying a PostgreSQL database while it is being written to can produce a backup
that will not restore.

Stopping, for a backup or for anything else, gives Flight Finder and then
PostgreSQL two minutes between them before Home Assistant forces them to, rather
than its default of 10 seconds, so the database is shut down cleanly.

## Updates

Updates arrive by updating this application. Flight Finder's version is pinned,
so a new one arrives as a release of this application rather than silently.

PostgreSQL stays on 17, and takes the updates within 17 that come with each
release of this application. A database can only be opened by the major version
that created it. If an update ever starts on a database from another major
version, it stops rather than starting PostgreSQL, and its log says so.
Restoring the backup taken before that update brings back the release that
matches the database.

## Support

Open an issue on the
[issue tracker](https://github.com/kanso-labs/home-assistant-applications/issues).

For questions about Flight Finder itself rather than this packaging, see its
[repository](https://github.com/affromero/flight-finder).

## Credits

This packaging is new, and its shape follows the other applications in this
repository: it builds on Flight Finder's own image, as Seerr's does, and runs
PostgreSQL alongside it, as Authentik's does.

Flight Finder is developed by [affromero](https://github.com/affromero) and is
licensed under the MIT License. The icon is Flight Finder's own, and the logo is
built from it.
