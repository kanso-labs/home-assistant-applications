# Changelog

All notable changes to this application are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.3.1](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.3.0...grimmory-v1.3.1) (2027-01-02)


### Bug Fixes

* update ghcr.io/grimmory-tools/grimmory docker tag to v3.7.1 ([#1460](https://github.com/kanso-labs/home-assistant-applications/issues/1460)) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))


### Upstream changes

* **v3.7.1:** [**api:** Add access checks to bulk metadata requests (`0a43303`)](https://github.com/grimmory-tools/grimmory/issues/3564) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**api:** Add unique constraint to book cover hash (`bda0a71`)](https://github.com/grimmory-tools/grimmory/issues/3513) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**api:** Drop unused `ShelfService:getShelf` (`94e5fb9`)](https://github.com/grimmory-tools/grimmory/issues/3508) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**api:** Ensure magic and regular shelves have similar restrictions (`4f12db1`)](https://github.com/grimmory-tools/grimmory/issues/3507) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**api:** Mark Library-Book endpoints deprecated / admin only (`d7ad96d`)](https://github.com/grimmory-tools/grimmory/issues/3460) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**api:** Prevent delete of public shelf by non-admin (`28c9606`)](https://github.com/grimmory-tools/grimmory/issues/3503) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**api:** Remove extra download trigger on book review endpoint (`cb6151b`)](https://github.com/grimmory-tools/grimmory/issues/3486) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**api:** Use `Files.createTempFile` for temporary move backups (`7cc8259`)](https://github.com/grimmory-tools/grimmory/issues/3459) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**book:** Prevent detecting a file as a duplicate of itself for naming (`2e5efa4`)](https://github.com/grimmory-tools/grimmory/issues/3544) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**books:** Keep other books when deleting folder audiobooks (`2125e3a`)](https://github.com/grimmory-tools/grimmory/issues/3572) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**books:** Re-allow deleting a primary file when alternatives exist (`9af7e09`)](https://github.com/grimmory-tools/grimmory/issues/2628) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**books:** Supplementary file uploads for physical books (`ac6e6ab`)](https://github.com/grimmory-tools/grimmory/issues/2621) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**cover:** Unify cover regeneration and metadata refresh for cover actions (`e64ce34`)](https://github.com/grimmory-tools/grimmory/issues/2666) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump domutils from 4.0.2 to 4.1.2 (`9f433b7`)](https://github.com/grimmory-tools/grimmory/issues/3506) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump epub4j to 2.1.1 (`4711cc2`)](https://github.com/grimmory-tools/grimmory/issues/3551) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump jsdom from 31.0.1 to 31.3.0 (`06b7e7b`)](https://github.com/grimmory-tools/grimmory/issues/3541) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump lucide to 1.94.0 (`97749aa`)](https://github.com/grimmory-tools/grimmory/issues/3532) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump noble/hashes from 2.5.0 to 2.5.1 (`7cd9289`)](https://github.com/grimmory-tools/grimmory/issues/3540) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump optimus-ui from 2.2.1 to 2.2.23 (`38b28fe`)](https://github.com/grimmory-tools/grimmory/issues/3538) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump org.apache.tika:tika-core from 4.2.0 to 4.3.0 (`7727c67`)](https://github.com/grimmory-tools/grimmory/issues/3534) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump org.springframework.boot from 4.2.0 to 4.2.1 (`9027881`)](https://github.com/grimmory-tools/grimmory/issues/3536) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump playwright/test from 1.65.2 to 1.66.1 (`96b3ffc`)](https://github.com/grimmory-tools/grimmory/issues/3539) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump postcss-selector-parser from 7.1.7 to 7.2.1 (`c6e0871`)](https://github.com/grimmory-tools/grimmory/issues/3505) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump tanstack/angular-query from 5.108.7 to 5.108.9 (`7903f8e`)](https://github.com/grimmory-tools/grimmory/issues/3542) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump tanstack/angular-virtual from 6.1.18 to 6.2.4 (`751d789`)](https://github.com/grimmory-tools/grimmory/issues/3543) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump the angular group across 1 directory with 14 updates (`c0a2798`)](https://github.com/grimmory-tools/grimmory/issues/3537) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump the oxlint group across 1 directory with 4 updates (`32dec08`)](https://github.com/grimmory-tools/grimmory/issues/3535) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**deps:** Bump typescript-eslint from 8.76.0 to 8.77.0 (`4ff8ecf`)](https://github.com/grimmory-tools/grimmory/issues/3533) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**epub:** Align URL decoding with epub spec (`08834c1`)](https://github.com/grimmory-tools/grimmory/issues/3523) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**epub:** Drop unused epub content reader methods (`19e3b98`)](https://github.com/grimmory-tools/grimmory/issues/3522) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**epub:** Use non-epub4j writing for test epubs (`912b3d6`)](https://github.com/grimmory-tools/grimmory/issues/3525) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**epub:** Write epub3 title with refinement `main` for kindle compatibility (`2fb49e9`)](https://github.com/grimmory-tools/grimmory/issues/3386) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**i18n:** Convert remaining hard coded english to transloco strings (`39582c9`)](https://github.com/grimmory-tools/grimmory/issues/3470) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**kobo:** Better floating point precision (`6c90f60`)](https://github.com/grimmory-tools/grimmory/issues/3560) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**kobo:** Do not emit entitlements for inaccessible books (`57b82ba`)](https://github.com/grimmory-tools/grimmory/issues/3493) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**kobo:** Emit removal entitlements when books are deleted (`098d417`)](https://github.com/grimmory-tools/grimmory/issues/3490) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**kobo:** Isolate book fetch for kobo download / thumbnail services (`593ef23`)](https://github.com/grimmory-tools/grimmory/issues/3509) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**kobo:** Isolate book queries for kobo (`55e8d8e`)](https://github.com/grimmory-tools/grimmory/issues/3475) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**kobo:** Move all kobo tests to kobo test package (`7f24d7d`)](https://github.com/grimmory-tools/grimmory/issues/3511) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**kobo:** Move kobo shelf create / delete logic to shelf service (`41c0087`)](https://github.com/grimmory-tools/grimmory/issues/3492) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**kobo:** Prevent all sync token usage when sync is disabled (`3dfbd36`)](https://github.com/grimmory-tools/grimmory/issues/3496) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**kobo:** Use `KoboBookService` for generating tags (`9bbee36`)](https://github.com/grimmory-tools/grimmory/issues/3512) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**kobo:** Use `KoboBookService` in reading state / rating service (`ad16cd6`)](https://github.com/grimmory-tools/grimmory/issues/3510) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**koreader:** Add xpointer compatibility for text & body match counters (`c5abc98`)](https://github.com/grimmory-tools/grimmory/issues/3546) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**koreader:** Ignore body step converting koreader to cfi (`096be9a`)](https://github.com/grimmory-tools/grimmory/issues/3550) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**koreader:** Support paged progress sync with koreader (`37cc9b7`)](https://github.com/grimmory-tools/grimmory/issues/3529) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**koreader:** Sync koreader by book file rather than primary (`5d5eb2e`)](https://github.com/grimmory-tools/grimmory/issues/3531) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**koreader:** Validate xpointer spine matches CFIConverter spine (`0015654`)](https://github.com/grimmory-tools/grimmory/issues/3600) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**metadata:** Restore book detail UI provider links (`d35da0e`)](https://github.com/grimmory-tools/grimmory/issues/3383) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**reader:** Stop appending access token to streaming reader resources (`2363b8d`)](https://github.com/grimmory-tools/grimmory/issues/3583) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**reader:** Stop using token query param in cbx reader HTTP client (`4477ceb`)](https://github.com/grimmory-tools/grimmory/issues/3584) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**shelf:** Handle `null` magic shelf public setting as false (`123d4fd`)](https://github.com/grimmory-tools/grimmory/issues/3502) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**shelf:** Prevent access to other user's magic shelves (`437c665`)](https://github.com/grimmory-tools/grimmory/issues/3504) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**shelf:** Use HTTP exceptions for shelf / magic shelf service (`4458a64`)](https://github.com/grimmory-tools/grimmory/issues/3501) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Consolidate book action functions (`716d0ba`)](https://github.com/grimmory-tools/grimmory/issues/3514) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Consolidate metadata picker fields (`e6bbd85`)](https://github.com/grimmory-tools/grimmory/issues/3524) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Extract book metadata UI into individual components (`10ba42c`)](https://github.com/grimmory-tools/grimmory/issues/3567) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Fall back to start when cfi cannot be parsed (`aa523d8`)](https://github.com/grimmory-tools/grimmory/issues/3526) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Fix form resets from data query refresh (`1d1f8ac`)](https://github.com/grimmory-tools/grimmory/issues/3579) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Fix narrow author edit controls on mobile (`1b6a103`)](https://github.com/grimmory-tools/grimmory/issues/3467) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Improve clarity of book read options (`b8de1d5`)](https://github.com/grimmory-tools/grimmory/issues/3594) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Migrate book metadata center mutations to new data services (`d1867ed`)](https://github.com/grimmory-tools/grimmory/issues/3557) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Migrate metadata center queries to new data services (`76fa381`)](https://github.com/grimmory-tools/grimmory/issues/3556) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Modernise metadata viewer state and internals (`666574f`)](https://github.com/grimmory-tools/grimmory/issues/3595) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Modernised metadata file UI and integrate sidecar data (`f99f819`)](https://github.com/grimmory-tools/grimmory/issues/3569) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Move book review tab to new data services (`64da9d2`)](https://github.com/grimmory-tools/grimmory/issues/3499) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Move note, chapter and reading session tabs to new data services (`8a05a8a`)](https://github.com/grimmory-tools/grimmory/issues/3497) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Move sidecar viewer UI to new data services (`11ea813`)](https://github.com/grimmory-tools/grimmory/issues/3498) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Query book data directly in covers and files tabs (`e7c5c61`)](https://github.com/grimmory-tools/grimmory/issues/3580) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Rebuild book details controls on the shared book menu (`3869e25`)](https://github.com/grimmory-tools/grimmory/issues/3592) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Refine autocomplete and tag inputs (`5b7d079`)](https://github.com/grimmory-tools/grimmory/issues/3577) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Refined sidebar layout and navigation structure (`feb5a5b`)](https://github.com/grimmory-tools/grimmory/issues/3448) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Remove `CustomReuseStrategy` and use default route reuse (`423a320`)](https://github.com/grimmory-tools/grimmory/issues/3598) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Remove table cover lazy loading (`156c59c`)](https://github.com/grimmory-tools/grimmory/issues/3484) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Reorganize book menu and clarify delete options (`b66ef45`)](https://github.com/grimmory-tools/grimmory/issues/3587) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Replace sidebar notification UI with activity box (`09ebc89`)](https://github.com/grimmory-tools/grimmory/issues/3485) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Select and date control refinements (`d0994c5`)](https://github.com/grimmory-tools/grimmory/issues/3576) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Shared book actions and menu sections (`34eecc4`)](https://github.com/grimmory-tools/grimmory/issues/3586) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Shared UI control refinement (`b9d8fc2`)](https://github.com/grimmory-tools/grimmory/issues/3574) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Sidebar edit mode UI with enhanced ordering and visibility controls (`d421d55`)](https://github.com/grimmory-tools/grimmory/issues/3449) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Surface error log notifications as toasts (`b2104f3`)](https://github.com/grimmory-tools/grimmory/issues/3471) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Switch book detail tabs to shared tab components (`1098142`)](https://github.com/grimmory-tools/grimmory/issues/3581) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Text input control refinements (`3bcb4cc`)](https://github.com/grimmory-tools/grimmory/issues/3575) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Use review count label for Hardcover and Audible (`d2676b8`)](https://github.com/grimmory-tools/grimmory/issues/3465) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [**ui:** Use shared metadata fields for editor UI (`7b7ccde`)](https://github.com/grimmory-tools/grimmory/issues/3521) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))
* **v3.7.1:** [Render provider links as URL fields (`2378297`)](https://github.com/grimmory-tools/grimmory/issues/3559) ([71ede0f](https://github.com/kanso-labs/home-assistant-applications/commit/71ede0f02919f8ce787a79f2aff0286839ddcd89))


### Dependencies

* update dependency hassio-addons/bashio to v0.21.0 ([#1461](https://github.com/kanso-labs/home-assistant-applications/issues/1461)) ([fd4fe41](https://github.com/kanso-labs/home-assistant-applications/commit/fd4fe4128af5079997a6c09ce98da9d8cf1bbb26))

## [1.3.0](https://github.com/kanso-labs/home-assistant-applications/compare/grimmory-v1.2.0...grimmory-v1.3.0) (2026-12-21)


### Features

* update ghcr.io/grimmory-tools/grimmory docker tag to v3.7.0 ([#1378](https://github.com/kanso-labs/home-assistant-applications/issues/1378)) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))


### Upstream changes

* **v3.7.0:** [**api:** Add bookdrop restriction to bookdrop cover endpoint (`39efd96`)](https://github.com/grimmory-tools/grimmory/issues/3441) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**api:** Add content restrictions to shelf / book access (`7d7a743`)](https://github.com/grimmory-tools/grimmory/issues/3403) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**api:** Add permission checks to book review endpoints (`4b33e3a`)](https://github.com/grimmory-tools/grimmory/issues/3307) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**api:** Avoid using comma as delimiter in facet request params (`ca36554`)](https://github.com/grimmory-tools/grimmory/issues/3457) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**api:** Emit restrictive content security policy for cover images (`243ffe7`)](https://github.com/grimmory-tools/grimmory/issues/3432) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**api:** Move book access verification to a service (`dc24927`)](https://github.com/grimmory-tools/grimmory/issues/3388) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**bookdrop:** Prevent bookdrop finalization into inaccessible libraries (`580c19d`)](https://github.com/grimmory-tools/grimmory/issues/3453) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**browse:** Add douban rating fields and keep provider ratings in list view (`5d57f1b`)](https://github.com/grimmory-tools/grimmory/issues/3324) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump com.nimbusds:nimbus-jose-jwt from 10.11 to 10.11.1 in /backend (`0d1001b`)](https://github.com/grimmory-tools/grimmory/issues/3422) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump css-what from 8.0.0 to 8.1.0 (`9576dc3`)](https://github.com/grimmory-tools/grimmory/issues/3353) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump dompurify from 3.5.0 to 3.5.1 (`e7e2b7a`)](https://github.com/grimmory-tools/grimmory/issues/3429) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump gradle-wrapper from 9.9.3 to 9.9.4 in /backend (`e6e8850`)](https://github.com/grimmory-tools/grimmory/issues/3424) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump jakarta.xml.bind:jakarta.xml.bind-api from 4.0.5 to 4.0.6 in /backend in the jaxb group (`bbfe353`)](https://github.com/grimmory-tools/grimmory/issues/3338) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump minimatch from 11.0.9 to 11.0.10 (`ac4886a`)](https://github.com/grimmory-tools/grimmory/issues/3315) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump noble/hashes from 2.4.0 to 2.5.0 (`dbadc5e`)](https://github.com/grimmory-tools/grimmory/issues/3428) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump org.glassfish.jaxb:jaxb-runtime from 4.0.9 to 4.0.10 in /backend in the jaxb group (`2ecbbcf`)](https://github.com/grimmory-tools/grimmory/issues/3418) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump org.hibernate.orm from 7.4.17.Final to 7.4.18.Final (`d2bca48`)](https://github.com/grimmory-tools/grimmory/issues/3340) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump org.springdoc:springdoc-openapi-starter-webmvc-api from 3.2.1 to 3.3.0 in /backend (`778df6c`)](https://github.com/grimmory-tools/grimmory/issues/3423) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump org.tukaani:xz from 1.12 to 1.13 in /backend in the compress group (`b15ed67`)](https://github.com/grimmory-tools/grimmory/issues/3420) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump playwright/test from 1.65.1 to 1.65.2 (`39673fe`)](https://github.com/grimmory-tools/grimmory/issues/3356) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump postcss from 8.5.33 to 8.5.34 (`c1eb1dd`)](https://github.com/grimmory-tools/grimmory/issues/3293) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump postcss from 8.5.34 to 8.5.35 (`932664a`)](https://github.com/grimmory-tools/grimmory/issues/3427) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump stylelint from 18.1.0 to 18.2.0 in the stylelint group (`f50278e`)](https://github.com/grimmory-tools/grimmory/issues/3426) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump tailwind-merge from 3.7.0 to 3.7.3 (`3d39249`)](https://github.com/grimmory-tools/grimmory/issues/3355) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump tanstack/angular-query from 5.108.4 to 5.108.7 (`e9281f1`)](https://github.com/grimmory-tools/grimmory/issues/3431) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump tanstack/angular-virtual from 6.1.12 to 6.1.18 (`f28cf54`)](https://github.com/grimmory-tools/grimmory/issues/3354) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump the angular group across 1 directory with 15 updates (`701905a`)](https://github.com/grimmory-tools/grimmory/issues/3425) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump the eslint group across 1 directory with 2 updates (`812bb4f`)](https://github.com/grimmory-tools/grimmory/issues/3419) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump the eslint group across 1 directory with 2 updates (`f74649b`)](https://github.com/grimmory-tools/grimmory/issues/3339) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump the lucide group across 1 directory with 2 updates (`c638dea`)](https://github.com/grimmory-tools/grimmory/issues/3285) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump the lucide group across 1 directory with 2 updates (`d999f36`)](https://github.com/grimmory-tools/grimmory/issues/3417) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump the openng group across 1 directory with 3 updates (`7cf1e3f`)](https://github.com/grimmory-tools/grimmory/issues/3290) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump the oxlint group across 1 directory with 4 updates (`9908542`)](https://github.com/grimmory-tools/grimmory/issues/3288) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump the oxlint group with 3 updates (`5f4862b`)](https://github.com/grimmory-tools/grimmory/issues/3421) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump the vitest group across 1 directory with 2 updates (`ff1abd3`)](https://github.com/grimmory-tools/grimmory/issues/3291) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump types/node from 26.6.11 to 26.6.12 (`453e8ae`)](https://github.com/grimmory-tools/grimmory/issues/3430) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Bump types/node from 26.6.6 to 26.6.11 (`78bc44b`)](https://github.com/grimmory-tools/grimmory/issues/3292) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Update pnpm to 12.25.1 (`427cc93`)](https://github.com/grimmory-tools/grimmory/issues/3316) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**deps:** Update pnpm to 12.29 (`2becc0c`)](https://github.com/grimmory-tools/grimmory/issues/3436) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**email:** Disallow sending a restricted book (`348745d`)](https://github.com/grimmory-tools/grimmory/issues/3389) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**epub:** Reduce duplicate code in epub metadata writer (`a1ff94a`)](https://github.com/grimmory-tools/grimmory/issues/3351) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**i18n:** Sync translations from crowdin (`10cbc08`)](https://github.com/grimmory-tools/grimmory/issues/3442) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**i18n:** Sync translations from crowdin (`124f7a3`)](https://github.com/grimmory-tools/grimmory/issues/3348) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**kobo:** Restrict kobo access to accessible books (`1887317`)](https://github.com/grimmory-tools/grimmory/issues/3390) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**kobo:** Use lenient parser during kobo span map extraction (`c251ff1`)](https://github.com/grimmory-tools/grimmory/issues/3365) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**koreader:** Ignore progress with missing fields to match koreader server (`9778d35`)](https://github.com/grimmory-tools/grimmory/issues/3343) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**metadata:** Removed comic creators reappear after saving (`8ce08ec`)](https://github.com/grimmory-tools/grimmory/issues/3330) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**oidc:** Disable local linking users when auto-provisioning is enabled (`e414478`)](https://github.com/grimmory-tools/grimmory/issues/3387) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Clean up duplicate book navigation buttons (`b594de6`)](https://github.com/grimmory-tools/grimmory/issues/3409) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Clean up synopsis paragraph overflow handling (`b84dc4f`)](https://github.com/grimmory-tools/grimmory/issues/3410) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Enforce consistent chart heights (`349f8c6`)](https://github.com/grimmory-tools/grimmory/issues/3434) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Enhanced tab component and page width (`2f6418c`)](https://github.com/grimmory-tools/grimmory/issues/3445) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Hide rating reset and keep position stable (`da05483`)](https://github.com/grimmory-tools/grimmory/issues/3361) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Merge stats pages into single tabbed page (`1a243c5`)](https://github.com/grimmory-tools/grimmory/issues/3255) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Migrate detail pages to shared page layout and header (`c5686c8`)](https://github.com/grimmory-tools/grimmory/issues/3447) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Migrate top level pages to shared page layout and header (`69cd76b`)](https://github.com/grimmory-tools/grimmory/issues/3446) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Move desktop browse search to page header (`83feaa8`)](https://github.com/grimmory-tools/grimmory/issues/3438) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Move sidebar and layout shell to tailwind (`2879f46`)](https://github.com/grimmory-tools/grimmory/issues/3359) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Page header UI refinement (`a467fb7`)](https://github.com/grimmory-tools/grimmory/issues/3435) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Rename enter keyframes to avoid Safari layer clash (`c9317e4`)](https://github.com/grimmory-tools/grimmory/issues/3378) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Show book title attribute for hover tooltip (`127bf92`)](https://github.com/grimmory-tools/grimmory/issues/3405) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Switch ratings component to native alternative (`5b880e0`)](https://github.com/grimmory-tools/grimmory/issues/3357) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Update bookdrop checkbox component for range selection (`cb34008`)](https://github.com/grimmory-tools/grimmory/issues/3406) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Use author page query for sidebar count (`e04d3bf`)](https://github.com/grimmory-tools/grimmory/issues/3259) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Use brighter primary colour for book card progress bar (`c35ed39`)](https://github.com/grimmory-tools/grimmory/issues/3367) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Use reader background for iPhone Duo right rail (`5f37bcc`)](https://github.com/grimmory-tools/grimmory/issues/3369) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**ui:** Wrap book tags across lines and show expand button (`9e3c88b`)](https://github.com/grimmory-tools/grimmory/issues/3407) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [**watcher:** Respect allowed formats for new files (`9fdd5cb`)](https://github.com/grimmory-tools/grimmory/issues/3224) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [&lt; - Audiobook cover endpoint serves files without `Content-Security-Policy`](https://github.com/grimmory-tools/grimmory/security/advisories/GHSA-jxhr-553h-mv73&gt;) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [&lt; - Book email endpoint discloses files from unassigned libraries](https://github.com/grimmory-tools/grimmory/security/advisories/GHSA-jcr9-wv5m-7r59&gt;) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [&lt; - Bookdrop cover endpoint lacks access controls](https://github.com/grimmory-tools/grimmory/security/advisories/GHSA-xcfv-jg9p-wj7x&gt;) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [&lt; - Bookdrop import finalization does not check library access](https://github.com/grimmory-tools/grimmory/security/advisories/GHSA-gmgg-5r2j-m269&gt;) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [&lt; - Kobo sync API allows access to books from libraries they have no access to](https://github.com/grimmory-tools/grimmory/security/advisories/GHSA-r46v-ppq4-hq95&gt;) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [&lt; - Library-Level Authorization Bypass on Review Read Endpoints](https://github.com/grimmory-tools/grimmory/security/advisories/GHSA-wjq4-6632-ffxj&gt;) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [&lt; - OIDC auto-provisioning bypasses disabled local-account linking](https://github.com/grimmory-tools/grimmory/security/advisories/GHSA-5877-33m3-cm4p&gt;) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [&lt; - Organizing Audiobooks allows limited path traversal](https://github.com/grimmory-tools/grimmory/security/advisories/GHSA-pxq8-5j44-mxcf&gt;) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [&lt; - Shelf assignment and reads bypass book restrictions](https://github.com/grimmory-tools/grimmory/security/advisories/GHSA-7vvr-wgjf-jpcm&gt;) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [`use buildkit-cache-dance` for docker build dependencies (`ebc82be`)](https://github.com/grimmory-tools/grimmory/issues/3321) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [Avoid path traversal when renaming files (`c835904`)](https://github.com/grimmory-tools/grimmory/issues/3452) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [CodeQL storing duplicate cache entries (`f8ab7fb`)](https://github.com/grimmory-tools/grimmory/issues/3319) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [Support java flyway migrations in CI (`ecec103`)](https://github.com/grimmory-tools/grimmory/issues/3322) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))
* **v3.7.0:** [Use setup-gradle for caching (`baf3460`)](https://github.com/grimmory-tools/grimmory/issues/3320) ([ab77eaa](https://github.com/kanso-labs/home-assistant-applications/commit/ab77eaa7012e910ea958e29fdb5633d989bd07a5))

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
