# Changelog

All notable changes to this application are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/questarr-v1.1.4...questarr-v1.2.0) (2027-01-02)


### Features

* update ghcr.io/doezer/questarr docker tag to v1.8.0 ([#1463](https://github.com/kanso-labs/home-assistant-applications/issues/1463)) ([6b269ec](https://github.com/kanso-labs/home-assistant-applications/commit/6b269ec25facc088cb58312cc562eb62970a9c54))

## [1.1.4](https://github.com/kanso-labs/home-assistant-applications/compare/questarr-v1.1.3...questarr-v1.1.4) (2027-01-02)


### Dependencies

* update dependency hassio-addons/bashio to v0.21.0 ([#1461](https://github.com/kanso-labs/home-assistant-applications/issues/1461)) ([fd4fe41](https://github.com/kanso-labs/home-assistant-applications/commit/fd4fe4128af5079997a6c09ce98da9d8cf1bbb26))

## [1.1.3](https://github.com/kanso-labs/home-assistant-applications/compare/questarr-v1.1.2...questarr-v1.1.3) (2026-12-26)


### Bug Fixes

* update ghcr.io/doezer/questarr docker tag to v1.7.3 ([#1407](https://github.com/kanso-labs/home-assistant-applications/issues/1407)) ([1cd72af](https://github.com/kanso-labs/home-assistant-applications/commit/1cd72afd577e1c8922e0cf66bbc5fc5f5cd67735))


### Upstream changes

* **v1.7.3:** [GitHub Container Registry](https://github.com/Doezer/Questarr/pkgs/container/questarr) ([1cd72af](https://github.com/kanso-labs/home-assistant-applications/commit/1cd72afd577e1c8922e0cf66bbc5fc5f5cd67735))
* **v1.7.3:** **Security**: pinned the transitive `es-toolkit` dependency to a patched release for GHSA-mc5p-3gj7-h877 (high severity), so the release audit gate passes and the Docker `latest` image can move to th… ([1cd72af](https://github.com/kanso-labs/home-assistant-applications/commit/1cd72afd577e1c8922e0cf66bbc5fc5f5cd67735))

## [1.1.2](https://github.com/kanso-labs/home-assistant-applications/compare/questarr-v1.1.1...questarr-v1.1.2) (2026-12-18)


### Bug Fixes

* update ghcr.io/doezer/questarr docker tag to v1.7.2 ([#1365](https://github.com/kanso-labs/home-assistant-applications/issues/1365)) ([8209a8d](https://github.com/kanso-labs/home-assistant-applications/commit/8209a8d274a0cb1445c5b152691dc6de0a37dd0f))

## [1.1.1](https://github.com/kanso-labs/home-assistant-applications/compare/questarr-v1.1.0...questarr-v1.1.1) (2026-12-14)


### Bug Fixes

* update ghcr.io/doezer/questarr docker tag to v1.7.1 ([#1328](https://github.com/kanso-labs/home-assistant-applications/issues/1328)) ([df13c31](https://github.com/kanso-labs/home-assistant-applications/commit/df13c31c30298480bf9b4dbce00f24ae7d54cb3c))


### Upstream changes

* **v1.7.1:** [**Non-root containers**: Questarr exited right after startup when the container ran as a user other than `questarr` (for example uid 568 on TrueNAS), because the server log could not be created in `/…](https://github.com/Doezer/Questarr/issues/1541) ([df13c31](https://github.com/kanso-labs/home-assistant-applications/commit/df13c31c30298480bf9b4dbce00f24ae7d54cb3c))
* **v1.7.1:** [GitHub Container Registry](https://github.com/Doezer/Questarr/pkgs/container/questarr) ([df13c31](https://github.com/kanso-labs/home-assistant-applications/commit/df13c31c30298480bf9b4dbce00f24ae7d54cb3c))


### Dependencies

* update dependency unrar to v7.3.3 ([#1329](https://github.com/kanso-labs/home-assistant-applications/issues/1329)) ([93d21e6](https://github.com/kanso-labs/home-assistant-applications/commit/93d21e60fbd5d834b0c65ef2c83d24a970b03b01))

## [1.1.0](https://github.com/kanso-labs/home-assistant-applications/compare/questarr-v1.0.3...questarr-v1.1.0) (2026-12-14)


### Features

* update ghcr.io/doezer/questarr docker tag to v1.7.0 ([#1320](https://github.com/kanso-labs/home-assistant-applications/issues/1320)) ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))


### Upstream changes

* **v1.7.0:** **Automatic upgrades of owned games**: be notified, or let Questarr download a release whose name proves a newer version than yours. ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))
* **v1.7.0:** **Direct downloads**: new Real-Debrid, TorBox and AllDebrid downloaders, with hoster links you paste or pick up from RSS feeds, and FitGirl and DODI repacks as a built-in search source. ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))
* **v1.7.0:** **Discover**: a "Recommended for You" row built from your library. ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))
* **v1.7.0:** **Integrations**: signed outbound webhooks and admin API keys. ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))
* **v1.7.0:** **Library**: import games found in other folders, hourly auto rescan, RomM folder repair, Nintendo Switch and version detection, Steam library import, tags, game modes and personal screenshots. ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))
* **v1.7.0:** **Packaging**: macOS and Linux tarballs with checksums and an `install.sh` service installer, and Docker that runs as a fixed non-root user. ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))
* **v1.7.0:** **Play time and backlog**: session timer, Steam and Playnite play time, burn-down and finish-by goals, weekly and monthly backlog quests, a weighted Backlog Roulette, and achievements from Steam, Ret… ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))
* **v1.7.0:** **Security**: dependency fixes (node-forge, engine.io, fast-xml-parser, minimatch, ws, cross-spawn) and an Apprise SSRF fix, all listed in the changelog. ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))
* **v1.7.0:** **Setup and care**: a setup wizard, a Diagnostics page, secret-free support reports, and Backup and restore. ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))
* **v1.7.0:** After an archive import, ClamAV also scans the extracted folder. A detection quarantines it and raises a Security Alert. ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))
* **v1.7.0:** Settings moved to one page per section under `/settings`; **Integrations** is now **Connections**. ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))
* **v1.7.0:** Take a backup first: **Activity → Backups** saves the database and `config.yaml`. ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))
* **v1.7.0:** The **Naming Pattern** now includes the platform folder. Existing installs keep their paths: saved patterns get `{Platform}/` added in front. ([669f091](https://github.com/kanso-labs/home-assistant-applications/commit/669f09126c2784fb1444ee194b91abede028329b))

## [1.0.3](https://github.com/kanso-labs/home-assistant-applications/compare/questarr-v1.0.2...questarr-v1.0.3) (2026-12-11)


### Dependencies

* update nginx apk package to v1.30.9-r0 ([#1310](https://github.com/kanso-labs/home-assistant-applications/issues/1310)) ([190d046](https://github.com/kanso-labs/home-assistant-applications/commit/190d046c3f28b39e02834bb4ae8e70613a382c75))

## [1.0.2](https://github.com/kanso-labs/home-assistant-applications/compare/questarr-v1.0.1...questarr-v1.0.2) (2026-12-06)


### Dependencies

* update nginx apk package ([#1267](https://github.com/kanso-labs/home-assistant-applications/issues/1267)) ([9613b4c](https://github.com/kanso-labs/home-assistant-applications/commit/9613b4cebdc98b024c982de106e18d219593ff02))

## [1.0.1](https://github.com/kanso-labs/home-assistant-applications/compare/questarr-v1.0.0...questarr-v1.0.1) (2026-12-02)


### Dependencies

* update nginx apk package ([#1233](https://github.com/kanso-labs/home-assistant-applications/issues/1233)) ([a1876e3](https://github.com/kanso-labs/home-assistant-applications/commit/a1876e361e42d617d4ccb6f0b4ca972ccef401bd))

## [1.0.0](https://github.com/kanso-labs/home-assistant-applications/compare/questarr-v0.2.0...questarr-v1.0.0) (2026-11-26)


### Features

* **questarr:** release 1.0.0 ([c51f557](https://github.com/kanso-labs/home-assistant-applications/commit/c51f557aee5b12a3afc1e0160400a3a14e1f648b))

## [0.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/questarr-v0.1.0...questarr-v0.2.0) (2026-11-26)


### Features

* **questarr:** add Questarr as an application ([#1172](https://github.com/kanso-labs/home-assistant-applications/issues/1172)) ([d8f9130](https://github.com/kanso-labs/home-assistant-applications/commit/d8f9130895a9303fe0312eec112df03cbc49e3ce))
* **questarr:** serve through ingress and build UnRAR from source ([#1174](https://github.com/kanso-labs/home-assistant-applications/issues/1174)) ([2f89339](https://github.com/kanso-labs/home-assistant-applications/commit/2f893399aaa3df55a27fa9a0ab6cf77e28bf13bc))

## [0.1.0]

### Added

- Initial release, running Questarr 1.6.0.
