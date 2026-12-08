> [!CAUTION]
> **Experimental software. Use at your own risk. Provided as is, with no warranty. HomeGadgets accepts no liability for its use.**

## What it does

Price Now searches the HomeGadgets catalogue of Canadian electronics and appliance prices, then checks a product's price live, from your own computer, at the moment you ask. Each result shows the price we recorded and its date, and the live check shows the price each retailer charges now.

![The Price Now window](https://raw.githubusercontent.com/madriz/homegadgets-tools/main/docs/images/price-now-app-window.png)

## Who it's for

Windows 10 or Windows 11, 64-bit. The installer is 94.7 MB. macOS and Linux will come soon.

## Install

1. Download `HomeGadgets-windows-x64-setup.exe` below.
2. Check the file (next section). If the SHA-256 does not match, do not run it.
3. Run it. Windows shows "Windows protected your PC": choose **More info**, then **Run anyway**.
4. Read the notice and the licence agreement on the installer's first screen, tick **I accept**, and finish the installer. You cannot install Price Now without accepting them.

The installer is not code-signed, which is why Windows shows that warning.

![The installer's licence page](https://raw.githubusercontent.com/madriz/homegadgets-tools/main/docs/images/price-now-installer-licence.png)

## Check the file

SHA-256 of `HomeGadgets-windows-x64-setup.exe` (also in `SHA256SUMS.txt`):

```
a39fc2428c3abd127bfc3fdc17d74b0b66e5ddf9f99bffab39204d706f749194
```

In PowerShell, in the folder you saved it to:

```powershell
Get-FileHash .\HomeGadgets-windows-x64-setup.exe -Algorithm SHA256
```

## What data it sends

To the HomeGadgets server (`mcp.homegadgets.ca`):

- What you type in the search box, and the product a live check is for.
- A random install id made on your computer, and the app's version and build date.
- Usage notes: first run, each launch, each search (the text typed), each product looked up, and for a live check how many retailers answered, how long it took and whether it worked.

It never sends your name, email, account, location, browsing history or any price you see, and the server keeps no IP address for the usage notes. A live check runs on your computer and your own internet connection, so the retailers involved see your IP address, as with any visit.

## When this version stops working

This version (0.4.2612, built 2026-12-04) stops working on **2027-01-31** at 00:00 your local time. It then shows "This version has expired" with a button that opens the latest release on this page: <https://github.com/madriz/homegadgets-tools/releases/latest>.

## Uninstall

Settings > Apps > Installed apps > HomeGadgets > Uninstall.

## Links

- <https://www.homegadgets.ca/apps>
- Privacy policy: <https://www.homegadgets.ca/price-now/privacy>
