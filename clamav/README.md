# Home Assistant Application: ClamAV

Virus scanner that Questarr sends each download to before importing it.

It runs [ClamAV](https://www.clamav.net/)'s clamd on Home Assistant's internal
network, where Questarr reaches it with no port opened, and freshclam beside it
to keep the signatures up to date.

![Supports aarch64 Architecture][aarch64-shield]
![Supports amd64 Architecture][amd64-shield]

See the **Documentation** tab for installation and usage.

[aarch64-shield]: https://img.shields.io/badge/aarch64-yes-green.svg
[amd64-shield]: https://img.shields.io/badge/amd64-yes-green.svg
