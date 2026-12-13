# Changelog

All notable changes to the HomeGadgets.ca Tools repository and the tools it
documents are listed here. Dates are UTC. [Français](CHANGELOG.fr.md)

## 2026-12-12

- 2026-12-12: `server.json` added: the MCP registry entry for the remote server at `https://mcp.homegadgets.ca/mcp` (name `ca.homegadgets/prices`, streamable HTTP, remote only), following the official registry schema of 2025-12-11.
- 2026-12-12: "For agents" section added to both READMEs: links to `/llms.txt`, the OpenAPI description, the plugin manifest, the MCP endpoint and `server.json`, and the usage limits quoted as published on <https://www.homegadgets.ca/api> and <https://www.homegadgets.ca/fr/api>.
- 2026-12-12: Repository homepage set to <https://www.homegadgets.ca>, and topics added for search on GitHub.
- 2026-12-12: `versions.json` checked against what is live: Android app 1.1.0 on Google Play, Chrome extension 0.5.0 in the Chrome Web Store, Price Now 0.4.2612 as the latest release here. No change needed.

## 2026-12-10

### Android app 1.1.0

Live on Google Play on 2026-12-10. What's new in 1.1.0, as on the Google Play listing:

- Up to 10 new offers per product, sorted by price. Open box, refurbished, scratch & dent and used offers each have their own labelled section.
- A 90-day chart of new prices.
- A link to the product's full page on HomeGadgets.ca.
- A short tour on first launch, with the licence agreement. Until you accept it, store links are plain links that earn no commission.
- Send feedback from the About screen.
- Works in both orientations and on tablets, with larger touch targets.

### This repository

- 2026-12-10: Android app 1.1.0 live on Google Play: the table row, the README section and the Google Play badge (EN and fr-CA), linked to the listing.
- 2026-12-10: `docs/android-app.md` and `docs/fr/application-android.md` added: install, use, permissions, privacy (Android 7.0 or later, Canada only, no account).
- 2026-12-10: `versions.json` states the Android app as live, so `tests/version_check.py` requires its version in both READMEs.

## 2026-12-08

- 2026-12-08: Chrome extension version 0.4.5 changed to 0.5.0 in the READMEs, `docs/browser-extension.md` and `docs/fr/installation.md`.
- 2026-12-08: Chrome extension licence screen documented: commission (affiliate) links are used only after you accept the licence at <https://www.homegadgets.ca/extension/licence>; plain links otherwise.
- 2026-12-08: Chrome extension `storage` permission and privacy text now say that your answer to the licence screen is kept on your device, and that after you accept a retailer link carries a short marker.
- 2026-12-08: Price Now: "There is no Mac or Linux version" replaced by "macOS and Linux will come soon" in the README, `docs/price-now.md` and the 0.4.2612 release notes.
- 2026-12-08: Price Now installer size stated as 94.7 MB.
- 2026-12-08: Price Now current version (0.4.2612, stops working 2027-01-31) stated in both READMEs.
- 2026-12-08: Wording on how a live check works removed from the README, `docs/price-now.md` and the 0.4.2612 and 0.4.2611 release notes; the Live tier duration removed from the README and `docs/public-api.md`.
- 2026-12-08: The five tools (Android app, Chrome extension, Price Now for Windows, MCP server, API) named in the opening paragraph and the table of both READMEs.
- 2026-12-08: French release notes for Price Now 0.4.2612 (`releases/price-now/RELEASE_NOTES-v0.4.2612.fr.md`) and a French changelog (`CHANGELOG.fr.md`).
- 2026-12-08: `tests/disclosure_check.py` added: fails when a text file describes how prices are collected or checked, or lists which retailers are covered.
- 2026-12-08: `tests/version_check.py` and `versions.json` added: fail when a README states a version other than the published one. Both checks are described in `CONTRIBUTING.md`.

## [Unreleased]

Release preparation (branch `release-prep`). Nothing here is published until
the owner approves it.

### Added

- README in English and French: what each tool is, its status, and a link to
  its page on homegadgets.ca.
- Price Now risk notice at the top of the README, in English
  (`NOTICE_PRICE_NOW.md`) and French (`docs/fr/NOTICE_PRICE_NOW.md`), the one
  text every surface copies word for word.
- Guides in `docs/`: MCP server, public API, browser extension, Price Now
  (install, use, troubleshooting, privacy, FAQ), and French install steps in
  `docs/fr/installation.md`.
- Price Now licence, `PRICE_NOW_LICENSE.md` and `PRICE_NOW_LICENSE.fr.md`. The
  MIT licence in `LICENSE` covers the documentation only.
- `SECURITY.md` and `CONTRIBUTING.md`.
- Release notes and checksum file for Price Now in `releases/price-now/`.

### Changed

- The README no longer says the MCP server is "coming soon": it has been live
  at `https://mcp.homegadgets.ca/mcp` since before this release.
- The README no longer says the extension does "live price checks": it shows
  prices we recorded, with their dates.

### Tool versions documented

- MCP server: Beta 0.9 (four tools: `search_products`, `get_price`,
  `compare_retailers`, `server_info`).
- Browser extension: HomeGadgets Price Check 0.4.5, Chrome Web Store.
- Price Now for Windows: 0.4.2612 built 2026-12-04 (Experimental), installer not
  code-signed. Its installer shows the licence agreement, which must be accepted
  to install. It stops working on 2027-01-31.

## Price Now downloads

One download location: the Releases page of this repository,
<https://github.com/madriz/homegadgets-tools/releases/latest>. Only the current
version is downloadable. Earlier versions are listed below as history; their
installers are not offered.

The app's update link points to the same address. The earlier repository,
`madriz/homegadgets-downloads`, is archived and its README points here.

### Version history

| Version | Date (UTC) | State |
|---|---|---|
| 0.4.2612 | 2026-12-04 | Public release. Experimental, installer not code-signed. The installer shows the licence agreement (a commission cookie can be set only when you click a retailer link in the app) and cannot install without it. Sends usage notes (see the README). Stops working 2027-01-31. Current. |
| 0.4.2611 | 2026-11-30 | Prepared as a draft, never published. Replaced by 0.4.2612. |
| 0.4.2611 | 2026-11-18 | Test build (pre-release). Stops working 2026-12-06. Replaced by the 2026-11-30 build. |
| 0.4.2610 | 2026-10-10 | Test build (pre-release). Price Now no longer froze the window during a lookup. Replaced by 0.4.2611. |
| 0.3.2610 | 2026-10-09 | First build. Withdrawn to a pre-release. Replaced by 0.4.2610. |

## 2026-07-29

- Repository scaffold: README, CHANGELOG, LICENSE.
