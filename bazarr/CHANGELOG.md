# Changelog

All notable changes to this application are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.11](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.2.10...bazarr-v1.2.11) (2026-12-29)


### Dependencies

* update home assistant base images ([#1438](https://github.com/kanso-labs/home-assistant-applications/issues/1438)) ([49f16a2](https://github.com/kanso-labs/home-assistant-applications/commit/49f16a272d74c86544ca522345916aa439017577))

## [1.2.10](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.2.9...bazarr-v1.2.10) (2026-12-14)


### Dependencies

* update dependency unrar to v7.3.3 ([#1329](https://github.com/kanso-labs/home-assistant-applications/issues/1329)) ([93d21e6](https://github.com/kanso-labs/home-assistant-applications/commit/93d21e60fbd5d834b0c65ef2c83d24a970b03b01))

## [1.2.9](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.2.8...bazarr-v1.2.9) (2026-12-14)


### Bug Fixes

* update dependency morpheus65535/bazarr to v1.6.3 ([#1319](https://github.com/kanso-labs/home-assistant-applications/issues/1319)) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))


### Upstream changes

* **v1.6.3:** [Added 7-zip archive extraction support to Zimuku via vendored py7zr](https://github.com/morpheus65535/bazarr/commit/65ead19470fea205da1e5e9614a4a100c2c7fbf5) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added a configurable request timeout setting for the Lingarr translator instead of the hard-coded 32 minutes value.](https://github.com/morpheus65535/bazarr/issues/3725) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added a hash refresh mechanism to AnimeSub.info provider to prevent download failures due to provider-side hash invalidation.](https://github.com/morpheus65535/bazarr/issues/3610) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added a Host header allowlist middleware that refuses requests for unlisted host names and protect against DNS rebinding attacks.](https://github.com/morpheus65535/bazarr/commit/dca8c3aac72aa02ddc823db39781c2b965dfd661) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added AltyaziDB subtitles provider](https://github.com/morpheus65535/bazarr/commit/5d2ee19214fa01bb685fdf7611265c231612965d) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added backup upload endpoint to store user-provided backup archives in the backup directory after archive content validation](https://github.com/morpheus65535/bazarr/commit/f993b5c862a5fd5c00044b7495768b1f8ac14d1a) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added basedpyright, annotated and documented bazarr/utilities Python code](https://github.com/morpheus65535/bazarr/commit/c76e971f8aba8c7bb6e0d29164facc5c4e6a1e9b) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added comprehensive tests for missing subtitles indexer covering subtitle type combinations, cutoff detection, and profile item ordering independence.](https://github.com/morpheus65535/bazarr/commit/ab4a2dafcba3b180f4c42f9aa0910f2ce3734352) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added database indexes on movie_file_id and IMDb/TVDB ID columns to speed up ffprobe cache and Plex webhook lookups.](https://github.com/morpheus65535/bazarr/issues/3699) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added database table to store missing languages and improved check sync responses](https://github.com/morpheus65535/bazarr/commit/3842ec3e696ec98c6d7ed9c90787bc55107fc45f) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added dedicated database table to store failed subtitles attempts](https://github.com/morpheus65535/bazarr/commit/b76058c1b8b9229d814e360696799d78d8ec9a41) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added enhanced languages profiles to deal with complex subtitles requirements](https://github.com/morpheus65535/bazarr/commit/31f72ddd770b1501753afe8eab54962cf6c0f670) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added job cancellation support for long-running tasks including series/movies sync, subtitles indexing, and wanted searches](https://github.com/morpheus65535/bazarr/commit/89ba7362657b10d9dda80b855cccd5bd381bffd9) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added job duration tracking and display in jobs manager UI](https://github.com/morpheus65535/bazarr/commit/748b3ff701bfb61e023d4ff6eaac8e7dcec1bba1) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added Korean encodings (cp949, euc_kr) to subtitle encoding detection so Korean subtitles are decoded correctly.](https://github.com/morpheus65535/bazarr/issues/3755) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added LAPSE as an alternative subtitles synchronization engine](https://github.com/morpheus65535/bazarr/commit/6faf8ad001c94024c0df703a96c365542c7bfbcc) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added local Yunsuo CAPTCHA solver to Zimuku provider and harden WAF bypass](https://github.com/morpheus65535/bazarr/commit/5d457e2a80f14a162f5d02116fadb5b03f2984c9) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added native OpenID Connect (OIDC) authentication](https://github.com/morpheus65535/bazarr/commit/809227b8c143c6db047e65d4cc9be5939637ddb0) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added onboarding](https://github.com/morpheus65535/bazarr/pull/3656) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added OpenAI-compatible subtitles translation provider and translation fallback when none is found for desired language](https://github.com/morpheus65535/bazarr/commit/1cdc4e7c360cd3fdb193c3f5f2e93bc3d0889753) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added opt-in Whisper fallback for searches triggered by Sonarr/Radarr import webhooks](https://github.com/morpheus65535/bazarr/commit/5f51c27a3205b9f1125ad6712c3fa78eb4045f69) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added series ended status filter to allow filtering series by continuing/ended status](https://github.com/morpheus65535/bazarr/commit/92ebbd1999b90b328fe6159bd88a67cc3e36ffa9) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added SignalR behavior explanation](https://github.com/morpheus65535/bazarr/pull/3681) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added support for cancelling running translation jobs, including cancelling the remote request on Lingarr, and fixed running jobs queue lookups to iterate a snapshot so concurrent changes no longer r…](https://github.com/morpheus65535/bazarr/commit/8033a06abc93bb57d89574be5dd6fac4a6e14cc2) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added support for Python 3.14 and updated CONTRIBUTING.md accordingly](https://github.com/morpheus65535/bazarr/commit/dbe9e77896306f186eb38bf487ed4e23c4f55d8f) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added TMDB ID to series, synced from Sonarr and exposed to subliminal Episode objects via the database refiner](https://github.com/morpheus65535/bazarr/commit/ccb81790d999797a82dd30e4b11335e363b774c4) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Added usage of the new missing-language table rows in subtitle workflows](https://github.com/morpheus65535/bazarr/commit/4343fbd6fe7716aa0b1a0d620f6fec3a9f8e3da4) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Changed Jellyfin refresh_item default imageRefreshMode from None to ValidationOnly.](https://github.com/morpheus65535/bazarr/issues/3672) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [chore: Bump lint dependencies](https://github.com/morpheus65535/bazarr/commit/5915346443e73dab4fbc9c71b8335b4495995bce) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed AnimeKalesi provider to match seasonless entries by absolute episode number and store the requested season/episode on subtitles.](https://github.com/morpheus65535/bazarr/issues/3674) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed animetosho xyz filename for scoring](https://github.com/morpheus65535/bazarr/pull/3613) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed animetosho_xyz to use the new .net domain name](https://github.com/morpheus65535/bazarr/commit/9283f7ececc8eeb724cfd46987ea7b4600ec47d5) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed animetosho.xyz matching the season of releases named for another season.](https://github.com/morpheus65535/bazarr/issues/3688) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Assrt provider for anime season packs and 30002 search errors](https://github.com/morpheus65535/bazarr/commit/285b1814566fd7d9a34ec779ab63e01af7740176) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Assrt provider to fall back to alternative titles and series names when the main title search returns no results, and added tests for the fallback behavior.](https://github.com/morpheus65535/bazarr/issues/3772) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed assrt to support current search schema](https://github.com/morpheus65535/bazarr/commit/8619addb584498dbd34a063dd4dd66f30ea3c7f1) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Autopulse webhook failures when optional values are missing](https://github.com/morpheus65535/bazarr/commit/fe6092c19d93069c67dc86649e347144989caa26) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed backup to create the temporary database copy via tempfile.mkstemp and ensure connections are closed and the temp file is removed even on failure.](https://github.com/morpheus65535/bazarr/issues/3684) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Bazarr freezing while removing hearing impaired tags from ASS subtitles with long drawing lines](https://github.com/morpheus65535/bazarr/commit/9f57610929de2fe7e541b61de8bbd7b31c11eab0) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed custom language alpha2 code resolution in missing subtitles indexer for series and movies.](https://github.com/morpheus65535/bazarr/issues/3640) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed database connection leak by closing thread-scoped session in job completion handler to prevent PostgreSQL connection exhaustion.](https://github.com/morpheus65535/bazarr/issues/3635) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed database refiner failing on series without a TVDB ID](https://github.com/morpheus65535/bazarr/commit/2ab5ce3e6c6864a1f7ad70d007fa444638277ebd) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed database.scalar calls in UI by wrapping System.updated and System.configured in select](https://github.com/morpheus65535/bazarr/commit/e89afceb8c563e8b8903c88c586aca1ba14ebe04) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed embedded subtitle HI flag handling and safe upgrade cleanup.](https://github.com/morpheus65535/bazarr/issues/3753) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed embedded subtitles discarding complete tracks based on frame count.](https://github.com/morpheus65535/bazarr/issues/3775) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed embedded subtitles provider to detect Cantonese (zh-HK) tracks as distinct from Mandarin Chinese using IETF tags and title markers.](https://github.com/morpheus65535/bazarr/issues/3719) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Embedded Subtitles provider to only refine stream languages with mediainfo regions or scripts that the provider offers, so tracks tagged with unsupported regions like `en-US` keep their ffprobe…](https://github.com/morpheus65535/bazarr/issues/3749) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed episode video refinement to take `original_series` from the scene name so a year in the renamed file path no longer prevents year-less release names from matching.](https://github.com/morpheus65535/bazarr/issues/3712) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed forced subtitles being tagged HI and replaced by upgrades.](https://github.com/morpheus65535/bazarr/issues/3813) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed form login sessions to be revocable server-side by tracking token digests in a registry, invalidating them on logout, re-login, expiry, or credential/auth type changes](https://github.com/morpheus65535/bazarr/commit/48d4f439b2d1a3aa9a4e29fdfddcbddbdafe1b0d) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Gemini translator to convert non-SRT subtitles (ASS, SSA, VTT) to a temporary SRT file before translation, since the translator can only parse SRT content.](https://github.com/morpheus65535/bazarr/issues/3741) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Gemini translator to raise an error instead of silently returning when API keys are missing, rate limited, or inputs are invalid, so failed translations are no longer recorded as successful.](https://github.com/morpheus65535/bazarr/issues/3743) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed hearing impaired removal deleting dialogue between two brackets.](https://github.com/morpheus65535/bazarr/issues/3686) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed HI mode lookup for profiles with the same language both normal and hearing-impaired.](https://github.com/morpheus65535/bazarr/issues/3643) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed HI/non-HI subtitle type handling in missing subtitles indexer to prevent incorrect cutoff detection and item conflicts when same language has multiple subtitle type requirements.](https://github.com/morpheus65535/bazarr/issues/3647) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed indexed subtitle path check to reverse path mappings before lookup, since the UI sends mapped local paths while the index stores Sonarr/Radarr-side paths](https://github.com/morpheus65535/bazarr/commit/768a5259202ea7bfa5a395d6b39a9e8eac88f817) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed invalid JSON escape sequences in openai_compatible translator responses](https://github.com/morpheus65535/bazarr/commit/227239a4715985be75ab4d27d67e785f8a48fd71) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Legendas.net provider to send search parameters as query string and use TMDB ID instead of IMDb ID, with fallback to title/series name.](https://github.com/morpheus65535/bazarr/issues/3668) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Lingarr translator sending the Sonarr series id instead of the episode id](https://github.com/morpheus65535/bazarr/commit/55e6446cff2a170a202278740fa7ac5211dd2ef1) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Lingarr translator to map the `ea` language code to `es-MX`, so Latin American Spanish is passed correctly to the service.](https://github.com/morpheus65535/bazarr/issues/3773) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed log formatter leaving most of an API key readable](https://github.com/morpheus65535/bazarr/commit/8ac76db7c226ce0892afb442ec283b7021de1573) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed manual sync returning 404 for an embedded subtitles track reference and ignoring tracks from 10 and up](https://github.com/morpheus65535/bazarr/commit/91ffc9ccf5c1c6c17b23e452411845a80bf27b96) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed mass download crashes by checking for None before dereferencing query results.](https://github.com/morpheus65535/bazarr/issues/3628) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed missing subtitles indexers to run as progress jobs when called without a media id (e.g.: a change to languages profiles)](https://github.com/morpheus65535/bazarr/commit/607fdcb9984d50aa2a8beef54e9c59968953ab76) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed OpenAI-compatible translator failing with HTTP 400 on endpoints that reject chat_template_kwargs.](https://github.com/morpheus65535/bazarr/issues/3705) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed OpenAI-compatible translator to remember when an endpoint rejects chat_template_kwargs so later batches skip the failing request instead of re-probing on every batch. 3705](https://github.com/morpheus65535/bazarr/commit/0378a8c60b6d99ef4e3ff64913c3c33586508ee1) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Radarr history request to use radarr.http_timeout instead of sonarr.http_timeout](https://github.com/morpheus65535/bazarr/commit/78aa7f767ee8513542b0a85e5232003789a6f2cd) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed security issues in authentication, subtitle tools, backup and updates](https://github.com/morpheus65535/bazarr/commit/6836ca2dd5ef36dd8115fe6f35f604b85ffe5b5c) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed SignalR restart keeping old Sonarr and Radarr connections after API key change, and added a negotiate timeout.](https://github.com/morpheus65535/bazarr/issues/3782) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Socket.IO refused behind HTTPS reverse proxy by trusting forwarded headers from configurable Trusted Networks.](https://github.com/morpheus65535/bazarr/issues/3776) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Sonarr and Radarr SignalR connections to URL-encode the API key in the access token query parameter, so keys containing special characters no longer break the websocket URL.](https://github.com/morpheus65535/bazarr/issues/3756) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed SubDL AI translations preferring non-English sources](https://github.com/morpheus65535/bazarr/pull/3680) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Subdl provider to detect forced markers in release names, including when glued to a three-letter language code (e.g.: EngForced).](https://github.com/morpheus65535/bazarr/issues/3740) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Subsource provider to drop non-forced subtitles when only the forced variant of a language is requested.](https://github.com/morpheus65535/bazarr/issues/3764) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed SubSource provider to extract subtitles from RAR archives in addition to ZIP, and treat corrupt or unreadable RAR files as a per-subtitle failure instead of a provider throttle.](https://github.com/morpheus65535/bazarr/issues/3750) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Subsource provider to request all languages in a single call and follow pagination instead of only searching the first language and page.](https://github.com/morpheus65535/bazarr/issues/3735) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed SubSource rate limiting with a shared schedule and stopped caching failed or empty searches.](https://github.com/morpheus65535/bazarr/issues/3792) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed subsync quality guard only running when framerate-fixing is enabled.](https://github.com/morpheus65535/bazarr/issues/3608) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Subsynchro provider title matching to require exact matches for short titles and whole-word phrase matches otherwise.](https://github.com/morpheus65535/bazarr/issues/3353) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Subsynchro provider to fall back to HTML search and scraping when the JSON endpoint is unavailable or returns non-JSON, and added tests for both the API and HTML paths.](https://github.com/morpheus65535/bazarr/issues/3353) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed subtitle upgrade minimum score calculation to use score_out_of from history instead of hardcoded +1 increment of previous subtitles score](https://github.com/morpheus65535/bazarr/commit/4fbed304387b6cca8a88bed07f69f78a579508fb) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed subtitles sync to report failure when ffsubsync rejects the alignment or raises an error, so rejected syncs are no longer recorded as successful and the job name reflects the actual outcome.](https://github.com/morpheus65535/bazarr/commit/0de95209b53d29923443a2753f6cb72ec0d63e5a) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed subtitles synchronization settings saving by adding float parsing](https://github.com/morpheus65535/bazarr/commit/8c30eb812b1496e4145f0d53a987f536224f000a) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Titrari provider to check for rate limiting in the decoded response text instead of raw bytes, so `TooManyRequests` is raised correctly rather than failing with a type error.](https://github.com/morpheus65535/bazarr/issues/3759) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed translation fallback to skip when the requested language is the fallback source language, so same-language subtitles are saved without an unnecessary translation attempt, and made the translato…](https://github.com/morpheus65535/bazarr/issues/3742) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed translator language code conversion to check custom languages before babelfish, so Latin American Spanish maps to `es-419`/`es-MX` and produces correct subtitle filenames.](https://github.com/morpheus65535/bazarr/issues/3774) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed TsukiHime year match for later anime seasons.](https://github.com/morpheus65535/bazarr/issues/3695) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed TVSubtitles provider to dynamically retrieve the search form destination from the main page instead of using the hard-coded `search.php` URL.](https://github.com/morpheus65535/bazarr/commit/91cf96738f36eca00fb791a781230dfb823425f2) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed update checker not offering releases on deprecated Python, handled PlexAuthError in Plex OAuth PIN check, and returned 400 for unparseable subtitle files in contents endpoint](https://github.com/morpheus65535/bazarr/commit/747b0363c803780982239e10f2a436f3981cca29) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Whisper audio delay detection to compute PTS relative to container start time and ignore implausible delays over 30s, preventing huge silence buffers on MPEG-TS captures.](https://github.com/morpheus65535/bazarr/issues/3667) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Whisper provider by keeping the endpoint's scheme and path](https://github.com/morpheus65535/bazarr/commit/101fcbc788b4da9185e2f8c43fd562d4045bbdab) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Wizdom provider to use a random browser User-Agent instead of the Subliminal one, and removed unused imports.](https://github.com/morpheus65535/bazarr/issues/3709) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed YIFY Subtitles provider to match language labels case-insensitively and ignore punctuation, so subtitles labeled like `brazilian_portuguese` or `farsi_persian` are no longer silently skipped, a…](https://github.com/morpheus65535/bazarr/issues/3757) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Zimuku provider to make at most one paid anti-captcha attempt per Yunsuo challenge and added a shared cooldown for pitchers after a failed or rejected solve, so unsolvable captchas no longer dr…](https://github.com/morpheus65535/bazarr/issues/3734) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Fixed Zimuku selecting the wrong Chinese variant from a shared subtitle archive](https://github.com/morpheus65535/bazarr/commit/8477ca513a56fa0ccc1584edc603fd81efe5d4c0) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Improved episodes audio languages for series listing by implementing batching](https://github.com/morpheus65535/bazarr/commit/e306cd5f4e0edccaa65d0c72169202b530dac485) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Improved Jellyfin reliably in finding and refreshing the episode instead of whole libraries.](https://github.com/morpheus65535/bazarr/issues/3770) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Improved performance of subtitles API queries by batching them](https://github.com/morpheus65535/bazarr/commit/a607f20aa9aae2194c7383cccb6786b1e8ce4320) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Improved scheduled wanted searches by implementing batching](https://github.com/morpheus65535/bazarr/commit/35bbb439d4f4118c025f0b193e0fdefdc215317d) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Improved stability by running ffsubsync in a separate process and preventing resource exhaustion by limiting the number of concurrent subtitles sync jobs](https://github.com/morpheus65535/bazarr/commit/659db5e3ef32b3a14e1fb3caba80efbdae9ca313) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Improved SubDL provider handling of dl.subdl.com download refusals](https://github.com/morpheus65535/bazarr/commit/bd8e32b11c104ad77db2c29dc2231b46cef9dc35) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Improved SubDL provider series search by TMDB ID, API key handling and limit messages](https://github.com/morpheus65535/bazarr/commit/ec256e51f9d12afe3faaa0e777deafc0b476122a) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Refactored adaptive wanted-search checks into a batch process for speed improvement](https://github.com/morpheus65535/bazarr/commit/281e5959d0202b2a0105371e2204eee1190fca93) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Refactored movie blacklist query to build statement separately before execution with pagination support.](https://github.com/morpheus65535/bazarr/issues/3626) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Refactored Prijevodi Online provider to use the new API.](https://github.com/morpheus65535/bazarr/issues/3694) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Removed missing_subtitles columns from movies and episodes](https://github.com/morpheus65535/bazarr/commit/beff7d38f447c45f937da59d02749f531515d2e8) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Removed Subs4Free and Subs4Series providers as both sites are no longer working at all since they've been put behind multiple layer of anti-bot protection (Cloudflare, Anubis, etc.).](https://github.com/morpheus65535/bazarr/issues/1470) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Renamed Gestdown provider to Subvault to match the new upstream name, with automatic migration of enabled providers at startup so users keep their selection.](https://github.com/morpheus65535/bazarr/issues/3738) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Restored language_utils unused functions that are part of an ongoing PRs group](https://github.com/morpheus65535/bazarr/commit/6323ae7c78a40533a8f602228ecc1479f9b47d26) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Restricted subtitles contents and PATCH endpoints to files indexed by Bazarr, including sync references, to prevent reading or modifying arbitrary files on disk](https://github.com/morpheus65535/bazarr/commit/d84777c61a34a90a37238cfb566e7e8cd102d303) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Simplified migrations get_engine to use db.engine directly, dropping the Flask-SQLAlchemy&lt;3 fallback](https://github.com/morpheus65535/bazarr/commit/1f3d0a63af44ecea4e5264fa9dbfad4fe0f558f2) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Updated Apprise documentation link to point to URL Builder tool instead of general wiki page](https://github.com/morpheus65535/bazarr/commit/8c68f16a1e12f8e7985baeb73fb4199b5149108a) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Updated multiple vendored modules](https://github.com/morpheus65535/bazarr/commit/94622b3550669c2eb4a8b142b894f76bae3b4f89) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Updated the list of supported subtitles providers in README to add missing providers and remove discontinued ones.](https://github.com/morpheus65535/bazarr/commit/d4341e91f5afc3cd198a05cc6be4023e09c16baf) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Upgraded vendored fese module to drain ffmpeg stderr in a separate thread, preventing deadlocks when the pipe fills during extraction.](https://github.com/morpheus65535/bazarr/issues/3665) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))
* **v1.6.3:** [Upgraded vendored pydantic module](https://github.com/morpheus65535/bazarr/commit/6ac0f8724f0938f9b6cce0d33f8eb48e6cd04e0e) ([583e9df](https://github.com/kanso-labs/home-assistant-applications/commit/583e9dff5f978b2aeb143782a8d7697136fa532e))

## [1.2.8](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.2.7...bazarr-v1.2.8) (2026-11-25)


### Dependencies

* update home assistant base images ([#1149](https://github.com/kanso-labs/home-assistant-applications/issues/1149)) ([4768960](https://github.com/kanso-labs/home-assistant-applications/commit/4768960e80d2dc1e9c68c6315782b8502af88e32))

## [1.2.7](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.2.6...bazarr-v1.2.7) (2026-11-06)


### Dependencies

* update home assistant base images ([#976](https://github.com/kanso-labs/home-assistant-applications/issues/976)) ([5f2ec80](https://github.com/kanso-labs/home-assistant-applications/commit/5f2ec803f448bc342a49456c16a791e9f692e951))

## [1.2.6](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.2.5...bazarr-v1.2.6) (2026-10-28)


### Dependencies

* update home assistant base images ([#903](https://github.com/kanso-labs/home-assistant-applications/issues/903)) ([52aeb10](https://github.com/kanso-labs/home-assistant-applications/commit/52aeb1093dd34c03a25d6be2ae74e8aa0739e673))

## [1.2.5](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.2.4...bazarr-v1.2.5) (2026-10-27)


### Dependencies

* update home assistant base images ([#895](https://github.com/kanso-labs/home-assistant-applications/issues/895)) ([2e56129](https://github.com/kanso-labs/home-assistant-applications/commit/2e56129b54b52a90c7b6451271e7652b13427f6d))

## [1.2.4](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.2.3...bazarr-v1.2.4) (2026-10-23)


### Dependencies

* update ghcr.io/home-assistant/base-python:3.14-alpine3.24 docker digest to e85a15b ([#864](https://github.com/kanso-labs/home-assistant-applications/issues/864)) ([58c7e28](https://github.com/kanso-labs/home-assistant-applications/commit/58c7e28d9f161d9f87ec2776a31b4081e4416c28))

## [1.2.3](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.2.2...bazarr-v1.2.3) (2026-10-20)


### Bug Fixes

* **bazarr:** scope the session cookie to the ingress path ([#826](https://github.com/kanso-labs/home-assistant-applications/issues/826)) ([a59e5ba](https://github.com/kanso-labs/home-assistant-applications/commit/a59e5ba3fd4af569ab0b4915f4713de0e13e9937))

## [1.2.2](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.2.1...bazarr-v1.2.2) (2026-10-20)


### Dependencies

* pin dependencies ([#807](https://github.com/kanso-labs/home-assistant-applications/issues/807)) ([e0dcf16](https://github.com/kanso-labs/home-assistant-applications/commit/e0dcf16b1da605e23394313d9f5e5143f8f6a6f5))

## [1.2.1](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.2.0...bazarr-v1.2.1) (2026-10-19)


### Bug Fixes

* **bazarr:** go back to UnRAR 7.23, and keep settings like no intact ([#777](https://github.com/kanso-labs/home-assistant-applications/issues/777)) ([1ef86c1](https://github.com/kanso-labs/home-assistant-applications/commit/1ef86c1215ecbc841fdb2070c751ea8b12d863c1))

## [1.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.1.7...bazarr-v1.2.0) (2026-10-18)


### Features

* **bazarr:** open Bazarr through ingress and seed a login on new installs ([#746](https://github.com/kanso-labs/home-assistant-applications/issues/746)) ([1fc6053](https://github.com/kanso-labs/home-assistant-applications/commit/1fc605347a1d7532be4b4679446ec7cc4c5d701d))


### Dependencies

* update dependency unrar to v7.3.1 ([#732](https://github.com/kanso-labs/home-assistant-applications/issues/732)) ([1791b8b](https://github.com/kanso-labs/home-assistant-applications/commit/1791b8b46c72295bfcb67936d024e4dbf48ed585))

## [1.1.7](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.1.6...bazarr-v1.1.7) (2026-10-17)


### Bug Fixes

* **bazarr:** move to Alpine 3.24 and a current UnRAR ([#705](https://github.com/kanso-labs/home-assistant-applications/issues/705)) ([e33ba8d](https://github.com/kanso-labs/home-assistant-applications/commit/e33ba8db278fde27abede7f3a9566f178a459ed0))

## [1.1.6](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.1.5...bazarr-v1.1.6) (2026-09-26)


### Bug Fixes

* update dependency morpheus65535/bazarr to v1.6.2 ([#443](https://github.com/kanso-labs/home-assistant-applications/issues/443)) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))


### Upstream changes

* **v1.6.2:** [Added additional URL parameters to the generic webhook call](https://github.com/morpheus65535/bazarr/commit/58e8729f61315aba5bda1cc5b1a47478b7ffedd6) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))
* **v1.6.2:** [Added anime provider tsukihime](https://github.com/morpheus65535/bazarr/pull/3597) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))
* **v1.6.2:** [Added clickable GitHub issue links to release notes by parsing #\&lt;number&gt; patterns and converting them to hyperlinks](https://github.com/morpheus65535/bazarr/commit/02bae52912867767e2b484e9408b6041d8d0450b) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))
* **v1.6.2:** [Added distinct clause to history queries to prevent duplicate entries in episode and movie subtitle history API endpoints.](https://github.com/morpheus65535/bazarr/issues/3558) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))
* **v1.6.2:** [Added existence of subtitle in database before attempting deletion to prevent unauthorized file deletion](https://github.com/morpheus65535/bazarr/commit/c76f5833d5c9c8ec462c593e9e0b961918cde209) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))
* **v1.6.2:** [Added hash-only mode to napiprojekt provider.](https://github.com/morpheus65535/bazarr/issues/3227) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))
* **v1.6.2:** [Added quality check parameters for subsync framerate-fix mode to prevent ruining correct subtitles by settings minimum score, max offset, and max framerate deviation.](https://github.com/morpheus65535/bazarr/issues/3599) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))
* **v1.6.2:** [Fixed cutoff logic to correctly consider non-HI subtitles when HI is excluded in language profile for both series and movies.](https://github.com/morpheus65535/bazarr/issues/3607) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))
* **v1.6.2:** [Fixed duplicate history entries by using subquery with MIN to select single external subtitle path per episode/movie instead of joining all subtitle records.](https://github.com/morpheus65535/bazarr/issues/3558) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))
* **v1.6.2:** [Fixed mass checkbox disabled for non srt formats](https://github.com/morpheus65535/bazarr/commit/fc8ab886e35046bfbefd2b4400d2fdaad4b64883) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))
* **v1.6.2:** [Fixed napiprojekt to use SSL](https://github.com/morpheus65535/bazarr/commit/d30a659d87c28fed41736b8678e186802132b861) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))
* **v1.6.2:** [Improved subssabbz by adding a fallback to folder/file title for non-ASCII titles and prevent empty query dumps](https://github.com/morpheus65535/bazarr/commit/3f012ccc23f63a8bb5baff3159b9e69afc68a8b3) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))
* **v1.6.2:** [Refactored post-processing placeholder replacement to use dictionary-based lookup and single regex pattern](https://github.com/morpheus65535/bazarr/commit/954b47b11648f7b1e4d6c3339168bb573a368b33) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))
* **v1.6.2:** [Refactored post-processing to pass arguments as list instead of command string to prevent shell injection and fix Windows path handling.](https://github.com/morpheus65535/bazarr/issues/3598) ([42b8954](https://github.com/kanso-labs/home-assistant-applications/commit/42b8954393b7780c065ec7c395314f357efeb8aa))

## [1.1.5](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.1.4...bazarr-v1.1.5) (2026-09-18)


### Dependencies

* update ghcr.io/home-assistant/base-python docker tag to v3.14 ([#366](https://github.com/kanso-labs/home-assistant-applications/issues/366)) ([6661778](https://github.com/kanso-labs/home-assistant-applications/commit/6661778a7e79b8df8da7c4ae0492cac9bd63e529))

## [1.1.4](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.1.3...bazarr-v1.1.4) (2026-09-15)


### Bug Fixes

* update dependency morpheus65535/bazarr to v1.6.1 ([#332](https://github.com/kanso-labs/home-assistant-applications/issues/332)) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))


### Upstream changes

* **v1.6.1:** ["no log: Revert update GitHub Actions to use `actions/download-artifact@v9`."](https://github.com/morpheus65535/bazarr/commit/983ed6b69361ff87cca3a9c92a5d470a92d99a66) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added animetosho xyz provider](https://github.com/morpheus65535/bazarr/pull/3445) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added audio language column to SeriesView and improved backend logic for parsing audio languages from episodes when retrieving series data, and audio_language is empty.](https://github.com/morpheus65535/bazarr/commit/c14fcda917d8752f6695b2b96d88d9c00989a75c) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added blacklisting of files that fail to decode due to parsing errors](https://github.com/morpheus65535/bazarr/commit/ab6dc34bbf494a61423c7b7cfbfe56f96ec03a60) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added database indexes to improve query performance for episodes and movies subtitles tables.](https://github.com/morpheus65535/bazarr/issues/3461) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added embedded subtitles manual extraction](https://github.com/morpheus65535/bazarr/commit/6e458ea3dbc54c0a73d56890e7c311b3857fc39e) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added index definitions to database model for improved query performance across multiple tables.](https://github.com/morpheus65535/bazarr/commit/74a2659010c72dd5e2edfa99083d3aaa2d5772cc) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added mass subtitles page poster view, improved pagination and UI selection](https://github.com/morpheus65535/bazarr/pull/3515) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added new history chart views and improve responsive layout](https://github.com/morpheus65535/bazarr/pull/3530) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added poster view](https://github.com/morpheus65535/bazarr/pull/3487) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added preview subtitle modal](https://github.com/morpheus65535/bazarr/pull/3478) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added randomized User-Agent header to PrijevodiOnline provider session initialization.](https://github.com/morpheus65535/bazarr/issues/3474) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added sort and filter](https://github.com/morpheus65535/bazarr/pull/3498) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added spotlight](https://github.com/morpheus65535/bazarr/pull/3418) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added SubsDump subtitles provider](https://github.com/morpheus65535/bazarr/commit/b26e644e75afa2b74198b2f63eb7f47a8375dde6) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added subtitle track duration to manual search to tell same-language embedded subtitles tracks apart](https://github.com/morpheus65535/bazarr/commit/5e823c88bd8e72962a0f3ad27783f3b198388829) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added SubtitleCat provider](https://github.com/morpheus65535/bazarr/commit/5054d83f276454c45cc0f41d7970c0ce33b26d7b) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added support for excluding hearing-impaired subtitles (non-HI languages profile mode)](https://github.com/morpheus65535/bazarr/commit/42a7a765a795378131e42dc4856b77741557b7b5) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added support for language equivalence in subtitles indexing and expanded desired and actual subtitles logic to account for custom and regional language mappings.](https://github.com/morpheus65535/bazarr/issues/2820) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added support for Traditional Chinese (`zh-tw`) in `fese/tags.py` and updated `fese` dependency to a custom fork with unmerged changes.](https://github.com/morpheus65535/bazarr/commit/671636b9265c9da4d8ab561d54152623a9fe23ff) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added translation of embedded subtitles and original-format preservation](https://github.com/morpheus65535/bazarr/commit/b1868e6ba4cd0124b49db4766ddccd385a592908) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Added validation to ensure subtitle modification applies only to `.srt` files and improved logging for unsupported file types.](https://github.com/morpheus65535/bazarr/issues/3501) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Adjusted settings provider responsive screen](https://github.com/morpheus65535/bazarr/commit/0be3a67a7ae254a68e492732804830bcb44fe970) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Aligned plex and jellyfin settings with design system](https://github.com/morpheus65535/bazarr/pull/3547) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Enhanced AvistazNetworkSubtitle with caching and added results in manual search](https://github.com/morpheus65535/bazarr/commit/2a6b658a305ef4ec5f3c233fd3fb5d2c081e3a8c) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed `throttled_count` never decaying, leaving providers with no retries after their first throttle](https://github.com/morpheus65535/bazarr/commit/0775346f0f423b2fa4737097de4aad2b669fda34) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed animetosho Brazilian Portuguese detection](https://github.com/morpheus65535/bazarr/commit/3c9bce9f5515ab5629a65ebde21df8eeaa08387b) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed AnimeTosho discarding distinct release associations that share the same attachment URL.](https://github.com/morpheus65535/bazarr/issues/3582) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed animetosho forced subtitles](https://github.com/morpheus65535/bazarr/pull/3580) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed Brazilian Portuguese detection on animetosho_xyz](https://github.com/morpheus65535/bazarr/commit/5be026c07559e9ee00b9daad3fdf5a468c01a99b) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed default value handling in `calculate_score` to correctly distinguish `0` from `None`.](https://github.com/morpheus65535/bazarr/issues/3439) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed embedded subtitles handling by refining language fallback logic by taking disposition into account.](https://github.com/morpheus65535/bazarr/issues/3573) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed Google translator baking errors into subtitles and silently swallowing per-line failures](https://github.com/morpheus65535/bazarr/commit/00ff1724a1c1ad4fcd45c082537177186f28791f) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed GreekSubs manual downloads with expired tokens](https://github.com/morpheus65535/bazarr/commit/14f901972a3dfdbf065f6c6a8bad0201a447ffd2) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed hdbits provider support for Swedish ("se") language mapping.](https://github.com/morpheus65535/bazarr/issues/3507) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed indexed embedded subtitles never being cleared when a rescan finds zero tracks](https://github.com/morpheus65535/bazarr/commit/3853ba3494895de5b2b41c6fd7606f78d894025c) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed job manager running job icon](https://github.com/morpheus65535/bazarr/pull/3452) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed Ktuvit provider returning zero results when catalog entry has no ReleaseYear.](https://github.com/morpheus65535/bazarr/issues/3420) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed language code inconsistencies in profiles by converting ISO 639-3 to ISO 639-1 and updating missing subtitles.](https://github.com/morpheus65535/bazarr/issues/3549) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed language keys in `subsource` converter and updated language parsing logic to improve compatibility with regional variants.](https://github.com/morpheus65535/bazarr/issues/3481) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed LegendasNet search returning no results when name is incorrect despite a valid IMDb ID, and added RAR support.](https://github.com/morpheus65535/bazarr/commit/49fc02e28f5df15db58f6f151fc2e8a7ffb00355) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed Lingarr translation with blank subtitle lines](https://github.com/morpheus65535/bazarr/commit/4feb61c88f3f0f140948a4e82a1f7b16caccd808) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed logging entire subtitle files when there's a UnicodeDecodeError on download](https://github.com/morpheus65535/bazarr/commit/0e7c286c884936fff6de1e4a686deb5e6abcfcac) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed mislabelling of Persian subtitles as hearing-impaired and improved log file redaction](https://github.com/morpheus65535/bazarr/commit/5f8b6b22304cdafd8c7c74c6de0994eb5dc0f054) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed missing icon tooltip](https://github.com/morpheus65535/bazarr/commit/b5f796e5fca69513ce60d6488188580cef63662e) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed Movie and series actions](https://github.com/morpheus65535/bazarr/commit/a21c08bb51449c288a86b1f24672db38e424a84d) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed queries for history API and upgrading subtitles to prevent duplicate entries.](https://github.com/morpheus65535/bazarr/issues/3558) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed stale job manager](https://github.com/morpheus65535/bazarr/pull/3458) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed subdl provider not detecting hearing-impaired markers in release names](https://github.com/morpheus65535/bazarr/commit/3da207aa33c90b81020060b07dd8a08a7ccbd021) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed subf2m provider not finding subtitles for seasons 13, 14, 18 and 20 due to misspelled season names](https://github.com/morpheus65535/bazarr/commit/98f03219509ddf4fb005893b01e8555768b89f4c) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed subsource being throttled for one hour when its API reports a reset delay of seconds](https://github.com/morpheus65535/bazarr/commit/6cf215cd409de2bed641005d2ea1ff2a087f208e) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed Subsource provider querying Brazilian Portuguese as generic Portuguese](https://github.com/morpheus65535/bazarr/commit/e0effeed3a3d3212d6b5153640d8479f8afd6804) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed subtitles modifications and post-processing to handle renamed files and properly update database when using remove HI mods.](https://github.com/morpheus65535/bazarr/commit/8c620790dac24130b521e937e9262e62c843b4ef) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed subtitles search when path and file ID are unchanged in movie and episode sync triggered by a SignalR event by deferring it until next scheduled task execution.](https://github.com/morpheus65535/bazarr/issues/3419) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed SuperSubtitles year matching](https://github.com/morpheus65535/bazarr/commit/8a39c60d2875615d9abaeb96e5b48e33790be9a2) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed sync issue with Sonarr API when it's unreachable](https://github.com/morpheus65535/bazarr/commit/f9bec077d6a68d50c53bb809ffa21fa38008bd66) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed syncing issue with Sonarr and Radarr on edge racing condition cases](https://github.com/morpheus65535/bazarr/commit/ea22d7a216aeef84a379a6153409faaf179a4ade) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed SyntaxWarning about `return` in a `finally` block following PEP 765.](https://github.com/morpheus65535/bazarr/commit/a2ee84136c66c98e85dbbf2ce53561507800b8af) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed table pagination](https://github.com/morpheus65535/bazarr/commit/5d5af6690d7dd343afc12368af5073567faff70a) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed Titrari repetitive subtitle descriptions issue](https://github.com/morpheus65535/bazarr/commit/b0c23e3ebddfc0d2ab84de3a9538efdf3ec4038d) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed track ID collision with changed attributes in embedded subtitles indexing.](https://github.com/morpheus65535/bazarr/issues/3588) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed translation of an embedded track in a single extract-and-translate job](https://github.com/morpheus65535/bazarr/commit/1e789acc415822c57e56519990ae05ae76c389ac) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed two point fit frozen modal](https://github.com/morpheus65535/bazarr/commit/db94ccc9a312f69e45979436b004defc00fa262d) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed type mismatch in Gemini translator by ensuring index comparison uses string conversion.](https://github.com/morpheus65535/bazarr/issues/3450) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed upload subtitle dropzone region](https://github.com/morpheus65535/bazarr/pull/3529) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed URL validation in series and movie image proxy endpoints to prevent SSRF attacks by validating URL schemes and verifying domain matching.](https://github.com/morpheus65535/bazarr/commit/5fc33435cdd3aa56f0990f9d50b788af3c450a73) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Fixed WhisperAI provider ignoring the configured ffmpeg_path when invoking ffprobe.](https://github.com/morpheus65535/bazarr/issues/3417) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Improve settings provider integration required warning](https://github.com/morpheus65535/bazarr/pull/3447) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Improved blacklisting of individual subtitles in a list of subtitles, if there's a parse error in save_subtitles in subliminal](https://github.com/morpheus65535/bazarr/commit/9d853cfd10c3dab5dd169bcb9ed68a664a6f0644) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Improved Gestdown provider matching by adding year match when TVDb ID matches between video and subtitle source.](https://github.com/morpheus65535/bazarr/commit/9013092b5b0ceb74891f13532be595fc3d4ad0c1) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Improved Jimaku provider matching by selecting entries with exact AniList ID and logging unmatched results.](https://github.com/morpheus65535/bazarr/issues/3302) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Improved jobs manager UI](https://github.com/morpheus65535/bazarr/pull/3433) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Improved Lingarr title management for movie translation](https://github.com/morpheus65535/bazarr/commit/34982f89775d87b0ff918b613c6da9ddef80d3f2) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Improved logging in `LingarrTranslator` by adding source file details and increased API timeout to handle extended translation durations.](https://github.com/morpheus65535/bazarr/issues/3534) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Improved matching logic in AnimeSubInfo provider, refactored search strategies for episodes and movies and replaced hardcoded User-Agent with random selection from a predefined list.](https://github.com/morpheus65535/bazarr/issues/3130) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Improved OpenSubtitles API query by refining IMDb matching logic to properly match year when imdb does.](https://github.com/morpheus65535/bazarr/issues/3574) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Improved settings saving by queuing long-running jobs instead of waiting for them to complete before returning.](https://github.com/morpheus65535/bazarr/commit/93ba651316b42a93584ffdf9a1a3479f9cd630e9) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Improved SubDL provider resilience and runtime controls](https://github.com/morpheus65535/bazarr/commit/4c66b91bf5211f14ffd0baa734f940c8d63f5c18) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Improved subtitle encoding detection by introducing `detect_encoding` utility and handling non-UTF-8 subtitles files.](https://github.com/morpheus65535/bazarr/issues/3508) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Optimize subtitle update logic for movies and episodes by skipping unchanged `path` and `file_id` checks, reducing unnecessary disk usage to index already properly indexed subtitles.](https://github.com/morpheus65535/bazarr/issues/3419) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Patched the `deep_translator` module to allow custom user-agent to be used with Google Translate.](https://github.com/morpheus65535/bazarr/issues/3557) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Persist sidebar theme switch](https://github.com/morpheus65535/bazarr/pull/3476) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Prevent path traversal in PWA asset handling by validating resolved file paths before serving.](https://github.com/morpheus65535/bazarr/commit/9ea62688dfc2bd56ed11f6352653eaaf68c2f758) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Redesign language mappings settings](https://github.com/morpheus65535/bazarr/pull/3552) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Redesigned login page](https://github.com/morpheus65535/bazarr/pull/3532) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Refactored `postprocessing` to use `shlex.split` with `shell=False` under Windows, enhancing security against CWE-78 OS command injection scenarios.](https://github.com/morpheus65535/bazarr/commit/ff1f5c420fc2dc0922c0dd695bec085e2bd04a74) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Refactored AnimeSubInfo provider search logic to improve handling of episode patterns, alternative titles, and movie titles.](https://github.com/morpheus65535/bazarr/issues/3130) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Refactored subtitle loading to use `open` with specified encoding, improving readability and consistency.](https://github.com/morpheus65535/bazarr/issues/3514) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Refined session handling in form-based authentication to improve security and code consistency.](https://github.com/morpheus65535/bazarr/commit/e79e37d64070596f4e7f35908f8a8de78cb7313a) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Removed duplicated tuple-unwrapping checks from subtitle download, wanted, manual, and upgrade flows now that processing returns normalized results.](https://github.com/morpheus65535/bazarr/commit/dc1b19c1158297d8857a71f0e0f0a88cb6037a6e) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Removed obsolete tuple-unwrapping check from manual subtitle upload flow following processing normalization.](https://github.com/morpheus65535/bazarr/commit/11eee3519857e69fe83d8055f432bdfe827b83d0) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Split settings into tabs and categories](https://github.com/morpheus65535/bazarr/pull/3559) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Updated API key logging code to hide more secrets](https://github.com/morpheus65535/bazarr/commit/15174eba074d48a12b3a2eecfa5b78d9e1de992b) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Updated subliminal_patch's user-agent list with externally sourced values.](https://github.com/morpheus65535/bazarr/issues/3474) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))
* **v1.6.1:** [Updated vendored `fese` module to include upstream improvements.](https://github.com/morpheus65535/bazarr/issues/3184) ([4016e15](https://github.com/kanso-labs/home-assistant-applications/commit/4016e157598646fed168154a2bca4bb85e24dbd9))

## [1.1.3](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.1.2...bazarr-v1.1.3) (2026-08-28)


### Bug Fixes

* **bazarr:** use the app_config map type Supervisor expects ([#228](https://github.com/kanso-labs/home-assistant-applications/issues/228)) ([427cefc](https://github.com/kanso-labs/home-assistant-applications/commit/427cefc1e12ec99b3c85ee2a4eaca3a9f8f60908))

## [1.1.2](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.1.1...bazarr-v1.1.2) (2026-08-13)


### Bug Fixes

* stop reporting an error when an application is stopped ([#97](https://github.com/kanso-labs/home-assistant-applications/issues/97)) ([68291d3](https://github.com/kanso-labs/home-assistant-applications/commit/68291d3f87b7edd3204eabc29fdfdf71e0273836))

## [1.1.1](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.1.0...bazarr-v1.1.1) (2026-08-12)


### Bug Fixes

* **bazarr:** pin to a Python version Bazarr supports ([#80](https://github.com/kanso-labs/home-assistant-applications/issues/80)) ([c353d3e](https://github.com/kanso-labs/home-assistant-applications/commit/c353d3e0418d35ce7bc91f6e47c41edb1287fe98))

## [1.1.0](https://github.com/kanso-labs/home-assistant-applications/compare/bazarr-v1.0.0...bazarr-v1.1.0) (2026-08-12)


### Features

* **bazarr:** add Bazarr as an application ([#62](https://github.com/kanso-labs/home-assistant-applications/issues/62)) ([53991aa](https://github.com/kanso-labs/home-assistant-applications/commit/53991aa65ece2d8f168f80c6c51ee2cb3deb34ff))


### Bug Fixes

* **deps:** update dependency morpheus65535/bazarr to v1.6.0 ([#66](https://github.com/kanso-labs/home-assistant-applications/issues/66)) ([e9e1372](https://github.com/kanso-labs/home-assistant-applications/commit/e9e137270667d4ab2f925180b3b4fd19e655b1c3))

## [1.0.0]

### Added

- Initial release, running Bazarr 1.5.2.
