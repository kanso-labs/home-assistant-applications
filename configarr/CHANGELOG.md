# Changelog

All notable changes to this application are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.11.1](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.11.0...configarr-v1.11.1) (2026-12-29)


### Bug Fixes

* update dependency raydak-labs/configarr to v1.45.1 ([#1436](https://github.com/kanso-labs/home-assistant-applications/issues/1436)) ([9106205](https://github.com/kanso-labs/home-assistant-applications/commit/9106205a50031e3ce8cbc9968068632aee5519c4))


### Upstream changes

* **v1.45.1:** [**client:** refuse redirects to keep API keys on-origin (BlackDark)](https://github.com/raydak-labs/configarr/issues/703) ([9106205](https://github.com/kanso-labs/home-assistant-applications/commit/9106205a50031e3ce8cbc9968068632aee5519c4))


### Dependencies

* update home assistant base images ([#1438](https://github.com/kanso-labs/home-assistant-applications/issues/1438)) ([49f16a2](https://github.com/kanso-labs/home-assistant-applications/commit/49f16a272d74c86544ca522345916aa439017577))

## [1.11.0](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.10.1...configarr-v1.11.0) (2026-12-28)


### Features

* update dependency raydak-labs/configarr to v1.45.0 ([#1415](https://github.com/kanso-labs/home-assistant-applications/issues/1415)) ([be4b33b](https://github.com/kanso-labs/home-assistant-applications/commit/be4b33b88ab6e4aa0e9129c72c70eedd2a29c569))


### Upstream changes

* **v1.45.0:** [**import-lists:** add monitor, availability, and list sync config (BlackDark)](https://github.com/raydak-labs/configarr/issues/702) ([be4b33b](https://github.com/kanso-labs/home-assistant-applications/commit/be4b33b88ab6e4aa0e9129c72c70eedd2a29c569))
* **v1.45.0:** [**seerr:** retry media server library refresh after failed sync (BlackDark)](https://github.com/raydak-labs/configarr/issues/699) ([be4b33b](https://github.com/kanso-labs/home-assistant-applications/commit/be4b33b88ab6e4aa0e9129c72c70eedd2a29c569))

## [1.10.1](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.10.0...configarr-v1.10.1) (2026-12-26)


### Bug Fixes

* update dependency raydak-labs/configarr to v1.44.2 ([#1403](https://github.com/kanso-labs/home-assistant-applications/issues/1403)) ([dfb1e71](https://github.com/kanso-labs/home-assistant-applications/commit/dfb1e71a7140fb081b9a09a083fc50c969e01f6c))
* update dependency raydak-labs/configarr to v1.44.3 ([#1409](https://github.com/kanso-labs/home-assistant-applications/issues/1409)) ([91b524b](https://github.com/kanso-labs/home-assistant-applications/commit/91b524b3eb3b7727d0e3fc1d6e6250028412adf5))


### Upstream changes

* **v1.44.2:** [**nix:** build with a fixed pnpm major to stop hash mismatches (BlackDark) (a1a3e0e), refs](https://github.com/raydak-labs/configarr/issues/692) ([dfb1e71](https://github.com/kanso-labs/home-assistant-applications/commit/dfb1e71a7140fb081b9a09a083fc50c969e01f6c))
* **v1.44.3:** [remove dead code, duplicated branches and redundant tests (BlackDark)](https://github.com/raydak-labs/configarr/issues/695) ([91b524b](https://github.com/kanso-labs/home-assistant-applications/commit/91b524b3eb3b7727d0e3fc1d6e6250028412adf5))
* **v1.44.3:** [show all planned changes and the cause of load errors (BlackDark)](https://github.com/raydak-labs/configarr/issues/697) ([91b524b](https://github.com/kanso-labs/home-assistant-applications/commit/91b524b3eb3b7727d0e3fc1d6e6250028412adf5))

## [1.10.0](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.9.1...configarr-v1.10.0) (2026-12-24)


### Features

* update dependency raydak-labs/configarr to v1.44.0 ([#1399](https://github.com/kanso-labs/home-assistant-applications/issues/1399)) ([ebc3f14](https://github.com/kanso-labs/home-assistant-applications/commit/ebc3f14f9802305c35547f4a0f4f6301020562ff))


### Bug Fixes

* update dependency raydak-labs/configarr to v1.44.1 ([#1400](https://github.com/kanso-labs/home-assistant-applications/issues/1400)) ([8277758](https://github.com/kanso-labs/home-assistant-applications/commit/8277758b74e4185fe2263f85e890adbb7221d28c))


### Upstream changes

* **v1.44.0:** [**config:** apply settings of a cloned quality profile regardless of order](https://github.com/raydak-labs/configarr/commit/0f3165ded5b942113af72cba912886bdbe9657e4) ([ebc3f14](https://github.com/kanso-labs/home-assistant-applications/commit/ebc3f14f9802305c35547f4a0f4f6301020562ff))
* **v1.44.0:** [**config:** download a repeated template URL only once](https://github.com/raydak-labs/configarr/commit/49b37737074527f4e89bfc62433b532d179b444e) ([ebc3f14](https://github.com/kanso-labs/home-assistant-applications/commit/ebc3f14f9802305c35547f4a0f4f6301020562ff))
* **v1.44.0:** [**config:** keep renameQualityProfiles from changing other instances](https://github.com/raydak-labs/configarr/commit/599fe42174d68e6e8341409a27e9fcb2eb00ca19) ([ebc3f14](https://github.com/kanso-labs/home-assistant-applications/commit/ebc3f14f9802305c35547f4a0f4f6301020562ff))
* **v1.44.0:** [**config:** keep scores set for a cloned quality profile](https://github.com/raydak-labs/configarr/commit/85d914e290848b09a4503f62558a69335025016a) ([ebc3f14](https://github.com/kanso-labs/home-assistant-applications/commit/ebc3f14f9802305c35547f4a0f4f6301020562ff))
* **v1.44.0:** [**config:** rename the quality profile of an include](https://github.com/raydak-labs/configarr/commit/e42db228606d59a4f18cfd3ee6ca2ce29f2b1773) ([ebc3f14](https://github.com/kanso-labs/home-assistant-applications/commit/ebc3f14f9802305c35547f4a0f4f6301020562ff))
* **v1.44.0:** [**config:** share one download between all includes of a URL](https://github.com/raydak-labs/configarr/commit/d3333cea23382a077441cd079105e701277c1f72) ([ebc3f14](https://github.com/kanso-labs/home-assistant-applications/commit/ebc3f14f9802305c35547f4a0f4f6301020562ff))
* **v1.44.0:** [**config:** warn that a boolean delete_unmanaged_* does not enable cleanup](https://github.com/raydak-labs/configarr/issues/684) ([ebc3f14](https://github.com/kanso-labs/home-assistant-applications/commit/ebc3f14f9802305c35547f4a0f4f6301020562ff))
* **v1.44.1:** [**config:** never delete resources when an include cannot be loaded (BlackDark)](https://github.com/raydak-labs/configarr/issues/688) ([8277758](https://github.com/kanso-labs/home-assistant-applications/commit/8277758b74e4185fe2263f85e890adbb7221d28c))

## [1.9.1](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.9.0...configarr-v1.9.1) (2026-12-23)


### Bug Fixes

* update dependency raydak-labs/configarr to v1.43.1 ([#1388](https://github.com/kanso-labs/home-assistant-applications/issues/1388)) ([acca54d](https://github.com/kanso-labs/home-assistant-applications/commit/acca54dbf4534f0e42be4bda83bc62184f9ce06d))


### Upstream changes

* **v1.43.1:** [fail the instance when a download client change is rejected (5d48010), closes](https://github.com/raydak-labs/configarr/issues/678) ([acca54d](https://github.com/kanso-labs/home-assistant-applications/commit/acca54dbf4534f0e42be4bda83bc62184f9ce06d))
* **v1.43.1:** [respect log settings and write the diff file when a run stops early](https://github.com/raydak-labs/configarr/issues/680) ([acca54d](https://github.com/kanso-labs/home-assistant-applications/commit/acca54dbf4534f0e42be4bda83bc62184f9ce06d))

## [1.9.0](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.8.0...configarr-v1.9.0) (2026-12-18)


### Features

* update dependency raydak-labs/configarr to v1.42.0 ([#1356](https://github.com/kanso-labs/home-assistant-applications/issues/1356)) ([412b666](https://github.com/kanso-labs/home-assistant-applications/commit/412b666536ccb93462754e5922d2afed2c076282))
* update dependency raydak-labs/configarr to v1.43.0 ([#1366](https://github.com/kanso-labs/home-assistant-applications/issues/1366)) ([147ed2e](https://github.com/kanso-labs/home-assistant-applications/commit/147ed2ed72e182927af9a29f7221f9c01bec18bb))


### Upstream changes

* **v1.42.0:** [**seerr:** add experimental Seerr support](https://github.com/raydak-labs/configarr/issues/669) ([412b666](https://github.com/kanso-labs/home-assistant-applications/commit/412b666536ccb93462754e5922d2afed2c076282))
* **v1.43.0:** [redact HTTP error responses for download client requests](https://github.com/raydak-labs/configarr/issues/672) ([147ed2e](https://github.com/kanso-labs/home-assistant-applications/commit/147ed2ed72e182927af9a29f7221f9c01bec18bb))
* **v1.43.0:** [support sensitive_fields for download client redaction](https://github.com/raydak-labs/configarr/issues/673) ([147ed2e](https://github.com/kanso-labs/home-assistant-applications/commit/147ed2ed72e182927af9a29f7221f9c01bec18bb))

## [1.8.0](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.7.0...configarr-v1.8.0) (2026-11-29)


### Features

* update dependency raydak-labs/configarr to v1.41.1 ([#1194](https://github.com/kanso-labs/home-assistant-applications/issues/1194)) ([fe6a5db](https://github.com/kanso-labs/home-assistant-applications/commit/fe6a5db8f3c64da0bfb340541c49d179bf9629a7))


### Upstream changes

* **v1.41.0:** [**sonarr-v5:** support TRaSH quality_definition presets per quality profile](https://github.com/raydak-labs/configarr/issues/642) ([fe6a5db](https://github.com/kanso-labs/home-assistant-applications/commit/fe6a5db8f3c64da0bfb340541c49d179bf9629a7))
* **v1.41.1:** [**quality-profiles:** extract custom format score resolution](https://github.com/raydak-labs/configarr/commit/fae19fcabf82784ab7e7364b435dcb525431544c) ([fe6a5db](https://github.com/kanso-labs/home-assistant-applications/commit/fe6a5db8f3c64da0bfb340541c49d179bf9629a7))
* **v1.41.1:** [**quality-profiles:** only warn on TRaSH conflicts with non-zero scores](https://github.com/raydak-labs/configarr/commit/a4c72e4c37c2bf8c9082ea5aacf71a64464b94c1) ([fe6a5db](https://github.com/kanso-labs/home-assistant-applications/commit/fe6a5db8f3c64da0bfb340541c49d179bf9629a7))

## [1.7.0](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.6.4...configarr-v1.7.0) (2026-11-26)


### Features

* update dependency raydak-labs/configarr to v1.40.0 ([#1182](https://github.com/kanso-labs/home-assistant-applications/issues/1182)) ([318cf46](https://github.com/kanso-labs/home-assistant-applications/commit/318cf4656e8b10232188c86c14c4086c0e28758e))


### Upstream changes

* **v1.40.0:** [**chaptarr:** add media-typed Chaptarr support](https://github.com/raydak-labs/configarr/issues/635) ([318cf46](https://github.com/kanso-labs/home-assistant-applications/commit/318cf4656e8b10232188c86c14c4086c0e28758e))
* **v1.40.0:** [**chaptarr:** make Chaptarr standalone from Readarr](https://github.com/raydak-labs/configarr/issues/638) ([318cf46](https://github.com/kanso-labs/home-assistant-applications/commit/318cf4656e8b10232188c86c14c4086c0e28758e))
* **v1.40.0:** [manage host backup policy on every *arr](https://github.com/raydak-labs/configarr/issues/633) ([318cf46](https://github.com/kanso-labs/home-assistant-applications/commit/318cf4656e8b10232188c86c14c4086c0e28758e))

## [1.6.4](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.6.3...configarr-v1.6.4) (2026-11-25)


### Dependencies

* update home assistant base images ([#1149](https://github.com/kanso-labs/home-assistant-applications/issues/1149)) ([4768960](https://github.com/kanso-labs/home-assistant-applications/commit/4768960e80d2dc1e9c68c6315782b8502af88e32))

## [1.6.3](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.6.2...configarr-v1.6.3) (2026-11-17)


### Bug Fixes

* update dependency raydak-labs/configarr to v1.39.2 ([#1062](https://github.com/kanso-labs/home-assistant-applications/issues/1062)) ([c35255f](https://github.com/kanso-labs/home-assistant-applications/commit/c35255f3cca59a18a7336548a8b6d2c73d891610))


### Upstream changes

* **v1.39.2:** [**ci:** deploy documentation after release-please](https://github.com/raydak-labs/configarr/commit/b2dfae95418877cb95d2064e9b1853b5aa4586a0) ([c35255f](https://github.com/kanso-labs/home-assistant-applications/commit/c35255f3cca59a18a7336548a8b6d2c73d891610))
* **v1.39.2:** [**ci:** expand CLI release build metadata](https://github.com/raydak-labs/configarr/commit/43f20cdfddcbae00a7496a67fe23e95bcff2813f) ([c35255f](https://github.com/kanso-labs/home-assistant-applications/commit/c35255f3cca59a18a7336548a8b6d2c73d891610))
* **v1.39.2:** [**remotePaths:** accept UNC paths and normalize trailing separators](https://github.com/raydak-labs/configarr/issues/628) ([c35255f](https://github.com/kanso-labs/home-assistant-applications/commit/c35255f3cca59a18a7336548a8b6d2c73d891610))
* **v1.39.2:** [align download client secret updates with the configured values](https://github.com/raydak-labs/configarr/issues/627) ([c35255f](https://github.com/kanso-labs/home-assistant-applications/commit/c35255f3cca59a18a7336548a8b6d2c73d891610))
* **v1.39.2:** [keep quality profile groups, ids and cutoffs stable](https://github.com/raydak-labs/configarr/issues/626) ([c35255f](https://github.com/kanso-labs/home-assistant-applications/commit/c35255f3cca59a18a7336548a8b6d2c73d891610))
* **v1.39.2:** [simplify utilities and split large modules](https://github.com/raydak-labs/configarr/issues/629) ([c35255f](https://github.com/kanso-labs/home-assistant-applications/commit/c35255f3cca59a18a7336548a8b6d2c73d891610))

## [1.6.2](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.6.1...configarr-v1.6.2) (2026-11-06)


### Bug Fixes

* update dependency raydak-labs/configarr to v1.39.1 ([#980](https://github.com/kanso-labs/home-assistant-applications/issues/980)) ([a7b487b](https://github.com/kanso-labs/home-assistant-applications/commit/a7b487bb1773a87f4ef7cf5ea9558e0106575f55))


### Upstream changes

* **v1.39.1:** [install corepack in the Node 26 image](https://github.com/raydak-labs/configarr/issues/619) ([a7b487b](https://github.com/kanso-labs/home-assistant-applications/commit/a7b487bb1773a87f4ef7cf5ea9558e0106575f55))
* **v1.39.1:** [keep git clones when an insteadOf rewrite changes the remote URL](https://github.com/raydak-labs/configarr/commit/0ad21d892af4716f399b55444e3555b8ea44d188) ([a7b487b](https://github.com/kanso-labs/home-assistant-applications/commit/a7b487bb1773a87f4ef7cf5ea9558e0106575f55))
* **v1.39.1:** [move the run loop from index.ts to run.ts](https://github.com/raydak-labs/configarr/commit/b9f41d1053623d7e823cb79e0935fc645aa66695) ([a7b487b](https://github.com/kanso-labs/home-assistant-applications/commit/a7b487bb1773a87f4ef7cf5ea9558e0106575f55))
* **v1.39.1:** [write pretty logs synchronously](https://github.com/raydak-labs/configarr/commit/8ba36df211e863893a13c949acc680a057c10c8d) ([a7b487b](https://github.com/kanso-labs/home-assistant-applications/commit/a7b487bb1773a87f4ef7cf5ea9558e0106575f55))

## [1.6.1](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.6.0...configarr-v1.6.1) (2026-11-06)


### Dependencies

* update home assistant base images ([#976](https://github.com/kanso-labs/home-assistant-applications/issues/976)) ([5f2ec80](https://github.com/kanso-labs/home-assistant-applications/commit/5f2ec803f448bc342a49456c16a791e9f692e951))

## [1.6.0](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.5.1...configarr-v1.6.0) (2026-11-04)


### Features

* update dependency raydak-labs/configarr to v1.39.0 ([#955](https://github.com/kanso-labs/home-assistant-applications/issues/955)) ([8ff5c30](https://github.com/kanso-labs/home-assistant-applications/commit/8ff5c30c0b49b1c209e83bbdc3da770fc15f1d48))


### Upstream changes

* **v1.39.0:** [avoid cloning custom formats for new profiles](https://github.com/raydak-labs/configarr/issues/588) ([8ff5c30](https://github.com/kanso-labs/home-assistant-applications/commit/8ff5c30c0b49b1c209e83bbdc3da770fc15f1d48))
* **v1.39.0:** [detect changes in primitive arrays](https://github.com/raydak-labs/configarr/issues/587) ([8ff5c30](https://github.com/kanso-labs/home-assistant-applications/commit/8ff5c30c0b49b1c209e83bbdc3da770fc15f1d48))
* **v1.39.0:** [manage notification connections and global indexer settings (4733ff9), closes](https://github.com/raydak-labs/configarr/issues/590) ([8ff5c30](https://github.com/kanso-labs/home-assistant-applications/commit/8ff5c30c0b49b1c209e83bbdc3da770fc15f1d48))
* **v1.39.0:** [push download client secrets only when the stored one fails](https://github.com/raydak-labs/configarr/issues/593) ([8ff5c30](https://github.com/kanso-labs/home-assistant-applications/commit/8ff5c30c0b49b1c209e83bbdc3da770fc15f1d48))
* **v1.39.0:** [share download client cleanup decisions](https://github.com/raydak-labs/configarr/commit/060c6a1a9f5d9c6ec6a175939bc43841f9d2d485) ([8ff5c30](https://github.com/kanso-labs/home-assistant-applications/commit/8ff5c30c0b49b1c209e83bbdc3da770fc15f1d48))
* **v1.39.0:** [share template custom format normalization](https://github.com/raydak-labs/configarr/issues/585) ([8ff5c30](https://github.com/kanso-labs/home-assistant-applications/commit/8ff5c30c0b49b1c209e83bbdc3da770fc15f1d48))
* **v1.39.0:** [sync General authentication and TLS settings](https://github.com/raydak-labs/configarr/commit/f0fd8c0da13c07c8754d81979150f93258241aeb) ([8ff5c30](https://github.com/kanso-labs/home-assistant-applications/commit/8ff5c30c0b49b1c209e83bbdc3da770fc15f1d48))
* **v1.39.0:** [sync metadata generation settings](https://github.com/raydak-labs/configarr/commit/43e401bdb5aa6d1831eae41af3b1cfa2a37aa43c) ([8ff5c30](https://github.com/kanso-labs/home-assistant-applications/commit/8ff5c30c0b49b1c209e83bbdc3da770fc15f1d48))
* **v1.39.0:** [sync settings for existing media indexers](https://github.com/raydak-labs/configarr/issues/583) ([8ff5c30](https://github.com/kanso-labs/home-assistant-applications/commit/8ff5c30c0b49b1c209e83bbdc3da770fc15f1d48))
* **v1.39.0:** [sync Whisparr general settings](https://github.com/raydak-labs/configarr/commit/45b46e15bf1ab30cdced8a7263f3c67efcf12d54) ([8ff5c30](https://github.com/kanso-labs/home-assistant-applications/commit/8ff5c30c0b49b1c209e83bbdc3da770fc15f1d48))
* **v1.39.0:** [synchronize Radarr and Sonarr import lists](https://github.com/raydak-labs/configarr/commit/39580d9e8ecc7b6490a3236bd79544166b5ec988) ([8ff5c30](https://github.com/kanso-labs/home-assistant-applications/commit/8ff5c30c0b49b1c209e83bbdc3da770fc15f1d48))
* **v1.39.0:** [validate metadata before synchronization](https://github.com/raydak-labs/configarr/commit/f0ead24a199b61f4655ed8121c1decb3c5af1849) ([8ff5c30](https://github.com/kanso-labs/home-assistant-applications/commit/8ff5c30c0b49b1c209e83bbdc3da770fc15f1d48))

## [1.5.1](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.5.0...configarr-v1.5.1) (2026-10-28)


### Dependencies

* update home assistant base images ([#903](https://github.com/kanso-labs/home-assistant-applications/issues/903)) ([52aeb10](https://github.com/kanso-labs/home-assistant-applications/commit/52aeb1093dd34c03a25d6be2ae74e8aa0739e673))

## [1.5.0](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.4.0...configarr-v1.5.0) (2026-10-27)


### Features

* update dependency raydak-labs/configarr to v1.38.0 ([#898](https://github.com/kanso-labs/home-assistant-applications/issues/898)) ([896c328](https://github.com/kanso-labs/home-assistant-applications/commit/896c328b2b0148b3e9417efef65c9010a63b18d3))


### Upstream changes

* **v1.38.0:** [**deps:** update dependencies (non-major)](https://github.com/raydak-labs/configarr/issues/577) ([896c328](https://github.com/kanso-labs/home-assistant-applications/commit/896c328b2b0148b3e9417efef65c9010a63b18d3))
* **v1.38.0:** [add Radarr v7 support](https://github.com/raydak-labs/configarr/issues/572) ([896c328](https://github.com/kanso-labs/home-assistant-applications/commit/896c328b2b0148b3e9417efef65c9010a63b18d3))


### Dependencies

* update home assistant base images ([#895](https://github.com/kanso-labs/home-assistant-applications/issues/895)) ([2e56129](https://github.com/kanso-labs/home-assistant-applications/commit/2e56129b54b52a90c7b6451271e7652b13427f6d))

## [1.4.0](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.3.0...configarr-v1.4.0) (2026-10-25)


### Features

* update dependency raydak-labs/configarr to v1.37.0 ([#880](https://github.com/kanso-labs/home-assistant-applications/issues/880)) ([e0b83b9](https://github.com/kanso-labs/home-assistant-applications/commit/e0b83b97dac3b669867570820eb54bfaaad299b5))


### Upstream changes

* **v1.37.0:** [add JSON Log Format Support](https://github.com/raydak-labs/configarr/issues/570) ([e0b83b9](https://github.com/kanso-labs/home-assistant-applications/commit/e0b83b97dac3b669867570820eb54bfaaad299b5))

## [1.3.0](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.2.3...configarr-v1.3.0) (2026-10-23)


### Features

* update dependency raydak-labs/configarr to v1.36.0 ([#869](https://github.com/kanso-labs/home-assistant-applications/issues/869)) ([1502319](https://github.com/kanso-labs/home-assistant-applications/commit/150231937d3491f1e66bedd8e509a3e09798f18e))


### Upstream changes

* **v1.36.0:** [support TRaSH profile quality sizes for Sonarr v5](https://github.com/raydak-labs/configarr/issues/565) ([1502319](https://github.com/kanso-labs/home-assistant-applications/commit/150231937d3491f1e66bedd8e509a3e09798f18e))

## [1.2.3](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.2.2...configarr-v1.2.3) (2026-10-22)


### Dependencies

* update home assistant base images ([#862](https://github.com/kanso-labs/home-assistant-applications/issues/862)) ([27cd3d7](https://github.com/kanso-labs/home-assistant-applications/commit/27cd3d7a8a69b41003cecd79e5bd19e1fe9caacb))

## [1.2.2](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.2.1...configarr-v1.2.2) (2026-10-20)


### Dependencies

* pin dependencies ([#807](https://github.com/kanso-labs/home-assistant-applications/issues/807)) ([e0dcf16](https://github.com/kanso-labs/home-assistant-applications/commit/e0dcf16b1da605e23394313d9f5e5143f8f6a6f5))

## [1.2.1](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.2.0...configarr-v1.2.1) (2026-10-18)


### Bug Fixes

* **configarr:** seed the internal Sonarr and Radarr hostnames ([#750](https://github.com/kanso-labs/home-assistant-applications/issues/750)) ([1e6bcac](https://github.com/kanso-labs/home-assistant-applications/commit/1e6bcacfb3e8c5c8b436eec65272ee6c1a7ab9bc))

## [1.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.1.4...configarr-v1.2.0) (2026-10-13)


### Features

* update dependency raydak-labs/configarr to v1.35.0 ([#626](https://github.com/kanso-labs/home-assistant-applications/issues/626)) ([4e511aa](https://github.com/kanso-labs/home-assistant-applications/commit/4e511aa8aaac24d9911d5ef6cde311c837bfbcf9))


### Upstream changes

* **v1.35.0:** [add sonarr v5 support](https://github.com/raydak-labs/configarr/issues/564) ([4e511aa](https://github.com/kanso-labs/home-assistant-applications/commit/4e511aa8aaac24d9911d5ef6cde311c837bfbcf9))

## [1.1.4](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.1.3...configarr-v1.1.4) (2026-10-08)


### Bug Fixes

* update dependency raydak-labs/configarr to v1.34.1 ([#563](https://github.com/kanso-labs/home-assistant-applications/issues/563)) ([789ed5e](https://github.com/kanso-labs/home-assistant-applications/commit/789ed5e85f556ff1e6595d591db2bb65e180ef52))


### Upstream changes

* **v1.34.1:** [build pinned Nix releases from the tagged revision](https://github.com/raydak-labs/configarr/issues/560) ([789ed5e](https://github.com/kanso-labs/home-assistant-applications/commit/789ed5e85f556ff1e6595d591db2bb65e180ef52))
* **v1.34.1:** [match Prowlarr fields ignoring case and underscores](https://github.com/raydak-labs/configarr/issues/562) ([789ed5e](https://github.com/kanso-labs/home-assistant-applications/commit/789ed5e85f556ff1e6595d591db2bb65e180ef52))

## [1.1.3](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.1.2...configarr-v1.1.3) (2026-10-04)


### Bug Fixes

* update dependency raydak-labs/configarr to v1.34.0 ([#530](https://github.com/kanso-labs/home-assistant-applications/issues/530)) ([fa56543](https://github.com/kanso-labs/home-assistant-applications/commit/fa56543ceca28961a90e408a61e222d4c462d7db))


### Upstream changes

* **v1.34.0:** [bind media feature syncs to per-*arr client contracts](https://github.com/raydak-labs/configarr/issues/555) ([fa56543](https://github.com/kanso-labs/home-assistant-applications/commit/fa56543ceca28961a90e408a61e222d4c462d7db))
* **v1.34.0:** [drop unreachable helpers and superseded merge pass](https://github.com/raydak-labs/configarr/issues/556) ([fa56543](https://github.com/kanso-labs/home-assistant-applications/commit/fa56543ceca28961a90e408a61e222d4c462d7db))
* **v1.34.0:** [dry run showed fake tag ids for not-yet-created tags](https://github.com/raydak-labs/configarr/commit/c0fd3544a74ac149721c4437da7fee13115a3d85) ([fa56543](https://github.com/kanso-labs/home-assistant-applications/commit/fa56543ceca28961a90e408a61e222d4c462d7db))
* **v1.34.0:** [propagate download-client pipeline failures instead of exiting 0](https://github.com/raydak-labs/configarr/commit/db7f7642f243918f7dae82221bcf9d97f9b2b173) ([fa56543](https://github.com/kanso-labs/home-assistant-applications/commit/fa56543ceca28961a90e408a61e222d4c462d7db))
* **v1.34.0:** [show *arr error body in API error messages](https://github.com/raydak-labs/configarr/issues/549) ([fa56543](https://github.com/kanso-labs/home-assistant-applications/commit/fa56543ceca28961a90e408a61e222d4c462d7db))
* **v1.34.0:** [stop creating Lidarr/Readarr tags during dry runs](https://github.com/raydak-labs/configarr/commit/35dc12048a3c3548c893181493ad846b662e2c7f) ([fa56543](https://github.com/kanso-labs/home-assistant-applications/commit/fa56543ceca28961a90e408a61e222d4c462d7db))
* **v1.34.0:** [stop dry runs from creating missing download client tags](https://github.com/raydak-labs/configarr/commit/cf0fef517df01d9916aefb69f17656f039a6092c) ([fa56543](https://github.com/kanso-labs/home-assistant-applications/commit/fa56543ceca28961a90e408a61e222d4c462d7db))
* **v1.34.0:** [stop leaking download client secrets into logs and diff reports](https://github.com/raydak-labs/configarr/issues/550) ([fa56543](https://github.com/kanso-labs/home-assistant-applications/commit/fa56543ceca28961a90e408a61e222d4c462d7db))
* **v1.34.0:** [unify tag handling and add tags/delete_unmanaged_tags config for all *arrs](https://github.com/raydak-labs/configarr/issues/548) ([fa56543](https://github.com/kanso-labs/home-assistant-applications/commit/fa56543ceca28961a90e408a61e222d4c462d7db))

## [1.1.2](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.1.1...configarr-v1.1.2) (2026-09-29)


### Bug Fixes

* update dependency raydak-labs/configarr to v1.33.0 ([#484](https://github.com/kanso-labs/home-assistant-applications/issues/484)) ([3a0a4d9](https://github.com/kanso-labs/home-assistant-applications/commit/3a0a4d9abf2393fbf256c624d6ebc674163049cb))


### Upstream changes

* **v1.33.0:** [**nix:** correct pnpmDeps hash for 1.32.0](https://github.com/raydak-labs/configarr/commit/153cd10bf046aef9cc1d574865966dc6c57f2bc2) ([3a0a4d9](https://github.com/kanso-labs/home-assistant-applications/commit/3a0a4d9abf2393fbf256c624d6ebc674163049cb))
* **v1.33.0:** [**prowlarr:** drop deprecated app_profile alias (soft-breaking)](https://github.com/raydak-labs/configarr/commit/d044d31450ea4d93f2ae8b53aec1a0bf0149959a) ([3a0a4d9](https://github.com/kanso-labs/home-assistant-applications/commit/3a0a4d9abf2393fbf256c624d6ebc674163049cb))
* **v1.33.0:** [count skipped download clients as failed changes](https://github.com/raydak-labs/configarr/commit/40eaae01703613b3721b26f5f24c82230ae73f71) ([3a0a4d9](https://github.com/kanso-labs/home-assistant-applications/commit/3a0a4d9abf2393fbf256c624d6ebc674163049cb))
* **v1.33.0:** [delete unmanaged Prowlarr resources after their dependents](https://github.com/raydak-labs/configarr/commit/cb28f5e00fb504b314d25d6a7da60f2e44f0f148) ([3a0a4d9](https://github.com/kanso-labs/home-assistant-applications/commit/3a0a4d9abf2393fbf256c624d6ebc674163049cb))
* **v1.33.0:** [enforce configuration validation](https://github.com/raydak-labs/configarr/issues/509) ([3a0a4d9](https://github.com/kanso-labs/home-assistant-applications/commit/3a0a4d9abf2393fbf256c624d6ebc674163049cb))
* **v1.33.0:** [persist disabled *arr providers without connection tests](https://github.com/raydak-labs/configarr/commit/4131e71ee19abe099497ff0d0738337e8db0e0d6) ([3a0a4d9](https://github.com/kanso-labs/home-assistant-applications/commit/3a0a4d9abf2393fbf256c624d6ebc674163049cb))
* **v1.33.0:** [support release profiles](https://github.com/raydak-labs/configarr/issues/542) ([3a0a4d9](https://github.com/kanso-labs/home-assistant-applications/commit/3a0a4d9abf2393fbf256c624d6ebc674163049cb))

## [1.1.1](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.1.0...configarr-v1.1.1) (2026-09-17)


### Bug Fixes

* update dependency raydak-labs/configarr to v1.32.0 ([#355](https://github.com/kanso-labs/home-assistant-applications/issues/355)) ([2c447e6](https://github.com/kanso-labs/home-assistant-applications/commit/2c447e6f3155840c0fe8aebeab9a5b333434e05f))


### Upstream changes

* **v1.32.0:** [**prowlarr:** add sync profile support](https://github.com/raydak-labs/configarr/commit/d5632ddc5ed84cfebfc94e27f82fa9e66b368184) ([2c447e6](https://github.com/kanso-labs/home-assistant-applications/commit/2c447e6f3155840c0fe8aebeab9a5b333434e05f))
* **v1.32.0:** [**prowlarr:** exclude profiles pending deletion from the dry-run handoff](https://github.com/raydak-labs/configarr/commit/0452ab5445cd665df089e932b9c99170f6c3d8a5) ([2c447e6](https://github.com/kanso-labs/home-assistant-applications/commit/2c447e6f3155840c0fe8aebeab9a5b333434e05f))
* **v1.32.0:** [**prowlarr:** keep unmanaged server props when updating a resource](https://github.com/raydak-labs/configarr/commit/0e8da70195fe28640bf21ca150ba51fbfc59dceb) ([2c447e6](https://github.com/kanso-labs/home-assistant-applications/commit/2c447e6f3155840c0fe8aebeab9a5b333434e05f))
* **v1.32.0:** [**prowlarr:** stop dry run creating tags](https://github.com/raydak-labs/configarr/commit/dbf7ff7cc68b5ecb8dfb026165e8d9ffbdebf323) ([2c447e6](https://github.com/kanso-labs/home-assistant-applications/commit/2c447e6f3155840c0fe8aebeab9a5b333434e05f))
* **v1.32.0:** [chown Whisparr's library folder to the container's runtime user](https://github.com/raydak-labs/configarr/commit/d542c813d37b737c888205975650cb7cd88941b4) ([2c447e6](https://github.com/kanso-labs/home-assistant-applications/commit/2c447e6f3155840c0fe8aebeab9a5b333434e05f))
* **v1.32.0:** [refresh quality-profile cache before Lidarr/Readarr root folders sync](https://github.com/raydak-labs/configarr/commit/28ccc1579b75839cc003904d775457ee27cd6d17) ([2c447e6](https://github.com/kanso-labs/home-assistant-applications/commit/2c447e6f3155840c0fe8aebeab9a5b333434e05f))
* **v1.32.0:** [replace unified client with typed per-arr clients and syncers](https://github.com/raydak-labs/configarr/commit/1518cc869e4ab828ecaa6184474aabc6f1493e43) ([2c447e6](https://github.com/kanso-labs/home-assistant-applications/commit/2c447e6f3155840c0fe8aebeab9a5b333434e05f))
* **v1.32.0:** [stop reporting Prowlarr's indexer-sync trigger as a config change](https://github.com/raydak-labs/configarr/commit/a1d682805b3ad49f6e4a0cbd8405d24d212f0523) ([2c447e6](https://github.com/kanso-labs/home-assistant-applications/commit/2c447e6f3155840c0fe8aebeab9a5b333434e05f))

## [1.1.0](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.0.0...configarr-v1.1.0) (2026-09-16)


### Features

* **configarr:** add Configarr as an application ([#345](https://github.com/kanso-labs/home-assistant-applications/issues/345)) ([8894405](https://github.com/kanso-labs/home-assistant-applications/commit/88944055451cceba76766ef46c68c1486ed975dd))

## [1.0.0]

### Added

- Initial release, running Configarr 1.31.0.
