# Changelog

All notable changes to this application are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.1.9...grimmory-v1.2.0) (2026-12-13)


### Features

* update ghcr.io/grimmory-tools/grimmory docker tag to v3.6.0 ([#1317](https://github.com/kanso-labs/home-assistant-applications/issues/1317)) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))


### Upstream changes

* **v3.6.0:** … 59 further changes are in the upstream release notes: https://github.com/grimmory-tools/grimmory/releases/tag/v3.6.0 ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** Add paginated author browse, facets, and ids endpoints (`b3a2b88`)](https://github.com/grimmory-tools/grimmory/issues/2354) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** Add reworked statistics endpoints (`8d9e6bd`)](https://github.com/grimmory-tools/grimmory/issues/2893) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** Allow logout with user `anonymousUser` (`82f2f4f`)](https://github.com/grimmory-tools/grimmory/issues/2764) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** Always map the all-metadata-locked field (`92971bc`)](https://github.com/grimmory-tools/grimmory/issues/2739) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** Copy `AppBookSpecification` to browse helpers (`70234d2`)](https://github.com/grimmory-tools/grimmory/issues/2888) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** Correctly compute allMetadataLocked in /books/page (`c0f4f65`)](https://github.com/grimmory-tools/grimmory/issues/2561) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** Drop strict language validation (`23b7dbf`)](https://github.com/grimmory-tools/grimmory/issues/3041) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** Enhanced facet number handling (`0cb1d73`)](https://github.com/grimmory-tools/grimmory/issues/2772) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** Individual facet endpoint (`02b18d7`)](https://github.com/grimmory-tools/grimmory/issues/2779) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** List facets without their values (`41da123`)](https://github.com/grimmory-tools/grimmory/issues/2815) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** Refine shelf facet and add magic shelves to response (`c6d1612`)](https://github.com/grimmory-tools/grimmory/issues/2981) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** Reworked books batch endpoint (`6e7c824`)](https://github.com/grimmory-tools/grimmory/issues/2713) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** Shared browse and facets service between books and authors (`6f58ab6`)](https://github.com/grimmory-tools/grimmory/issues/2889) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**api:** Use refresh token IDs in the database (`6a962bc`)](https://github.com/grimmory-tools/grimmory/issues/2762) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**audio:** Preserve MP4 tracks when metadata grows (`c03164c`)](https://github.com/grimmory-tools/grimmory/issues/3065) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**audiobook:** Stop unchanged chapters causing rescan lock timeouts (`56b8ede`)](https://github.com/grimmory-tools/grimmory/issues/3042) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**audnexus:** Safer URI building (`57d2d6e`)](https://github.com/grimmory-tools/grimmory/issues/2760) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**authors:** Keep author page tabs from shrinking after a search (`0827c3a`)](https://github.com/grimmory-tools/grimmory/issues/3111) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**bookdrop:** Rescan and retry the folder monitor when it failed to start (`993b683`)](https://github.com/grimmory-tools/grimmory/issues/3136) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**bookdrop:** Send bookdrop update notification at the correct time (`8931bb6`)](https://github.com/grimmory-tools/grimmory/issues/2633) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Add background job book submissions (`ca6046c`)](https://github.com/grimmory-tools/grimmory/issues/2189) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Add command adapter for legacy cache (`7ed1c35`)](https://github.com/grimmory-tools/grimmory/issues/2231) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Add reader navigation, book permission checks, and additional commands (`b7cfd20`)](https://github.com/grimmory-tools/grimmory/issues/2350) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Add shelf data layer (`9be47b7`)](https://github.com/grimmory-tools/grimmory/issues/2188) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Add subtitle field (`78e132a`)](https://github.com/grimmory-tools/grimmory/issues/2712) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Clean up book mutations (`0ed394c`)](https://github.com/grimmory-tools/grimmory/issues/3021) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Complete book query and command services (`826c219`)](https://github.com/grimmory-tools/grimmory/issues/3023) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Migrate services off the old book cache (`25bfff3`)](https://github.com/grimmory-tools/grimmory/issues/2218) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Per-item facet logic (`eba2cf1`)](https://github.com/grimmory-tools/grimmory/issues/2853) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Re-add book browsing series collapse support (`240addd`)](https://github.com/grimmory-tools/grimmory/issues/2825) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Refresh paginated cache after legacy actions (`49cc7ad`)](https://github.com/grimmory-tools/grimmory/issues/2222) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Remove dead app-books pagination code (`79ebf13`)](https://github.com/grimmory-tools/grimmory/issues/2221) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Shared search normalisation and debounce helpers + migrate command palette to server-side queries (`04467d7`)](https://github.com/grimmory-tools/grimmory/issues/2232) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Stop duplicate book merges across library paths when not valid (`b9f790f`)](https://github.com/grimmory-tools/grimmory/issues/2665) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Update both book caches from socket events (`2c9581f`)](https://github.com/grimmory-tools/grimmory/issues/2209) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**books:** Use naming pattern in duplicate book check (`f3930c7`)](https://github.com/grimmory-tools/grimmory/issues/3227) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**browse:** Extract shared pagination, scoping, and facet responses (`3c8c398`)](https://github.com/grimmory-tools/grimmory/issues/2351) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**cbx-reader:** Preserve scroll position when trimming infinite-scroll DOM window (`7769d55`)](https://github.com/grimmory-tools/grimmory/issues/2403) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ci:** Use single develop branch pnpm cache for CI (`3283315`)](https://github.com/grimmory-tools/grimmory/issues/3117) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**cover:** Apply bulk cover actions to audiobook covers (`3c04d91`)](https://github.com/grimmory-tools/grimmory/issues/2623) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**cover:** Write ebook covers to the ebook file, not the primary file (`5b1aa9f`)](https://github.com/grimmory-tools/grimmory/issues/2624) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**db:** Add repair callback to clean up booklore 2.3.1 migrations (`502d661`)](https://github.com/grimmory-tools/grimmory/issues/2722) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**epub-reader:** Fall back to default for missing media types (`f9b629d`)](https://github.com/grimmory-tools/grimmory/issues/3278) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**epub:** Normalize formatted ISBNs before persistence (`47f9068`)](https://github.com/grimmory-tools/grimmory/issues/2956) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**frontend:** Add bookdrop query and command services (`914138d`)](https://github.com/grimmory-tools/grimmory/issues/3035) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**frontend:** Add library and shelf data services (`9589ea6`)](https://github.com/grimmory-tools/grimmory/issues/3033) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**frontend:** Add metadata source mutations (`ce43456`)](https://github.com/grimmory-tools/grimmory/issues/3034) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**frontend:** Add reading query and command services (`4eb5168`)](https://github.com/grimmory-tools/grimmory/issues/3036) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**goodreads:** Use new goodreads GraphQL token + a valid user agent (`9b7772c`)](https://github.com/grimmory-tools/grimmory/issues/3310) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**isbn:** Move library check to backend (`d32298a`)](https://github.com/grimmory-tools/grimmory/issues/3004) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**kobo:** Avoid controller state for kobo token (`23a9371`)](https://github.com/grimmory-tools/grimmory/issues/2809) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**kobo:** Create Kobo shelf when sync is enabled (`873cf3d`)](https://github.com/grimmory-tools/grimmory/issues/2979) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**kobo:** Reject renaming the Kobo shelf (`f6f6234`)](https://github.com/grimmory-tools/grimmory/issues/3135) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**kobo:** Safer URI building in kobo server proxy (`3707c97`)](https://github.com/grimmory-tools/grimmory/issues/2759) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**login:** Ignore repeated submissions while a login request is in flight (`59f6f14`)](https://github.com/grimmory-tools/grimmory/issues/3187) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**logo:** Favicon and logo colour consistency (`c9b5ae7`)](https://github.com/grimmory-tools/grimmory/issues/2822) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**magic-shelf:** Ignore other user progression for rule evaluator (`b2965c7`)](https://github.com/grimmory-tools/grimmory/issues/3160) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**metadata:** Apply field locks to automated updates only (`47581af`)](https://github.com/grimmory-tools/grimmory/issues/3195) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**metadata:** Consolidate metadata providers on the frontend (`6b70d54`)](https://github.com/grimmory-tools/grimmory/issues/2719) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**metadata:** Keep editor action buttons visible in book details dialog (`5ce502d`)](https://github.com/grimmory-tools/grimmory/issues/3102) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**metadata:** Metadata source query service (`c0f6f9c`)](https://github.com/grimmory-tools/grimmory/issues/2718) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**oidc:** Ignore userinfo responses with a malformed Content-Type (`51caaa1`)](https://github.com/grimmory-tools/grimmory/issues/3099) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**opds:** Ensure consistent sort by adding book ID as tie breaker (`c03260b`)](https://github.com/grimmory-tools/grimmory/issues/2708) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**pdf-reader:** Keep current page on viewer and spread switch (`55e49b8`)](https://github.com/grimmory-tools/grimmory/issues/3249) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**reader:** Stop page turns while panning, and allow mouse drag to pan in the comic reader (`c11582e`)](https://github.com/grimmory-tools/grimmory/issues/2832) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**reader:** Web reader safe areas, status bar colour and fullscreen handling (`27c706b`)](https://github.com/grimmory-tools/grimmory/issues/2856) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**reader:** Zoom in where you double-tap in the paginated comic reader (`c4371e9`)](https://github.com/grimmory-tools/grimmory/issues/2948) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**sidecar:** Include comic creator roles in sidecar export (`8ddca59`)](https://github.com/grimmory-tools/grimmory/issues/3106) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**stats:** Redesigned stats page and chart components (`482d898`)](https://github.com/grimmory-tools/grimmory/issues/2894) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Avoid overwriting global view options on invalid pages (`cc2f82f`)](https://github.com/grimmory-tools/grimmory/issues/3219) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Book browse field registry, facet and sort query helpers (`742b550`)](https://github.com/grimmory-tools/grimmory/issues/2571) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Book browse table on TanStack table v9 (`e6fed6e`)](https://github.com/grimmory-tools/grimmory/issues/2572) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Book card detail preference (`7cf465d`)](https://github.com/grimmory-tools/grimmory/issues/3170) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Catch promise errors in OPDS url copy (`ab6d4af`)](https://github.com/grimmory-tools/grimmory/issues/2814) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Disable force selection on file attacher autocomplete (`7bcc8d7`)](https://github.com/grimmory-tools/grimmory/issues/3153) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Error toast support for tanstack mutations (`6fbd8dd`)](https://github.com/grimmory-tools/grimmory/issues/3214) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Fix grid column overscan (`c85934c`)](https://github.com/grimmory-tools/grimmory/issues/2942) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Hide provider fields in browse page (`3878c42`)](https://github.com/grimmory-tools/grimmory/issues/3110) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Match placeholder in-app docs to reality (`b4edae3`)](https://github.com/grimmory-tools/grimmory/issues/2803) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Migrate author detail pages to browse data services (`40c6ff7`)](https://github.com/grimmory-tools/grimmory/issues/3147) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Migrate dashboard to new UI and integrate with browser (`0feb6ff`)](https://github.com/grimmory-tools/grimmory/issues/2857) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Mitigate iOS webkit upload bug (`b89449c`)](https://github.com/grimmory-tools/grimmory/issues/2738) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Mobile filter scroll fade and button alignment (`a8b1c85`)](https://github.com/grimmory-tools/grimmory/issues/2767) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Paginated author browsing page (`8071fea`)](https://github.com/grimmory-tools/grimmory/issues/3145) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Paginated book browser page (`a2f41b2`)](https://github.com/grimmory-tools/grimmory/issues/2573) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Reader column gap slider minimum width (`6a9ba50`)](https://github.com/grimmory-tools/grimmory/issues/3115) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Redesigned book card and menu (`5572fc2`)](https://github.com/grimmory-tools/grimmory/issues/2396) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Remove dialog header colour block (`ceb7c78`)](https://github.com/grimmory-tools/grimmory/issues/3010) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Remove the fixed filter section height (`af8689b`)](https://github.com/grimmory-tools/grimmory/issues/3139) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Show confirmation dialog on bulk progress reset action (`d52fa52`)](https://github.com/grimmory-tools/grimmory/issues/3213) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Stop disabling locked fields for manual edits in editor UI (`bda3e51`)](https://github.com/grimmory-tools/grimmory/issues/3196) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Update filter params to fix compile error (`d6e0ca3`)](https://github.com/grimmory-tools/grimmory/issues/3037) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Use flexible menu height (`9bd7740`)](https://github.com/grimmory-tools/grimmory/issues/3218) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Use noble/hashes sha256 implementation for OIDC (`26d1ba7`)](https://github.com/grimmory-tools/grimmory/issues/3161) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**ui:** Use separate permissions for single vs bulk actions (`b0f3fb4`)](https://github.com/grimmory-tools/grimmory/issues/3215) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [**upload:** Bypass the service worker for uploads in every browser (`48a8e89`)](https://github.com/grimmory-tools/grimmory/issues/3137) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [Add `no-transform` to frontend cache control (`8a7c03b`)](https://github.com/grimmory-tools/grimmory/issues/2823) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [Clean up empty directories after sidecar deletion (`611fde2`)](https://github.com/grimmory-tools/grimmory/issues/3151) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [Drop chapter cache service (`84a6097`)](https://github.com/grimmory-tools/grimmory/issues/2773) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [Make two-way progress sync always-on (`18b0c8c`)](https://github.com/grimmory-tools/grimmory/issues/2734) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [Revalidate navigation after Cloudflare Access session expiry (`ca875a0`)](https://github.com/grimmory-tools/grimmory/issues/2842) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))
* **v3.6.0:** [Run library scans one at a time (`7d3c0cf`)](https://github.com/grimmory-tools/grimmory/issues/3068) ([ff5aeb6](https://github.com/kanso-labs/home-assistant-applications/commit/ff5aeb6c23ae05eede505f1f0b74c88790783114))

## [1.1.9](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.1.8...grimmory-v1.1.9) (2026-12-11)


### Dependencies

* update nginx apk package to v1.30.9-r0 ([#1310](https://github.com/kanso-labs/home-assistant-applications/issues/1310)) ([190d046](https://github.com/kanso-labs/home-assistant-applications/commit/190d046c3f28b39e02834bb4ae8e70613a382c75))

## [1.1.8](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.1.7...grimmory-v1.1.8) (2026-12-06)


### Dependencies

* update nginx apk package ([#1267](https://github.com/kanso-labs/home-assistant-applications/issues/1267)) ([9613b4c](https://github.com/kanso-labs/home-assistant-applications/commit/9613b4cebdc98b024c982de106e18d219593ff02))

## [1.1.7](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.1.6...grimmory-v1.1.7) (2026-12-02)


### Dependencies

* update nginx apk package ([#1233](https://github.com/kanso-labs/home-assistant-applications/issues/1233)) ([a1876e3](https://github.com/kanso-labs/home-assistant-applications/commit/a1876e361e42d617d4ccb6f0b4ca972ccef401bd))

## [1.1.6](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.1.5...grimmory-v1.1.6) (2026-11-25)


### Dependencies

* update nginx apk package to v1.30.8-r0 ([#1158](https://github.com/kanso-labs/home-assistant-applications/issues/1158)) ([ed6ea9e](https://github.com/kanso-labs/home-assistant-applications/commit/ed6ea9eddc6913f07fa35f0d8751345a9ee7eaea))

## [1.1.5](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.1.4...grimmory-v1.1.5) (2026-11-25)


### Dependencies

* update dependency hassio-addons/bashio to v0.20.0 ([#1135](https://github.com/kanso-labs/home-assistant-applications/issues/1135)) ([d6f4a0e](https://github.com/kanso-labs/home-assistant-applications/commit/d6f4a0e4d2816c9a035b94875b77c6063651821c))

## [1.1.4](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.1.3...grimmory-v1.1.4) (2026-11-20)


### Bug Fixes

* update ghcr.io/grimmory-tools/grimmory docker tag to v3.5.1 ([#1100](https://github.com/kanso-labs/home-assistant-applications/issues/1100)) ([2c818d7](https://github.com/kanso-labs/home-assistant-applications/commit/2c818d76d3e30fba257541f5292896694c249edd))


### Upstream changes

* **v3.5.1:** [mitigate CVE-2026-114938](https://github.com/grimmory-tools/grimmory/issues/3167) ([2c818d7](https://github.com/kanso-labs/home-assistant-applications/commit/2c818d76d3e30fba257541f5292896694c249edd))

## [1.1.3](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.1.2...grimmory-v1.1.3) (2026-11-20)


### Dependencies

* update mariadb apk package to v11.8.10-r0 ([#1091](https://github.com/kanso-labs/home-assistant-applications/issues/1091)) ([80babd6](https://github.com/kanso-labs/home-assistant-applications/commit/80babd6edb157ad7b51da40a3e755cc4eea62f6e))

## [1.1.2](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.1.1...grimmory-v1.1.2) (2026-11-18)


### Dependencies

* update nginx apk package to v1.30.7-r0 ([#1077](https://github.com/kanso-labs/home-assistant-applications/issues/1077)) ([47a6dcc](https://github.com/kanso-labs/home-assistant-applications/commit/47a6dcc27b4c5202ef066b2cfea808f9568a495e))

## [1.1.1](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.1.0...grimmory-v1.1.1) (2026-10-23)


### Dependencies

* update nginx apk package to v1.30.6-r0 ([#865](https://github.com/kanso-labs/home-assistant-applications/issues/865)) ([9c4d295](https://github.com/kanso-labs/home-assistant-applications/commit/9c4d2952753f2e1feb82eed458ccd458865692c9))

## [1.1.0](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.0.1...grimmory-v1.1.0) (2026-10-21)


### Features

* **grimmory:** serve through ingress ([#831](https://github.com/kanso-labs/home-assistant-applications/issues/831)) ([0f805d2](https://github.com/kanso-labs/home-assistant-applications/commit/0f805d2cedf41b1d3e9dbbf84ba91b1d7cccf4da))


### Dependencies

* update mariadb apk package to v11.8.9-r0 ([#821](https://github.com/kanso-labs/home-assistant-applications/issues/821)) ([76e5aa5](https://github.com/kanso-labs/home-assistant-applications/commit/76e5aa5d4348c31217aa261389bdc07996e3a3b7))

## [1.0.1](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.0.0...grimmory-v1.0.1) (2026-10-17)


### Bug Fixes

* **grimmory:** repair the database's ownership and give it time to stop ([#709](https://github.com/kanso-labs/home-assistant-applications/issues/709)) ([19e24c6](https://github.com/kanso-labs/home-assistant-applications/commit/19e24c61a98be7f841a72671fd0432a8c2418a6c))

## [1.0.0](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v0.2.0...grimmory-v1.0.0) (2026-10-08)


### Features

* **grimmory:** release 1.0.0 ([f088f00](https://github.com/kanso-labs/home-assistant-applications/commit/f088f008ae61b882974518b564558ff24643122d))

## [0.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v0.1.0...grimmory-v0.2.0) (2026-10-05)


### Features

* **grimmory:** add Grimmory as an application ([#538](https://github.com/kanso-labs/home-assistant-applications/issues/538)) ([6c9039c](https://github.com/kanso-labs/home-assistant-applications/commit/6c9039c953c59644e7beb0fe62d3e6dda1384113))

## [0.1.0]

### Added

- Initial release, running Grimmory v3.5.0 with MariaDB 11.8.
