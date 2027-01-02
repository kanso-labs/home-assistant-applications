# Changelog

All notable changes to this application are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.4](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.1.3...muxarr-v1.1.4) (2027-01-02)


### Dependencies

* update dependency hassio-addons/bashio to v0.21.0 ([#1461](https://github.com/kanso-labs/home-assistant-applications/issues/1461)) ([fd4fe41](https://github.com/kanso-labs/home-assistant-applications/commit/fd4fe4128af5079997a6c09ce98da9d8cf1bbb26))

## [1.1.3](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.1.2...muxarr-v1.1.3) (2027-01-01)


### Bug Fixes

* update ghcr.io/kirovair/muxarr docker tag to v0.9.25 ([#1456](https://github.com/kanso-labs/home-assistant-applications/issues/1456)) ([d6aa419](https://github.com/kanso-labs/home-assistant-applications/commit/d6aa4190261be532c7004d7eb010f10797c424a4))


### Upstream changes

* **v0.9.25:** [Subtitle files in an older encoding than UTF-8 can now be merged into the video. If Muxarr is not sure about the encoding it leaves the file alone and the file page tells you why](https://github.com/KirovAir/muxarr/issues/120) ([d6aa419](https://github.com/kanso-labs/home-assistant-applications/commit/d6aa4190261be532c7004d7eb010f10797c424a4))
* **v0.9.25:** A conversion that runs into an unexpected error now fails with the reason in its log, and no longer blocks the rest of the queue ([d6aa419](https://github.com/kanso-labs/home-assistant-applications/commit/d6aa4190261be532c7004d7eb010f10797c424a4))
* **v0.9.25:** Titles and original languages are kept when Sonarr or Radarr cannot be reached during a sync ([d6aa419](https://github.com/kanso-labs/home-assistant-applications/commit/d6aa4190261be532c7004d7eb010f10797c424a4))

## [1.1.2](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.1.1...muxarr-v1.1.2) (2026-12-28)


### Bug Fixes

* update ghcr.io/kirovair/muxarr docker tag to v0.9.24 ([#1433](https://github.com/kanso-labs/home-assistant-applications/issues/1433)) ([9e7e753](https://github.com/kanso-labs/home-assistant-applications/commit/9e7e753ce2af3f4f80b3013376765d214f793902))


### Upstream changes

* **v0.9.24:** ["Default track" on the subtitle tab has a new choice, "Only forced subtitles"](https://github.com/KirovAir/muxarr/issues/115) ([9e7e753](https://github.com/kanso-labs/home-assistant-applications/commit/9e7e753ce2af3f4f80b3013376765d214f793902))
* **v0.9.24:** [A file with more than one episode gets its title and original language from Sonarr](https://github.com/KirovAir/muxarr/issues/117) ([9e7e753](https://github.com/kanso-labs/home-assistant-applications/commit/9e7e753ce2af3f4f80b3013376765d214f793902))
* **v0.9.24:** [A forced flag on an audio track no longer keeps it from being the default](https://github.com/KirovAir/muxarr/issues/118) ([9e7e753](https://github.com/kanso-labs/home-assistant-applications/commit/9e7e753ce2af3f4f80b3013376765d214f793902))
* **v0.9.24:** An MP4 whose only subtitle is SDH no longer keeps showing up as needing work with "Default track" on "Spec compliant" ([9e7e753](https://github.com/kanso-labs/home-assistant-applications/commit/9e7e753ce2af3f4f80b3013376765d214f793902))

## [1.1.1](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.1.0...muxarr-v1.1.1) (2026-12-06)


### Bug Fixes

* update ghcr.io/kirovair/muxarr docker tag to v0.9.23 ([#1270](https://github.com/kanso-labs/home-assistant-applications/issues/1270)) ([302231f](https://github.com/kanso-labs/home-assistant-applications/commit/302231f0c8fdbad8f623657aa2edc016f64e879c))


### Upstream changes

* **v0.9.23:** [Muxarr is in the TrueNAS app catalog, under Apps, Discover Apps](https://github.com/KirovAir/muxarr/issues/110) ([302231f](https://github.com/kanso-labs/home-assistant-applications/commit/302231f0c8fdbad8f623657aa2edc016f64e879c))
* **v0.9.23:** [With "Keep the region in file names" on, subtitle files like `Movie.pt-BR.srt` keep their region when Sonarr or Radarr renames the video after a conversion](https://github.com/KirovAir/muxarr/issues/114) ([302231f](https://github.com/kanso-labs/home-assistant-applications/commit/302231f0c8fdbad8f623657aa2edc016f64e879c))

## [1.1.0](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.0.11...muxarr-v1.1.0) (2026-12-04)


### Features

* **muxarr:** open Muxarr through ingress ([#1261](https://github.com/kanso-labs/home-assistant-applications/issues/1261)) ([2ad43fa](https://github.com/kanso-labs/home-assistant-applications/commit/2ad43faff9402cf166820165734ce103b182b356))

## [1.0.11](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.0.10...muxarr-v1.0.11) (2026-12-04)


### Bug Fixes

* update ghcr.io/kirovair/muxarr docker tag to v0.9.22 ([#1258](https://github.com/kanso-labs/home-assistant-applications/issues/1258)) ([5d60964](https://github.com/kanso-labs/home-assistant-applications/commit/5d60964fb0924589116e1456302d4bc03f1bfcfd))


### Upstream changes

* **v0.9.22:** [The container can be started as a plain user (compose `user:`, Kubernetes, TrueNAS) instead of as root with `PUID` and `PGID`](https://github.com/KirovAir/muxarr/issues/110) ([5d60964](https://github.com/kanso-labs/home-assistant-applications/commit/5d60964fb0924589116e1456302d4bc03f1bfcfd))
* **v0.9.22:** `/health` answers before the setup is done and without a login, so a container healthcheck can use it ([5d60964](https://github.com/kanso-labs/home-assistant-applications/commit/5d60964fb0924589116e1456302d4bc03f1bfcfd))
* **v0.9.22:** `Movie.pt.srt` and `Movie.pt-BR.srt` next to one video are both merged, and replacing subtitle files tells them apart ([5d60964](https://github.com/kanso-labs/home-assistant-applications/commit/5d60964fb0924589116e1456302d4bc03f1bfcfd))
* **v0.9.22:** A conversion is refused when the output lost Dolby Vision or HDR data the source had. The original stays in place ([5d60964](https://github.com/kanso-labs/home-assistant-applications/commit/5d60964fb0924589116e1456302d4bc03f1bfcfd))
* **v0.9.22:** An MP4 that carried its HDR tag only in the container now keeps it ([5d60964](https://github.com/kanso-labs/home-assistant-applications/commit/5d60964fb0924589116e1456302d4bc03f1bfcfd))
* **v0.9.22:** Atmos and DTS:X are detected from the stream itself. The track table and the `{codec}` placeholder show "TrueHD Atmos", "E-AC-3 Atmos" or "DTS:X", and such a track counts as spatial audio without nee… ([5d60964](https://github.com/kanso-labs/home-assistant-applications/commit/5d60964fb0924589116e1456302d4bc03f1bfcfd))
* **v0.9.22:** Muxarr only stops the ffmpeg and mkvmerge processes it started itself. It used to stop every one on the machine at startup and on cancel, which outside Docker could hit another app's transcode ([5d60964](https://github.com/kanso-labs/home-assistant-applications/commit/5d60964fb0924589116e1456302d4bc03f1bfcfd))
* **v0.9.22:** The Jellyfin notification has a switch "Refresh only the converted file". Jellyfin then rescans just that file, as long as it sees the file under the same path as Muxarr ([5d60964](https://github.com/kanso-labs/home-assistant-applications/commit/5d60964fb0924589116e1456302d4bc03f1bfcfd))
* **v0.9.22:** The language code `ga` is read as Irish ([5d60964](https://github.com/kanso-labs/home-assistant-applications/commit/5d60964fb0924589116e1456302d4bc03f1bfcfd))

## [1.0.10](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.0.9...muxarr-v1.0.10) (2026-12-04)


### Bug Fixes

* update ghcr.io/kirovair/muxarr docker tag to v0.9.21 ([#1251](https://github.com/kanso-labs/home-assistant-applications/issues/1251)) ([4be24cb](https://github.com/kanso-labs/home-assistant-applications/commit/4be24cbef92a23a7df5fc158f028b00541a87488))


### Upstream changes

* **v0.9.21:** ["Save as files" has a switch "Keep the region in file names". With it on, a Brazilian Portuguese subtitle is saved as `Movie.pt-BR.srt` instead of `Movie.pt.srt`, the name Bazarr uses, so Bazarr does…](https://github.com/KirovAir/muxarr/issues/83) ([4be24cb](https://github.com/kanso-labs/home-assistant-applications/commit/4be24cbef92a23a7df5fc158f028b00541a87488))
* **v0.9.21:** A template with `{trackname}` in it kept adding to the name on every scan, and the file kept coming back for conversion ([4be24cb](https://github.com/kanso-labs/home-assistant-applications/commit/4be24cbef92a23a7df5fc158f028b00541a87488))
* **v0.9.21:** A track name template no longer leaves a loose separator or empty brackets behind when a placeholder is empty ([4be24cb](https://github.com/kanso-labs/home-assistant-applications/commit/4be24cbef92a23a7df5fc158f028b00541a87488))
* **v0.9.21:** Scans skip the Samba and Unraid recycle folders (`.recycle`, `.Recycle.Bin`) ([4be24cb](https://github.com/kanso-labs/home-assistant-applications/commit/4be24cbef92a23a7df5fc158f028b00541a87488))
* **v0.9.21:** The loading overlay over a list is dark on the dark theme ([4be24cb](https://github.com/kanso-labs/home-assistant-applications/commit/4be24cbef92a23a7df5fc158f028b00541a87488))

## [1.0.9](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.0.8...muxarr-v1.0.9) (2026-12-03)


### Bug Fixes

* update ghcr.io/kirovair/muxarr docker tag to v0.9.20 ([#1248](https://github.com/kanso-labs/home-assistant-applications/issues/1248)) ([6c85f83](https://github.com/kanso-labs/home-assistant-applications/commit/6c85f83b29dc5f798bf27135850a8f226aacd4a4))


### Upstream changes

* **v0.9.19:** [New "Only for these original languages" field on the General tab of a profile. With a language there the profile only takes films and shows made in that language, so profiles can share a folder: one…](https://github.com/KirovAir/muxarr/issues/42) ([6c85f83](https://github.com/kanso-labs/home-assistant-applications/commit/6c85f83b29dc5f798bf27135850a8f226aacd4a4))
* **v0.9.19:** A profile folder matches on whole names, so a profile on `/media/Movies` no longer takes a webhook file in `/media/Movies4K` ([6c85f83](https://github.com/kanso-labs/home-assistant-applications/commit/6c85f83b29dc5f798bf27135850a8f226aacd4a4))
* **v0.9.19:** A profile picked on a file's page for one run is now the one the conversion uses. Before, only the preview changed ([6c85f83](https://github.com/kanso-labs/home-assistant-applications/commit/6c85f83b29dc5f798bf27135850a8f226aacd4a4))
* **v0.9.20:** [The original language setting from v0.9.19 is now a switch at the bottom of the General tab, "Only for certain original languages". Profiles that already use it keep their languages](https://github.com/KirovAir/muxarr/issues/42) ([6c85f83](https://github.com/kanso-labs/home-assistant-applications/commit/6c85f83b29dc5f798bf27135850a8f226aacd4a4))
* **v0.9.20:** Batch edit removes a track by unticking its row, like the custom conversion does ([6c85f83](https://github.com/kanso-labs/home-assistant-applications/commit/6c85f83b29dc5f798bf27135850a8f226aacd4a4))
* **v0.9.20:** Shorter help texts in the profile editor. The placeholder list for track names sits behind a "Placeholders" link ([6c85f83](https://github.com/kanso-labs/home-assistant-applications/commit/6c85f83b29dc5f798bf27135850a8f226aacd4a4))
* **v0.9.20:** Tooltips near the edge of the window stay on screen ([6c85f83](https://github.com/kanso-labs/home-assistant-applications/commit/6c85f83b29dc5f798bf27135850a8f226aacd4a4))

## [1.0.8](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.0.7...muxarr-v1.0.8) (2026-12-03)


### Bug Fixes

* update ghcr.io/kirovair/muxarr docker tag to v0.9.18 ([#1240](https://github.com/kanso-labs/home-assistant-applications/issues/1240)) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))


### Upstream changes

* **v0.9.15:** ["Norwegian" in a profile covers Bokmål and Nynorsk, and both can be listed on their own](https://github.com/KirovAir/muxarr/issues/66) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.15:** [A file that Sonarr or Radarr replaces while it is being converted is left alone](https://github.com/KirovAir/muxarr/issues/98) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.15:** [A file whose original language is not known yet keeps every language under "Original Language", so it no longer loses its real soundtrack. The details page says when that is the case](https://github.com/KirovAir/muxarr/issues/108) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.15:** [MP4 cover art survives a conversion](https://github.com/KirovAir/muxarr/issues/94) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.15:** [The converted copy is on disk before the original is removed, and keeps the write permissions the original had, like 0666 on an Unraid share](https://github.com/KirovAir/muxarr/issues/98) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.15:** [When none of a file's audio languages is wanted, the default track is kept instead of the last one](https://github.com/KirovAir/muxarr/issues/101) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.15:** A .muxbak left behind by an earlier conversion is never put back over the current file ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.16:** [A file can be ignored, from its details page or for a selection in the library. An ignored file is never flagged or queued automatically, and the "Ignored" filter in the library finds it again](https://github.com/KirovAir/muxarr/issues/103) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.16:** [A file with several audio tracks keeps the one without a language when nothing else is the film in its original language](https://github.com/KirovAir/muxarr/issues/101) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.16:** [New "Subtitle types" setting on a profile's subtitle tab: keep full and forced subtitles, full only, or forced only](https://github.com/KirovAir/muxarr/issues/27) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.16:** [The conversion log says why each track was removed](https://github.com/KirovAir/muxarr/issues/101) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.16:** [When a profile would remove all audio, the track that stays is the film itself and not a commentary or audio description](https://github.com/KirovAir/muxarr/issues/101) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.16:** A track that is only marked as forced, SDH or commentary in its name keeps that flag when the name is standardized ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.16:** MP4 track names that a conversion does not change are no longer lost ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.17:** "Apply Profile" in a custom conversion now also clears names the profile clears and sets the original flag ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.17:** [Batch edit can remove tracks: each audio and subtitle row has a remove button that drops that track from every file the row matches. A file that would be left without audio is skipped](https://github.com/KirovAir/muxarr/issues/112) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.17:** A custom conversion or batch edit that is still queued when Sonarr or Radarr replaces the file is no longer applied to the new file ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.18:** [New "Subtitle files" tab on a profile. "Merge into the video" adds the .srt and .ass files next to an MKV as subtitle tracks, "Save as files" writes the text subtitles of a video to files next to it…](https://github.com/KirovAir/muxarr/issues/36) ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.18:** A subtitle file that Muxarr deletes or replaces is kept in `trash/subtitles` in the config folder for 30 days ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))
* **v0.9.18:** Subtitle files next to a video are listed with its tracks, and a custom conversion can merge one in or write a subtitle out ([fdd54a5](https://github.com/kanso-labs/home-assistant-applications/commit/fdd54a5efd06d2a825d17b9e61e71e923c9325da))

## [1.0.7](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.0.6...muxarr-v1.0.7) (2026-11-25)


### Dependencies

* update dependency hassio-addons/bashio to v0.20.0 ([#1135](https://github.com/kanso-labs/home-assistant-applications/issues/1135)) ([d6f4a0e](https://github.com/kanso-labs/home-assistant-applications/commit/d6f4a0e4d2816c9a035b94875b77c6063651821c))

## [1.0.6](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.0.5...muxarr-v1.0.6) (2026-11-09)


### Bug Fixes

* update ghcr.io/kirovair/muxarr docker tag to v0.9.14 ([#991](https://github.com/kanso-labs/home-assistant-applications/issues/991)) ([9a22903](https://github.com/kanso-labs/home-assistant-applications/commit/9a22903bd38452cd8098ae092d54cc4e852b5f00))


### Upstream changes

* **v0.9.14:** ["Hi-Res", "Hi-Fi" and "Hi-Def" in a track name are no longer read as hearing impaired](https://github.com/KirovAir/muxarr/issues/93) ([9a22903](https://github.com/kanso-labs/home-assistant-applications/commit/9a22903bd38452cd8098ae092d54cc4e852b5f00))
* **v0.9.14:** [A conversion no longer replaces a file whose source is cut off or damaged. It used to write the part it could read and call it completed](https://github.com/KirovAir/muxarr/issues/97) ([9a22903](https://github.com/kanso-labs/home-assistant-applications/commit/9a22903bd38452cd8098ae092d54cc4e852b5f00))
* **v0.9.14:** [A paused queue stays paused after a restart](https://github.com/KirovAir/muxarr/issues/96) ([9a22903](https://github.com/kanso-labs/home-assistant-applications/commit/9a22903bd38452cd8098ae092d54cc4e852b5f00))
* **v0.9.14:** [Matroska track flags are read from the header, so AC-3 audio coded for visually or hearing impaired listeners no longer needs a metadata fix after every conversion](https://github.com/KirovAir/muxarr/issues/102) ([9a22903](https://github.com/kanso-labs/home-assistant-applications/commit/9a22903bd38452cd8098ae092d54cc4e852b5f00))
* **v0.9.14:** [The UI is usable on phones](https://github.com/KirovAir/muxarr/issues/90) ([9a22903](https://github.com/kanso-labs/home-assistant-applications/commit/9a22903bd38452cd8098ae092d54cc4e852b5f00))

## [1.0.5](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.0.4...muxarr-v1.0.5) (2026-10-26)


### Bug Fixes

* update ghcr.io/kirovair/muxarr docker tag to v0.9.13 ([#886](https://github.com/kanso-labs/home-assistant-applications/issues/886)) ([c2f6edd](https://github.com/kanso-labs/home-assistant-applications/commit/c2f6edd6386366ce5349453690ae875a913f3f32))


### Upstream changes

* **v0.9.13:** [A conversion opened while it runs shows its real progress instead of 0%](https://github.com/KirovAir/muxarr/issues/91) ([c2f6edd](https://github.com/kanso-labs/home-assistant-applications/commit/c2f6edd6386366ce5349453690ae875a913f3f32))
* **v0.9.13:** [Conversions check for free space before writing the converted copy](https://github.com/KirovAir/muxarr/issues/89) ([c2f6edd](https://github.com/kanso-labs/home-assistant-applications/commit/c2f6edd6386366ce5349453690ae875a913f3f32))
* **v0.9.13:** [Dolby Vision is kept when ffmpeg rewrites an MP4](https://github.com/KirovAir/muxarr/issues/86) ([c2f6edd](https://github.com/kanso-labs/home-assistant-applications/commit/c2f6edd6386366ce5349453690ae875a913f3f32))
* **v0.9.13:** [File names can no longer run as part of the post-processing command](https://github.com/KirovAir/muxarr/issues/88) ([c2f6edd](https://github.com/kanso-labs/home-assistant-applications/commit/c2f6edd6386366ce5349453690ae875a913f3f32))
* **v0.9.13:** [Times show in the container's timezone instead of UTC](https://github.com/KirovAir/muxarr/issues/85) ([c2f6edd](https://github.com/kanso-labs/home-assistant-applications/commit/c2f6edd6386366ce5349453690ae875a913f3f32))
* **v0.9.13:** An undetermined track is kept when the profile explicitly allows it ([c2f6edd](https://github.com/kanso-labs/home-assistant-applications/commit/c2f6edd6386366ce5349453690ae875a913f3f32))
* **v0.9.13:** Codec exclusion runs before the "only option" checks, so a SDH or commentary track is no longer removed because of a track that gets excluded anyway ([c2f6edd](https://github.com/kanso-labs/home-assistant-applications/commit/c2f6edd6386366ce5349453690ae875a913f3f32))
* **v0.9.13:** Dependency updates (EF Core 10.0.13, mkvtoolnix 103) which also clear the Cryptography.Xml advisories ([c2f6edd](https://github.com/kanso-labs/home-assistant-applications/commit/c2f6edd6386366ce5349453690ae875a913f3f32))
* **v0.9.13:** Details pages show a not found message again instead of an error ([c2f6edd](https://github.com/kanso-labs/home-assistant-applications/commit/c2f6edd6386366ce5349453690ae875a913f3f32))

## [1.0.4](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.0.3...muxarr-v1.0.4) (2026-10-19)


### Bug Fixes

* **muxarr:** give the first start after an update five minutes ([#785](https://github.com/kanso-labs/home-assistant-applications/issues/785)) ([ef6e597](https://github.com/kanso-labs/home-assistant-applications/commit/ef6e59778e17ef0aa71961ba495f062804c2c920))

## [1.0.3](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.0.2...muxarr-v1.0.3) (2026-10-17)


### Bug Fixes

* **muxarr:** add a health check so the watchdog can see a hang ([#721](https://github.com/kanso-labs/home-assistant-applications/issues/721)) ([6e432ee](https://github.com/kanso-labs/home-assistant-applications/commit/6e432eef14462dcb7a444f889fad8f4a94c022aa))

## [1.0.2](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.0.1...muxarr-v1.0.2) (2026-10-15)


### Bug Fixes

* update ghcr.io/kirovair/muxarr docker tag to v0.9.12 ([#647](https://github.com/kanso-labs/home-assistant-applications/issues/647)) ([4813710](https://github.com/kanso-labs/home-assistant-applications/commit/48137106ac1831f9152d8144c8259735c7275a60))


### Upstream changes

* **v0.9.12:** [mkvmerge and mkvpropedit come from the MKVToolNix repo now: v102 instead of Ubuntu's v82 from 2024, pinned so both architectures get the same one](https://github.com/KirovAir/muxarr/issues/82) ([4813710](https://github.com/kanso-labs/home-assistant-applications/commit/48137106ac1831f9152d8144c8259735c7275a60))
* **v0.9.12:** [When Sonarr or Radarr refuse the webhook, the message now says why, in their words. Usually it is a Muxarr URL they cannot reach](https://github.com/KirovAir/muxarr/issues/81) ([4813710](https://github.com/kanso-labs/home-assistant-applications/commit/48137106ac1831f9152d8144c8259735c7275a60))

## [1.0.1](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v1.0.0...muxarr-v1.0.1) (2026-10-14)


### Bug Fixes

* update ghcr.io/kirovair/muxarr docker tag to v0.9.11 ([#641](https://github.com/kanso-labs/home-assistant-applications/issues/641)) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))


### Upstream changes

* **v0.9.10:** [`POST /api/queue` queues every file that needs work, so you can turn off auto-queue and convert from a cron job at night](https://github.com/KirovAir/muxarr/issues/68) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.10:** [Audio codec exclusion actually works now, the setting used to be wired to subtitle codecs only](https://github.com/KirovAir/muxarr/issues/74) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.10:** [Lost your password? Start once with `MUXARR__AUTH__RESET=true`, see &lt;](https://github.com/KirovAir/muxarr/issues/65) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.10:** [New notification trigger "Queue finished": one message per batch with the totals, handy for a single media server refresh](https://github.com/KirovAir/muxarr/issues/72) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.10:** [New setting "Queue new files found by a scan" under Processing, for files that were skipped as hardlinked earlier](https://github.com/KirovAir/muxarr/issues/71) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.10:** [README has a section on running without Docker](https://github.com/KirovAir/muxarr/issues/63) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.10:** [Sonarr webhooks work again. Sonarr v4 sends an `episodeFiles` array and Muxarr only read the old single `episodeFile`, so Download events never found a path](https://github.com/KirovAir/muxarr/issues/76) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.10:** [Sorting the library by Tracks no longer throws, sorting by Size is fast on large libraries](https://github.com/KirovAir/muxarr/issues/73) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.10:** Notifications were only sent after someone opened the Notifications settings page since the last restart. They now work right after start ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.11:** [`GET /api/conversions` lists conversions, newest first, with `?filePath=` to follow one file after queueing it. Thanks matthew-inamdar](https://github.com/KirovAir/muxarr/issues/70) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.11:** [Autoscan actually scans now. The interval only took effect after a restart, and a timed scan did nothing but sync with the arrs](https://github.com/KirovAir/muxarr/issues/75) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.11:** [Sonarr and Radarr now hear about a converted file. They rescan it, and rename it when their naming format has something in it that changed, like the audio codec or languages. Muxarr follows the new n…](https://github.com/KirovAir/muxarr/issues/79) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.11:** [Telegram notifications can go to a forum topic. Thanks alejandroVasquez812](https://github.com/KirovAir/muxarr/issues/64) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.11:** [The webhook notification payload has `filePath` next to `fileName`. Thanks matthew-inamdar](https://github.com/KirovAir/muxarr/issues/69) ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.11:** A cancel that lands after the file was already swapped no longer flips a finished conversion to cancelled ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))
* **v0.9.11:** There is a CONTRIBUTING.md now, have a look before opening a PR ([d9b4978](https://github.com/kanso-labs/home-assistant-applications/commit/d9b49789bcea7c0964e6bb5e87771ebc74518e7b))

## [1.0.0](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v0.2.0...muxarr-v1.0.0) (2026-09-23)


### Features

* **muxarr:** release 1.0.0 ([89be67c](https://github.com/kanso-labs/home-assistant-applications/commit/89be67c820e5fa5805992595c00604fc6577a15a))

## [0.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/muxarr-v0.1.0...muxarr-v0.2.0) (2026-09-23)


### Features

* **muxarr:** add Muxarr as an application ([#404](https://github.com/kanso-labs/home-assistant-applications/issues/404)) ([214f70c](https://github.com/kanso-labs/home-assistant-applications/commit/214f70ce95d12ff7a739349dc85a406507ca3f02))

## [0.1.0]

### Added

- Initial release, running Muxarr 0.9.9.
