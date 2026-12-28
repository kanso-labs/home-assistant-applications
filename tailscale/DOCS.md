# Home Assistant Application: Tailscale

[Tailscale](https://tailscale.com/) joins your devices into a private network of
their own, a tailnet, over WireGuard. With this application Home Assistant is
one of them, so your phone reaches it from anywhere with no port open on your
router, and it can lead your other devices to the rest of your home.

It is a port of the
[Tailscale app of the Home Assistant Community Apps](https://github.com/hassio-addons/app-tailscale)
and has all of its options, under the same names. If you use that one, read
[Moving from the community app](#moving-from-the-community-app) before anything
else: the two cannot run at once, and there is a way to change over that does
not lock you out.

**This application is new and has not yet run on a real Home Assistant.** What
it still has to show there is that Home Assistant OS's kernel accepts every
firewall rule under load, that Supervisor loads its AppArmor profile, that
MagicDNS answers Home Assistant's own DNS server, that Serve and Funnel hand out
their certificate, and that it follows the host's network when that changes.
Until it has, keep another way into your Home Assistant.

## Installation

You need a Tailscale account, which is free for personal use and which you can
also create on the way, at [tailscale.com](https://tailscale.com/start).

1. Add this repository to your Home Assistant instance.
2. Install the "Tailscale" application.
3. Start it, then select **Open Web UI** and log in. Tailscale's own page opens
   in a new window. The address to log in at is in the application's log too,
   which helps when the browser blocks the window.
4. On the [Machines page](https://console.tailscale.com/admin/machines) of the
   admin console, open the menu of the new device and select **Disable key
   expiry**. Without that, Home Assistant drops out of your tailnet after the
   time your tailnet sets, 180 days by default, until someone logs in again.
5. Turn on **Watchdog** on the application's **Info** tab, and leave **Start on
   boot** on.

Install Tailscale on your phone and log in to the same account. Home Assistant
then answers there at `http://<address>:8123`, with the address the Machines
page gives this device.

## Configuration

These are the defaults, and with them Home Assistant is a device of your tailnet
and nothing more:

```yaml
accept_dns: true
accept_routes: false
advertise_connector: false
advertise_exit_node: false
advertise_routes: []
advertise_tags: []
log_suppression: true
log_upload: false
login_server: https://controlplane.tailscale.com
services: []
share_homeassistant: disabled
share_on_port: 443
snat_subnet_routes: true
stateful_filtering: false
taildrive:
  app_configs: false
  backup: false
  config: false
  local_apps: false
  media: false
  share: false
  ssl: false
taildrop: false
tweaks:
  always_use_derp: false
  force_noise_443: false
userspace_networking: false
```

A change takes effect once the application is restarted. Tailscale's own page
shows some of these settings and does not let you change them, because whatever
was set there would be replaced by these at the next start.

Turn on **Watchdog** on the application's **Info** tab to have Home Assistant
restart Tailscale when it stops answering, not only when it exits. The check
fails when Tailscale has been cut off from its control server, or has lost its
address on this host, for more than five minutes, or has not reached it within
an hour of starting. Waiting for you to log in counts towards that hour. It
cannot see a fault in Tailscale's relays or in Funnel while the control server
still answers. It is off by default.

### Option: `advertise_routes`

Subnets your other devices reach through this one, such as `192.168.1.0/24` or
`fd12:3456:abcd::/64`. It is how a phone away from home opens the printer's
page, or a camera, without Tailscale on either.

```yaml
advertise_routes:
  - 192.168.1.0/24
```

Each has to be approved before it works: on the
[Machines page](https://console.tailscale.com/admin/machines), open this
device's menu, select **Edit route settings** and tick it. More in
[Subnet routers](https://tailscale.com/docs/features/subnet-routers).

### Option: `advertise_exit_node`

Offers this device as an exit node: a phone that chooses it sends all its
internet traffic through your home. It has to be approved in the same **Edit
route settings**. More in
[Exit nodes](https://tailscale.com/docs/features/exit-nodes).

It cannot be used together with `exit_node`. With both set, the application
clears `exit_node`, says so in the log and starts, rather than leaving you
without the connection you would need to correct it.

### Option: `advertise_tags`

[Tags](https://tailscale.com/docs/features/tags) for this device, each starting
with `tag:`. Your tailnet's policy has to define them first. A tagged device
belongs to its tags rather than to you, and its key does not expire.

### Option: `accept_dns`

Uses the DNS settings on the [DNS page](https://console.tailscale.com/admin/dns)
of the admin console. Off, only the names of the tailnet's own devices resolve,
and none of the DNS servers set there are used. See [DNS](#dns). It is on by
default.

### Option: `accept_routes`

Reaches the subnets that other devices of your tailnet route. A subnet this host
is on itself always stays on the local network, so that a tailnet with the same
addresses elsewhere cannot cut your Home Assistant off. The cost is that this
host cannot share the routing of its own subnet with a second router.

### Option: `exit_node`

Optional. Sends this host's internet traffic through another device of your
tailnet, given by its Tailscale address, or through whichever Tailscale thinks
best with `auto:any`. The local network stays reachable, since nothing in Home
Assistant works without it.

### Option: `share_homeassistant`

Gives Home Assistant an address with a valid certificate, such as
`https://homeassistant.tail1234.ts.net`:

- `serve` offers it to your tailnet, with
  [Tailscale Serve](https://tailscale.com/docs/features/tailscale-serve).
- `funnel` offers it to the whole internet, with
  [Tailscale Funnel](https://tailscale.com/docs/features/tailscale-funnel). Any
  browser reaches your login page without Tailscale, so use strong passwords and
  multi-factor authentication.
- `disabled`, the default, offers nothing.

Before turning either on:

1. In Home Assistant, go to **Settings → System → Network → HTTP server**, leave
   **SSL/TLS** off, turn on **Trust X-Forwarded-For** and add `127.0.0.1` to
   **Trusted proxies**, then restart Home Assistant. It refuses requests that
   come through a proxy otherwise, and the application then stops and says so.
   Home Assistant with SSL of its own works too, only slower.
2. On the [DNS page](https://console.tailscale.com/admin/dns) of the admin
   console, turn on **MagicDNS** and **HTTPS Certificates**.
3. For Funnel, give this device the `funnel` attribute in your
   [policy file](https://tailscale.com/docs/features/tailscale-funnel#funnel-node-attribute).

The address can take ten minutes to work the first time.

### Option: `share_on_port`

The port of that address: `443`, the default, `8443` or `10000`, which are the
ones Tailscale allows.

### Option: `services`

[Tailscale Services](https://tailscale.com/docs/features/tailscale-services)
this device offers, each under a name and an address of its own, for something
that runs here or elsewhere on your network:

```yaml
services:
  - name: svc:music
    target: http://127.0.0.1:13378
    protocol: https
    port: 443
```

| Field      | Holds                                                                                                                         |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `name`     | The service's name, starting with `svc:`                                                                                      |
| `target`   | Where requests go: `http://`, `https://`, `https+insecure://` or, for the two TCP protocols, `tcp://`, then a host and a port |
| `protocol` | How it answers: `http`, `https`, `tcp` or `tls-terminated-tcp`                                                                |
| `port`     | The port it answers on                                                                                                        |
| `path`     | Optional, for `http` and `https` alone. The default is `/`                                                                    |

This device needs a tag, in `advertise_tags`. Define the service on the
[Services page](https://console.tailscale.com/admin/services) of the admin
console, restart the application, and approve this device as its host there.
`https` and `tls-terminated-tcp` need HTTPS certificates turned on, as above.

The list here is the whole truth: a service set up with the `tailscale` command
is withdrawn at the next start.

### Option: `taildrop`

Receives the files your other devices send with
[Taildrop](https://tailscale.com/docs/features/taildrop), in `/share/taildrop`.

### Option: `taildrive`

The Home Assistant folders shared with your tailnet through
[Taildrive](https://tailscale.com/docs/features/taildrive). Your tailnet's
policy has to give this device `drive:share`, and says who may read each folder
and who may write to it. `ssl` holds private keys, `config` holds Home
Assistant's passwords, and `backup` holds both, so think twice about those
three.

### Option: `advertise_connector`

Offers this device as an
[app connector](https://tailscale.com/docs/features/app-connectors), so that the
traffic of the services you choose in the admin console leaves from its address.

### Option: `userspace_networking`

Runs Tailscale without a network interface on this host. Your tailnet still
reaches Home Assistant, its applications and the advertised subnets, but this
host cannot reach your tailnet and has no MagicDNS, and Tailscale touches
neither its firewall nor its routes. Home Assistant sees every connection from
the tailnet as coming from `127.0.0.1`.

It is off by default, and then Home Assistant sees each device's own Tailscale
address, which is not a local one: a user with **Can only log in from the local
network** cannot log in through the tailnet, unless it goes through Serve or a
subnet route.

### Option: `snat_subnet_routes`

Has the devices of the advertised subnets see the tailnet's traffic as coming
from this host, so that they know where to answer. Turn it off only to join
whole networks, as
[Site-to-site networking](https://tailscale.com/docs/features/site-to-site)
describes. Of its steps, forwarding is on in Home Assistant already and the
application keeps TCP segments within the tunnel's MTU.

### Option: `stateful_filtering`

Forwards to the subnets and the internet only packets that belong to a
connection already open. It is off by default, as it is in Tailscale.

### Option: `login_server`

The control server, for one of your own such as
[Headscale](https://github.com/juanfont/headscale). Changing it makes this
device log in again, so do it from your own network.

### Option: `log_suppression`

Leaves out tailscaled's messages after the first 200, since it is quite
talkative. Turn it off while looking into a problem.

### Option: `log_upload`

Sends Tailscale's own logs to `log.tailscale.com`. It is off by default. Some
tailnets require it in their policy, and Tailscale then refuses to connect
without it.

### Option: `tweaks`

- `always_use_derp` sends all traffic through Tailscale's relays. It is slower,
  and only for when connections freeze although the device still answers a ping,
  which an internet provider that loses UDP packets can cause.
- `force_noise_443` reaches the control server over port 443 alone. Try it when
  the device drops out minutes after each start and comes back a quarter of an
  hour later, with `map response long-poll timed out!` in the log.

## Ingress

**Open Web UI** shows Tailscale's own page, where you log in and see how this
device is connected. It is reached only through Home Assistant's own login, and
changes no setting.

## Ports

| Port        | Default | Use                                                      |
| ----------- | ------- | -------------------------------------------------------- |
| `41641/udp` | closed  | WireGuard and peer-to-peer traffic, on a port you choose |

While it is empty, Tailscale picks a free port, and almost always finds a direct
path between two devices by itself. If one of them only ever connects through a
relay, set this port and forward it on your router.

## DNS

Tailscale answers for the names of your tailnet's devices at `100.100.100.100`,
which it calls [MagicDNS](https://tailscale.com/docs/features/magicdns). To use
those names in Home Assistant and its applications, make it a DNS server from
the SSH application:

```shell
ha dns options --servers dns://100.100.100.100
```

It has to be done once. Always use the whole name, such as
`nas.tail1234.ts.net`, since `nas` alone does not resolve. To undo it, run
`ha dns reset` and then `ha dns restart`.

**Never put that address under Settings → System → Network.** Those servers are
where MagicDNS sends the names it does not know, so they would go round in a
loop. If it finds the address there, the application turns on
`userspace_networking`, which leaves MagicDNS out, and says so in the log.

## Moving from the community app

Both applications use the host's network, and each needs an interface named
`tailscale0`, the same firewall chains and the same routing rules. The kernel
gives the interface to one alone, so they cannot run at once, and this one stops
with a message while the community app is running, or while anything else on the
host has that interface.

**The community app has no such check.** Started while this one runs, it fails,
and it takes this one's connection down with it. With **Watchdog** on, Home
Assistant restarts this one after about five minutes, which brings the
connection back. With it off, restart it yourself. So turn off the community
app's **Start on boot** and **Watchdog** before you start this one.

If both have Watchdog on, they do not restart each other for ever. Home
Assistant gives up on an application that fails five times in a row, and one of
the two is left running: this one, or the community app if it starts in the
moment this one is stopped, since this one then refuses to start. It may not be
the one you want, and the connection comes and goes until then.

**Do this from your home network**, or through another way in that is not
Tailscale. The connection through the community app ends when you stop it, and
if anything goes wrong you need to reach Home Assistant without it.

There are two ways over. Update the community app first, and copy its options:
open **Configuration → ⋮ → Edit in YAML** on each, and paste. The names are the
same, with two exceptions, under
[Differences](#a-note-on-the-differences-from-the-community-app).

### With a new login

Simpler, and nothing is copied. Tailscale sees a new device.

1. Install this application, without starting it, and copy the options.
2. Stop the community app, and turn off its **Start on boot** and **Watchdog**.
3. Start this one, open its page and log in.
4. Reach Home Assistant from a phone that is off your Wi-Fi, at the new device's
   `100.x.y.z`, which the
   [Machines page](https://console.tailscale.com/admin/machines) shows.
5. On that page, do again for the new device what belonged to the old one:

   | What                       | What to do                                                                                                                   |
   | -------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
   | Name                       | Remove the old device, then rename the new one, whose name ends in `-1` while the old one is there                           |
   | Address                    | It is a new `100.x.y.z`. Change it wherever you wrote it down, or give the new device the old address after removing the old |
   | Subnet routes, exit node   | Approve them again                                                                                                           |
   | Key expiry                 | Turn it off again                                                                                                            |
   | Exit node on other devices | Choose the new one on each                                                                                                   |
   | Policy file                | Change any rule that names the old address                                                                                   |
   | Tailscale Services         | Approve the new device as a host                                                                                             |
   | Serve, Funnel              | Restart the application after renaming: they keep the name it started with. Set your own `tailscale serve` entries again     |
   | MagicDNS in Home Assistant | Nothing. The setting is Home Assistant's own                                                                                 |

6. Uninstall the community app.

If the phone does not get through in step 4, stop this one and start the
community app: its identity is untouched. Once step 5 has removed the old
device, going back needs a new login there.

### Keeping the same device

The identity is in the application's data, and copied over it is the same
device: the same name and address, with its routes, key expiry and approvals.
Home Assistant has no button for it, so it takes the community application
**Advanced SSH & Web Terminal**, with **Protection mode** off while you do it.

1. Install this application, without starting it, and copy the options.
2. Stop the community app, and turn off its **Start on boot** and **Watchdog**.
   The copy has to be made while it is stopped.
3. In the terminal:

   ```shell
   docker exec hassio_supervisor sh -c '
     cp -a /data/apps/data/a0d7b954_tailscale/. /data/apps/data/2dd33fbd_tailscale/ &&
     ls /data/apps/data/2dd33fbd_tailscale'
   ```

   It has to list `tailscaled.state`. `2dd33fbd` is this repository's prefix, as
   the application's **Hostname** on the **Info** tab shows it.

4. Start this one. It connects without asking for a login.
5. Reach Home Assistant from a phone that is off your Wi-Fi. Then uninstall the
   community app, and turn **Protection mode** back on.

**Never run the community app again after that.** Two devices with one identity
push each other out of the tailnet. To go back, stop this one first.

## Storage

| Path                                                                  | Access     | Holds                                                            |
| --------------------------------------------------------------------- | ---------- | ---------------------------------------------------------------- |
| `/data`                                                               | read/write | This device's identity and Tailscale's state                     |
| `/share`                                                              | read/write | `taildrop`, and the folder Taildrive shares                      |
| `/config`, `/media`, `/backup`, `/ssl`, `/app_configs`, `/local_apps` | read/write | Nothing of its own. Taildrive shares them when an option says so |

The shared folders are writable because your tailnet's policy, not this
application, says who may write to them. With Taildrive and Taildrop off,
nothing here reads or writes any of them.

## Backups

Backups are taken while Tailscale runs, so making one does not cut you off. What
it keeps is a few small files that are always replaced whole, so there is
nothing to catch half written.

A backup holds this device's private key: whoever has it can join your tailnet
as this device. Encrypt your backups. Restored onto a second Home Assistant, it
is the same device twice, so remove the application there and install it anew.

## Updates

Version bumps arrive as pull requests against the repository and reach you as an
application update once released. An update keeps the identity, so there is no
login after it. The connection drops while the application restarts, for less
than a minute, so do not update several things at once from away.

Tailscale's own notes are in [its changelog](https://tailscale.com/changelog).

## Support

Open an issue on the
[issue tracker](https://github.com/kanso-labs/home-assistant-applications/issues).
Turn `log_suppression` off first, and take your addresses and your tailnet's
name out of the log.

For questions about Tailscale itself rather than this packaging, see
[its documentation](https://tailscale.com/docs) and
[its repository](https://github.com/tailscale/tailscale).

## Credits

This is a port of
[hassio-addons/app-tailscale](https://github.com/hassio-addons/app-tailscale),
by [Franck Nijhof](https://github.com/frenck) and
[its contributors](https://github.com/hassio-addons/app-tailscale/graphs/contributors),
copyright (c) 2021-2026 Franck Nijhof and licensed under the MIT License. The
options, the two DNS proxies, the protection of the local subnets, the
forwarding to the host's address and the health check are its design.

Copying the identity over follows the way described by
[lmagyar](https://github.com/lmagyar/homeassistant-addon-tailscale), who
maintains a fork of it.

Tailscale is developed by
[Tailscale Inc.](https://github.com/tailscale/tailscale) and is licensed under
the BSD 3-Clause License. The icon and the logo are drawn from the ones in its
repository. Tailscale is a trademark of Tailscale Inc., which has no part in
this application. WireGuard is a registered trademark of Jason A. Donenfeld.

## A note on the differences from the community app

- **It refuses to start beside another Tailscale**, as above.
- **It asks for less.** It does without `SYS_ADMIN` and without the host's
  D-Bus. The first was for giving tailscaled a `resolv.conf` of its own, and
  here the whole container uses the one tailscaled needs. The second was for
  hearing that the network had changed, and here the host's addresses are read
  every ten seconds instead.
- **Its AppArmor profile is a list of what it may do.** The community app's
  allows every file.
- **Its own firewall rules are nftables ones**, in tables whose names start with
  `tailscale_app`, so they need no iptables extension and are gone when it
  stops. MagicDNS queries from this host itself work on every version of Home
  Assistant OS, where the community app needs 19.0.
- **`local_subnets` is not accepted** in `advertise_routes`. Write the subnets
  out. The community app only takes it to convert configurations from before.
- **Options of old versions are not converted**, such as `proxy`, `funnel` or
  `tags`. Updating the community app before copying its options converts them.
- **Its binaries are checked** against Tailscale's signature when the image is
  built.

## A note on what it is allowed to do

- **The host's network.** The interface, the routes and the firewall have to be
  the host's, or the tailnet would reach this container instead of Home
  Assistant.
- **`NET_ADMIN` and `/dev/net/tun`**, to create the interface, its routes and
  its firewall rules.
- **`NET_RAW`**, for the raw sockets tailscaled looks for direct paths and pings
  with.
- **The Supervisor API**, in its default role, to read this host's networks,
  name and DNS servers, Home Assistant's port, and whether the community app is
  running, and to correct the two option combinations above.

tailscaled drives iptables, and uses its `comment`, `connmark`, `conntrack` and
`mark` matches and its `CONNMARK`, `MARK`, `MASQUERADE` and `TCPMSS` targets.
Home Assistant OS 18.4 and later have all of them. With `userspace_networking`
it uses none.
