# Changelog

All notable changes to this application are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.9](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.2.8...nginx-proxy-manager-v1.2.9) (2026-12-29)


### Dependencies

* update home assistant base images ([#1438](https://github.com/kanso-labs/home-assistant-applications/issues/1438)) ([49f16a2](https://github.com/kanso-labs/home-assistant-applications/commit/49f16a272d74c86544ca522345916aa439017577))

## [1.2.8](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.2.7...nginx-proxy-manager-v1.2.8) (2026-12-18)


### Dependencies

* update dependency certbot to v5.12.1 ([#1358](https://github.com/kanso-labs/home-assistant-applications/issues/1358)) ([1b6e069](https://github.com/kanso-labs/home-assistant-applications/commit/1b6e069b87bd99ffa7597910184e1c66de71958b))

## [1.2.7](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.2.6...nginx-proxy-manager-v1.2.7) (2026-12-17)


### Dependencies

* update dependency certbot to v5.12.0 ([#1339](https://github.com/kanso-labs/home-assistant-applications/issues/1339)) ([71744c5](https://github.com/kanso-labs/home-assistant-applications/commit/71744c515a8e2b221454a0aca59543c63af68b4c))

## [1.2.6](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.2.5...nginx-proxy-manager-v1.2.6) (2026-12-09)


### Dependencies

* update dependency nginx to v1.31.11-1~trixie ([#1302](https://github.com/kanso-labs/home-assistant-applications/issues/1302)) ([2a09e73](https://github.com/kanso-labs/home-assistant-applications/commit/2a09e73e4a1b37920fb6b961e189795536c8c2c2))

## [1.2.5](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.2.4...nginx-proxy-manager-v1.2.5) (2026-12-09)


### Dependencies

* update dependency certbot to v5.11.0 ([#1291](https://github.com/kanso-labs/home-assistant-applications/issues/1291)) ([321337b](https://github.com/kanso-labs/home-assistant-applications/commit/321337bfc40907b3674e2c95e75f706b922f9fc2))
* update dependency nodejs to v22.24.0-1nodesource1 ([#1300](https://github.com/kanso-labs/home-assistant-applications/issues/1300)) ([2e227e2](https://github.com/kanso-labs/home-assistant-applications/commit/2e227e28d8299a0d7cd81ee94aed6107f1ecf379))

## [1.2.4](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.2.3...nginx-proxy-manager-v1.2.4) (2026-11-25)


### Dependencies

* update home assistant base images ([#1149](https://github.com/kanso-labs/home-assistant-applications/issues/1149)) ([4768960](https://github.com/kanso-labs/home-assistant-applications/commit/4768960e80d2dc1e9c68c6315782b8502af88e32))

## [1.2.3](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.2.2...nginx-proxy-manager-v1.2.3) (2026-11-23)


### Dependencies

* update dependency nginx to v1.31.10-1~trixie ([#1121](https://github.com/kanso-labs/home-assistant-applications/issues/1121)) ([9cf4f4f](https://github.com/kanso-labs/home-assistant-applications/commit/9cf4f4f84f4c8cfcaac11fff8963d62bea89f02f))

## [1.2.2](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.2.1...nginx-proxy-manager-v1.2.2) (2026-11-19)


### Bug Fixes

* update dependency nginxproxymanager/nginx-proxy-manager to v2.17.1 ([#1085](https://github.com/kanso-labs/home-assistant-applications/issues/1085)) ([19b0aa5](https://github.com/kanso-labs/home-assistant-applications/commit/19b0aa57fc5c103b58253cb246b5b5141931028f))


### Upstream changes

* **v2.17.1:** [jc21/nginx-proxy-manager:2.17.1](https://hub.docker.com/layers/jc21/nginx-proxy-manager/2.17.1/images/sha256-ddccef5311d962ce733bc3439f9efdc11f167888804e60c5912f8a37ecdc5d52) ([19b0aa5](https://github.com/kanso-labs/home-assistant-applications/commit/19b0aa57fc5c103b58253cb246b5b5141931028f))
* **v2.17.1:** [jc21/nginx-proxy-manager:2](https://hub.docker.com/layers/jc21/nginx-proxy-manager/2/images/sha256-ddccef5311d962ce733bc3439f9efdc11f167888804e60c5912f8a37ecdc5d52) ([19b0aa5](https://github.com/kanso-labs/home-assistant-applications/commit/19b0aa57fc5c103b58253cb246b5b5141931028f))
* **v2.17.1:** [jc21/nginx-proxy-manager:latest](https://hub.docker.com/layers/jc21/nginx-proxy-manager/latest/images/sha256-ddccef5311d962ce733bc3439f9efdc11f167888804e60c5912f8a37ecdc5d52) ([19b0aa5](https://github.com/kanso-labs/home-assistant-applications/commit/19b0aa57fc5c103b58253cb246b5b5141931028f))
* **v2.17.1:** [Uses updated base OpenResty image with nginx2root backported fixes (thanks TKlerx)](https://nginx2root.com/) ([19b0aa5](https://github.com/kanso-labs/home-assistant-applications/commit/19b0aa57fc5c103b58253cb246b5b5141931028f))
* **v2.17.1:** Fix: SSL toggles reset to off when requesting a new certificate on host creation (thanks adman234) ([19b0aa5](https://github.com/kanso-labs/home-assistant-applications/commit/19b0aa57fc5c103b58253cb246b5b5141931028f))
* **v2.17.1:** Moved nginx variables to their own include file, re-added `forward_host` variable (thanks Dv2Corn) ([19b0aa5](https://github.com/kanso-labs/home-assistant-applications/commit/19b0aa57fc5c103b58253cb246b5b5141931028f))

## [1.2.1](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.2.0...nginx-proxy-manager-v1.2.1) (2026-11-18)


### Dependencies

* update dependency nginx to v1.31.9-1~trixie ([#1075](https://github.com/kanso-labs/home-assistant-applications/issues/1075)) ([b602122](https://github.com/kanso-labs/home-assistant-applications/commit/b6021229768f8b19dcd802dccd4f188b8106393f))

## [1.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.1.12...nginx-proxy-manager-v1.2.0) (2026-11-12)


### Features

* update dependency nginxproxymanager/nginx-proxy-manager to v2.17.0 ([#1031](https://github.com/kanso-labs/home-assistant-applications/issues/1031)) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))


### Upstream changes

* **v2.17.0:** [jc21/nginx-proxy-manager:2.17.0](https://hub.docker.com/layers/jc21/nginx-proxy-manager/2.17.0/images/sha256-577fe4e54c99309ed7a3a998b8e1c3a8e01c0f600c538582b8a0ff5986c270ba) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** [jc21/nginx-proxy-manager:2](https://hub.docker.com/layers/jc21/nginx-proxy-manager/2/images/sha256-577fe4e54c99309ed7a3a998b8e1c3a8e01c0f600c538582b8a0ff5986c270ba) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** [jc21/nginx-proxy-manager:latest](https://hub.docker.com/layers/jc21/nginx-proxy-manager/latest/images/sha256-577fe4e54c99309ed7a3a998b8e1c3a8e01c0f600c538582b8a0ff5986c270ba) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** 🇫🇷 Updated french translations (thanks Alexis-Loskoutoff) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** 🇳🇱 Updated Netherlands locale (thanks Stephan-P) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** 🇹🇼 Add Traditional Chinese (Taiwan) translation (thanks occultsound) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** 🇻🇳 Updated Vietnamese locale (thanks nglinh28) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Add certbot plugin for Scaleway DNS (thanks seaeagle1) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Added ip-projects certbot definitions (thanks capitain-schos) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Apply the HSTS sub-domains setting per host (thanks Juice-de-Orange) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Backend: refresh yarn.lock within the declared ranges (fixes 15 of 16 advisories, incl. body-parser DoS) (thanks mikeyhenein) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Changed target plugin for Beget (thanks l1n-x) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Don't start IP ranges renewal timer when fetching is disabled (thanks PrassanthVG) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Fix access list rules and SSL missing from re-rendered host configs ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Fix authentication oracle (thanks Alexis-Loskoutoff) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Fix nginx reload after certificate renewal (thanks Waterman1997) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** fix: omit certificate_key from certificate API responses (thanks Amitind) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** fix: only chown /data/keys.json if necessary (thanks xJayMorex) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Frontend tests: disable Node's built-in localStorage so vitest works on Node 25+ (thanks mikeyhenein) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Frontend: refresh dependencies (thanks mikeyhenein) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Preserve client ports in forwarded Host headers (thanks lennondotw) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Preserve hostname keys in HTTP certificate test results (thanks hafizahmedzia) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Prevent data loss when dismissing unsaved forms (thanks mirfalltnixein) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Rate limit auth endpoints and scope user proxy host permissions (thanks auzcoder) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Reject unknown keys in PUT /api/users/:id/permissions (an extra key crashes the backend) (thanks mikeyhenein) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Remove a certificate's certbot files on delete even when revoking fails (thanks mikeyhenein) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Require authentication to validate certificates (thanks Alexis-Loskoutoff) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Rremove stale nginx pid file before starting nginx (thanks Rip-07) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** s6-overlay 3.2.3.2 (thanks mikeyhenein) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Show certbot's failure reason in the UI instead of "Internal Error" (thanks mikeyhenein) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Show certificate details in host tables (thanks SebZar) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Skip propagation seconds option for Route 53 DNS challenge (thanks junkerderprovinz) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Update Akamai Edge DNS plugin and credentials for v0.3.0 (thanks jeezat) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Update dns-multi plugin version to 5.6.0 (thanks wikrie) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Update Hetzner certbot plugin to v4.0.0 (thanks lsr0) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Update infomaniak certbot plugin to 0.3.3 (thanks Alexis-Loskoutoff) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Update Korean translation (thanks StopDragon) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Update package name and version for Baidu DNS plugin (thanks chenghaopeng) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))
* **v2.17.0:** Updated Add missing German (de) and Italian (it) translations (thanks Juice-de-Orange) ([41649fd](https://github.com/kanso-labs/home-assistant-applications/commit/41649fdd76aabafefddf3f9ff76978a012b32524))

## [1.1.12](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.1.11...nginx-proxy-manager-v1.1.12) (2026-11-11)


### Dependencies

* update dependency nodejs to v22.23.5-1nodesource1 ([#1020](https://github.com/kanso-labs/home-assistant-applications/issues/1020)) ([cf9de9f](https://github.com/kanso-labs/home-assistant-applications/commit/cf9de9f1625b744f5866bb0b202b4871ffeb0181))

## [1.1.11](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.1.10...nginx-proxy-manager-v1.1.11) (2026-11-11)


### Dependencies

* update dependency certbot to v5.10.0 ([#1012](https://github.com/kanso-labs/home-assistant-applications/issues/1012)) ([f19bbef](https://github.com/kanso-labs/home-assistant-applications/commit/f19bbef96bd3b7aa780237e19e549072f2f03496))

## [1.1.10](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.1.9...nginx-proxy-manager-v1.1.10) (2026-11-06)


### Dependencies

* update home assistant base images ([#976](https://github.com/kanso-labs/home-assistant-applications/issues/976)) ([5f2ec80](https://github.com/kanso-labs/home-assistant-applications/commit/5f2ec803f448bc342a49456c16a791e9f692e951))

## [1.1.9](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.1.8...nginx-proxy-manager-v1.1.9) (2026-10-30)


### Dependencies

* update dependency certbot to v5.9.0 ([#929](https://github.com/kanso-labs/home-assistant-applications/issues/929)) ([92e2067](https://github.com/kanso-labs/home-assistant-applications/commit/92e206780419a693c804dd43159d513510f8afb6))

## [1.1.8](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.1.7...nginx-proxy-manager-v1.1.8) (2026-10-28)


### Dependencies

* update home assistant base images ([#903](https://github.com/kanso-labs/home-assistant-applications/issues/903)) ([52aeb10](https://github.com/kanso-labs/home-assistant-applications/commit/52aeb1093dd34c03a25d6be2ae74e8aa0739e673))

## [1.1.7](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.1.6...nginx-proxy-manager-v1.1.7) (2026-10-27)


### Dependencies

* update home assistant base images ([#895](https://github.com/kanso-labs/home-assistant-applications/issues/895)) ([2e56129](https://github.com/kanso-labs/home-assistant-applications/commit/2e56129b54b52a90c7b6451271e7652b13427f6d))

## [1.1.6](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.1.5...nginx-proxy-manager-v1.1.6) (2026-10-22)


### Dependencies

* update home assistant base images ([#862](https://github.com/kanso-labs/home-assistant-applications/issues/862)) ([27cd3d7](https://github.com/kanso-labs/home-assistant-applications/commit/27cd3d7a8a69b41003cecd79e5bd19e1fe9caacb))

## [1.1.5](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.1.4...nginx-proxy-manager-v1.1.5) (2026-10-21)


### Dependencies

* update dependency nginx to v1.31.8-1~trixie ([#858](https://github.com/kanso-labs/home-assistant-applications/issues/858)) ([3e74726](https://github.com/kanso-labs/home-assistant-applications/commit/3e747268ead0b6df0d681fc3dbe82410c3c35820))
* update dependency nodejs to v22.23.4-1nodesource1 ([#851](https://github.com/kanso-labs/home-assistant-applications/issues/851)) ([7d7c41e](https://github.com/kanso-labs/home-assistant-applications/commit/7d7c41ec2977e5200b3eb65726156ffe8231c412))

## [1.1.4](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.1.3...nginx-proxy-manager-v1.1.4) (2026-10-20)


### Dependencies

* pin dependencies ([#807](https://github.com/kanso-labs/home-assistant-applications/issues/807)) ([e0dcf16](https://github.com/kanso-labs/home-assistant-applications/commit/e0dcf16b1da605e23394313d9f5e5143f8f6a6f5))

## [1.1.3](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.1.2...nginx-proxy-manager-v1.1.3) (2026-10-18)


### Bug Fixes

* **nginx-proxy-manager:** add a health check so a hung proxy can be restarted ([#759](https://github.com/kanso-labs/home-assistant-applications/issues/759)) ([6232fc0](https://github.com/kanso-labs/home-assistant-applications/commit/6232fc06493808d57db4442d4ab8337a19cec021))

## [1.1.2](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.1.1...nginx-proxy-manager-v1.1.2) (2026-10-17)


### Bug Fixes

* **nginx-proxy-manager:** update nginx to 1.31.7 and keep it current ([#698](https://github.com/kanso-labs/home-assistant-applications/issues/698)) ([f0611d2](https://github.com/kanso-labs/home-assistant-applications/commit/f0611d2c36d38c1cbf6a500a8ff0c29e4596653b))

## [1.1.1](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.1.0...nginx-proxy-manager-v1.1.1) (2026-09-24)


### Bug Fixes

* update dependency nginxproxymanager/nginx-proxy-manager to v2.16.0 ([#422](https://github.com/kanso-labs/home-assistant-applications/issues/422)) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))


### Upstream changes

* **v2.16.0:** [jc21/nginx-proxy-manager:2.16.0](https://hub.docker.com/layers/jc21/nginx-proxy-manager/2.16.0/images/sha256-57d85bffc776c01909c7b24e127a69a72b7d8c75d387e6cb26c762978fc43e4c) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** [jc21/nginx-proxy-manager:2](https://hub.docker.com/layers/jc21/nginx-proxy-manager/2/images/sha256-57d85bffc776c01909c7b24e127a69a72b7d8c75d387e6cb26c762978fc43e4c) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** [jc21/nginx-proxy-manager:latest](https://hub.docker.com/layers/jc21/nginx-proxy-manager/latest/images/sha256-57d85bffc776c01909c7b24e127a69a72b7d8c75d387e6cb26c762978fc43e4c) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** 🇦🇿 Add Azerbaijani locale (thanks jamalkamaladdin) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** 🇩🇪 Updated German locale (thanks CallMeLeon167) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** 🇪🇪 Updated Estonian locale (thanks siimaarmaa) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** 🇮🇷 Add Persian locale (thanks zalaghi) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** 🇹🇷 Updated Turkish locale (thanks qwist1233-cpu) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** 🇺🇦 Add Ukrainian locale (thanks tapacko88) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Add a Logs viewer to the UI (thanks carlosalbertorg) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Add LWS DNS certbot plugin (thanks zergflag) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Add reuseport to improve performance and reduce packet drops (thanks 7heMech) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Add Tencent Cloud EdgeOne DNS certbot plugin (thanks hurole) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Changed order of escape to prevent RCE (thanks Yasha-ops) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Collapse custom locations into a filterable list (thanks fatihemre) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Fix config changes not taking effect (thanks vgoer) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Fix Insufficient private key permissions (thanks vgoer) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Fix missing new on PermissionError so denied requests return 403, not 404 (thanks timothestoifl24) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Fix streams bracket IPv6 forward host for valid nginx upstream (thanks addielaruee) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Fix Tencent Cloud apex and wildcard certificate issuance (thanks xzy103) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Fixed Estonian flag bug (thanks quokkawiki) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Invalidate tokens issued before a password change (thanks jmrplens) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Keep the failed nginx config as a .conf.err file (thanks vzagorovskiy) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Per-path access lists in Proxy Host modal (thanks drakhaw) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Redirect authenticated login visits to dashboard (thanks hulkbig) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Remove broken sorting from Audit Logs (thanks 12LuA) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Remove DNS provider credentials from disk after certbot runs (thanks shawnhank) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Update s6 overlay to support podman socket activation (thanks fo5for) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Updated Azure DNS certbot plugin to certbot-dns-azure-modern (thanks cloudchristoph) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Updated Timeweb Cloud certbot plugin (thanks frenck) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Updated Websupport DNS plugin (thanks setrin) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Use local QR code generation to prevent leaking 2FA keys to third-parties (thanks vgoer) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))
* **v2.16.0:** Use the row's own model and host type in regenerate-config (thanks vzagorovskiy) ([a8a8321](https://github.com/kanso-labs/home-assistant-applications/commit/a8a8321866cfa8dfaa76cdc4be1214cb38cf76f0))

## [1.1.0](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.0.0...nginx-proxy-manager-v1.1.0) (2026-09-22)


### Features

* **nginx-proxy-manager:** add Nginx Proxy Manager as an application ([#390](https://github.com/kanso-labs/home-assistant-applications/issues/390)) ([16fa28a](https://github.com/kanso-labs/home-assistant-applications/commit/16fa28a798fcd238c4510b5a01e3f6816fd4d8e2))

## [1.0.0]

### Added

- Initial release, running Nginx Proxy Manager 2.15.1.
