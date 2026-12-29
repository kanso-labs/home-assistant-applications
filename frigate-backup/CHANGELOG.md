# Changelog

All notable changes to this application are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.5.2](https://github.com/kanso-labs/home-assistant-applications/compare/frigate-backup-v0.5.1...frigate-backup-v0.5.2) (2026-12-29)


### Dependencies

* update home assistant base images ([#1438](https://github.com/kanso-labs/home-assistant-applications/issues/1438)) ([49f16a2](https://github.com/kanso-labs/home-assistant-applications/commit/49f16a272d74c86544ca522345916aa439017577))

## [0.5.1](https://github.com/kanso-labs/home-assistant-applications/compare/frigate-backup-v0.5.0...frigate-backup-v0.5.1) (2026-12-28)


### Bug Fixes

* **frigate-backup:** keep the footage an accepted video does not hold ([#1422](https://github.com/kanso-labs/home-assistant-applications/issues/1422)) ([a5e94d3](https://github.com/kanso-labs/home-assistant-applications/commit/a5e94d3623474e112b5a8a345260acc5daca57e3))

## [0.5.0](https://github.com/kanso-labs/home-assistant-applications/compare/frigate-backup-v0.4.2...frigate-backup-v0.5.0) (2026-12-28)


### Features

* **frigate-backup:** show missing footage as a card, so the hourly video keeps the clock ([#1420](https://github.com/kanso-labs/home-assistant-applications/issues/1420)) ([c6068cd](https://github.com/kanso-labs/home-assistant-applications/commit/c6068cd349207cfce66855f95a3a57fae4db707d))


### Bug Fixes

* **frigate-backup:** make the video of an hour with empty segments ([#1418](https://github.com/kanso-labs/home-assistant-applications/issues/1418)) ([71a061e](https://github.com/kanso-labs/home-assistant-applications/commit/71a061e01b5d7759c91c960704fee21a6990e715))

## [0.4.2](https://github.com/kanso-labs/home-assistant-applications/compare/frigate-backup-v0.4.1...frigate-backup-v0.4.2) (2026-12-28)


### Bug Fixes

* **frigate-backup:** raise the hourly videos notification once per lost hour ([#1417](https://github.com/kanso-labs/home-assistant-applications/issues/1417)) ([f0c0db9](https://github.com/kanso-labs/home-assistant-applications/commit/f0c0db96cfb60c5e76f0fc15f56fa564b96e03d2))

## [0.4.1](https://github.com/kanso-labs/home-assistant-applications/compare/frigate-backup-v0.4.0...frigate-backup-v0.4.1) (2026-12-10)


### Bug Fixes

* update dependency rclone/rclone to v1.76.1 ([#1305](https://github.com/kanso-labs/home-assistant-applications/issues/1305)) ([81796b5](https://github.com/kanso-labs/home-assistant-applications/commit/81796b5f487e1f5ca46b5a61143798988ff8dbf9))

## [0.4.0](https://github.com/kanso-labs/home-assistant-applications/compare/frigate-backup-v0.3.1...frigate-backup-v0.4.0) (2026-12-07)


### Features

* **frigate-backup:** write the notifications in Home Assistant's language ([#1284](https://github.com/kanso-labs/home-assistant-applications/issues/1284)) ([a456b8b](https://github.com/kanso-labs/home-assistant-applications/commit/a456b8bd0da490f7c056972c233835b13b249059))

## [0.3.1](https://github.com/kanso-labs/home-assistant-applications/compare/frigate-backup-v0.3.0...frigate-backup-v0.3.1) (2026-12-07)


### Bug Fixes

* **frigate-backup:** count hours Frigate no longer tracks apart from failures ([#1283](https://github.com/kanso-labs/home-assistant-applications/issues/1283)) ([25076cf](https://github.com/kanso-labs/home-assistant-applications/commit/25076cf5611841dcf1fd1467bd5543896269b095))
* **frigate-backup:** keep each camera's "since" across restarts ([#1285](https://github.com/kanso-labs/home-assistant-applications/issues/1285)) ([c4e7f21](https://github.com/kanso-labs/home-assistant-applications/commit/c4e7f2154aede78e529e471be50a3f0840142be1))

## [0.3.0](https://github.com/kanso-labs/home-assistant-applications/compare/frigate-backup-v0.2.2...frigate-backup-v0.3.0) (2026-12-06)


### Features

* **frigate-backup:** back up the recordings Frigate held before the first start ([#1277](https://github.com/kanso-labs/home-assistant-applications/issues/1277)) ([2c58857](https://github.com/kanso-labs/home-assistant-applications/commit/2c58857ecf91286ebe3f2063a54e888137996b04))

## [0.2.2](https://github.com/kanso-labs/home-assistant-applications/compare/frigate-backup-v0.2.1...frigate-backup-v0.2.2) (2026-12-06)


### Bug Fixes

* **frigate-backup:** address the lows of the second re-check ([#1275](https://github.com/kanso-labs/home-assistant-applications/issues/1275)) ([d8d7d1b](https://github.com/kanso-labs/home-assistant-applications/commit/d8d7d1bd9e094cdc3fa95eca9895fafffdec8a30))

## [0.2.1](https://github.com/kanso-labs/home-assistant-applications/compare/frigate-backup-v0.2.0...frigate-backup-v0.2.1) (2026-12-06)


### Bug Fixes

* **frigate-backup:** address the follow-ups of the second re-check ([#1273](https://github.com/kanso-labs/home-assistant-applications/issues/1273)) ([2036984](https://github.com/kanso-labs/home-assistant-applications/commit/20369845b25125fd62693a882b5793a5a1678723))

## [0.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/frigate-backup-v0.1.0...frigate-backup-v0.2.0) (2026-12-06)


### Features

* **frigate-backup:** add Frigate Backup as an application ([#1271](https://github.com/kanso-labs/home-assistant-applications/issues/1271)) ([e172ad8](https://github.com/kanso-labs/home-assistant-applications/commit/e172ad829b0a4f858c3a907cf05631d5675a3695))

## [0.1.0]

### Added

- Initial release, running rclone 1.76.0.
