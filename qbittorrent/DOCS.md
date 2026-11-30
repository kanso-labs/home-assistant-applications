# Home Assistant Application: qBittorrent

## Installation

1. Add this repository to your Home Assistant instance.
2. Install the "qBittorrent" application.
3. Start it, then select **Open Web UI**, or open port 8080.

## First login

qBittorrent does not ship with a fixed password. On first start it generates a
temporary one and writes it to the application log:

```
The WebUI administrator username is: admin
The WebUI administrator password was not set. A temporary password is provided
for this session: <password>
```

Read it from the log, sign in, and set your own password under Tools then
Options then Web UI. The temporary password changes every restart until you do.

No credentials are stored in this application's configuration, which is
deliberate.

## Configuration

qBittorrent itself is configured from its own web interface, and the settings
live in the application's configuration directory so they survive restarts and
updates.

Two defaults are seeded on first start, because qBittorrent's own would be wrong
here:

| Setting           | Seeded value                   | Why                                                             |
| ----------------- | ------------------------------ | --------------------------------------------------------------- |
| Default save path | `/share/qbittorrent/downloads` | qBittorrent would otherwise download into its own config volume |
| Peer port         | `6881`                         | qBittorrent would otherwise pick a random port nothing forwards |

Both are only written when no configuration exists, so anything you change
afterwards is left alone.

The application's options are all for the optional WireGuard VPN, described
under [WireGuard VPN](#wireguard-vpn). Left as they are, it behaves exactly as
it did before they existed.

```yaml
wireguard_enabled: false
wireguard_config: proton.conf
wireguard_dns: ''
wireguard_port_forwarding: false
wireguard_proxy: false
```

### Option: `wireguard_enabled`

Sends everything the application sends through a WireGuard VPN, and lets nothing
out any other way. Off by default.

### Option: `wireguard_config`

The provider's WireGuard file, by its name in the application's configuration
folder, such as `proton.conf`. Left empty, the only `.conf` file there is used,
and the application refuses to start if there are several.

### Option: `wireguard_dns`

DNS servers to use through the tunnel, separated by commas, for a WireGuard file
that names none in its `DNS` line. The file's own servers win when it has them.

### Option: `wireguard_port_forwarding`

Asks the VPN to forward a port to qBittorrent over NAT-PMP, and makes that port
qBittorrent's listening port, as it changes. Proton VPN offers it. Off by
default.

### Option: `wireguard_proxy`

Runs an HTTP proxy on port 8118 for the other applications on this Home
Assistant, whose traffic leaves through the tunnel too. Off by default.

### Watchdog

Turn on **Watchdog** on the application's Info tab to have Home Assistant
restart qBittorrent when it stops answering, not only when it exits. The image
asks qBittorrent directly for its web interface every 30 seconds, and five
failures in a row count as a hang. It is off by default.

## Ingress

qBittorrent is served through Home Assistant's ingress, so it opens inside Home
Assistant and comes along wherever Home Assistant does, Home Assistant Cloud
included. Turn on **Show in sidebar** on the application's page to keep it a
click away. Ingress is authenticated by Home Assistant, which lets only
administrators in.

The published port keeps working alongside it, for the browser at home and for
everything that calls qBittorrent's API: Radarr, Sonarr and the rest reach
qBittorrent directly, as before, and need no change.

qBittorrent names every address in its pages relatively, so it needs no URL base
under ingress. Ingress still reaches it through nginx, on a port of its own that
only Supervisor may call, which makes three adjustments on the way and changes
none of your settings. qBittorrent turns away a request that names a port other
than its own, and ingress names Home Assistant's, so nginx gives it
qBittorrent's own address. A request from the page you are on in Home Assistant
then names that address as where it came from too, while one from any other site
keeps its own, so qBittorrent still turns it away. And qBittorrent's page
expects to be the whole window, so nginx tells it that it is, inside Home
Assistant's frame too. qBittorrent's own protections, against requests from
other sites and against being framed by them, stay on.

Four things follow from that:

- **qBittorrent sees ingress as coming from the loopback address.** It still
  asks for its own password there. Turning on **Bypass authentication for
  clients on localhost** under Tools → Options → WebUI skips that for ingress
  alone, since Home Assistant has already asked for one, and the published port
  keeps asking.
- **Failed sign-ins through ingress all count against that one address.** Too
  many wrong passwords there bans ingress as a whole for the ban duration set
  under Tools → Options → WebUI, while the published port keeps working.
  Restarting the application lifts the ban.
- **Phone apps cannot use ingress**, because it needs a Home Assistant session
  in a browser. They still work on the published port.
- **Use HTTPS instead of HTTP has to stay off**, under Tools → Options → WebUI.
  Once it has a certificate and key it can load, qBittorrent answers only HTTPS
  on 8080, while nginx and the image's health check both ask it over plain HTTP.
  Ingress then shows a 502 error, and with Watchdog on, Home Assistant restarts
  qBittorrent again and again. A certificate or key it cannot load leaves it on
  plain HTTP, and its log says HTTPS setup failed. For HTTPS from outside your
  network, put Traefik or Nginx Proxy Manager in front of port 8080 instead.

## Ports

| Port       | Purpose                                                                                        |
| ---------- | ---------------------------------------------------------------------------------------------- |
| `6881/tcp` | Peer connections. Forward this on your router to seed well.                                    |
| `6881/udp` | Peer connections and DHT.                                                                      |
| `8080/tcp` | Web interface and API, which Radarr and Sonarr call.                                           |
| `8118/tcp` | The proxy through the tunnel, with `wireguard_proxy` on. Closed, and needs no port: see below. |

With WireGuard on, peers reach qBittorrent through the tunnel alone, so `6881`
does nothing and forwarding it on your router is pointless. The port that
matters then is the one the VPN forwards.

## WireGuard VPN

With `wireguard_enabled` on, everything the application sends to the internet
goes through a WireGuard tunnel to your VPN provider, and nothing goes any other
way once the tunnel is up. Bring your own provider and its WireGuard file;
Proton VPN is the one to pick if you want to seed well, because it forwards a
port over NAT-PMP, and the steps for it are at the end of this section.

**This has been tested in containers, against a WireGuard server of the tests'
own, and not yet on a real Home Assistant with a real provider.** The checks
below are what the tests prove.

### What it guarantees

- **qBittorrent does not start until the tunnel is up.** The application brings
  the tunnel up first and waits for the VPN server to answer. If it does not, or
  the WireGuard file cannot be used, or the kill switch cannot be written, it
  stops with the reason in its log, and qBittorrent never starts. If Home
  Assistant does not answer when the application asks for its options, it reads
  the copy Home Assistant writes before every start instead. If it cannot read
  that either, it does what it did the last time it could: it stops if WireGuard
  was on then, and starts without it, as before WireGuard was an option, if it
  was off. If it has never read them, it stops. It then asks for the public
  address traffic leaves under, and stops if that is your own. That check needs
  an answer from a public address service, with the tunnel and without it, and
  when one does not come, the log says so and qBittorrent starts behind the kill
  switch anyway, without the comparison.
- **Before the tunnel is up, three things leave the usual way:** the question to
  `api.ipify.org`, or `icanhazip.com` if it does not answer, for your own public
  address, which the monitor compares against later; the DNS lookups of those
  names; and the lookup of the VPN server's name, when the WireGuard file's
  `Endpoint` gives a name rather than an address. Proton VPN's files give an
  address. qBittorrent is not running yet.
- **Nothing leaves outside the tunnel, in three layers.** qBittorrent's torrent
  traffic is bound to the tunnel's interface, `wg0`, under Tools → Options →
  Advanced. The container's routing sends everything into the tunnel, with
  nothing behind it but a dead end, except the tunnel's own packets, traffic to
  Home Assistant's network, and what is sent from the container's own address
  there, which the firewall then holds. And a firewall lets nothing out of Home
  Assistant's network except the tunnel itself, traffic to Home Assistant and
  the other applications, and replies to connections that came in, such as your
  browser's. The firewall is the layer that holds on its own: the tests break
  the routing on purpose and check that nothing gets out. The firewall is
  written in native nftables, which Home Assistant OS's kernel has whole, so
  that it does not depend on the few iptables extensions that kernel carries.
  qBittorrent runs without the privilege that changes either, so it cannot
  change them itself. That is not a wall around what it runs, though: it still
  runs as root, as an application that writes to `/share` and `/media` has to,
  so a program set under **Run external program** could rewrite one the
  application runs with that privilege. Set one only if you trust it as you
  would the application.
- **If the tunnel goes down, nothing gets out.** Torrents stall rather than
  carry on in the open. A monitor checks the tunnel every 30 seconds, logs when
  the VPN server has stopped answering and when it is back, and starts the
  tunnel over every two minutes meanwhile. Every five minutes it also asks for
  the public address traffic leaves under, and if that is ever your own, it
  stops the application at once.
- **DNS goes through the tunnel.** Names are looked up from the servers in the
  WireGuard file's `DNS` line, or `wireguard_dns`, through the tunnel. Home
  Assistant's own DNS server, and Docker's, are blocked, so no lookup can leave
  any other way, and a server that would not be reached through the tunnel is
  refused at start.
- **IPv6 cannot leak.** It goes through the tunnel when the WireGuard file gives
  the tunnel an IPv6 address and sends `::/0` through it, and is blocked
  outright otherwise.
- **UPnP and NAT-PMP to your router are turned off** in qBittorrent, since the
  router would forward a port to an address qBittorrent no longer listens on.

The web interface keeps working as before, through ingress, from your browser on
port 8080, and for Radarr, Sonarr and the rest, which reach qBittorrent over
Home Assistant's internal network. So does the API.

`PostUp`, `PreUp`, `PostDown`, `PreDown`, `Table` and `SaveConfig` lines in the
WireGuard file are ignored, with a warning in the log: they run commands and
write routes, and the application makes its own.

### Port forwarding

Without a forwarded port, qBittorrent can only reach peers, never be reached by
them, which is fine for downloading and poor for seeding. With
`wireguard_port_forwarding` on, the application asks the VPN for a port over
NAT-PMP every 30 seconds, as Proton VPN asks, and sets qBittorrent's listening
port to it through qBittorrent's API whenever it changes, including after the
tunnel reconnects.

NAT-PMP is asked of the tunnel's first DNS server, which is the VPN's gateway at
the providers that offer it: `10.2.0.1` at Proton VPN.

To call the API without your password, the application uses qBittorrent's API
key, under Tools → Options → WebUI, and creates one when there is none. If you
regenerate it, the application reads the new one. The key opens the whole API
without a password, so keep it as you would the password. A key the application
created is removed again when WireGuard is turned off, unless it was replaced
meanwhile. Version 1.4.0 did not note which key it created, so one made then is
left in place, and the log says so when WireGuard is turned off: remove it under
Tools → Options → WebUI if you do not use it.

### The proxy

With `wireguard_proxy` on, an HTTP proxy listens on port 8118 on Home
Assistant's internal network, and what it fetches leaves through the tunnel,
under the same kill switch. It is for the other applications: Prowlarr, for one,
can send its indexer requests through it, under Settings → General → Proxy, with
`2dd33fbd-qbittorrent` as the host, `8118` as the port, and type HTTP. It
answers Home Assistant's applications alone, so the port stays closed under
Network. Use the **Hostname** on this application's **Info** tab if yours
differs from `2dd33fbd-qbittorrent`: it does when the repository was added with
a trailing slash or `.git`.

### What changes in qBittorrent's settings

Turning WireGuard on binds qBittorrent to `wg0` and turns UPnP off, and the
forwarded port, when there is one, becomes its listening port, with an API key
to set it by. What those settings were is kept in `/data`, and turning WireGuard
off puts them back: the listening port goes back to what it was only if it is
still the one the VPN forwarded, so a port you chose by hand meanwhile stays.

While WireGuard is on, names of other applications and of Home Assistant itself
do not resolve inside this application, since Home Assistant's DNS server is
blocked. Nothing in qBittorrent needs them.

### Proton VPN, step by step

1. Sign in to your Proton account, open **Downloads**, then **WireGuard
   configuration**.
2. Give the device a name, choose **Router** or **GNU/Linux** as the platform,
   and turn on **NAT-PMP (Port Forwarding)**. Leave **VPN Accelerator** as it
   is.
3. Pick a server marked with the port forwarding icon, a P2P server, and select
   **Create**, then **Download**. Proton shows the private key only now, so keep
   the file: deleting its configuration in your account revokes it.
4. Rename the file to something short, such as `proton.conf`, and copy it into
   this application's configuration folder. That is
   `addon_configs/2dd33fbd_qbittorrent` on Home Assistant's file shares, with
   the Samba or the Studio Code Server application, or
   `/addon_configs/2dd33fbd_qbittorrent` from the SSH application. Its name
   there carries the same prefix as its **Hostname** on the **Info** tab.
5. On this application's **Configuration** tab, turn on **WireGuard**, set
   **WireGuard configuration** to `proton.conf`, and turn on **Port
   forwarding**. Save, then restart the application.
6. Check the log. It should say that the tunnel is up, the address traffic
   leaves under, that DNS goes through the tunnel, and, within a minute, the
   port Proton forwards. qBittorrent's Tools → Options → Connection then shows
   that port.

Proton's file names `10.2.0.1` as its DNS server, which is also where NAT-PMP is
asked, so `wireguard_dns` stays empty.

## Storage

| Path      | Access     | Holds                                                                                            |
| --------- | ---------- | ------------------------------------------------------------------------------------------------ |
| `/config` | read/write | The qBittorrent configuration and state, and your WireGuard file                                 |
| `/data`   | read/write | Whether WireGuard was on, and while it is, the qBittorrent settings it changed, to put them back |
| `/media`  | read/write | Your media library                                                                               |
| `/share`  | read/write | Downloads, under `qbittorrent/downloads`                                                         |

Downloads still land in `/share` by default, and letting Radarr and Sonarr file
them into `/media` remains the tidier arrangement. `/media` is mapped so that
qBittorrent can also be pointed straight at a library path when you want it to
save there, and so that seeding from a file already in the library works without
a second copy.

## Backups

Backups are taken cold, so Home Assistant stops qBittorrent for the duration.
Torrent state is written continuously while it runs, and copying it mid-write
can produce a backup that restores into a broken session.

## Updates

Version bumps arrive as pull requests against the repository and reach you as an
application update once released. qBittorrent ships no updater of its own.

## Support

Open an issue on the
[issue tracker](https://github.com/kanso-labs/home-assistant-applications/issues).

For questions about qBittorrent itself rather than this packaging, see the
[qBittorrent wiki](https://github.com/qbittorrent/qBittorrent/wiki).

## Credits

The icon comes from
[alexbelgium/hassio-addons](https://github.com/alexbelgium/hassio-addons), MIT
licensed, which also served as a reference for what a Home Assistant qBittorrent
needs. Its WireGuard support was the model for this one's: binding qBittorrent
to the tunnel's interface, and checking the public address against the host's.
The implementation here is written afresh, and differs where it matters: it
keeps the WireGuard file's DNS rather than removing it, sends the whole
container through the tunnel behind a firewall rather than routing by source
address, and forwards a port over NAT-PMP. That packaging is still considerably
broader than this one — it carries OpenVPN, CIFS mounts and hardware device
access, none of which ships here.

The logo sets the same icon beside qBittorrent's name.

qBittorrent itself is developed by the
[qBittorrent team](https://github.com/qbittorrent/qBittorrent). Its source is
GPLv2 or later, while the binary distribution is GPLv3 or later, since it
carries GPLv3 assets. What ships here is Alpine's `qbittorrent-nox` package.

## A note on elevated privileges

This application asks Home Assistant for one privilege, `NET_ADMIN`, so that it
can create the WireGuard interface and write the routes and the firewall rules
that keep traffic inside it. It did without any until WireGuard support came,
and Home Assistant shows the privilege, and a lower security rating, whether or
not WireGuard is on.

`NET_ADMIN` here reaches only the application's own network, which Docker keeps
apart from the host's and every other application's: the rules it writes cannot
touch them. Nothing uses it while WireGuard is off. It does not need
`/dev/net/tun` either, which a WireGuard written in software would, since it
uses the host kernel's WireGuard, which Home Assistant OS ships.
