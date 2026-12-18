:robot: I have created a release *beep* *boop*
---


<details><summary>authentik: 1.2.1</summary>

## [1.2.1](https://github.com/kanso-labs/home-assistant-applications/compare/authentik-v1.2.0...authentik-v1.2.1) (2026-12-18)


### Bug Fixes

* update ghcr.io/goauthentik/server docker tag to v2026.11.1 ([#1354](https://github.com/kanso-labs/home-assistant-applications/issues/1354)) ([bedfeb2](https://github.com/kanso-labs/home-assistant-applications/commit/bedfeb21a9c3dc01f7dace66c2d6c6e0a043c168))
</details>

<details><summary>bazarr-plus: 1.2.2</summary>

## [1.2.2](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-plus-v1.2.1...bazarr-plus-v1.2.2) (2026-12-18)


### Bug Fixes

* update ghcr.io/lavx/bazarr docker tag to v2.8.2 ([#1355](https://github.com/kanso-labs/home-assistant-applications/issues/1355)) ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))


### Upstream changes

* **v2.8.2:** [**Provider catalog (`LavX/bazarr-provider-catalog`):** adds AltyaziDB, migrates Gestdown to Subvault (`subvault.tv`) preserving existing settings, updates Zimuku (`zimuku.org`), SubDL, Assrt, SubSour&](https://github.com/LavX/bazarr/issues/1019) ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** [Add `.mailmap`, `REUSE.toml` provenance metadata, and automated sync workflow.](https://github.com/LavX/bazarr/issues/1010) ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** [Add LAPSE sync, CIDR trusted proxies, backup upload, enhanced notifications, M.49 tags, series filter, and job durations.](https://github.com/LavX/bazarr/issues/1017) ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** [Add the 2.8.1 release lock.](https://github.com/LavX/bazarr/issues/1009) ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** [Clear remaining SonarCloud findings in `download_subtitle`, `site-stats`, and scanner config.](https://github.com/LavX/bazarr/issues/1012) ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** [Resolve SonarCloud security, reliability, accessibility, infrastructure, and test issues.](https://github.com/LavX/bazarr/issues/1011) ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** [Route forced subtitle searches through Provider Hub and enforce strict forced flags.](https://github.com/LavX/bazarr/issues/1018) ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** [Subtitle scoring, SignalR/Jellyfin, subsync isolation, database indexes, security hardening, and WhisperAI progress.](https://github.com/LavX/bazarr/issues/1015) ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** [Sync `REUSE.toml` provenance metadata.](https://github.com/LavX/bazarr/issues/1013) ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** [Sync `REUSE.toml` provenance metadata.](https://github.com/LavX/bazarr/issues/1016) ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** [Sync `REUSE.toml` provenance metadata.](https://github.com/LavX/bazarr/issues/1020) ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** [Update maintenance and contributor docs for standalone repository status.](https://github.com/LavX/bazarr/issues/1021) ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** **CIDR `trusted_proxy` and Socket.IO scheme monitor:** accepts comma-separated IPs, IPv4/IPv6 CIDR networks, YAML lists, `*`, or empty (trust nothing) with live per-request reload, untrusted header s& ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** **Hardened backup archive upload:** adds `POST /api/system/backups/upload` (password-confirmation gated, bounded request and streaming decompressed sizes, Zip Slip, symlink, duplicate-entry, and Dyna& ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** **Jellyfin:** uses `ValidationOnly` `imageRefreshMode` by default and improves targeted episode and series refresh with year fallback. ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** **Job execution durations:** records whole-second elapsed execution durations for completed jobs in `/api/system/jobs` and displays formatted durations in the Jobs Manager drawer. ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** **Opt-in enhanced notifications:** adds an `enhanced_notifications` toggle in **Settings &gt; Notifications** for structured multi-line alerts with direct media links (defaulting off and keeping legacy& ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** **Opt-in UN M.49 language tags:** adds a `use_m49_language_tag` toggle in **Settings &gt; Subtitles** to write mapped UN M.49 region tags (such as `es-419`), while parsing only registered IANA BCP-47 UN& ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** **Plugin catalog (`LavX/bazarr-plugin-catalog`):** ships WhisperAI `v2.5.0` with granular transcription progress streaming and `Bazarr+` User-Agent cleanup. ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** **PostgreSQL remains fully supported and first-class.** ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** **Provider Hub and HTTP:** hardens archive extraction error classification, deduplicates pool candidates by `(id, language)`, adds a shared 15-minute captcha solve cooldown, improves translator langu& ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** **Series continuing/ended filter:** adds `All`, `Continuing`, and `Ended` status filtering with active filter chips on the Series library view. ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** **SignalR:** URL-encodes SignalR API keys, adds negotiate timeouts, cleanly restarts SignalR connections on key changes, and adds `NO_SIGNALR` `OFF` badge support in the UI. ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** **WhisperAI live progress:** streams granular audio extraction, Silero VAD segmentation, chunk transcription, and post-processing milestones straight into Jobs Manager while preserving backwards comp& ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** `e9a2c4f6b810` (`series_tmdb_id_and_lookup_indexes`): adds `table_shows.tmdbId` (synced from Sonarr) and creates four lookup indexes (`ix_episodes_tvdb_id`, `ix_shows_imdb_id`, `ix_movies_imdb_id`, `& ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** Adds `.mailmap`, file-level `REUSE.toml`, and `.github/workflows/provenance.yml` for automated GPL-3 copyright provenance tracking and SPDX SBOM verification (`reuse lint` and `reuse spdx`). ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** All new features (LAPSE sync, enhanced notifications, UN M.49 language tags, `subsync.concurrent_syncs` cap) are opt-in or keep safe defaults, so existing configurations continue working unchanged. ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** Back up your configuration and database before upgrading. One additive schema migration (`e9a2c4f6b810`) runs automatically on first start; if you ever need to downgrade to v2.8.1, restore a pre-upgr& ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** Enforce the `score_out_of` minimum upgrade floor consistently across episodes, movies, and standalone Media Sources, and fix dual normal plus HI profile searches and forced cutoff guards. ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** Enforces `os.path.realpath` and `Path.is_relative_to` containment and clean 404 responses for PWA assets, backup downloads, and Swagger UI static files. ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** Enforces indexed subtitle path and extension allowlists on `GET /api/subtitles/contents` and `PATCH /api/subtitles` (including sync `reference` validation and HTTP 400 on unknown `media_type`), and a& ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** Guard missing or empty `tvdbId` in the database refiner, preserve `original_series` from scene names on episodes, prepend deduplicated `originalTitle` to Sonarr and Radarr `alternativeTitles`, catch& ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** Hardens Basic and Form authentication against timing oracles with constant-time comparisons, PBKDF2 work normalization, HMAC-keyed verified-credentials caching (bypassed on explicit password confirma& ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** Hardens Dockerfiles and GitHub Actions workflows for pip pinning, binary-only installs, npm script safety, and checkout security. ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** Prevent forced subtitles from being misclassified by HI regex tagging and protect `.forced` files from non-forced upgrade deletion. ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** Refreshes baked Docker offline catalog floor locks to signed `main` commits `75a7a57d5d52` (`LavX/bazarr-provider-catalog`) and `8eac8e5bbec8` (`LavX/bazarr-plugin-catalog`). ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** Resolves all open SonarCloud security, reliability, accessibility, frontend promise/test, and infrastructure findings across `development`, reaching 0 open issues with A/A/A ratings. ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** Tighten `HI_brackets_full` in Remove HI to preserve dialogue between two bracketed cues and fix the hyphen escape in `HI_brackets`. ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** To see granular WhisperAI extraction, VAD, and chunk progress in Jobs Manager, update the `whisper` plugin to `v2.5.0` from Plugin Hub (baked into the v2.8.2 Docker image floor automatically). ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** Updates repository maintenance and contributor documentation (`docs/MAINTENANCE.md`, `CONTRIBUTING.md`, `README.md`) to reflect `LavX/bazarr` operating as an independent standalone repository outside& ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
* **v2.8.2:** URL-encodes Sonarr and Radarr filesystem query parameters, enforces `0o600` backup permissions, and rejects Dynaconf template converters during restore. ([c432beb](https://github.com/kanso-labs/home-assistant-applications/commit/c432bebdbeb2f43dbd8268254dd88c24cb6389ce))
</details>

<details><summary>configarr: 1.9.0</summary>

## [1.9.0](https://github.com/kanso-labs/home-assistant-applications/compare/configarr-v1.8.0...configarr-v1.9.0) (2026-12-18)


### Features

* update dependency raydak-labs/configarr to v1.42.0 ([#1356](https://github.com/kanso-labs/home-assistant-applications/issues/1356)) ([412b666](https://github.com/kanso-labs/home-assistant-applications/commit/412b666536ccb93462754e5922d2afed2c076282))
* update dependency raydak-labs/configarr to v1.43.0 ([#1366](https://github.com/kanso-labs/home-assistant-applications/issues/1366)) ([147ed2e](https://github.com/kanso-labs/home-assistant-applications/commit/147ed2ed72e182927af9a29f7221f9c01bec18bb))


### Upstream changes

* **v1.42.0:** [**seerr:** add experimental Seerr support](https://github.com/raydak-labs/configarr/issues/669) ([412b666](https://github.com/kanso-labs/home-assistant-applications/commit/412b666536ccb93462754e5922d2afed2c076282))
* **v1.43.0:** [redact HTTP error responses for download client requests](https://github.com/raydak-labs/configarr/issues/672) ([147ed2e](https://github.com/kanso-labs/home-assistant-applications/commit/147ed2ed72e182927af9a29f7221f9c01bec18bb))
* **v1.43.0:** [support sensitive_fields for download client redaction](https://github.com/raydak-labs/configarr/issues/673) ([147ed2e](https://github.com/kanso-labs/home-assistant-applications/commit/147ed2ed72e182927af9a29f7221f9c01bec18bb))
</details>

<details><summary>immich: 2.0.0</summary>

## [2.0.0](https://github.com/kanso-labs/home-assistant-applications/compare/immich-v1.1.9...immich-v2.0.0) (2026-12-18)


###   BREAKING CHANGES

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

* **v4.0.0:** & 66 further changes are in the upstream release notes: https://github.com/immich-app/immich/releases/tag/v4.0.0 ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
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
* **v4.0.0:** JXL and HEIF images with gain maps (e.g. HEIFs from iPhones) wont be recognised as HDR, so the outputs will be SDR for these images ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** Notifications with Apprise ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** Passkeys ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** Security and performance improvements ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** System config as environment variables ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** Targeting WebP will always output SDR ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** The mobile app does not render images in HDR just yet, though the web app does ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
</details>

<details><summary>immich-machine-learning: 2.0.0</summary>

## [2.0.0](https://github.com/kanso-labs/home-assistant-applications/compare/immich-machine-learning-v1.2.3...immich-machine-learning-v2.0.0) (2026-12-18)


###   BREAKING CHANGES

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

* **v4.0.0:** & 66 further changes are in the upstream release notes: https://github.com/immich-app/immich/releases/tag/v4.0.0 ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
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
* **v4.0.0:** JXL and HEIF images with gain maps (e.g. HEIFs from iPhones) wont be recognised as HDR, so the outputs will be SDR for these images ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** Notifications with Apprise ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** Passkeys ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** Security and performance improvements ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** System config as environment variables ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** Targeting WebP will always output SDR ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
* **v4.0.0:** The mobile app does not render images in HDR just yet, though the web app does ([ec2395f](https://github.com/kanso-labs/home-assistant-applications/commit/ec2395ffaa8d22c7e5c594aa994fc957554e0cf6))
</details>

<details><summary>n8n: 1.9.11</summary>

## [1.9.11](https://github.com/kanso-labs/home-assistant-applications/compare/n8n-v1.9.10...n8n-v1.9.11) (2026-12-18)


### Bug Fixes

* update dependency n8n to v2.50.16 ([#1361](https://github.com/kanso-labs/home-assistant-applications/issues/1361)) ([c05a390](https://github.com/kanso-labs/home-assistant-applications/commit/c05a3906ba946958f66fe85c5af06abf4f7b42d6))


### Upstream changes

* **v2.50.16:** [**core, AI Agent Node:** Handle multi-block auto-fix replies and deduplicate retried tool actions](https://github.com/n8n-io/n8n/issues/48083) ([c05a390](https://github.com/kanso-labs/home-assistant-applications/commit/c05a3906ba946958f66fe85c5af06abf4f7b42d6))
* **v2.50.16:** [**core:** Abort and retry stalled Azure Blob requests](https://github.com/n8n-io/n8n/issues/47003) ([c05a390](https://github.com/kanso-labs/home-assistant-applications/commit/c05a3906ba946958f66fe85c5af06abf4f7b42d6))
* **v2.50.16:** [**core:** Claim the next due scheduler task as soon as a run ends](https://github.com/n8n-io/n8n/issues/48067) ([c05a390](https://github.com/kanso-labs/home-assistant-applications/commit/c05a3906ba946958f66fe85c5af06abf4f7b42d6))
* **v2.50.16:** [**core:** Match execution redaction to the run check in personal projects](https://github.com/n8n-io/n8n/issues/47947) ([c05a390](https://github.com/kanso-labs/home-assistant-applications/commit/c05a3906ba946958f66fe85c5af06abf4f7b42d6))
* **v2.50.16:** [**core:** Rebuild Postgres pool when every connection stays stuck](https://github.com/n8n-io/n8n/issues/48055) ([c05a390](https://github.com/kanso-labs/home-assistant-applications/commit/c05a3906ba946958f66fe85c5af06abf4f7b42d6))
* **v2.50.16:** [**editor:** Show which agent ran a workflow on the execution page](https://github.com/n8n-io/n8n/issues/48073) ([c05a390](https://github.com/kanso-labs/home-assistant-applications/commit/c05a3906ba946958f66fe85c5af06abf4f7b42d6))
* **v2.50.16:** [**Google Sheets Trigger Node:** Offload XLSX parsing to a worker](https://github.com/n8n-io/n8n/issues/47944) ([c05a390](https://github.com/kanso-labs/home-assistant-applications/commit/c05a3906ba946958f66fe85c5af06abf4f7b42d6))


### Dependencies

* update dependency jdx/mise to v2026.12.11 ([#1359](https://github.com/kanso-labs/home-assistant-applications/issues/1359)) ([eb2edf9](https://github.com/kanso-labs/home-assistant-applications/commit/eb2edf96e1d782cb632773e15794eb4a228d4279))
* update dependency jdx/mise to v2026.12.12 ([#1364](https://github.com/kanso-labs/home-assistant-applications/issues/1364)) ([2e67d83](https://github.com/kanso-labs/home-assistant-applications/commit/2e67d839a95094954a645ed66e2f33893e19029d))
</details>

<details><summary>nginx-proxy-manager: 1.2.8</summary>

## [1.2.8](https://github.com/kanso-labs/home-assistant-applications/compare/nginx-proxy-manager-v1.2.7...nginx-proxy-manager-v1.2.8) (2026-12-18)


### Dependencies

* update dependency certbot to v5.12.1 ([#1358](https://github.com/kanso-labs/home-assistant-applications/issues/1358)) ([1b6e069](https://github.com/kanso-labs/home-assistant-applications/commit/1b6e069b87bd99ffa7597910184e1c66de71958b))
</details>

<details><summary>questarr: 1.1.2</summary>

## [1.1.2](https://github.com/kanso-labs/home-assistant-applications/compare/questarr-v1.1.1...questarr-v1.1.2) (2026-12-18)


### Bug Fixes

* update ghcr.io/doezer/questarr docker tag to v1.7.2 ([#1365](https://github.com/kanso-labs/home-assistant-applications/issues/1365)) ([8209a8d](https://github.com/kanso-labs/home-assistant-applications/commit/8209a8d274a0cb1445c5b152691dc6de0a37dd0f))
</details>

<details><summary>tdarr: 1.4.0</summary>

## [1.4.0](https://github.com/kanso-labs/home-assistant-applications/compare/tdarr-v1.3.0...tdarr-v1.4.0) (2026-12-18)


### Features

* update ghcr.io/haveagitgat/tdarr docker tag to v3.14.00 ([#1362](https://github.com/kanso-labs/home-assistant-applications/issues/1362)) ([8332373](https://github.com/kanso-labs/home-assistant-applications/commit/833237348ea7527a66bf0979db99b400be707f56))
</details>

<details><summary>traefik: 1.1.4</summary>

## [1.1.4](https://github.com/kanso-labs/home-assistant-applications/compare/traefik-v1.1.3...traefik-v1.1.4) (2026-12-18)


### Bug Fixes

* update dependency traefik/traefik to v3.8.3 ([#1353](https://github.com/kanso-labs/home-assistant-applications/issues/1353)) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))


### Upstream changes

* **v3.8.3:** [**accesslogs** Add TLSCurve access log field ( jacobsee)](https://github.com/traefik/traefik/pull/12714) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**acme** Bump github.com/go-acme/lego/v5 to v5.10.0 ( ldez)](https://github.com/traefik/traefik/pull/14510) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**acme** Bump github.com/go-acme/lego/v5 to v5.10.1 ( ldez)](https://github.com/traefik/traefik/pull/14519) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**acme** Bump github.com/go-acme/lego/v5 to v5.10.3 ( ldez)](https://github.com/traefik/traefik/pull/14537) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**acme** Bump github.com/go-acme/lego/v5 to v5.10.3 ( rtribotte)](https://github.com/traefik/traefik/pull/14549) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**docker** Bump github.com/docker/cli to v29.10.2 ( jnoordsij)](https://github.com/traefik/traefik/pull/14514) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**k8s/gatewayapi** Support TLS options on Gateway listeners ( rtribotte)](https://github.com/traefik/traefik/pull/14539) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**logs, middleware, tcp** Change log level from ERROR to DEBUG for rejected IPs in TCP IPAllowList ( craftydomops)](https://github.com/traefik/traefik/pull/13586) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**metrics, otel** Use s unit for the OpenTelemetry last config reload success gauge ( kpdagrt22)](https://github.com/traefik/traefik/pull/14545) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**middleware, k8s/ingress-nginx** Derive the ingress-nginx auth identity headers from the request ( youkoulayley)](https://github.com/traefik/traefik/pull/14367) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**middleware** Avoid per-token allocations when parsing Accept-Encoding ( youkoulayley)](https://github.com/traefik/traefik/pull/14414) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**tls, k8s/gatewayapi** Support TLS options on BackendTLSPolicy ( rtribotte)](https://github.com/traefik/traefik/pull/14532) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**tls, server, tcp** Apply the entryPoint readTimeout to the TLS handshake of TCP routers ( rtribotte)](https://github.com/traefik/traefik/pull/14431) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**tls** Test and document ML-DSA certificates with mutual TLS ( Enucatl)](https://github.com/traefik/traefik/pull/14102) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
* **v3.8.3:** [**webui** Bump webui dependencies ( gndz07)](https://github.com/traefik/traefik/pull/14518) ([80afcea](https://github.com/kanso-labs/home-assistant-applications/commit/80afcea797e7a2ebb21321e52e4b8e2f40341384))
</details>

---
This PR was generated with [Release Please](https://github.com/googleapis/release-please). See [documentation](https://github.com/googleapis/release-please#release-please).