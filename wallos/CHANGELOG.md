# Changelog

All notable changes to this application are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.2.1](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v2.2.0...wallos-v2.2.1) (2027-01-02)


### Dependencies

* update dependency hassio-addons/bashio to v0.21.0 ([#1461](https://github.com/kanso-labs/home-assistant-applications/issues/1461)) ([fd4fe41](https://github.com/kanso-labs/home-assistant-applications/commit/fd4fe4128af5079997a6c09ce98da9d8cf1bbb26))

## [2.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v2.1.1...wallos-v2.2.0) (2027-01-01)


### Features

* update bellamy/wallos docker tag to v6.3.0 ([#1453](https://github.com/kanso-labs/home-assistant-applications/issues/1453)) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* update bellamy/wallos docker tag to v6.4.0 ([#1457](https://github.com/kanso-labs/home-assistant-applications/issues/1457)) ([cd25b53](https://github.com/kanso-labs/home-assistant-applications/commit/cd25b531d82e52fc244ace87e0fe78ec7b8c706b))


### Upstream changes

* **v6.3.0:** [**ai:** treat one-time purchases as lifetime in on-demand recommendations](https://github.com/ellite/Wallos/commit/164073cd6b496d6b50aa5cee0679e7021aad2342) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [**ci:** refresh the image's system packages daily instead of reusing a cached layer](https://github.com/ellite/Wallos/commit/842f82419ffaf988186594bf7d5e4f76505bdd22) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [**dashboard:** add an option to convert the prices to the main currency (550aed2), closes](https://github.com/ellite/Wallos/issues/1142) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [**i18n:** add the current password and login limit strings to the other languages](https://github.com/ellite/Wallos/commit/16c298ce47be51a05bacc9a37f87d92ddf3b8c4b) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [**notifications:** report a refused notification as failed, not sent](https://github.com/ellite/Wallos/commit/98538bbc9a2ea1322dcaf13ebb4408ee0b52738c) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [**settings:** keep the convert prices setting usable with keyless providers](https://github.com/ellite/Wallos/commit/a1c8691001e6c87b51c5071f52ccd93ce9737b15) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [apply the category total rule to folder cards](https://github.com/ellite/Wallos/commit/29d75e00c9d91bae30f5dd8b79bb0288a14dfaba) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [include the server URL in single subscription calendar exports too](https://github.com/ellite/Wallos/commit/88c2a1263ad1e9af5b61868bd41faa3c479bd8dc) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [keep a price in its own currency when there is no exchange rate to convert it](https://github.com/ellite/Wallos/commit/de634ffdce15d93245317c7326912efe802f510e) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [leave a category total off when its currencies cannot be converted](https://github.com/ellite/Wallos/commit/2b2fbd8121a40815be5cf05aeee5d68bde65fdad) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [rewrite account names that were stored escaped twice](https://github.com/ellite/Wallos/commit/2cc34d23d9fb12d709ff458a9e6eec0c6522ed1b) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [show the amount still due this calendar month on the dashboard (by davidcelekli)](https://github.com/ellite/Wallos/issues/1362) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [stop escaping stored names twice on the settings, profile, admin and dashboard pages](https://github.com/ellite/Wallos/commit/a00ab63cefe1b30fda5ac47b3f45c9d895b3ebef) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [translate the dashboard price conversion setting](https://github.com/ellite/Wallos/commit/069e3571212285b30b43cf962b95a3d1f8d4d0d4) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.0:** [use one amount due rule everywhere, counting one-time purchases and leaving out paid payments](https://github.com/ellite/Wallos/commit/8c8f8bfd99261936d713f46e0dff4b362a4cdfb7) ([2c371cd](https://github.com/kanso-labs/home-assistant-applications/commit/2c371cd702fb920ddb1927c26ba3d696a94d45b4))
* **v6.3.1:** [**security:** stop serving the database directory, including SQLite's journal (GHSA-xm63-h555-wm8r, reported by skybleak333)](https://github.com/ellite/Wallos/commit/98ab06893695f2b08816ce48ce506aef62315ec2) ([cd25b53](https://github.com/kanso-labs/home-assistant-applications/commit/cd25b531d82e52fc244ace87e0fe78ec7b8c706b))
* **v6.3.1:** [**security:** store only a digest of stay-logged-in tokens and end the ones stored readable](https://github.com/ellite/Wallos/commit/16064d548b6af9a9bfa4266de3afbea059202cb4) ([cd25b53](https://github.com/kanso-labs/home-assistant-applications/commit/cd25b531d82e52fc244ace87e0fe78ec7b8c706b))
* **v6.3.2:** [**security:** give every uploaded picture a unique name so one account cannot overwrite another's (reported by Chester Lin)](https://github.com/ellite/Wallos/commit/2a894734bd080a943f3e830c43f3cee61638c37d) ([cd25b53](https://github.com/kanso-labs/home-assistant-applications/commit/cd25b531d82e52fc244ace87e0fe78ec7b8c706b))
* **v6.3.3:** [**security:** keep login failures apart for usernames that differ only in case](https://github.com/ellite/Wallos/commit/e8a04f329d718fa5d5c7a9245eebb38f42545cf7) ([cd25b53](https://github.com/kanso-labs/home-assistant-applications/commit/cd25b531d82e52fc244ace87e0fe78ec7b8c706b))
* **v6.3.4:** [**security:** link single sign-on to an existing account only after its password (reported by MAYASEVEN Netwalker)](https://github.com/ellite/Wallos/commit/f1ea463f53fffe6fc337e3dcf48d61400d194f44) ([cd25b53](https://github.com/kanso-labs/home-assistant-applications/commit/cd25b531d82e52fc244ace87e0fe78ec7b8c706b))
* **v6.3.4:** [**security:** never run scripts from the cron pages and escape what they print (GHSA-q6f3-m4gp-5q4q, reported by tuananh1704)](https://github.com/ellite/Wallos/commit/0e2bd5ea502ec82e47e6e08a353fa9d5e3a6ad01) ([cd25b53](https://github.com/kanso-labs/home-assistant-applications/commit/cd25b531d82e52fc244ace87e0fe78ec7b8c706b))
* **v6.4.0:** [**api:** let a Bearer header count only when the request has no key of its own](https://github.com/ellite/Wallos/commit/a3d773982c722a11df6549cdd8fcb1a2344e7b44) ([cd25b53](https://github.com/kanso-labs/home-assistant-applications/commit/cd25b531d82e52fc244ace87e0fe78ec7b8c706b))
* **v6.4.0:** [**api:** read and save the dashboard widget order](https://github.com/ellite/Wallos/commit/b23a7b82a4f0cb92d48a1981bfde14e124d58233) ([cd25b53](https://github.com/kanso-labs/home-assistant-applications/commit/cd25b531d82e52fc244ace87e0fe78ec7b8c706b))
* **v6.4.0:** [**dashboard:** compact the widget editor's button and toggles and let it fill the page](https://github.com/ellite/Wallos/commit/423d9e52513de3379b35f15d07ad09e7d0b9cdd3) ([cd25b53](https://github.com/kanso-labs/home-assistant-applications/commit/cd25b531d82e52fc244ace87e0fe78ec7b8c706b))
* **v6.4.0:** [**dashboard:** translate the widget editor and number its migration after the security fix](https://github.com/ellite/Wallos/commit/965da52b801d2374b48e7970afd1ec93e15bf914) ([cd25b53](https://github.com/kanso-labs/home-assistant-applications/commit/cd25b531d82e52fc244ace87e0fe78ec7b8c706b))
* **v6.4.0:** [nothing is still due before a subscription's start date](https://github.com/ellite/Wallos/commit/b2858553934ccf1e3a51b6ced9528e5aaee6f2de) ([cd25b53](https://github.com/kanso-labs/home-assistant-applications/commit/cd25b531d82e52fc244ace87e0fe78ec7b8c706b))

## [2.1.1](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v2.1.0...wallos-v2.1.1) (2026-12-26)


### Bug Fixes

* update bellamy/wallos docker tag to v6.2.1 ([#1408](https://github.com/kanso-labs/home-assistant-applications/issues/1408)) ([533426e](https://github.com/kanso-labs/home-assistant-applications/commit/533426e401e6720aae4741aace05286a3e20e1d9))


### Upstream changes

* **v6.2.1:** [**security:** apply the standard-user internal address setting to SMTP servers](https://github.com/ellite/Wallos/commit/3ed06ddc32133edf0b81457afaf7e166d0ac8e0a) ([533426e](https://github.com/kanso-labs/home-assistant-applications/commit/533426e401e6720aae4741aace05286a3e20e1d9))
* **v6.2.1:** [**security:** connect to the validated address for user SMTP servers to stop DNS rebinding](https://github.com/ellite/Wallos/commit/c768165791e04a7fdf8415cf821d6fc48cfcf0c0) ([533426e](https://github.com/kanso-labs/home-assistant-applications/commit/533426e401e6720aae4741aace05286a3e20e1d9))
* **v6.2.1:** [**security:** enforce session identity check in cronjobs validate.php](https://github.com/ellite/Wallos/commit/2ac5f263ce22242ea3227f2d7b64b6ccb5020cc6) ([533426e](https://github.com/kanso-labs/home-assistant-applications/commit/533426e401e6720aae4741aace05286a3e20e1d9))
* **v6.2.1:** [**security:** expire remember-me tokens and require current password for sensitive account actions](https://github.com/ellite/Wallos/commit/16311aab78e8e049b739baf9267974f8ae440cc4) ([533426e](https://github.com/kanso-labs/home-assistant-applications/commit/533426e401e6720aae4741aace05286a3e20e1d9))
* **v6.2.1:** [**security:** prevent SSRF bypass when outbound HTTP proxy is configured](https://github.com/ellite/Wallos/commit/f684fd15cb6b8cf4421969e85bbfbb284f3d0a72) ([533426e](https://github.com/kanso-labs/home-assistant-applications/commit/533426e401e6720aae4741aace05286a3e20e1d9))
* **v6.2.1:** [**security:** refuse webhook hosts that curl would decode into a different name](https://github.com/ellite/Wallos/commit/754c8223a09e7c90d85fe28f9b74f0a6e37bd66c) ([533426e](https://github.com/kanso-labs/home-assistant-applications/commit/533426e401e6720aae4741aace05286a3e20e1d9))
* **v6.2.1:** [keep the account id in the cancellation cron so later channels are checked against the right user](https://github.com/ellite/Wallos/commit/f49ac092a017982be5c0b3ba248acbd92b29f8c3) ([533426e](https://github.com/kanso-labs/home-assistant-applications/commit/533426e401e6720aae4741aace05286a3e20e1d9))

## [2.1.0](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v2.0.0...wallos-v2.1.0) (2026-12-17)


### Features

* update bellamy/wallos docker tag to v6.2.0 ([#1340](https://github.com/kanso-labs/home-assistant-applications/issues/1340)) ([b215907](https://github.com/kanso-labs/home-assistant-applications/commit/b215907ba969cfacae1206a7e44cfc363406a1ec))


### Upstream changes

* **v6.2.0:** [**ui:** keep list view columns aligned when a subscription has no payment method](https://github.com/ellite/Wallos/commit/0db9201918d103550aa3e81b13389a25d2741578) ([b215907](https://github.com/kanso-labs/home-assistant-applications/commit/b215907ba969cfacae1206a7e44cfc363406a1ec))
* **v6.2.0:** [api/users/register.php, no_users in login options, and registration shared by the page and the endpoint](https://github.com/ellite/Wallos/commit/0f40dbc3d04bb63aea56cdd5d7044c7e526324fc) ([b215907](https://github.com/kanso-labs/home-assistant-applications/commit/b215907ba969cfacae1206a7e44cfc363406a1ec))

## [2.0.0](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v1.2.1...wallos-v2.0.0) (2026-12-14)


### ⚠ BREAKING CHANGES

* update bellamy/wallos docker tag to v6 ([#1292](https://github.com/kanso-labs/home-assistant-applications/issues/1292))

### Features

* update bellamy/wallos docker tag to v6 ([#1292](https://github.com/kanso-labs/home-assistant-applications/issues/1292)) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))


### Upstream changes

* **v6.0.0:** [**api:** accept an empty payment method when adding a subscription](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** account deletion, new API key, calendar token, usage figures, database backup and restore, and which login links to show](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** add AI provider and recommendation endpoints](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** add endpoints to save and test notification settings](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** add folder, clone, renew, unmark paid and bulk edit endpoints](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** add payment method sorting and logo search endpoints](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** add per-user data export and import](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** add profile, avatar and password endpoints](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** add two-factor authentication endpoint](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** add user management endpoints](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** allow removing a logo and exporting without images](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** carry the recorded cost history in the data export, and convert old points in the trend graph](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** cover the rest of the admin page, keep masked secrets and leave environment settings alone](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** include budgets in data export and import](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** keep the budget period when only some fields are sent, and cover all period settings](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** let the settings endpoint drop custom colors](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** make the web logo search work and let each source and the Google key state be asked for](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** never authenticate with a third-party key field](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** reorder categories](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** sign in with username, password and two-factor code to get the API key](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** sign the mobile app in through the browser, single sign-on included](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** switch a notification channel or change AI settings without sending stored secrets again](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**api:** word the password refusal for the person who reads it](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [**i18n:** missing accents in the Portuguese texts](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [add data export and import to the profile page](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [count payments due on the 1st of next month in the cost forecast](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [importing data replaces what the account has, with a warning first](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [keep an environment-managed OIDC client secret out of the admin page](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [keep the billing day of month-end subscriptions through short months](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [keep the themed logo variant when cloning a subscription](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [leave a logo with colour on its own backing alone instead of inverting the backing](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [measure billing progress and paid status by calendar periods instead of 30-day months](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [picking a category deselects "No category"](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [refresh only the account's own currencies when the main currency changes](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [refuse a duplicate username when the administrator adds a user](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [restate exchange rates when the main currency changes, and add an API endpoint to refresh them](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** [stop a subscription being chosen as its own replacement](https://github.com/ellite/Wallos/commit/2f1301326c58dfe63635ced6077ad4205279aec4) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.0:** importing data replaces what the account has, with a warning first ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.0.1:** [run each scheduled job once in the Docker image](https://github.com/ellite/Wallos/issues/1341) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.1.0:** [**api:** offer registration on a server without users so the app can set it up](https://github.com/ellite/Wallos/commit/3a6fe9e262f2abd9aeda0ebc06e74e260de7bb38) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.1.0:** [new accounts start with logo backgrounds removed and a logo version for each theme](https://github.com/ellite/Wallos/commit/3a6fe9e262f2abd9aeda0ebc06e74e260de7bb38) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.1.0:** [report a payment method icon that could not be written instead of saving a missing file](https://github.com/ellite/Wallos/issues/930) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.1.0:** [send every outbound request through the configured proxy, not only rates and logos](https://github.com/ellite/Wallos/issues/1338) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))
* **v6.1.1:** [**api:** refuse in Demo Mode what the web pages refuse and what would lock out or wipe a public demo](https://github.com/ellite/Wallos/commit/5f1a7b94a807767748fb627e9a49fd96df617b46) ([8f24437](https://github.com/kanso-labs/home-assistant-applications/commit/8f24437ae1346beffee1184463455d71d3bff8d2))

## [1.2.1](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v1.2.0...wallos-v1.2.1) (2026-12-04)


### Bug Fixes

* update bellamy/wallos docker tag to v5.13.1 ([#1265](https://github.com/kanso-labs/home-assistant-applications/issues/1265)) ([f1585e1](https://github.com/kanso-labs/home-assistant-applications/commit/f1585e12b3ca958f5096122c8b502758f179ac5b))


### Upstream changes

* **v5.13.1:** [**security:** centralize logo URL fetching and normalize scheme when pinning port to prevent SSRF bypass](https://github.com/ellite/Wallos/commit/77e981386a53a28ba359a9bce1f9df92f145e554) ([f1585e1](https://github.com/kanso-labs/home-assistant-applications/commit/f1585e12b3ca958f5096122c8b502758f179ac5b))
* **v5.13.1:** [**security:** check ownership of the edited subscription before rewriting its payer and category links](https://github.com/ellite/Wallos/commit/77e981386a53a28ba359a9bce1f9df92f145e554) ([f1585e1](https://github.com/kanso-labs/home-assistant-applications/commit/f1585e12b3ca958f5096122c8b502758f179ac5b))
* **v5.13.1:** [**security:** end other signed-in sessions when the password is changed or reset](https://github.com/ellite/Wallos/commit/77e981386a53a28ba359a9bce1f9df92f145e554) ([f1585e1](https://github.com/kanso-labs/home-assistant-applications/commit/f1585e12b3ca958f5096122c8b502758f179ac5b))
* **v5.13.1:** [**security:** escape currency symbol in iCal exports to prevent CRLF injection](https://github.com/ellite/Wallos/commit/77e981386a53a28ba359a9bce1f9df92f145e554) ([f1585e1](https://github.com/kanso-labs/home-assistant-applications/commit/f1585e12b3ca958f5096122c8b502758f179ac5b))
* **v5.13.1:** [**security:** escape OIDC-provided usernames at storage and on cron and header output](https://github.com/ellite/Wallos/commit/77e981386a53a28ba359a9bce1f9df92f145e554) ([f1585e1](https://github.com/kanso-labs/home-assistant-applications/commit/f1585e12b3ca958f5096122c8b502758f179ac5b))
* **v5.13.1:** [**security:** invalidate stale sessions of deleted accounts and stop reusing user ids](https://github.com/ellite/Wallos/commit/77e981386a53a28ba359a9bce1f9df92f145e554) ([f1585e1](https://github.com/kanso-labs/home-assistant-applications/commit/f1585e12b3ca958f5096122c8b502758f179ac5b))
* **v5.13.1:** [**security:** use a calendar-only token in the iCal export URL instead of the API key](https://github.com/ellite/Wallos/commit/77e981386a53a28ba359a9bce1f9df92f145e554) ([f1585e1](https://github.com/kanso-labs/home-assistant-applications/commit/f1585e12b3ca958f5096122c8b502758f179ac5b))

## [1.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v1.1.0...wallos-v1.2.0) (2026-11-29)


### Features

* update bellamy/wallos docker tag to v5.13.0 ([#1199](https://github.com/kanso-labs/home-assistant-applications/issues/1199)) ([ef207c0](https://github.com/kanso-labs/home-assistant-applications/commit/ef207c09fff3b72a01df169eaef64344adaabbfd))


### Upstream changes

* **v5.13.0:** [**i18n:** add Hindi (hi) translation](https://github.com/ellite/Wallos/issues/1335) ([ef207c0](https://github.com/kanso-labs/home-assistant-applications/commit/ef207c09fff3b72a01df169eaef64344adaabbfd))

## [1.1.0](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v1.0.0...wallos-v1.1.0) (2026-11-29)


### Features

* update bellamy/wallos docker tag to v5.12.0 ([#1197](https://github.com/kanso-labs/home-assistant-applications/issues/1197)) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))


### Upstream changes

* **v5.12.0:** [accept one-time purchases when creating and editing through the API](https://github.com/ellite/Wallos/issues/1326) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))
* **v5.12.0:** [allow slow local AI recommendations to finish](https://github.com/ellite/Wallos/commit/15d97705e5dd8703566b87eb00bf1dbcf78baf96) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))
* **v5.12.0:** [exclude extension and cross-origin requests from service worker caching](https://github.com/ellite/Wallos/issues/1322) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))
* **v5.12.0:** [handle local password recovery for OIDC-created accounts](https://github.com/ellite/Wallos/commit/cde0ce367e72c2418d5aba081eded8ae6c964d47) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))
* **v5.12.0:** [honor disabled SMTP encryption in every email job](https://github.com/ellite/Wallos/issues/956) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))
* **v5.12.0:** [make migrations atomic and finish schema setup before serving requests](https://github.com/ellite/Wallos/issues/921) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))
* **v5.12.0:** [prevent currency provider notes from collapsing on mobile](https://github.com/ellite/Wallos/commit/cde0ce367e72c2418d5aba081eded8ae6c964d47) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))
* **v5.12.0:** [release session locks during remote logo searches](https://github.com/ellite/Wallos/issues/1096) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))
* **v5.12.0:** [require patched NGINX in container builds](https://github.com/ellite/Wallos/issues/1320) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))
* **v5.12.0:** [restore scheduled notification jobs at startup](https://github.com/ellite/Wallos/issues/958) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))
* **v5.12.0:** [scale price distribution bins to subscription amounts](https://github.com/ellite/Wallos/issues/1242) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))
* **v5.12.0:** [support multiple saved AI providers with an active provider selector](https://github.com/ellite/Wallos/commit/cde0ce367e72c2418d5aba081eded8ae6c964d47) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))
* **v5.12.0:** [support outbound proxies for currency providers and logo catalogues](https://github.com/ellite/Wallos/issues/1327) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))
* **v5.12.0:** [support paid actions on dashboard and calendar popups](https://github.com/ellite/Wallos/issues/1310) ([1d7f348](https://github.com/kanso-labs/home-assistant-applications/commit/1d7f348a6ebc5e72bbaf0d413e83dd05fdacb3e3))

## [1.0.0](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.7.3...wallos-v1.0.0) (2026-11-26)


### Features

* **wallos:** release 1.0.0 ([8b40839](https://github.com/kanso-labs/home-assistant-applications/commit/8b40839cbc21ceadfcce7c26e184ed55ba4a29f3))

## [0.7.3](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.7.2...wallos-v0.7.3) (2026-11-25)


### Dependencies

* update dependency hassio-addons/bashio to v0.20.0 ([#1135](https://github.com/kanso-labs/home-assistant-applications/issues/1135)) ([d6f4a0e](https://github.com/kanso-labs/home-assistant-applications/commit/d6f4a0e4d2816c9a035b94875b77c6063651821c))

## [0.7.2](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.7.1...wallos-v0.7.2) (2026-11-20)


### Bug Fixes

* update bellamy/wallos docker tag to v5.11.3 ([#1109](https://github.com/kanso-labs/home-assistant-applications/issues/1109)) ([332f20b](https://github.com/kanso-labs/home-assistant-applications/commit/332f20b895a80dfe8c9b1b097e4d87c44c959327))


### Upstream changes

* **v5.11.3:** [**security:** deny access to the database and temp folders on Apache](https://github.com/ellite/Wallos/commit/b42104177bdbecda84d31c2d4e4b5a0f54218a5f) ([332f20b](https://github.com/kanso-labs/home-assistant-applications/commit/332f20b895a80dfe8c9b1b097e4d87c44c959327))
* **v5.11.3:** [**security:** fill managed SMTP fields in the test email only for the admin](https://github.com/ellite/Wallos/commit/b42104177bdbecda84d31c2d4e4b5a0f54218a5f) ([332f20b](https://github.com/kanso-labs/home-assistant-applications/commit/332f20b895a80dfe8c9b1b097e4d87c44c959327))
* **v5.11.3:** [**security:** re-validate every redirect hop in the logo and payment searches](https://github.com/ellite/Wallos/commit/b42104177bdbecda84d31c2d4e4b5a0f54218a5f) ([332f20b](https://github.com/kanso-labs/home-assistant-applications/commit/332f20b895a80dfe8c9b1b097e4d87c44c959327))
* **v5.11.3:** [**security:** require a login for the logo and payment search endpoints](https://github.com/ellite/Wallos/commit/b42104177bdbecda84d31c2d4e4b5a0f54218a5f) ([332f20b](https://github.com/kanso-labs/home-assistant-applications/commit/332f20b895a80dfe8c9b1b097e4d87c44c959327))
* **v5.11.3:** [**security:** require the current password to change the account password](https://github.com/ellite/Wallos/commit/b42104177bdbecda84d31c2d4e4b5a0f54218a5f) ([332f20b](https://github.com/kanso-labs/home-assistant-applications/commit/332f20b895a80dfe8c9b1b097e4d87c44c959327))
* **v5.11.3:** [**security:** revoke remember-me logins when the password changes or is reset](https://github.com/ellite/Wallos/commit/b42104177bdbecda84d31c2d4e4b5a0f54218a5f) ([332f20b](https://github.com/kanso-labs/home-assistant-applications/commit/332f20b895a80dfe8c9b1b097e4d87c44c959327))
* **v5.11.3:** [**security:** throttle failed password logins](https://github.com/ellite/Wallos/commit/b42104177bdbecda84d31c2d4e4b5a0f54218a5f) ([332f20b](https://github.com/kanso-labs/home-assistant-applications/commit/332f20b895a80dfe8c9b1b097e4d87c44c959327))

## [0.7.1](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.7.0...wallos-v0.7.1) (2026-11-19)


### Bug Fixes

* update bellamy/wallos docker tag to v5.11.2 ([#1080](https://github.com/kanso-labs/home-assistant-applications/issues/1080)) ([6b07496](https://github.com/kanso-labs/home-assistant-applications/commit/6b07496dda5c9ad6424d09606427468332496849))


### Upstream changes

* **v5.11.2:** [validate subscription frequency and harden payment loops against infinite execution](https://github.com/ellite/Wallos/commit/1c470f8c99648fd4633e94108ceae268dddc5a76) ([6b07496](https://github.com/kanso-labs/home-assistant-applications/commit/6b07496dda5c9ad6424d09606427468332496849))

## [0.7.0](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.6.4...wallos-v0.7.0) (2026-11-08)


### Features

* update bellamy/wallos docker tag to v5.11.1 ([#989](https://github.com/kanso-labs/home-assistant-applications/issues/989)) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))


### Upstream changes

* **v5.11.0:** [**admin:** group the instance notification settings in an accordion](https://github.com/ellite/Wallos/commit/10f7993d64ec0213c9d31c5e5b967e4a87f30167) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**currency:** add allratestoday.com as a second exchange-rate provider (thanks cahthuranag)](https://github.com/ellite/Wallos/issues/1291) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**folders:** delete a user's folders together with the account](https://github.com/ellite/Wallos/commit/7b8f29eebb57de9c24e525ef6bcd59081647e8b1) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**folders:** keep folder cards in step with AJAX list refresh](https://github.com/ellite/Wallos/commit/e62a04720921879ba6b1d906bf4b70d6e304543c) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**folders:** show full folder totals on page load too](https://github.com/ellite/Wallos/commit/41b1a77f52e3215a130480c19cb57078cbff4bb9) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**notifications:** one Gotify server for the installation, tokens stay personal (thanks thorstenhornung1)](https://github.com/ellite/Wallos/issues/1234) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**notifications:** one ntfy server for the installation, topics stay personal (thanks thorstenhornung1)](https://github.com/ellite/Wallos/issues/1233) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**notifications:** one Pushover application for the installation, user keys stay personal (thanks thorstenhornung1)](https://github.com/ellite/Wallos/issues/1235) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**notifications:** one Telegram bot for the installation, chat ids stay personal (thanks thorstenhornung1)](https://github.com/ellite/Wallos/issues/1232) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**notifications:** translate renewal notifications into each user's language (thanks Hellraiser28)](https://github.com/ellite/Wallos/issues/1280) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**notifications:** translate the cancellation notifications and the remaining titles](https://github.com/ellite/Wallos/commit/3a5678700f05b438ede15fe6c260585ef735794c) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**paid:** drop mark-as-paid from the flipped card, fix the swipe width and restyle the swipe button](https://github.com/ellite/Wallos/commit/5e9bb7642a6281c92d26378d0c94d2ffc50568fa) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**paid:** show the paid state and actions when the list refreshes through AJAX](https://github.com/ellite/Wallos/commit/34b4106b331ac82da147c5c6a82c991e77800e5b) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**paid:** use an outline icon for the swipe paid button](https://github.com/ellite/Wallos/commit/62c93c5132cd06fd46ae4554ccbe4a7698753ce6) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**pwa:** don't pair a newer page with the old worker's cached assets (thanks iamvicliu)](https://github.com/ellite/Wallos/issues/1279) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [**ui:** remove the green and red hover effects from the subscription dropdown](https://github.com/ellite/Wallos/commit/a449fe3691299cecbd96ba20f7186fa9a46ee619) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [add all missing translation keys](https://github.com/ellite/Wallos/commit/aafe4068f580f384351c23a7ec612afc8774a901) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [add mark/unmark paid buttons to subscriptions (thanks NodeJSmith)](https://github.com/ellite/Wallos/issues/1139) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [add missing translation keys for the instance Gotify server](https://github.com/ellite/Wallos/commit/c53c49b58a467ee2cb84e7787e4540c76644ddd3) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [add missing translation keys for the instance ntfy server](https://github.com/ellite/Wallos/commit/85f37fd2281765064bf8160dbd0392ef442faa68) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [add missing translation keys for the instance Pushover application](https://github.com/ellite/Wallos/commit/38f75cac201845c3c9ff62510123e220b588c774) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [add missing translation keys for the pay period and the instance Telegram bot](https://github.com/ellite/Wallos/commit/cb2011befa57d2f22e0829bdb38b953e87f6cb95) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [add missing translation keys for the renewal notifications](https://github.com/ellite/Wallos/commit/df574290de1f35aa203b3e8ced8508fa0b5a679e) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [add the missing delete and backup messages and fix the api_key_saved typo](https://github.com/ellite/Wallos/commit/1fa38f00e2e5b3f1e1e781d0497748fcdbed26b7) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [colored folders to group subscriptions (thanks Itaromi)](https://github.com/ellite/Wallos/issues/1156) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [continue notifications after SMTP exceptions (thanks rmtshnik)](https://github.com/ellite/Wallos/issues/1281) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [count whole payments in amount due this month (thanks ganeshmshetty)](https://github.com/ellite/Wallos/issues/1285) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [create the database when the file exists but has no tables](https://github.com/ellite/Wallos/issues/1302) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.0:** [scope statistics and calendar to the user's pay period (thanks gwpreston)](https://github.com/ellite/Wallos/issues/1213) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))
* **v5.11.1:** [escape folder names on output and let the Telegram test use the instance bot](https://github.com/ellite/Wallos/commit/259b12e862f20f2253cedbfa73bbacc7ed5b6b14) ([db29411](https://github.com/kanso-labs/home-assistant-applications/commit/db294119cb09ba2ae325da8d1e0ab14b278ce1f3))

## [0.6.4](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.6.3...wallos-v0.6.4) (2026-11-02)


### Bug Fixes

* update bellamy/wallos docker tag to v5.10.4 ([#942](https://github.com/kanso-labs/home-assistant-applications/issues/942)) ([9422696](https://github.com/kanso-labs/home-assistant-applications/commit/9422696db98860a76d9a0abdd9adb580582bb423))


### Upstream changes

* **v5.10.4:** [**ui:** stop plain-text taps from opening Chrome's Touch to Search](https://github.com/ellite/Wallos/issues/1298) ([9422696](https://github.com/kanso-labs/home-assistant-applications/commit/9422696db98860a76d9a0abdd9adb580582bb423))
* **v5.10.4:** [**vuln:** stored XSS in statistics page names and chart legend](https://github.com/ellite/Wallos/issues/1298) ([9422696](https://github.com/kanso-labs/home-assistant-applications/commit/9422696db98860a76d9a0abdd9adb580582bb423))
* **v5.10.4:** [**vuln:** stored XSS in subscriptions list names, headings and filter menus](https://github.com/ellite/Wallos/issues/1298) ([9422696](https://github.com/kanso-labs/home-assistant-applications/commit/9422696db98860a76d9a0abdd9adb580582bb423))
* **v5.10.4:** [missing _ for save_user.php in profile.php](https://github.com/ellite/Wallos/commit/e0f2d1d05e9e7e919f13fba22a34d36174f26fa9) ([9422696](https://github.com/kanso-labs/home-assistant-applications/commit/9422696db98860a76d9a0abdd9adb580582bb423))

## [0.6.3](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.6.2...wallos-v0.6.3) (2026-10-31)


### Bug Fixes

* update bellamy/wallos docker tag to v5.10.3 ([#937](https://github.com/kanso-labs/home-assistant-applications/issues/937)) ([ce0dcbd](https://github.com/kanso-labs/home-assistant-applications/commit/ce0dcbd15b1a0fd5f9c4eee82f73346b9f9fa4ef))


### Upstream changes

* **v5.10.3:** [**vuln:** stored XSS in admin context via unescaped push-service response in sendnotifications.php](https://github.com/ellite/Wallos/issues/1295) ([ce0dcbd](https://github.com/kanso-labs/home-assistant-applications/commit/ce0dcbd15b1a0fd5f9c4eee82f73346b9f9fa4ef))

## [0.6.2](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.6.1...wallos-v0.6.2) (2026-10-24)


### Bug Fixes

* update bellamy/wallos docker tag to v5.10.2 ([#874](https://github.com/kanso-labs/home-assistant-applications/issues/874)) ([ce9138b](https://github.com/kanso-labs/home-assistant-applications/commit/ce9138bafd6de651c02400ecf4b52c2c9ba1f9ba))


### Upstream changes

* **v5.10.2:** [**docker:** fall back to IPv4-only nginx when IPv6 is unavailable](https://github.com/ellite/Wallos/issues/1287) ([ce9138b](https://github.com/kanso-labs/home-assistant-applications/commit/ce9138bafd6de651c02400ecf4b52c2c9ba1f9ba))

## [0.6.1](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.6.0...wallos-v0.6.1) (2026-10-21)


### Bug Fixes

* update bellamy/wallos docker tag to v5.10.1 ([#853](https://github.com/kanso-labs/home-assistant-applications/issues/853)) ([a953f96](https://github.com/kanso-labs/home-assistant-applications/commit/a953f96b3aa3b809f8c5443e43d10af601505d59))


### Upstream changes

* **v5.10.1:** [**docker:** rebuild on php 8.3.36 to pick up the security release (CVE-2026-109618, CVE-2026-109619)](https://github.com/ellite/Wallos/commit/9e560ed091035b9524aca28e4e6026b2a1bac8f9) ([a953f96](https://github.com/kanso-labs/home-assistant-applications/commit/a953f96b3aa3b809f8c5443e43d10af601505d59))
* **v5.10.1:** [**docker:** rebuild on php 8.3.36 to pick up the security release (CVE-2026-109618, CVE-2026-109619)](https://github.com/ellite/Wallos/commit/a540a9e3146cdf689d88e2e5b2d2f8acbb1e064f) ([a953f96](https://github.com/kanso-labs/home-assistant-applications/commit/a953f96b3aa3b809f8c5443e43d10af601505d59))

## [0.6.0](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.5.1...wallos-v0.6.0) (2026-10-20)


### Features

* update bellamy/wallos docker tag to v5.10.0 ([#815](https://github.com/kanso-labs/home-assistant-applications/issues/815)) ([03ae5ce](https://github.com/kanso-labs/home-assistant-applications/commit/03ae5ceab6722f947afe389303224f4982a7cc3d))


### Upstream changes

* **v5.10.0:** [**bulk:** keep payer and category rows in step with bulk delete and set-category](https://github.com/ellite/Wallos/commit/b3a4d9879848e7d430d9f700fc2b8ec824dbab7c) ([03ae5ce](https://github.com/kanso-labs/home-assistant-applications/commit/03ae5ceab6722f947afe389303224f4982a7cc3d))
* **v5.10.0:** [**bulk:** polish the bulk toolbar and keep Apply disabled until it has something to apply](https://github.com/ellite/Wallos/commit/29b5b5d2a1e62ab97fbef0c817bf60e8e7037e55) ([03ae5ce](https://github.com/kanso-labs/home-assistant-applications/commit/03ae5ceab6722f947afe389303224f4982a7cc3d))
* **v5.10.0:** [**i18n:** rename default names when switching between any two languages](https://github.com/ellite/Wallos/commit/b3acdc0672aea5fa73a960c2f6617ef68065812b) ([03ae5ce](https://github.com/kanso-labs/home-assistant-applications/commit/03ae5ceab6722f947afe389303224f4982a7cc3d))

## [0.5.1](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.5.0...wallos-v0.5.1) (2026-10-19)


### Bug Fixes

* **wallos:** stream ingress uploads so a large backup can be restored ([#784](https://github.com/kanso-labs/home-assistant-applications/issues/784)) ([7877a7e](https://github.com/kanso-labs/home-assistant-applications/commit/7877a7ec89cc2c2b3918c995c03e9adebd437200))

## [0.5.0](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.4.0...wallos-v0.5.0) (2026-10-18)


### Features

* **wallos:** add a hosts option so sign-in can use Authentik's .local name ([#769](https://github.com/kanso-labs/home-assistant-applications/issues/769)) ([bbf17f0](https://github.com/kanso-labs/home-assistant-applications/commit/bbf17f09d35ef1b224786e1c61d6c4d509e4bad4))

## [0.4.0](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.3.0...wallos-v0.4.0) (2026-10-17)


### Features

* update bellamy/wallos docker tag to v5.9.0 ([#733](https://github.com/kanso-labs/home-assistant-applications/issues/733)) ([37dd15d](https://github.com/kanso-labs/home-assistant-applications/commit/37dd15da3c1363d966efdd0b9ae9eb443cebfe39))


### Bug Fixes

* **wallos:** stop asking GitHub for a new version ([#717](https://github.com/kanso-labs/home-assistant-applications/issues/717)) ([70d1909](https://github.com/kanso-labs/home-assistant-applications/commit/70d19096438ef6896959560d1933a491a1a81d21))


### Upstream changes

* **v5.8.4:** [**i18n:** complete Arabic translation and plural "days before" label](https://github.com/ellite/Wallos/issues/1266) ([37dd15d](https://github.com/kanso-labs/home-assistant-applications/commit/37dd15da3c1363d966efdd0b9ae9eb443cebfe39))
* **v5.9.0:** [**pwa:** rename the static cache when a script or stylesheet changes](https://github.com/ellite/Wallos/commit/1d37f898d458c97dee70c09767588a58e715af5b) ([37dd15d](https://github.com/kanso-labs/home-assistant-applications/commit/37dd15da3c1363d966efdd0b9ae9eb443cebfe39))
* **v5.9.0:** [**stats:** drop point labels and dates from the cost trend graph](https://github.com/ellite/Wallos/commit/3a1da1c00677766201588cae7baa247b112a1934) ([37dd15d](https://github.com/kanso-labs/home-assistant-applications/commit/37dd15da3c1363d966efdd0b9ae9eb443cebfe39))
* **v5.9.0:** [**subscriptions:** allow several categories per subscription](https://github.com/ellite/Wallos/commit/d750eacc6b6bb80bc25d365cd378671589d25ffb) ([37dd15d](https://github.com/kanso-labs/home-assistant-applications/commit/37dd15da3c1363d966efdd0b9ae9eb443cebfe39))
* **v5.9.0:** [**subscriptions:** allow several payers per subscription](https://github.com/ellite/Wallos/commit/faa0226801ca6fc85326efa212c33c8f19525798) ([37dd15d](https://github.com/kanso-labs/home-assistant-applications/commit/37dd15da3c1363d966efdd0b9ae9eb443cebfe39))
* **v5.9.0:** [**subscriptions:** show card actions as a 2x2 grid](https://github.com/ellite/Wallos/commit/a224dd2b2dc332673c3043aeb1095a364e8a4302) ([37dd15d](https://github.com/kanso-labs/home-assistant-applications/commit/37dd15da3c1363d966efdd0b9ae9eb443cebfe39))

## [0.3.0](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.2.0...wallos-v0.3.0) (2026-10-16)


### Features

* **wallos:** open Wallos through ingress ([#670](https://github.com/kanso-labs/home-assistant-applications/issues/670)) ([fd5c289](https://github.com/kanso-labs/home-assistant-applications/commit/fd5c289b33390f5ae5d6ee716bd927165826ceb7))

## [0.2.0](https://github.com/kanso-labs/home-assistant-applications/compare/wallos-v0.1.0...wallos-v0.2.0) (2026-10-12)


### Features

* **wallos:** add Wallos as an application ([#609](https://github.com/kanso-labs/home-assistant-applications/issues/609)) ([0f2ff7c](https://github.com/kanso-labs/home-assistant-applications/commit/0f2ff7c195e26eba40cb0d17e3c3cb1dbdd843f5))

## [0.1.0]

### Added

- Initial release, running Wallos 5.8.3.
