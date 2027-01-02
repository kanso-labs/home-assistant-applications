# Changelog

All notable changes to this application are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.3](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v2.0.2...immich-v2.0.3) (2027-01-02)


### Dependencies

* update dependency hassio-addons/bashio to v0.21.0 ([#1461](https://github.com/kanso-labs/home-assistant-applications/issues/1461)) ([fd4fe41](https://github.com/kanso-labs/home-assistant-applications/commit/fd4fe4128af5079997a6c09ce98da9d8cf1bbb26))

## [2.0.2](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v2.0.1...immich-v2.0.2) (2026-12-22)


### ⚠ BREAKING CHANGES

* **v4.0.1:** raise vchord minimum by mertalev](https://github.com/immich-app/immich/pull/34271)

### Bug Fixes

* update immich to v4.0.1 ([#1385](https://github.com/kanso-labs/home-assistant-applications/issues/1385)) ([3331dad](https://github.com/kanso-labs/home-assistant-applications/commit/3331dad33b679635dff05062daa2acea5c340a23))


### Upstream changes

* **v4.0.1:** [chore(server)!: raise vchord minimum by mertalev](https://github.com/immich-app/immich/pull/34271) ([3331dad](https://github.com/kanso-labs/home-assistant-applications/commit/3331dad33b679635dff05062daa2acea5c340a23))
* **v4.0.1:** [feat(backups): futo backups 1.47.0 by nutgood](https://github.com/immich-app/immich/pull/34348) ([3331dad](https://github.com/kanso-labs/home-assistant-applications/commit/3331dad33b679635dff05062daa2acea5c340a23))
* **v4.0.1:** [fix(ml): apply icc profiles by mertalev](https://github.com/immich-app/immich/pull/34281) ([3331dad](https://github.com/kanso-labs/home-assistant-applications/commit/3331dad33b679635dff05062daa2acea5c340a23))
* **v4.0.1:** [fix(mobile): hide version warning when version read fails by santoshakil](https://github.com/immich-app/immich/pull/34292) ([3331dad](https://github.com/kanso-labs/home-assistant-applications/commit/3331dad33b679635dff05062daa2acea5c340a23))
* **v4.0.1:** [fix(mobile): send the backup delay to the android worker by santoshakil](https://github.com/immich-app/immich/pull/34014) ([3331dad](https://github.com/kanso-labs/home-assistant-applications/commit/3331dad33b679635dff05062daa2acea5c340a23))
* **v4.0.1:** [fix(native): avoid gamma underflow by mertalev](https://github.com/immich-app/immich/pull/34317) ([3331dad](https://github.com/kanso-labs/home-assistant-applications/commit/3331dad33b679635dff05062daa2acea5c340a23))
* **v4.0.1:** [fix(server): allow saving jpeg images larger than 8192x8192 by mertalev](https://github.com/immich-app/immich/pull/34246) ([3331dad](https://github.com/kanso-labs/home-assistant-applications/commit/3331dad33b679635dff05062daa2acea5c340a23))
* **v4.0.1:** [fix(server): handle colour interpretation in native core by mertalev](https://github.com/immich-app/immich/pull/34279) ([3331dad](https://github.com/kanso-labs/home-assistant-applications/commit/3331dad33b679635dff05062daa2acea5c340a23))
* **v4.0.1:** [fix(server): normalize embeddings when converting to halfvec by mertalev](https://github.com/immich-app/immich/pull/34249) ([3331dad](https://github.com/kanso-labs/home-assistant-applications/commit/3331dad33b679635dff05062daa2acea5c340a23))
* **v4.0.1:** [fix(server): online returning library files by jrasm91](https://github.com/immich-app/immich/pull/34243) ([3331dad](https://github.com/kanso-labs/home-assistant-applications/commit/3331dad33b679635dff05062daa2acea5c340a23))
* **v4.0.1:** [fix(server): plugin version upgrade by jrasm91](https://github.com/immich-app/immich/pull/34218) ([3331dad](https://github.com/kanso-labs/home-assistant-applications/commit/3331dad33b679635dff05062daa2acea5c340a23))
* **v4.0.1:** [fix(web): show contributor counts in shared album options by tech00exploere](https://github.com/immich-app/immich/pull/34260) ([3331dad](https://github.com/kanso-labs/home-assistant-applications/commit/3331dad33b679635dff05062daa2acea5c340a23))

## [2.0.1](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v2.0.0...immich-v2.0.1) (2026-12-20)


### Dependencies

* **immich:** update pgvector to 1.0.0 ([#1372](https://github.com/kanso-labs/home-assistant-applications/issues/1372)) ([2741ee8](https://github.com/kanso-labs/home-assistant-applications/commit/2741ee8ebcd378baa792123fd4c17a1dda20e3c0))

## [2.0.0](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.1.9...immich-v2.0.0) (2026-12-18)


### ⚠ BREAKING CHANGES

* update immich to v4 ([#1367](https://github.com/kanso-labs/home-assistant-applications/issues/1367))
* **v4.0.0:** remove deprecated items by danieldietzler](https://github.com/immich-app/immich/pull/33591)
* **v4.0.0:** only accept form bodies on endpoints that need them by bo0tzz](https://github.com/immich-app/immich/pull/33705)
* **v4.0.0:** layered config sources by jrasm91](https://github.com/immich-app/immich/pull/33633)
* **v4.0.0:** enable helmet by default by bo0tzz](https://github.com/immich-app/immich/pull/33837)
* **v4.0.0:** make v2 models default by mertalev](https://github.com/immich-app/immich/pull/33838)
* **v4.0.0:** reject empty passwords by timonrieger](https://github.com/immich-app/immich/pull/33870)
* **v4.0.0:** remove albums and facets from search response by timonrieger](https://github.com/immich-app/immich/pull/33936)

### Features

* update immich to v4 ([#1367](https://github.com/kanso-labs/home-assistant-applications/issues/1367)) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))


### Upstream changes

* **v4.0.0:** … 66 further changes are in the upstream release notes: https://github.com/immich-app/immich/releases/tag/v4.0.0 ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** ./cache:/cache ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [chore: mount cache dir by danieldietzler](https://github.com/immich-app/immich/pull/34194) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [chore!: make PATCH the default in the sdk for updateAdminConfig by danieldietzler](https://github.com/immich-app/immich/pull/33780) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [chore!: remove "me" album user shortcut by timonrieger](https://github.com/immich-app/immich/pull/33874) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [chore!: remove backups feature flag by jrasm91](https://github.com/immich-app/immich/pull/33927) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [chore!: remove deprecated deviceId and deviceAssetId by timonrieger](https://github.com/immich-app/immich/pull/33871) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [chore(ml)!: make v2 models default by mertalev](https://github.com/immich-app/immich/pull/33838) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [chore(mobile): remove swipe to delete album by alextran1502](https://github.com/immich-app/immich/pull/33581) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [chore(server)!: remove deprecated items by danieldietzler](https://github.com/immich-app/immich/pull/33591) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat: add 360p thumbnail resolution by mertalev](https://github.com/immich-app/immich/pull/33376) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat: Apprise notifications by caronc](https://github.com/immich-app/immich/pull/32605) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat: Convert buttons calling goto to links by TyHil](https://github.com/immich-app/immich/pull/33803) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat: filter by GPS coordinates in geolocation utility by yoshovski](https://github.com/immich-app/immich/pull/22227) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat: hdr previews for camera raws by mertalev](https://github.com/immich-app/immich/pull/33810) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat: per-setting config locks by jrasm91](https://github.com/immich-app/immich/pull/33640) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat: support pinning albums to top of list by aweeri](https://github.com/immich-app/immich/pull/30893) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat: unhide FUTO Backups by nutgood](https://github.com/immich-app/immich/pull/33864) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat: workflow tag filter children matching by danieldietzler](https://github.com/immich-app/immich/pull/33213) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat!: nullable empty string fields by jrasm91](https://github.com/immich-app/immich/pull/33520) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(backups): futo backups 1.36.0 by nutgood](https://github.com/immich-app/immich/pull/34134) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(backups): futo backups 1.39.1 by nutgood](https://github.com/immich-app/immich/pull/34175) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(mobile): avif decoder by santoshakil](https://github.com/immich-app/immich/pull/32809) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(mobile): delete passkeys by santoshakil](https://github.com/immich-app/immich/pull/32785) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(mobile): list passkeys by santoshakil](https://github.com/immich-app/immich/pull/32783) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(mobile): login with passkey by santoshakil](https://github.com/immich-app/immich/pull/32782) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(mobile): passkeys page with new passkey by santoshakil](https://github.com/immich-app/immich/pull/32781) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(mobile): passkeys through the server's web page by santoshakil](https://github.com/immich-app/immich/pull/33453) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(mobile): rename passkeys by santoshakil](https://github.com/immich-app/immich/pull/32784) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server): change default to `ViT-B-16-SigLIP2__webli` for new instances by mertalev](https://github.com/immich-app/immich/pull/33842) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server): config environment variables by jrasm91](https://github.com/immich-app/immich/pull/33636) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server): count finished jobs per queue in telemetry by kevinpark1217](https://github.com/immich-app/immich/pull/33025) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server): keyset cursor pagination by timonrieger](https://github.com/immich-app/immich/pull/32458) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server): memory-efficient vector indexing by mertalev](https://github.com/immich-app/immich/pull/33836) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server): per-property config locks by jrasm91](https://github.com/immich-app/immich/pull/33634) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server): resumable uploads by mertalev](https://github.com/immich-app/immich/pull/22385) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server): return a documented view of validation errors by timonrieger](https://github.com/immich-app/immich/pull/34036) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server): run futo backups across multiple api workers by nutgood](https://github.com/immich-app/immich/pull/33820) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server): setup complete flag by danieldietzler](https://github.com/immich-app/immich/pull/33923) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server): thumbnail effort by mertalev](https://github.com/immich-app/immich/pull/33335) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server): ultra hdr images by mertalev](https://github.com/immich-app/immich/pull/33757) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server): use libvips directly for HDR previews by mertalev](https://github.com/immich-app/immich/pull/33735) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server)!: enable helmet by default by bo0tzz](https://github.com/immich-app/immich/pull/33837) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server)!: layered config sources by jrasm91](https://github.com/immich-app/immich/pull/33633) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(server)!: remove albums and facets from search response by timonrieger](https://github.com/immich-app/immich/pull/33936) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(ui): show personal storage usage for unlimited quotas by 0xshuzo](https://github.com/immich-app/immich/pull/31888) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(web): add none rating search by dschodits](https://github.com/immich-app/immich/pull/33594) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [feat(web): tag bulk update by jorbrock](https://github.com/immich-app/immich/pull/28570) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix: render storage template previews on the server by bo0tzz and danishjoseph](https://github.com/immich-app/immich/pull/33282) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix: trim activity comments by timonrieger](https://github.com/immich-app/immich/pull/33973) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix!: strict birthdate validation by danieldietzler](https://github.com/immich-app/immich/pull/33250) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): add background uploads to synced albums by santoshakil](https://github.com/immich-app/immich/pull/33162) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): align memory ordering with server by CodeByArnob](https://github.com/immich-app/immich/pull/33060) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): clear the app's cookies on logout by santoshakil](https://github.com/immich-app/immich/pull/32965) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): delete leftover share files when the app starts by santoshakil](https://github.com/immich-app/immich/pull/32989) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): don't cache error and redirect answers on android by santoshakil](https://github.com/immich-app/immich/pull/33107) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): don't crash on relative redirects on android by santoshakil](https://github.com/immich-app/immich/pull/33196) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): handle links to locked and trashed photos by santoshakil](https://github.com/immich-app/immich/pull/33034) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): handle server url redirects on login by santoshakil](https://github.com/immich-app/immich/pull/33477) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): ignore taps on a button while its action runs by santoshakil](https://github.com/immich-app/immich/pull/33029) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): keep assets selected after upload by santoshakil](https://github.com/immich-app/immich/pull/33242) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): keep the newest logs when trimming the app log by santoshakil](https://github.com/immich-app/immich/pull/33489) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): keep the store cache in sync with the db by santoshakil](https://github.com/immich-app/immich/pull/32966) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): preload only the preview of big neighbor photos by santoshakil](https://github.com/immich-app/immich/pull/33481) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): prevent spam taps in memories viewer by moepanda](https://github.com/immich-app/immich/pull/32869) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): scroll timeline to the closed photo by santoshakil](https://github.com/immich-app/immich/pull/33158) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): show memories right after the first login by santoshakil](https://github.com/immich-app/immich/pull/33030) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): show view in timeline for photos opened from a deep link by santoshakil](https://github.com/immich-app/immich/pull/33001) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): skip files the server doesn't accept in backup by santoshakil](https://github.com/immich-app/immich/pull/33320) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): skip original load when local preview is already full size by LeLunZ](https://github.com/immich-app/immich/pull/33513) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(mobile): use the same album sort labels as web by santoshakil](https://github.com/immich-app/immich/pull/32822) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server): convert to nv12 before hwupload for VAAPI with software decoding by arno0392](https://github.com/immich-app/immich/pull/32474) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server): default shared links to not allow uploads by bo0tzz](https://github.com/immich-app/immich/pull/32622) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server): keep source timestamps when transcoding VFR video by alexzeitgeist](https://github.com/immich-app/immich/pull/31407) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server): mark jobs as failed when handler throws by tech00exploere](https://github.com/immich-app/immich/pull/32860) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server): preserve library filenames in downloads by dkleber89](https://github.com/immich-app/immich/pull/32853) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server): redact credentials in request logs by bo0tzz](https://github.com/immich-app/immich/pull/33682) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server): reject cross-origin requests that use the session cookie by bo0tzz](https://github.com/immich-app/immich/pull/33288) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server): remove includeSubDomains from hsts by bo0tzz](https://github.com/immich-app/immich/pull/33279) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server): remove upgrade-insecure-requests from csp by bo0tzz](https://github.com/immich-app/immich/pull/33276) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server): remux fragmented mp4 by jrasm91](https://github.com/immich-app/immich/pull/33502) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server): respect thumbnail settings for face thumbnails by mertalev](https://github.com/immich-app/immich/pull/33333) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server): sync transaction isolation by mertalev](https://github.com/immich-app/immich/pull/32820) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server)!: only accept form bodies on endpoints that need them by bo0tzz](https://github.com/immich-app/immich/pull/33705) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(server)!: reject empty passwords by timonrieger](https://github.com/immich-app/immich/pull/33870) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(web): ignore timeline top section height while the viewer is open by bo0tzz](https://github.com/immich-app/immich/pull/33542) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(web): keep video settings menu above the controls by nornewman](https://github.com/immich-app/immich/pull/33544) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(web): load email template preview from the server by bo0tzz](https://github.com/immich-app/immich/pull/33344) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(web): pass locale to heatmap start date for weekday alignment by abdul-karim-mia](https://github.com/immich-app/immich/pull/33324) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(web): people thumbnail refresh by jrasm91](https://github.com/immich-app/immich/pull/33361) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(web): person merge suggestion name by jrasm91](https://github.com/immich-app/immich/pull/33368) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(web): reveal the timeline before focusing the jumped-to asset by bo0tzz](https://github.com/immich-app/immich/pull/33543) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(web): search for unknown city by jrasm91](https://github.com/immich-app/immich/pull/33047) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(web): setting input label by jrasm91](https://github.com/immich-app/immich/pull/33365) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [fix(web): tag navigation from a missing path by jrasm91](https://github.com/immich-app/immich/pull/33052) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [perf(mobile): leaner thumbnail tiles by mertalev](https://github.com/immich-app/immich/pull/33378) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** [perf(server): scan libraries with walkrs by jrasm91](https://github.com/immich-app/immich/pull/33527) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** /etc/localtime:/etc/localtime:ro ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** # change the left side to wherever the cache data should be stored ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** ${UPLOAD_LOCATION}:/data ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** Bulk updating tags (web) ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** FUTO Backups ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** HDR preview images ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** image: ghcr.io/immich-app/postgres:14-vectorchord0.4.3-pgvectors0.2.0@sha256:bcf63357191b76a916ae5eb93464d65c07511da41e3bf7a8416db519b40b1c23 ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** image: ghcr.io/immich-app/postgres:19-vectorchord1.5.0-upgrade ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** IMMICH_VERSION=v3 ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** IMMICH_VERSION=v4 ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** JXL and HEIF images with gain maps (e.g. HEIFs from iPhones) won’t be recognised as HDR, so the outputs will be SDR for these images ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** Notifications with Apprise ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** Passkeys ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** Security and performance improvements ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** System config as environment variables ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** Targeting WebP will always output SDR ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** The mobile app does not render images in HDR just yet, though the web app does ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))

## [1.1.9](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.1.8...immich-v1.1.9) (2026-12-17)


### Bug Fixes

* update immich to v3.4.3 ([#1147](https://github.com/kanso-labs/home-assistant-applications/issues/1147)) ([24d4c9c](https://github.com/kanso-labs/home-assistant-applications/commit/24d4c9cca035cf3ceea7e65f12ef264f42cb7865))


### Upstream changes

* **v3.4.2:** [fix: filename alignment detail panel by danieldietzler](https://github.com/immich-app/immich/pull/33240) ([24d4c9c](https://github.com/kanso-labs/home-assistant-applications/commit/24d4c9cca035cf3ceea7e65f12ef264f42cb7865))
* **v3.4.2:** [fix: integrity report downloads by danieldietzler](https://github.com/immich-app/immich/pull/33239) ([24d4c9c](https://github.com/kanso-labs/home-assistant-applications/commit/24d4c9cca035cf3ceea7e65f12ef264f42cb7865))
* **v3.4.2:** [fix: prometheus exporter listening by danieldietzler](https://github.com/immich-app/immich/pull/33450) ([24d4c9c](https://github.com/kanso-labs/home-assistant-applications/commit/24d4c9cca035cf3ceea7e65f12ef264f42cb7865))
* **v3.4.2:** [fix(server): drop range=pc on vaapi by mertalev](https://github.com/immich-app/immich/pull/33262) ([24d4c9c](https://github.com/kanso-labs/home-assistant-applications/commit/24d4c9cca035cf3ceea7e65f12ef264f42cb7865))
* **v3.4.2:** [fix(web): hash external styles for csp by bo0tzz](https://github.com/immich-app/immich/pull/33275) ([24d4c9c](https://github.com/kanso-labs/home-assistant-applications/commit/24d4c9cca035cf3ceea7e65f12ef264f42cb7865))
* **v3.4.2:** [fix(web): hide slideshow play/pause without autoplay by jrasm91](https://github.com/immich-app/immich/pull/33219) ([24d4c9c](https://github.com/kanso-labs/home-assistant-applications/commit/24d4c9cca035cf3ceea7e65f12ef264f42cb7865))
* **v3.4.2:** [fix(web): prevent duplicate combobox keys on unknown camera make by abdul-karim-mia](https://github.com/immich-app/immich/pull/33189) ([24d4c9c](https://github.com/kanso-labs/home-assistant-applications/commit/24d4c9cca035cf3ceea7e65f12ef264f42cb7865))
* **v3.4.3:** [fix: prometheus exporter listening by danieldietzler](https://github.com/immich-app/immich/pull/33480) ([24d4c9c](https://github.com/kanso-labs/home-assistant-applications/commit/24d4c9cca035cf3ceea7e65f12ef264f42cb7865))
* **v3.4.3:** [fix(server): ignore exiftool json tags by jrasm91](https://github.com/immich-app/immich/pull/34126) ([24d4c9c](https://github.com/kanso-labs/home-assistant-applications/commit/24d4c9cca035cf3ceea7e65f12ef264f42cb7865))

## [1.1.8](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.1.7...immich-v1.1.8) (2026-12-09)


### Dependencies

* update valkey/valkey docker tag to v9.2.2 ([#1296](https://github.com/kanso-labs/home-assistant-applications/issues/1296)) ([8cbb0fe](https://github.com/kanso-labs/home-assistant-applications/commit/8cbb0feba8f20a8915d6e092f8d527a8ebf3b3a0))

## [1.1.7](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.1.6...immich-v1.1.7) (2026-11-28)


### Dependencies

* update dependency postgresql-17-pgvector to v0.8.7-2.pgdg13+1 ([#1188](https://github.com/kanso-labs/home-assistant-applications/issues/1188)) ([207482c](https://github.com/kanso-labs/home-assistant-applications/commit/207482c08d9dab3678f8f66d1db79bb58181e776))

## [1.1.6](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.1.5...immich-v1.1.6) (2026-11-26)


### Dependencies

* update valkey/valkey docker tag to v9.2.1 ([#1168](https://github.com/kanso-labs/home-assistant-applications/issues/1168)) ([963eb47](https://github.com/kanso-labs/home-assistant-applications/commit/963eb4723f64f6ab7ad226bbf43ecd40ced4713d))

## [1.1.5](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.1.4...immich-v1.1.5) (2026-11-25)


### Dependencies

* update dependency hassio-addons/bashio to v0.20.0 ([#1135](https://github.com/kanso-labs/home-assistant-applications/issues/1135)) ([d6f4a0e](https://github.com/kanso-labs/home-assistant-applications/commit/d6f4a0e4d2816c9a035b94875b77c6063651821c))

## [1.1.4](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.1.3...immich-v1.1.4) (2026-11-21)


### Bug Fixes

* update ghcr.io/immich-app/immich-server docker tag to v3.4.2 ([#1081](https://github.com/kanso-labs/home-assistant-applications/issues/1081)) ([abc7ea5](https://github.com/kanso-labs/home-assistant-applications/commit/abc7ea5247c0fb09028f6670275ade4c43b0cffe))


### Upstream changes

* **v3.4.2:** [fix: filename alignment detail panel by danieldietzler](https://github.com/immich-app/immich/pull/33240) ([abc7ea5](https://github.com/kanso-labs/home-assistant-applications/commit/abc7ea5247c0fb09028f6670275ade4c43b0cffe))
* **v3.4.2:** [fix: integrity report downloads by danieldietzler](https://github.com/immich-app/immich/pull/33239) ([abc7ea5](https://github.com/kanso-labs/home-assistant-applications/commit/abc7ea5247c0fb09028f6670275ade4c43b0cffe))
* **v3.4.2:** [fix: prometheus exporter listening by danieldietzler](https://github.com/immich-app/immich/pull/33450) ([abc7ea5](https://github.com/kanso-labs/home-assistant-applications/commit/abc7ea5247c0fb09028f6670275ade4c43b0cffe))
* **v3.4.2:** [fix(server): drop range=pc on vaapi by mertalev](https://github.com/immich-app/immich/pull/33262) ([abc7ea5](https://github.com/kanso-labs/home-assistant-applications/commit/abc7ea5247c0fb09028f6670275ade4c43b0cffe))
* **v3.4.2:** [fix(web): hash external styles for csp by bo0tzz](https://github.com/immich-app/immich/pull/33275) ([abc7ea5](https://github.com/kanso-labs/home-assistant-applications/commit/abc7ea5247c0fb09028f6670275ade4c43b0cffe))
* **v3.4.2:** [fix(web): hide slideshow play/pause without autoplay by jrasm91](https://github.com/immich-app/immich/pull/33219) ([abc7ea5](https://github.com/kanso-labs/home-assistant-applications/commit/abc7ea5247c0fb09028f6670275ade4c43b0cffe))
* **v3.4.2:** [fix(web): prevent duplicate combobox keys on unknown camera make by abdul-karim-mia](https://github.com/immich-app/immich/pull/33189) ([abc7ea5](https://github.com/kanso-labs/home-assistant-applications/commit/abc7ea5247c0fb09028f6670275ade4c43b0cffe))

## [1.1.3](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.1.2...immich-v1.1.3) (2026-11-19)


### Dependencies

* update valkey/valkey docker tag to v9.1.4 ([#1079](https://github.com/kanso-labs/home-assistant-applications/issues/1079)) ([eb2bfac](https://github.com/kanso-labs/home-assistant-applications/commit/eb2bfac1832da5b3d268869bc429c4de00c7f93b))
* update valkey/valkey docker tag to v9.2.0 ([#1088](https://github.com/kanso-labs/home-assistant-applications/issues/1088)) ([126ef0f](https://github.com/kanso-labs/home-assistant-applications/commit/126ef0f44553e5b6434c76e7eeb5c79c03a0297a))

## [1.1.2](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.1.1...immich-v1.1.2) (2026-11-13)


### Dependencies

* update dependency postgresql-17 to v17.12-1.pgdg13+1 ([#1040](https://github.com/kanso-labs/home-assistant-applications/issues/1040)) ([37bd678](https://github.com/kanso-labs/home-assistant-applications/commit/37bd678e50514622c0ec62a3ca296411c8d5e254))
* update dependency postgresql-17-pgvector to v0.8.7-1.pgdg13+2 ([#1038](https://github.com/kanso-labs/home-assistant-applications/issues/1038)) ([da02a6b](https://github.com/kanso-labs/home-assistant-applications/commit/da02a6b4cbdeb41eaf1bbde17b51f3a0d076ce88))

## [1.1.1](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.1.0...immich-v1.1.1) (2026-11-12)


### Bug Fixes

* update ghcr.io/immich-app/immich-server docker tag to v3.4.1 ([#1030](https://github.com/kanso-labs/home-assistant-applications/issues/1030)) ([4b7eb6e](https://github.com/kanso-labs/home-assistant-applications/commit/4b7eb6ecddc27b492c904972aa08b8b2090b110c))


### Upstream changes

* **v3.4.1:** [feat: futo backups 1.16.0 by nutgood](https://github.com/immich-app/immich/pull/33216) ([4b7eb6e](https://github.com/kanso-labs/home-assistant-applications/commit/4b7eb6ecddc27b492c904972aa08b8b2090b110c))
* **v3.4.1:** [fix: filename element on detail panel by danieldietzler](https://github.com/immich-app/immich/pull/33199) ([4b7eb6e](https://github.com/kanso-labs/home-assistant-applications/commit/4b7eb6ecddc27b492c904972aa08b8b2090b110c))
* **v3.4.1:** [fix: prometheus exporter should listen on all interfaces by danieldietzler](https://github.com/immich-app/immich/pull/33203) ([4b7eb6e](https://github.com/kanso-labs/home-assistant-applications/commit/4b7eb6ecddc27b492c904972aa08b8b2090b110c))
* **v3.4.1:** [fix: workflow step fields default values by danieldietzler](https://github.com/immich-app/immich/pull/33211) ([4b7eb6e](https://github.com/kanso-labs/home-assistant-applications/commit/4b7eb6ecddc27b492c904972aa08b8b2090b110c))
* **v3.4.1:** [fix(server): map .hif to image/heif by nornewman](https://github.com/immich-app/immich/pull/33167) ([4b7eb6e](https://github.com/kanso-labs/home-assistant-applications/commit/4b7eb6ecddc27b492c904972aa08b8b2090b110c))
* **v3.4.1:** [fix(server): queue job status query by jrasm91](https://github.com/immich-app/immich/pull/33182) ([4b7eb6e](https://github.com/kanso-labs/home-assistant-applications/commit/4b7eb6ecddc27b492c904972aa08b8b2090b110c))
* **v3.4.1:** [fix(web): highlight advanced search filters with camera filters set by Snowknight26](https://github.com/immich-app/immich/pull/33193) ([4b7eb6e](https://github.com/kanso-labs/home-assistant-applications/commit/4b7eb6ecddc27b492c904972aa08b8b2090b110c))
* **v3.4.1:** [fix(web): info panel filename alignment by Snowknight26](https://github.com/immich-app/immich/pull/33175) ([4b7eb6e](https://github.com/kanso-labs/home-assistant-applications/commit/4b7eb6ecddc27b492c904972aa08b8b2090b110c))
* **v3.4.1:** [perf(server): shared links cover query by jrasm91](https://github.com/immich-app/immich/pull/33179) ([4b7eb6e](https://github.com/kanso-labs/home-assistant-applications/commit/4b7eb6ecddc27b492c904972aa08b8b2090b110c))

## [1.1.0](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.0.8...immich-v1.1.0) (2026-11-10)


### Features

* update immich to v3.4.0 ([#1008](https://github.com/kanso-labs/home-assistant-applications/issues/1008)) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))


### Upstream changes

* **v3.4.0:** [chore(web): update translations by weblate](https://github.com/immich-app/immich/pull/32256) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [docs: add Polish README translation by jakksoft](https://github.com/immich-app/immich/pull/32745) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat: backups by insertish](https://github.com/immich-app/immich/pull/32268) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat: cluster group admin permission for regenerate people by danieldietzler](https://github.com/immich-app/immich/pull/32787) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat: futo backups 1.12.1 with restic's parallel scan by zackpollard](https://github.com/immich-app/immich/pull/32830) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat: inline hashes in helmet CSP by bo0tzz](https://github.com/immich-app/immich/pull/30529) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat: keyboard shortcuts for person page by enVolt](https://github.com/immich-app/immich/pull/31679) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat: option for mobile smooth timeline scrubbing by TiDeane](https://github.com/immich-app/immich/pull/32552) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat: workflow filter by missing EXIF property by austinmdillow](https://github.com/immich-app/immich/pull/32713) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat(mobile): jxl decoder by mertalev](https://github.com/immich-app/immich/pull/32592) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat(mobile): limit max zoom by image pixel size by LeLunZ](https://github.com/immich-app/immich/pull/32423) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat(mobile): mobile tags by staticdog](https://github.com/immich-app/immich/pull/30753) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat(mobile): share logs from the startup error screen by santoshakil](https://github.com/immich-app/immich/pull/32288) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat(server): add jxl as target format by mertalev](https://github.com/immich-app/immich/pull/32732) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat(server): add OCR extraction workflow filter by avaly](https://github.com/immich-app/immich/pull/32464) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat(server): compress database backups with pigz when it is installed by zackpollard](https://github.com/immich-app/immich/pull/32806) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat(server): remove deprecated password field from update-me by bo0tzz](https://github.com/immich-app/immich/pull/32623) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [feat(web): enable the shortcut "f" to favorite/unfavorite in multiselection mode by Bautrell12](https://github.com/immich-app/immich/pull/31411) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: asset viewer reactivity by danieldietzler](https://github.com/immich-app/immich/pull/32978) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: avoid duplicate manufacturer in camera name by brent20](https://github.com/immich-app/immich/pull/32657) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: clarify PUT to PATCH migration by danieldietzler](https://github.com/immich-app/immich/pull/32010) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: download archive filename handling for edited assets by danieldietzler](https://github.com/immich-app/immich/pull/33126) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: font loading by danieldietzler](https://github.com/immich-app/immich/pull/32873) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: include partner shared assets for people even without showInTimeline by shenlong-tanwen](https://github.com/immich-app/immich/pull/32675) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: locking around concurrency-1 jobs by bo0tzz](https://github.com/immich-app/immich/pull/28410) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: oauth regressions by danieldietzler](https://github.com/immich-app/immich/pull/32934) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: people page websockets by danieldietzler](https://github.com/immich-app/immich/pull/32940) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: permission for admin notification endpoints by YarosMallorca](https://github.com/immich-app/immich/pull/32567) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: preserve stack primary asset selection by KairuiLiu](https://github.com/immich-app/immich/pull/31380) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: remove asset from album doesn't resize the timeline by alextran1502](https://github.com/immich-app/immich/pull/32856) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: smpt email visibility by jrasm91](https://github.com/immich-app/immich/pull/32492) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: truncate filename in detail panel by danieldietzler](https://github.com/immich-app/immich/pull/33104) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: unsupported locale for date format by shenlong-tanwen](https://github.com/immich-app/immich/pull/32267) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: user admin actions by jrasm91](https://github.com/immich-app/immich/pull/32491) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: watch asset delete/archive in search by YarosMallorca](https://github.com/immich-app/immich/pull/31343) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: web error handler by danieldietzler](https://github.com/immich-app/immich/pull/32935) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix: web worker import by danieldietzler](https://github.com/immich-app/immich/pull/32876) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(cli): only act on files that were sent in the bulk upload check by bo0tzz](https://github.com/immich-app/immich/pull/32564) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(docs): update README_ca_ES.md to match the English version by Ereza](https://github.com/immich-app/immich/pull/30300) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(i18n): remove unused load preview translations by LeLunZ](https://github.com/immich-app/immich/pull/32343) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(logging): avoid multiline logging of feature flags in server service by brandon1024](https://github.com/immich-app/immich/pull/32275) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(ml): move logging config to code by bo0tzz](https://github.com/immich-app/immich/pull/32220) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(ml): preloaded model loaded twice by YarosMallorca](https://github.com/immich-app/immich/pull/32610) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(ml): Round OCR max resolution up to a multiple of 32 by murarustefaan](https://github.com/immich-app/immich/pull/32263) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): bump sqlite3_connection_pool to 0.2.13 by santoshakil](https://github.com/immich-app/immich/pull/32662) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): cancel cronet image requests only between reads by santoshakil](https://github.com/immich-app/immich/pull/32659) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): cancel the iOS background uploads when the foreground backup starts by santoshakil](https://github.com/immich-app/immich/pull/31944) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): decouple delete action messages from context by PeterOmbodi](https://github.com/immich-app/immich/pull/31093) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): don't block startup when offline by YarosMallorca](https://github.com/immich-app/immich/pull/32652) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): fallback localizations for unsupported locales by santoshakil](https://github.com/immich-app/immich/pull/32452) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): format year filter chip without thousands separator by devyourown](https://github.com/immich-app/immich/pull/32159) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): hide server addresses and tokens in shared logs by santoshakil](https://github.com/immich-app/immich/pull/32287) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): hide server addresses in upload error logs by santoshakil](https://github.com/immich-app/immich/pull/32550) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): Keep asset viewer controls hidden if they were hidden before zooming. by dagstuan](https://github.com/immich-app/immich/pull/31832) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): keep header image when starting selection by clementdelestre](https://github.com/immich-app/immich/pull/32356) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): log out before resetting the local database by santoshakil](https://github.com/immich-app/immich/pull/32928) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): ocr delete by asset by F-Ethan](https://github.com/immich-app/immich/pull/32611) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): prevent timeline bucket selection provider leak by PeterOmbodi](https://github.com/immich-app/immich/pull/32100) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): render random widget images at the widget's display resolution by devyourown](https://github.com/immich-app/immich/pull/32215) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): save typed coordinates in the location picker by santoshakil](https://github.com/immich-app/immich/pull/32460) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): show 10-bit heic and avif originals on ios by santoshakil](https://github.com/immich-app/immich/pull/32821) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): show play instead of replay button for unplayed videos by LeLunZ](https://github.com/immich-app/immich/pull/32307) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): sort time zones by name within the same offset by devyourown](https://github.com/immich-app/immich/pull/32087) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): sort timeline assets by the date their headers group on by santoshakil](https://github.com/immich-app/immich/pull/30262) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): start the session when a link opens the app by santoshakil](https://github.com/immich-app/immich/pull/32181) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): stop long images squishing on android by santoshakil](https://github.com/immich-app/immich/pull/32213) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): stop playing video when dismissing on iOS by agg23](https://github.com/immich-app/immich/pull/31772) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): stop trashing assets after deletion cancellation by DustinOnGithub](https://github.com/immich-app/immich/pull/32522) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): update share quality option text from "Thumbnail" to "Preview" by LeLunZ](https://github.com/immich-app/immich/pull/32340) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): update sqlite_async to 0.14.8 by santoshakil](https://github.com/immich-app/immich/pull/33099) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(mobile): use context search once server features are loaded by DawidKrynski](https://github.com/immich-app/immich/pull/31800) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): add album-shared assets to albums by YarosMallorca](https://github.com/immich-app/immich/pull/32609) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): anchor plugin allowedHosts matching by bo0tzz](https://github.com/immich-app/immich/pull/32560) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): anchor the folder view path match by bo0tzz](https://github.com/immich-app/immich/pull/32612) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): apply shared link metadata visibility in asset mapper by bo0tzz](https://github.com/immich-app/immich/pull/32561) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): do not expose album members to shared link viewers by bo0tzz](https://github.com/immich-app/immich/pull/32607) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): dont follow symlinks by etnoy](https://github.com/immich-app/immich/pull/32614) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): escape template variables in custom email templates by bo0tzz](https://github.com/immich-app/immich/pull/32563) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): exclude partners' locked assets from legacy search by bo0tzz](https://github.com/immich-app/immich/pull/32604) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): index edited assets in smart search by MaxRink](https://github.com/immich-app/immich/pull/32300) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): keep ocr search text after edits and thumbnail regeneration by Shadi-Alrashoodi](https://github.com/immich-app/immich/pull/32577) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): keep user motion files on embedded motion replace by zackpollard](https://github.com/immich-app/immich/pull/32079) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): live photo match library by zackpollard](https://github.com/immich-app/immich/pull/32080) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): normalize bounding boxes when matching detected faces to existing faces by pauverblom](https://github.com/immich-app/immich/pull/32486) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): offline live photo motion deletion by zackpollard](https://github.com/immich-app/immich/pull/32077) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): only serve edited assets to shared links in archive downloads by bo0tzz](https://github.com/immich-app/immich/pull/32562) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): only set OAuth cookies for server-generated state by bo0tzz](https://github.com/immich-app/immich/pull/32600) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): read only valid ISO values by Snowknight26](https://github.com/immich-app/immich/pull/32938) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): require update access on the motion video when linking a live photo by bo0tzz](https://github.com/immich-app/immich/pull/32606) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): require upload access for checksum duplicate check by bo0tzz](https://github.com/immich-app/immich/pull/32559) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): restrict partner timeline requests to timeline assets by bo0tzz](https://github.com/immich-app/immich/pull/32565) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): sanitize EXIF template variables and tighten storage path check by bo0tzz](https://github.com/immich-app/immich/pull/32566) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): scope duplicate group resolution to the caller's assets by bo0tzz](https://github.com/immich-app/immich/pull/32603) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): single library exclusion matcher by zackpollard](https://github.com/immich-app/immich/pull/32081) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(server): validate motion photo video range before extraction by bo0tzz](https://github.com/immich-app/immich/pull/32931) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(web): don't swallow Escape in sidebar by ChocolateChipKookie](https://github.com/immich-app/immich/pull/32364) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(web): downloads aborted when switching assets in the viewer by antoniosarro](https://github.com/immich-app/immich/pull/32663) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(web): event manager forgetting subscribed callbacks by meesfrensel](https://github.com/immich-app/immich/pull/32217) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(web): handle album users being empty for shared links by danieldietzler](https://github.com/immich-app/immich/pull/33105) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(web): more reactivity issues around `[@const](https://github.com/const)` by danieldietzler](https://github.com/immich-app/immich/pull/33106) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(web): scroll memory by danieldietzler](https://github.com/immich-app/immich/pull/32964) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(web): show metadata field if it is missing for one duplicate asset by meesfrensel](https://github.com/immich-app/immich/pull/32601) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(web): stale caches by danieldietzler](https://github.com/immich-app/immich/pull/33131) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(web): update album start date when the album changes by DawidKrynski](https://github.com/immich-app/immich/pull/32242) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [fix(web): update FaceEditor to handle HLS video elements correctly by T-Zaid](https://github.com/immich-app/immich/pull/32538) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [perf: RKNN half RAM model usage + no weight duplication in multi-core by todorangrg](https://github.com/immich-app/immich/pull/23958) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [perf(server): check shared link asset access without scanning the album by bo0tzz](https://github.com/immich-app/immich/pull/32411) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [perf(server): index asset (ownerId, updateId) for sync by bo0tzz](https://github.com/immich-app/immich/pull/32624) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [perf(server): index updateId on asset_face, stack and workflow by bo0tzz](https://github.com/immich-app/immich/pull/32432) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [perf(server): only serialize exif for returned search rows by bo0tzz](https://github.com/immich-app/immich/pull/32620) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [perf(server): stop aggregating every album asset when loading a shared link by bo0tzz](https://github.com/immich-app/immich/pull/32412) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [perf(server): stop loading every album asset to build album responses by bo0tzz](https://github.com/immich-app/immich/pull/32413) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [perf(server): use a createdAt range for "recently added" time buckets by bo0tzz](https://github.com/immich-app/immich/pull/32434) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** [perf(web): reduce favicon assets by cevdetch](https://github.com/immich-app/immich/pull/32594) ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** Make/model display changes ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** Performance improvements ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** Security fixes ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))
* **v3.4.0:** Workflow improvements ([e1135cb](https://github.com/kanso-labs/home-assistant-applications/commit/e1135cb99520524c86f0f6a6c000a5853681acdb))

## [1.0.8](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.0.7...immich-v1.0.8) (2026-11-04)


### Bug Fixes

* update immich to v3.3.6 ([#961](https://github.com/kanso-labs/home-assistant-applications/issues/961)) ([f7ca606](https://github.com/kanso-labs/home-assistant-applications/commit/f7ca606800527368a45f26af45a9259c3e44dfe2))


### Upstream changes

* **v3.3.6:** [fix(ml): disable onnxruntime telemetry by mjkent](https://github.com/immich-app/immich/pull/32956) ([f7ca606](https://github.com/kanso-labs/home-assistant-applications/commit/f7ca606800527368a45f26af45a9259c3e44dfe2))

## [1.0.7](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.0.6...immich-v1.0.7) (2026-10-27)


### Dependencies

* update valkey/valkey docker tag to v9.1.3 ([#901](https://github.com/kanso-labs/home-assistant-applications/issues/901)) ([61ed690](https://github.com/kanso-labs/home-assistant-applications/commit/61ed6907630f6fbb8071c656c4bb948a6a79ba24))

## [1.0.6](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.0.5...immich-v1.0.6) (2026-10-21)


### Bug Fixes

* update immich to v3.3.5 ([#856](https://github.com/kanso-labs/home-assistant-applications/issues/856)) ([c38bbe5](https://github.com/kanso-labs/home-assistant-applications/commit/c38bbe5acb85ef5fc709c8f4413028d9dcd5a454))


### Upstream changes

* **v3.3.5:** [chore(deps): update dependency certifi to v2026.10.19 by bo0tzz](https://github.com/immich-app/immich/pull/32636) ([c38bbe5](https://github.com/kanso-labs/home-assistant-applications/commit/c38bbe5acb85ef5fc709c8f4413028d9dcd5a454))
* **v3.3.5:** [chore(deps): update python docker digests by bo0tzz](https://github.com/immich-app/immich/pull/32635) ([c38bbe5](https://github.com/kanso-labs/home-assistant-applications/commit/c38bbe5acb85ef5fc709c8f4413028d9dcd5a454))

## [1.0.5](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.0.4...immich-v1.0.5) (2026-10-20)


### Bug Fixes

* update immich to v3.3.4 ([#822](https://github.com/kanso-labs/home-assistant-applications/issues/822)) ([20bc118](https://github.com/kanso-labs/home-assistant-applications/commit/20bc11881e8e2f862da604df3ca30557f2d2d138))


### Upstream changes

* **v3.3.4:** [fix: missing translation by waclaw66](https://github.com/immich-app/immich/pull/32485) ([20bc118](https://github.com/kanso-labs/home-assistant-applications/commit/20bc11881e8e2f862da604df3ca30557f2d2d138))
* **v3.3.4:** [perf(server): more efficient person queries by mertalev](https://github.com/immich-app/immich/pull/32523) ([20bc118](https://github.com/kanso-labs/home-assistant-applications/commit/20bc11881e8e2f862da604df3ca30557f2d2d138))

## [1.0.4](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.0.3...immich-v1.0.4) (2026-10-18)


### Bug Fixes

* **immich:** show the read-only database password on the Configuration tab ([#754](https://github.com/kanso-labs/home-assistant-applications/issues/754)) ([ab0f2d9](https://github.com/kanso-labs/home-assistant-applications/commit/ab0f2d977d9b73ab031df86e5d5036bf44c14228))

## [1.0.3](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.0.2...immich-v1.0.3) (2026-10-17)


### Bug Fixes

* **immich:** tune and protect the database, and grant every GPU ([#707](https://github.com/kanso-labs/home-assistant-applications/issues/707)) ([bf49c48](https://github.com/kanso-labs/home-assistant-applications/commit/bf49c484b9fcce5509c0d3d322c2109d42bf35f1))

## [1.0.2](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.0.1...immich-v1.0.2) (2026-10-14)


### Bug Fixes

* update immich to v3.3.3 ([#642](https://github.com/kanso-labs/home-assistant-applications/issues/642)) ([b4b4a2b](https://github.com/kanso-labs/home-assistant-applications/commit/b4b4a2b515af0c5f70fab343a69571b2d59e589e))


### Upstream changes

* **v3.3.3:** [fix(mobile): show the memories date in every app language by santoshakil](https://github.com/immich-app/immich/pull/32259) ([b4b4a2b](https://github.com/kanso-labs/home-assistant-applications/commit/b4b4a2b515af0c5f70fab343a69571b2d59e589e))
* **v3.3.3:** [perf(server): improve people query performance by zackpollard](https://github.com/immich-app/immich/pull/32405) ([b4b4a2b](https://github.com/kanso-labs/home-assistant-applications/commit/b4b4a2b515af0c5f70fab343a69571b2d59e589e))

## [1.0.1](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.0.0...immich-v1.0.1) (2026-10-09)


### Bug Fixes

* update immich to v3.3.1 ([#580](https://github.com/kanso-labs/home-assistant-applications/issues/580)) ([f447254](https://github.com/kanso-labs/home-assistant-applications/commit/f447254f7f22916f1a4cf0ffdad51f5e1c75113f))


### Upstream changes

* **v3.3.1:** [chore(web): update translations by weblate](https://github.com/immich-app/immich/pull/32029) ([f447254](https://github.com/kanso-labs/home-assistant-applications/commit/f447254f7f22916f1a4cf0ffdad51f5e1c75113f))
* **v3.3.1:** [docs: Add MACHINE_LEARNING_MODEL_REVISION variable to docs by JPar99](https://github.com/immich-app/immich/pull/32221) ([f447254](https://github.com/kanso-labs/home-assistant-applications/commit/f447254f7f22916f1a4cf0ffdad51f5e1c75113f))
* **v3.3.1:** [docs: document persistent QNAP database storage by yuhuan417](https://github.com/immich-app/immich/pull/32222) ([f447254](https://github.com/kanso-labs/home-assistant-applications/commit/f447254f7f22916f1a4cf0ffdad51f5e1c75113f))
* **v3.3.1:** [feat: shared person indicator by danieldietzler](https://github.com/immich-app/immich/pull/32223) ([f447254](https://github.com/kanso-labs/home-assistant-applications/commit/f447254f7f22916f1a4cf0ffdad51f5e1c75113f))
* **v3.3.1:** [fix: clarify people sharing does not share assets by jrasm91](https://github.com/immich-app/immich/pull/32231) ([f447254](https://github.com/kanso-labs/home-assistant-applications/commit/f447254f7f22916f1a4cf0ffdad51f5e1c75113f))
* **v3.3.1:** [fix: include partner shared assets for people even without showInTimeline by danieldietzler](https://github.com/immich-app/immich/pull/32219) ([f447254](https://github.com/kanso-labs/home-assistant-applications/commit/f447254f7f22916f1a4cf0ffdad51f5e1c75113f))
* **v3.3.1:** [fix: include unamed people in otherPeople by jrasm91](https://github.com/immich-app/immich/pull/32237) ([f447254](https://github.com/kanso-labs/home-assistant-applications/commit/f447254f7f22916f1a4cf0ffdad51f5e1c75113f))
* **v3.3.1:** [fix: run workflow steps in their configured order by infocus13](https://github.com/immich-app/immich/pull/32240) ([f447254](https://github.com/kanso-labs/home-assistant-applications/commit/f447254f7f22916f1a4cf0ffdad51f5e1c75113f))
* **v3.3.1:** [fix: show date on memories page by alextran1502](https://github.com/immich-app/immich/pull/32206) ([f447254](https://github.com/kanso-labs/home-assistant-applications/commit/f447254f7f22916f1a4cf0ffdad51f5e1c75113f))
* **v3.3.1:** [fix(mobile): keep memories full screen while swiping by santoshakil](https://github.com/immich-app/immich/pull/32171) ([f447254](https://github.com/kanso-labs/home-assistant-applications/commit/f447254f7f22916f1a4cf0ffdad51f5e1c75113f))
* **v3.3.1:** [fix(mobile): prevent rapid toggling and rerendering of cells by agg23](https://github.com/immich-app/immich/pull/32200) ([f447254](https://github.com/kanso-labs/home-assistant-applications/commit/f447254f7f22916f1a4cf0ffdad51f5e1c75113f))
* **v3.3.1:** [fix(server): read ISO values above 65535 by bo0tzz](https://github.com/immich-app/immich/pull/32182) ([f447254](https://github.com/kanso-labs/home-assistant-applications/commit/f447254f7f22916f1a4cf0ffdad51f5e1c75113f))

## [1.0.0](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v0.3.2...immich-v1.0.0) (2026-10-08)


### Features

* **immich:** release 1.0.0 ([fd4a090](https://github.com/kanso-labs/home-assistant-applications/commit/fd4a09006c6f8cab4bbefc8d8c6ba2ad35c8f06c))

## [0.3.2](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v0.3.1...immich-v0.3.2) (2026-10-08)


### Bug Fixes

* update immich to v3.3.0 ([#560](https://github.com/kanso-labs/home-assistant-applications/issues/560)) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))


### Upstream changes

* **v3.3.0:** “Everyone with shared access” — means an update will apply for everyone, covering the typical family use case where one or two users are supposed to be responsible for the entire family's people. ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** “Only me” — means the names and dates of births will remain unchanged for other users ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [chore(docs): add note about opening issues to contributing by meesfrensel](https://github.com/immich-app/immich/pull/31607) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [chore(docs): deprecate outlook SMTP by mmomjian](https://github.com/immich-app/immich/pull/31139) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [chore(web): update translations by weblate](https://github.com/immich-app/immich/pull/31376) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [chore(web): update translations by weblate](https://github.com/immich-app/immich/pull/31864) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [docs: add QNAP install guide by hraabis](https://github.com/immich-app/immich/pull/30695) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [docs: document locked folder session behaviour by howroyd](https://github.com/immich-app/immich/pull/31735) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [docs: link to the docker compose builder by bo0tzz](https://github.com/immich-app/immich/pull/31610) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [docs: update backup settings menu path to Database Dump Settings by MalibThalion](https://github.com/immich-app/immich/pull/31270) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [docs(server): document the UTC timestamp format for timeBucket by alangrainger](https://github.com/immich-app/immich/pull/31421) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat: asset face v3 by jrasm91](https://github.com/immich-app/immich/pull/31591) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat: birthday memories by alextran1502](https://github.com/immich-app/immich/pull/30831) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat: editors can update album title & description by jrasm91](https://github.com/immich-app/immich/pull/31805) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat: extract manufacturer and device for samsung videos by jonastahl](https://github.com/immich-app/immich/pull/29375) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat: improved storage template onboarding by bwees](https://github.com/immich-app/immich/pull/31531) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat: memory UI for birthday by alextran1502](https://github.com/immich-app/immich/pull/31798) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat: new FAQ entries by bo0tzz](https://github.com/immich-app/immich/pull/31227) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat: people management by danieldietzler](https://github.com/immich-app/immich/pull/31620) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat(ml): improve model loading by mertalev](https://github.com/immich-app/immich/pull/31742) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat(ml): optimized model inference by mertalev](https://github.com/immich-app/immich/pull/31750) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat(ml): ppocr v6 by mertalev](https://github.com/immich-app/immich/pull/32147) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat(ml): trt-rtx by mertalev](https://github.com/immich-app/immich/pull/31863) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat(mobile): editors can update album title & description by shenlong-tanwen](https://github.com/immich-app/immich/pull/31954) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat(mobile): stack edited photos over the original on upload by santoshakil](https://github.com/immich-app/immich/pull/31082) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat(server): add support for .jfif files by Trithereon](https://github.com/immich-app/immich/pull/31778) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat(server): linear-light resampling by mertalev](https://github.com/immich-app/immich/pull/31236) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat(server): sync OAuth claims on login by thomasdelorge](https://github.com/immich-app/immich/pull/29013) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat(web): add leave album action by kojomba](https://github.com/immich-app/immich/pull/31768) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat(web): add shortcut to remove assets from an album by cratoo](https://github.com/immich-app/immich/pull/31940) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat(web): default the activity log to show the latest by nekorevend](https://github.com/immich-app/immich/pull/28938) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [feat(web): improve non-Latin text rendering on the map by meesfrensel](https://github.com/immich-app/immich/pull/31611) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: assetTagFilter any matching by danieldietzler](https://github.com/immich-app/immich/pull/32008) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: bounding box label clipping due to reactivity issue by danieldietzler](https://github.com/immich-app/immich/pull/32090) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: Build SDK in dev container by Pecacheu](https://github.com/immich-app/immich/pull/31096) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: email template by danieldietzler](https://github.com/immich-app/immich/pull/31859) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: face bounding box label alignment by danieldietzler](https://github.com/immich-app/immich/pull/31793) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: favorite workflow step description by xCJPECKOVERx](https://github.com/immich-app/immich/pull/31840) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: improper filename sanitizing by danieldietzler](https://github.com/immich-app/immich/pull/32009) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: library watcher should respect ignore patterns by etnoy](https://github.com/immich-app/immich/pull/31418) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: make local album provider reactive by shenlong-tanwen](https://github.com/immich-app/immich/pull/31582) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: memory upcoming query by jrasm91](https://github.com/immich-app/immich/pull/32164) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: metadata extraction for media streams with unknown profile by danieldietzler](https://github.com/immich-app/immich/pull/32007) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: page path in better face clusters guide by bo0tzz](https://github.com/immich-app/immich/pull/31671) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: people page search by danieldietzler](https://github.com/immich-app/immich/pull/32094) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: person management ids validation and permissions by danieldietzler](https://github.com/immich-app/immich/pull/31898) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: preserve scroll position on memories page by YarosMallorca](https://github.com/immich-app/immich/pull/31588) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: restore folder view scroll position by raahu1l](https://github.com/immich-app/immich/pull/31860) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: save user_version in migration transaction by shenlong-tanwen](https://github.com/immich-app/immich/pull/31039) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: set limit maximum zoom in asset viewer by TokenLimitExceeded](https://github.com/immich-app/immich/pull/31609) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: stale memory cover by danieldietzler](https://github.com/immich-app/immich/pull/32098) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: stale memory thumbnail by danieldietzler](https://github.com/immich-app/immich/pull/31975) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix: storage usage display on virtiofs and alike by danieldietzler](https://github.com/immich-app/immich/pull/31982) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(cli): sidecar precedence by etnoy](https://github.com/immich-app/immich/pull/31929) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(docs): add needed mobile app developer setup step by arth3mis](https://github.com/immich-app/immich/pull/31263) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(ml): incorrect outputs on alchemist and battlemage by mertalev](https://github.com/immich-app/immich/pull/32110) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(ml): openvino config has unnecessary devices and volumes by mertalev](https://github.com/immich-app/immich/pull/31253) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(ml): race when submitting to rknn execution queue by swbchangle](https://github.com/immich-app/immich/pull/31143) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(ml): serialize trt-rtx sessions by mertalev](https://github.com/immich-app/immich/pull/31951) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(ml): stricter typing and request validation by mertalev](https://github.com/immich-app/immich/pull/31856) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(ml): upgrade to openvino 2026.4.1 by mertalev](https://github.com/immich-app/immich/pull/31996) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(ml): widen empty half-precision arrays by mertalev](https://github.com/immich-app/immich/pull/31950) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): ask before deleting local only photos on android 10 and below by santoshakil](https://github.com/immich-app/immich/pull/31146) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): clamp out of range datetimes so timeline queries cannot crash by santoshakil](https://github.com/immich-app/immich/pull/30490) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): don't re-upload a photo the server already has by santoshakil](https://github.com/immich-app/immich/pull/31941) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): don't start the foreground backup in iOS background launches by santoshakil](https://github.com/immich-app/immich/pull/31943) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): face thumbnail stuck blank after renaming a person by santoshakil](https://github.com/immich-app/immich/pull/30769) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): fill video placeholder to prevent flicker on open by LeLunZ](https://github.com/immich-app/immich/pull/31621) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): image jumps when full-res image loads during pinch or zoom animation by LeLunZ](https://github.com/immich-app/immich/pull/31948) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): ios clear file cache feedback by yranandika05](https://github.com/immich-app/immich/pull/31401) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): load more than one image on Android with Remove animations by agg23](https://github.com/immich-app/immich/pull/31587) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): make EXIF provider reactive by agg23](https://github.com/immich-app/immich/pull/31552) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): make the iOS background batch wait for its remote sync by santoshakil](https://github.com/immich-app/immich/pull/31942) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): play the server copy when the local video file cannot be read by santoshakil](https://github.com/immich-app/immich/pull/31606) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): prevent live photo from getting stuck during dismiss animation by LeLunZ](https://github.com/immich-app/immich/pull/28080) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): prevent SurfaceLayer crashing on maps in Viewer on Android by agg23](https://github.com/immich-app/immich/pull/31709) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): resume after the app was launched in the background by santoshakil](https://github.com/immich-app/immich/pull/31557) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): retry the background backup when connectivity is restored by santoshakil](https://github.com/immich-app/immich/pull/30909) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): rewrite slideshow controller system by agg23](https://github.com/immich-app/immich/pull/30771) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): show the real date for android local photos with no exif by santoshakil](https://github.com/immich-app/immich/pull/29193) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(mobile): use timeline scroll velocity to add placeholders by agg23](https://github.com/immich-app/immich/pull/29443) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): attach error handler to accepted sockets to prevent crash on connection reset by aashish00021](https://github.com/immich-app/immich/pull/31079) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): compare integrity paths independently of unicode normalization by justadityaraj](https://github.com/immich-app/immich/pull/31102) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): don't select an audio stream ffprobe could not identify by RxChi1d](https://github.com/immich-app/immich/pull/30901) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): dont queue unneeded jobs when no xmp file exists by etnoy](https://github.com/immich-app/immich/pull/31927) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): emit sidecarwrites and assetupdates consequently by meesfrensel](https://github.com/immich-app/immich/pull/31777) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): exclude hidden assets from large files search by bo0tzz](https://github.com/immich-app/immich/pull/31479) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): ignore Samsung Gallery rotation tag for HEIF orientation by bo0tzz](https://github.com/immich-app/immich/pull/31937) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): include album owner for album shared links by meesfrensel](https://github.com/immich-app/immich/pull/31837) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): incorrect scaling of rotated videos when transcoding by fabxyz](https://github.com/immich-app/immich/pull/31473) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): make "limit" paramter use z.coerce by aviv926](https://github.com/immich-app/immich/pull/31899) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): make library exclusion matching consistently case-insensitive by etnoy](https://github.com/immich-app/immich/pull/31970) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): person birthdate timezone bug by jrasm91](https://github.com/immich-app/immich/pull/31901) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): use GeoNames for reverse-geocoded country names by rufusutt](https://github.com/immich-app/immich/pull/30199) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(server): write tag updates to exif table by jorbrock](https://github.com/immich-app/immich/pull/31425) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(web): album reactivity by meesfrensel](https://github.com/immich-app/immich/pull/32095) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(web): correct memory title date by Dhruthiya](https://github.com/immich-app/immich/pull/31643) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(web): cull offscreen thumbnails on individual shared links by bo0tzz](https://github.com/immich-app/immich/pull/31890) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(web): keep other comments visible when deleting a comment by DawidKrynski](https://github.com/immich-app/immich/pull/31848) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(web): no trash actions when trash is empty by meesfrensel](https://github.com/immich-app/immich/pull/32097) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(web): prevent race when editing album description during upload by dikshit-n](https://github.com/immich-app/immich/pull/31758) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(web): queue buttons focus outline by meesfrensel](https://github.com/immich-app/immich/pull/31657) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(web): refresh people after setting person thumbnail by meesfrensel](https://github.com/immich-app/immich/pull/31744) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(web): remember selected search type by DawidKrynski](https://github.com/immich-app/immich/pull/31799) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(web): scrollable search dropdown on mobile web by meesfrensel](https://github.com/immich-app/immich/pull/31634) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(web): show face name label above box when it would be hidden by joepadmiraal](https://github.com/immich-app/immich/pull/32088) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [fix(web): trim strings before searching/comparing by meesfrensel](https://github.com/immich-app/immich/pull/31614) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** [perf: faster server cold start by holoskii](https://github.com/immich-app/immich/pull/31630) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** Auto-stacked mobile edits ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** Birthday memories ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** Can be edited by both users (only the name & birth date fields) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** Higher quality thumbnails and previews ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** Machine learning performance and accuracy improvements (opt-in) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** New OCR models ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** Notable fix: correct storage size on MacOS ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** Shared people management ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** Shows up in both users’ list of people (on mobile and web) ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** Shows up in the asset viewer / asset detail view on both owned and shared assets ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))
* **v3.3.0:** Sync OAuth claims on every login ([658627b](https://github.com/kanso-labs/home-assistant-applications/commit/658627b53680422ffd0e6a7d90d4ca38a88bbc4f))

## [0.3.1](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v0.3.0...immich-v0.3.1) (2026-10-05)


### Dependencies

* update dependency postgresql-17-pgvector to v0.8.7-1.pgdg13+1 ([#540](https://github.com/kanso-labs/home-assistant-applications/issues/540)) ([211e90d](https://github.com/kanso-labs/home-assistant-applications/commit/211e90da60bccf6d377c08fc00d3a64d09420559))

## [0.3.0](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v0.2.0...immich-v0.3.0) (2026-10-02)


### Features

* **immich:** let other applications read the database ([#514](https://github.com/kanso-labs/home-assistant-applications/issues/514)) ([c916a0d](https://github.com/kanso-labs/home-assistant-applications/commit/c916a0ded7eeaa24f86836bf02054e262e8573d0))

## [0.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v0.1.0...immich-v0.2.0) (2026-09-29)


### Features

* **immich:** add Immich as an application ([#485](https://github.com/kanso-labs/home-assistant-applications/issues/485)) ([6b84cbc](https://github.com/kanso-labs/home-assistant-applications/commit/6b84cbcf95d5e4b4749a612974fe08362c48adda))

## [0.1.0]

### Added

- Initial release, running Immich v3.2.4 with PostgreSQL 17, VectorChord 1.1.1
  and Valkey 9.1.
