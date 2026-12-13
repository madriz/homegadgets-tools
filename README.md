# HomeGadgets.ca Tools

[Français](README.fr.md)

> [!CAUTION]
> **Experimental software. Use at your own risk. Provided as is, with no warranty. HomeGadgets accepts no liability for its use.**
>
> This covers Price Now, the Windows app. Its installer is not code-signed, so Windows shows a warning. Prices it returns may be wrong, incomplete or out of date: check the retailer before you buy.

**[Download the latest version of Price Now](https://github.com/madriz/homegadgets-tools/releases/latest)** (Windows 10 or 11, 64-bit).

[HomeGadgets.ca](https://www.homegadgets.ca) compares what Canadian retailers
charge for electronics and appliances, in Canadian dollars. This repository is
the public home of the five tools that use that data outside the website: the
Android app, the Chrome extension, Price Now for Windows, the MCP server and
the API. For each one: what it is, where it stands, how to install it, and what
it sends.

There is no source code for the tools in this repository; `tests/` holds two
small checks for this documentation (see [CONTRIBUTING.md](CONTRIBUTING.md)).
The MCP server and the API are
hosted services, the extension is installed from the Chrome Web Store, and the
Price Now installer is attached to this repository's
[Releases](https://github.com/madriz/homegadgets-tools/releases/latest).

## The tools

| Tool | Status | What it is | Page on homegadgets.ca |
|------|--------|------------|------------------------|
| **Android app** | Live on Google Play (1.1.0) | Search, scan a barcode, see the top 10 new offers and a 90-day price chart, and keep a watchlist with price alerts. No account. | [/apps/android](https://www.homegadgets.ca/apps/android) |
| **Chrome extension** | Live in Chrome (0.5.0). Not in Edge Add-ons yet. | Click it on a Canadian retailer product page to see the lowest price we recorded. | [/extension](https://www.homegadgets.ca/extension) |
| **Price Now for Windows** | **Experimental** | A Windows app that checks a product's price live, from your own computer. | [/apps/price-now](https://www.homegadgets.ca/apps/price-now) |
| **MCP server** | Live | A remote MCP server an AI assistant can call for Canadian prices. No key. | [/mcp](https://www.homegadgets.ca/mcp) |
| **API** | Live | A read-only REST API for Canadian prices: anonymous, free key, or Live tier. | [/api](https://www.homegadgets.ca/api) |

Every tool is read-only: it reports prices and links, and never places an
order. Every price is from a Canadian retailer or brand store, in CAD.

## For agents

Machine-readable entry points for AI agents and other programs. No key, no
account.

| What | Where |
|------|-------|
| Site summary for language models | <https://www.homegadgets.ca/llms.txt> |
| OpenAPI 3.1 description of the public API | <https://www.homegadgets.ca/public/v1/openapi.json> |
| Plugin manifest | <https://www.homegadgets.ca/.well-known/ai-plugin.json> |
| MCP server (streamable HTTP, no authentication) | `https://mcp.homegadgets.ca/mcp` |
| MCP registry entry for that server | [server.json](server.json) (`ca.homegadgets/prices`) |

**Usage limits, as published on <https://www.homegadgets.ca/api>:**

* "25 lookups a day per caller, at most 5 products per answer. The same
  question again within the hour is free."
* "One address collects at most 100 a day, however many clients it presents."
* Free key: "500 lookups a day per key, reset at 00:00 UTC."
* "A spent daily budget will not free up before 00:00 UTC." Tell your user
  when it resets instead of retrying.

The MCP server and the API each have their own allowance. Details:
[MCP server](#mcp-server) and [Public API](#public-api) below.

## MCP server

A remote [Model Context Protocol](https://modelcontextprotocol.io) server over
streamable HTTP. There is nothing to install.

```
https://mcp.homegadgets.ca/mcp
```

* **No key, no account, no signup.** Leave authentication empty.
* **Read-only.** It reports prices and links. It cannot place an order.
* **Canada only.** A request that names a location outside Canada is declined
  before any lookup.
* **Recorded prices, not live quotes.** Each price carries the date we
  recorded it. An offer we have not confirmed within 14 days is not returned.

**Add it to a client:** in any client that supports remote MCP servers, add a
new server (some clients call it a connector), paste the URL above and leave
authentication empty. The client then lists the four tools. A client that only
supports local servers it starts itself cannot use this endpoint.

**The four tools:**

| Tool | What it does |
|------|--------------|
| `search_products` | Free-text search (brand, model or name) with optional category, brand and price filters. Returns ranked matches, each with its best in-stock price and the retailer offering it. Location is optional; without one the result is national. |
| `get_price` | The best current in-stock offer for one product, identified by a keyword, a brand and model, a manufacturer part number, or a product id. A Canadian location (province, city or postal code) is required. |
| `compare_retailers` | For one product: the best price, the average, the highest, and how many retailers carry it. Location is optional. |
| `server_info` | The server version and what it does and does not support. |

**Limits (free, anonymous):**

* 25 lookups a day per caller, and at most 100 a day from one address.
* At most 5 products per answer.
* The same question again within the hour is free.
* Connecting and listing the tools never count.
* The count resets at 00:00 UTC. Over the limit, the tool returns a normal
  result that says when it resets, never an HTTP error.

Guide: [docs/mcp-server.md](docs/mcp-server.md).

## Public API

A read-only REST API. Full reference: <https://www.homegadgets.ca/api>.
Machine-readable: <https://www.homegadgets.ca/public/v1/openapi.json>.

| Access | How to get it | Allowance | What it returns |
|--------|---------------|-----------|-----------------|
| Anonymous | Nothing to ask for | 25 lookups a day per caller, at most 5 products per answer | Recorded prices: the two cheapest in-stock offers and a count of retailers |
| Free key | The form on [/api](https://www.homegadgets.ca/api) (name and email) | 500 lookups a day per key | Same as anonymous |
| Live tier | Issued by hand to approved partners, through [/contact](https://www.homegadgets.ca/contact) | Per key | A price checked at the moment you ask, with the full per-retailer list |

Search the catalogue:

```bash
curl "https://www.homegadgets.ca/public/v1/search?q=lg%2065%20inch%20tv&limit=5"
```

Best recorded price for one model number, deliverable in Ontario:

```bash
curl "https://www.homegadgets.ca/public/v1/price?mpn=98UT9000PUA&province=ON"
```

With a free key, send it in the `X-API-Key` header. Limits reset at 00:00 UTC.
Over the limit the API answers HTTP 429 with a `Retry-After` header and a JSON
body that says why.

Guide: [docs/public-api.md](docs/public-api.md).

## Chrome extension

**HomeGadgets Price Check**, version 0.5.0, in the
[Chrome Web Store](https://chromewebstore.google.com/detail/homegadgets-price-check/lfmjfgondkackobifkklnajlinilaeel).
It is not in the Microsoft Edge Add-ons store yet.

**What it does:** on a product page at a Canadian retailer we follow, click its
icon. If we carry that product, the panel shows the lowest price we recorded
for a new unit, the retailer, and the date we saw it. A cheaper open box or
returned unit is shown separately and labelled. Where we have the history, it
also shows the lowest and highest new price over the last 90 days.

**What it does not do:** it does not run when a page loads, does not read the
pages you visit, does not change the page, does not touch a cart or checkout,
has no coupons, and puts no number on its icon.

**Recorded prices, not live.** Every price is one we recorded, with its date.
Check the retailer before you buy.

**Licence screen (since 0.5.0):** the first time you open the panel, it asks
you to accept the
[licence agreement](https://www.homegadgets.ca/extension/licence). Commission
(affiliate) links are used only after you accept. Until then, the panel still
shows prices, and its retailer links are plain links with no affiliate tag. A
commission cookie can be set only when you click a retailer link in the panel.
The extension never sets a cookie itself and never changes a link on a page.

**Permissions:** `activeTab` (the one tab you clicked it on, after the click),
`scripting` (to read the product details that page publishes, after the click)
and `storage` (your language choice, your answer to the licence screen and a
random number used for anonymous usage counts, kept on your device). It asks
for no access to any website.

**Privacy:** after a click on a retailer site we follow, it sends the page
address, the product details the page publishes, and a model number if the
page shows one. It counts five anonymous usage events, each the result of a
click. Your answer to the licence screen is never sent on its own; after you
accept, a link to a retailer carries a short marker saying so. Some links are
affiliate links. Full policy: <https://www.homegadgets.ca/extension#privacy>.

Guide: [docs/browser-extension.md](docs/browser-extension.md).

## Price Now (Windows): Experimental

Read the caution notice at the top of this page before you download it.

**What it does:** searches the HomeGadgets catalogue and checks a product's
price live, from your own computer and your own internet connection, at the
moment you ask.

**System requirements:** Windows 10 or Windows 11, 64-bit; Microsoft Edge
WebView2 (already in Windows 11; the installer downloads it if missing);
94.7 MB for the installer; an internet connection whenever you use the app.
macOS and Linux will come soon.

**Current version:** 0.4.2612, built 2026-12-04. It stops working on
2027-01-31.

**Download:** `HomeGadgets-windows-x64-setup.exe` from this repository's
[Releases](https://github.com/madriz/homegadgets-tools/releases/latest). Each release
lists the file's SHA-256.

**Install:**

1. Download `HomeGadgets-windows-x64-setup.exe`.
2. Check the SHA-256 in PowerShell, from the folder you saved it to:
   `Get-FileHash .\HomeGadgets-windows-x64-setup.exe -Algorithm SHA256`.
   Compare it with the value in the release notes. **If the checksum does not
   match, do not run it.**
3. Run it. The installer is not code-signed, so Windows shows "Windows
   protected your PC". Choose **More info**, then **Run anyway**.
   Step by step: [Windows protected your PC](docs/price-now.md#windows-protected-your-pc).
4. Read the notice on the installer's first screen and tick **I accept** to
   continue.

**First run:** search for a product by name, brand or model number. Each result
shows the price we recorded and its date. Choose **Price Now** on a result to
check it live.

**Limits:** 50 live checks a day; 100 catalogue searches a day per install.
Each version stops working on a set date, stated in its release notes, and then
asks you to install the new one from
[Releases](https://github.com/madriz/homegadgets-tools/releases/latest).

**Uninstall:** Settings > Apps > Installed apps > HomeGadgets > Uninstall.

**What it sends:** to the HomeGadgets server (`mcp.homegadgets.ca`): what you
typed in the search box or the product a live check is for, a random install id
made on your computer, and the app's name, version, build date and app
identifier. Since version 0.4.2612 (built 2026-12-04) it also sends usage
notes: first run, each launch, each search (the text typed), each product
looked up, and for a live check how many retailers answered, how long it took
and whether it worked. Never a price. It never sends an account, name, email,
location or browsing history, and the server keeps no IP address for these
notes. A live check runs on your computer and your own internet connection, so
the retailers involved see your IP address, as with any visit.

**Privacy:** [docs/price-now.md#privacy](docs/price-now.md#privacy) and
<https://www.homegadgets.ca/privacy>.

**Licence:** Price Now is free to download and use, and is not open source. It
ships under its own licence: [PRICE_NOW_LICENSE.md](PRICE_NOW_LICENSE.md).

Guide: [docs/price-now.md](docs/price-now.md).

## Android app

<a href="https://play.google.com/store/apps/details?id=ca.homegadgets.app"><img src="docs/images/badges/google-play-en.png" alt="Get it on Google Play" height="80"></a>

**HomeGadgets** for Android, version 1.1.0, live on Google Play. Canada only.

**What it does:**

* Search the HomeGadgets catalogue by name, brand or model number.
* Scan a product's barcode with the camera. The picture stays on your phone;
  only the barcode number is sent.
* For a product, the top 10 new offers we recorded, each with its retailer and
  date, and a 90-day price chart.
* A watchlist, with price alerts listed in the app.
* A link to the product's full page on homegadgets.ca.
* English and French.
* No account: there is nothing to sign in to.

**System requirements:** Android 7.0 or later (API level 24), and an internet
connection.

**What it sends:** your searches (the text you type, or the barcode number you
scan), the products you watch and your alert choices, and a random id made on
your phone. It never sends your name, email or location.

**Licence:** <https://www.homegadgets.ca/apps/android/licence>.
**Privacy:** <https://www.homegadgets.ca/apps/android/privacy>.

Guide: [docs/android-app.md](docs/android-app.md).

## Security, contributing, changes

* Report a vulnerability: [SECURITY.md](SECURITY.md).
* Issues are welcome: [CONTRIBUTING.md](CONTRIBUTING.md).
* Changes: [CHANGELOG.md](CHANGELOG.md).
* Contact: <https://www.homegadgets.ca/contact>.

## Licence

The MIT licence in [LICENSE](LICENSE) covers the documentation in this
repository only. It does not cover the Price Now program or its installer
([PRICE_NOW_LICENSE.md](PRICE_NOW_LICENSE.md)), the HomeGadgets name and logo,
or the price data served by the MCP server and the API (see
<https://www.homegadgets.ca/terms>).

HomeGadgets is independent and is not affiliated with or endorsed by any
retailer or manufacturer. Product, brand and retailer names belong to their
owners.
