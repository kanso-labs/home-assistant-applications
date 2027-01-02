# Changelog

All notable changes to this application are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.4.6](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.4.5...cleanuparr-v1.4.6) (2027-01-02)


### Dependencies

* update dependency hassio-addons/bashio to v0.21.0 ([#1461](https://github.com/kanso-labs/home-assistant-applications/issues/1461)) ([fd4fe41](https://github.com/kanso-labs/home-assistant-applications/commit/fd4fe4128af5079997a6c09ce98da9d8cf1bbb26))

## [1.4.5](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.4.4...cleanuparr-v1.4.5) (2026-12-23)


### Bug Fixes

* update ghcr.io/cleanuparr/cleanuparr docker tag to v2.11.5 ([#1389](https://github.com/kanso-labs/home-assistant-applications/issues/1389)) ([24d82d1](https://github.com/kanso-labs/home-assistant-applications/commit/24d82d136bc84cc14038d9c01877144f516b9298))


### Upstream changes

* **v2.11.5:** [Fix high CPU usage due to a large job run history by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/947) ([24d82d1](https://github.com/kanso-labs/home-assistant-applications/commit/24d82d136bc84cc14038d9c01877144f516b9298))

## [1.4.4](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.4.3...cleanuparr-v1.4.4) (2026-12-22)


### Bug Fixes

* update ghcr.io/cleanuparr/cleanuparr docker tag to v2.11.4 ([#1384](https://github.com/kanso-labs/home-assistant-applications/issues/1384)) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))


### Upstream changes

* **v2.11.4:** [Add aMule support by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/913) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Add API key environment variable by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/945) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Add email notifications by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/909) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Add Flood tags support for rTorrent by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/912) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Add generic webhook notifications by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/874) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Add option for qBittorrent dead torrent strikes to ignore seeders by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/911) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Add option to recheck hardlinks before applying a seeding rule by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/942) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Add option to send notifications without images by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/910) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Add orphaned files move and purge events by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/937) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Add sample file skipping to force import by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/919) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Add system health notifications by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/941) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Fix dead torrent tag setting on clients without tags by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/932) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Fix ignored downloads handled differently across download clients by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/931) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Fix orphaned files being deleted when dry run is on by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/936) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Fix X-Forwarded-For multi header bypass by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/939) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Improve some UI elements by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/933) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Move category changes out of download clients by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/924) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Move hardlink scanning out of download clients by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/925) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Move malware file scanning out of download clients by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/928) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Move orphaned files path claims out of download clients by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/929) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Move queue rule checks out of download clients by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/927) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Move seeding rule cleanup out of download clients by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/926) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Remove feature logic from the download client base classes by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/930) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))
* **v2.11.4:** [Split download clients tests into multiple files by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/935) ([05714e7](https://github.com/kanso-labs/home-assistant-applications/commit/05714e7f8854dfbcaa7f34d71bbeab9783925852))

## [1.4.3](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.4.2...cleanuparr-v1.4.3) (2026-11-29)


### Bug Fixes

* update ghcr.io/cleanuparr/cleanuparr docker tag to v2.11.3 ([#1196](https://github.com/kanso-labs/home-assistant-applications/issues/1196)) ([b517cae](https://github.com/kanso-labs/home-assistant-applications/commit/b517cae996ee9c01fb8c1c50e821329b46337b08))


### Upstream changes

* **v2.11.3:** [Fix qBittorrent contract tests downloads permission error by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/918) ([b517cae](https://github.com/kanso-labs/home-assistant-applications/commit/b517cae996ee9c01fb8c1c50e821329b46337b08))
* **v2.11.3:** [Fix Transmission float limits by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/917) ([b517cae](https://github.com/kanso-labs/home-assistant-applications/commit/b517cae996ee9c01fb8c1c50e821329b46337b08))

## [1.4.2](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.4.1...cleanuparr-v1.4.2) (2026-11-25)


### Bug Fixes

* update ghcr.io/cleanuparr/cleanuparr docker tag to v2.11.2 ([#1140](https://github.com/kanso-labs/home-assistant-applications/issues/1140)) ([c16875b](https://github.com/kanso-labs/home-assistant-applications/commit/c16875b46898e096399abb8a049a8ba8950e6ccd))


### Upstream changes

* **v2.11.2:** [Add central package management for the backend by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/901) ([c16875b](https://github.com/kanso-labs/home-assistant-applications/commit/c16875b46898e096399abb8a049a8ba8950e6ccd))
* **v2.11.2:** [Add digest auth support for download clients by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/835) ([c16875b](https://github.com/kanso-labs/home-assistant-applications/commit/c16875b46898e096399abb8a049a8ba8950e6ccd))
* **v2.11.2:** [Fix dry run replacement searches firing in live runs by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/907) ([c16875b](https://github.com/kanso-labs/home-assistant-applications/commit/c16875b46898e096399abb8a049a8ba8950e6ccd))
* **v2.11.2:** [Fix failing e2e tests by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/902) ([c16875b](https://github.com/kanso-labs/home-assistant-applications/commit/c16875b46898e096399abb8a049a8ba8950e6ccd))
* **v2.11.2:** [Remove custom NuGet feed from the build process by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/900) ([c16875b](https://github.com/kanso-labs/home-assistant-applications/commit/c16875b46898e096399abb8a049a8ba8950e6ccd))
* **v2.11.2:** [Replace qBittorrent NuGet package with in-repo client project by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/898) ([c16875b](https://github.com/kanso-labs/home-assistant-applications/commit/c16875b46898e096399abb8a049a8ba8950e6ccd))
* **v2.11.2:** [Replace Transmission NuGet package with in-repo client project by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/899) ([c16875b](https://github.com/kanso-labs/home-assistant-applications/commit/c16875b46898e096399abb8a049a8ba8950e6ccd))


### Dependencies

* update dependency hassio-addons/bashio to v0.20.0 ([#1135](https://github.com/kanso-labs/home-assistant-applications/issues/1135)) ([d6f4a0e](https://github.com/kanso-labs/home-assistant-applications/commit/d6f4a0e4d2816c9a035b94875b77c6063651821c))

## [1.4.1](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.4.0...cleanuparr-v1.4.1) (2026-11-15)


### Bug Fixes

* update ghcr.io/cleanuparr/cleanuparr docker tag to v2.11.1 ([#1054](https://github.com/kanso-labs/home-assistant-applications/issues/1054)) ([1f0e4f5](https://github.com/kanso-labs/home-assistant-applications/commit/1f0e4f5da275c6af12f397433bc3caac2a72e380))


### Upstream changes

* **v2.11.1:** [Add option to exclude upgrades from queue rules by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/845) ([1f0e4f5](https://github.com/kanso-labs/home-assistant-applications/commit/1f0e4f5da275c6af12f397433bc3caac2a72e380))
* **v2.11.1:** [Fix temporary login token auth being fully authenticated by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/896) ([1f0e4f5](https://github.com/kanso-labs/home-assistant-applications/commit/1f0e4f5da275c6af12f397433bc3caac2a72e380))
* **v2.11.1:** [Fix TLS certificate validation being skipped for all HTTPS connections by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/897) ([1f0e4f5](https://github.com/kanso-labs/home-assistant-applications/commit/1f0e4f5da275c6af12f397433bc3caac2a72e380))
* **v2.11.1:** [Update Apprise version by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/891) ([1f0e4f5](https://github.com/kanso-labs/home-assistant-applications/commit/1f0e4f5da275c6af12f397433bc3caac2a72e380))

## [1.4.0](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.3.5...cleanuparr-v1.4.0) (2026-11-08)


### Features

* update ghcr.io/cleanuparr/cleanuparr docker tag to v2.11.0 ([#990](https://github.com/kanso-labs/home-assistant-applications/issues/990)) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))


### Upstream changes

* **v2.11.0:** [Add Chaptarr support by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/879) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add custom format gap selection strategy to Seeker by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/864) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add episode search mode for proactive searches by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/862) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add errored torrents to download strike docs by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/849) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add include tags for Seeker by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/850) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add Lidarr support for Seeker proactive search by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/870) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add local blocklist reloading when changes are detected by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/872) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add option to exclude recent grabs from proactive searches by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/851) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add Radarr availability option to Seeker by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/868) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add Seeker cycle reset button by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/859) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add Seeker eligibility preview by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/861) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add Seeker quiet hours by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/866) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add Seeker search cycle completion notification by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/860) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add Sportarr support for Seeker proactive search by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/881) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add stopped rTorrent torrents for Download Cleaner by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/885) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add stopped uTorrent torrents for Download Cleaner by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/886) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add the /wanted endpoints when checking for searchable items by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/852) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add Whisparr v2 support for Seeker proactive search by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/871) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Add Whisparr v3 support for Seeker proactive search by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/869) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Change the way specials and anime trigger searches by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/856) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Fix e2e containers running as a different UID by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/858) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Fix paused rTorrent downloads being struck as stalled by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/883) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Fix paused uTorrent downloads being read as downloading by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/884) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Fix Seeker active download limit ignoring torrents without metadata by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/876) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Fix tab bar showing vertical scrollbar by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/878) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Fix uTorrent stall check missing downloads with unknown ETA by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/888) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Improve e2e tests processig time by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/857) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Improve Seeker cycle tracking by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/853) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Order Seeker searches by the arr's last search time by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/863) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Run PR CI only on the top PR of a stack by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/875) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Skip upgrade searches when the profile disallows upgrades by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/848) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Snooze Seeker items after unsuccessful searches by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/865) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Update docs packages by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/890) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))
* **v2.11.0:** [Update frontend packages by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/889) ([195611e](https://github.com/kanso-labs/home-assistant-applications/commit/195611e40a1ab42f0677230f002262ae15e8fd04))

## [1.3.5](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.3.4...cleanuparr-v1.3.5) (2026-10-20)


### Bug Fixes

* update ghcr.io/cleanuparr/cleanuparr docker tag to v2.10.12 ([#812](https://github.com/kanso-labs/home-assistant-applications/issues/812)) ([2a16945](https://github.com/kanso-labs/home-assistant-applications/commit/2a169453ea175f70fe61a9c8100ca44c46c7de9c))


### Upstream changes

* **v2.10.12:** [Fix Deluge crashing when all files are blocked by Flaminel](https://github.com/Cleanuparr/Cleanuparr/pull/855) ([2a16945](https://github.com/kanso-labs/home-assistant-applications/commit/2a169453ea175f70fe61a9c8100ca44c46c7de9c))

## [1.3.4](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.3.3...cleanuparr-v1.3.4) (2026-10-18)


### Bug Fixes

* **cleanuparr:** leave the logs out of backups ([#749](https://github.com/kanso-labs/home-assistant-applications/issues/749)) ([5148dad](https://github.com/kanso-labs/home-assistant-applications/commit/5148dad8b26f4926dcc18dac8169fe451d76102a))

## [1.3.3](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.3.2...cleanuparr-v1.3.3) (2026-10-17)


### Bug Fixes

* **cleanuparr:** see downloads in /share and add a health check ([#712](https://github.com/kanso-labs/home-assistant-applications/issues/712)) ([61f2281](https://github.com/kanso-labs/home-assistant-applications/commit/61f22810020628eb2dfe6a99c84758da8f358100))

## [1.3.2](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.3.1...cleanuparr-v1.3.2) (2026-10-17)


### Bug Fixes

* **cleanuparr:** answer the ingress port for supervisor alone ([#694](https://github.com/kanso-labs/home-assistant-applications/issues/694)) ([36b81c3](https://github.com/kanso-labs/home-assistant-applications/commit/36b81c3424cc6d039dbe108823ace177f0482ed0))

## [1.3.1](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.3.0...cleanuparr-v1.3.1) (2026-10-16)


### Bug Fixes

* update ghcr.io/cleanuparr/cleanuparr docker tag to v2.10.11 ([#677](https://github.com/kanso-labs/home-assistant-applications/issues/677)) ([6f4c115](https://github.com/kanso-labs/home-assistant-applications/commit/6f4c1155aa0e1f2db20fc3883637cf30140037a2))

## [1.3.0](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.2.6...cleanuparr-v1.3.0) (2026-10-16)


### Features

* **cleanuparr:** open Cleanuparr through ingress ([#673](https://github.com/kanso-labs/home-assistant-applications/issues/673)) ([ec43dc0](https://github.com/kanso-labs/home-assistant-applications/commit/ec43dc0a068dbe6db5ddd3283f4a51c8c83d679b))

## [1.2.6](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.2.5...cleanuparr-v1.2.6) (2026-10-14)


### Bug Fixes

* update ghcr.io/cleanuparr/cleanuparr docker tag to v2.10.10 ([#634](https://github.com/kanso-labs/home-assistant-applications/issues/634)) ([f6a6c39](https://github.com/kanso-labs/home-assistant-applications/commit/f6a6c393b6e6a9f005eb0d1aeac3a89521d9ed2d))

## [1.2.5](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.2.4...cleanuparr-v1.2.5) (2026-10-08)


### Bug Fixes

* update ghcr.io/cleanuparr/cleanuparr docker tag to v2.10.9 ([#561](https://github.com/kanso-labs/home-assistant-applications/issues/561)) ([e1ed294](https://github.com/kanso-labs/home-assistant-applications/commit/e1ed29494ed93fe605f7d788349af25ed888e795))

## [1.2.4](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.2.3...cleanuparr-v1.2.4) (2026-09-24)


### Bug Fixes

* update ghcr.io/cleanuparr/cleanuparr docker tag to v2.10.8 ([#432](https://github.com/kanso-labs/home-assistant-applications/issues/432)) ([55443e9](https://github.com/kanso-labs/home-assistant-applications/commit/55443e92e3b4967043bef6f21d7d29859ab9c6f0))

## [1.2.3](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.2.2...cleanuparr-v1.2.3) (2026-09-23)


### Bug Fixes

* update ghcr.io/cleanuparr/cleanuparr docker tag to v2.10.7 ([#399](https://github.com/kanso-labs/home-assistant-applications/issues/399)) ([6debb56](https://github.com/kanso-labs/home-assistant-applications/commit/6debb566e7cf196756483ff33c59e88453f4090b))

## [1.2.2](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.2.1...cleanuparr-v1.2.2) (2026-09-15)


### Bug Fixes

* update ghcr.io/cleanuparr/cleanuparr docker tag to v2.10.6 ([#333](https://github.com/kanso-labs/home-assistant-applications/issues/333)) ([cb3db84](https://github.com/kanso-labs/home-assistant-applications/commit/cb3db84d6588388c914c54aef0088b663cd94eda))

## [1.2.1](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.2.0...cleanuparr-v1.2.1) (2026-08-28)


### Bug Fixes

* **cleanuparr:** use the app_config map type Supervisor expects ([#229](https://github.com/kanso-labs/home-assistant-applications/issues/229)) ([68e28b6](https://github.com/kanso-labs/home-assistant-applications/commit/68e28b69269e60ad18b88185b6f0b2479ed873fa))

## [1.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.1.0...cleanuparr-v1.2.0) (2026-08-18)


### Features

* **cleanuparr:** map the media library ([#152](https://github.com/kanso-labs/home-assistant-applications/issues/152)) ([258cf5a](https://github.com/kanso-labs/home-assistant-applications/commit/258cf5a7ae3130e425dea45df4c3f65f4bdf647f))

## [1.1.0](https://github.com/kanso-labs/home-assistant-applications/compare/cleanuparr-v1.0.0...cleanuparr-v1.1.0) (2026-08-18)


### Features

* **cleanuparr:** add Cleanuparr as an application ([#149](https://github.com/kanso-labs/home-assistant-applications/issues/149)) ([ad8a575](https://github.com/kanso-labs/home-assistant-applications/commit/ad8a575dd1964c0352aa6930939014195fdd7e5c))

## [1.0.0]

### Added

- Initial release, running Cleanuparr 2.10.5.
