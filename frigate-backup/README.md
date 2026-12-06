# Home Assistant Application: Frigate Backup

Copies Frigate's recordings to Google Drive, or any other rclone remote.

New footage reaches the remote minutes after it is recorded, so it survives the
server being stolen or breaking. Each finished hour becomes one video per
camera, and the oldest are deleted after the days you choose.

![Supports aarch64 Architecture][aarch64-shield]
![Supports amd64 Architecture][amd64-shield]

See the **Documentation** tab for installation and usage.

[aarch64-shield]: https://img.shields.io/badge/aarch64-yes-green.svg
[amd64-shield]: https://img.shields.io/badge/amd64-yes-green.svg
