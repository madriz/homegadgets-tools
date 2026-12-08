"""The version numbers the READMEs state must be the published ones.

Run from the repository root:

    python tests/version_check.py           # READMEs and guides against versions.json
    python tests/version_check.py --live    # also versions.json against the live sources

versions.json is the one place the current versions are written. Update it at
each release, in the same commit as the README; this check fails when a README
or a guide states a different number.

What is compared:

* chrome_extension: every "Chrome (x.y.z)", "Price Check, version x.y.z" and
  "Chrome Web Store, version x.y.z" in the READMEs and the extension guides.
* price_now: every Price Now version (0.4.2612 form) in the READMEs and the
  Price Now guide.
* android_app: every "Google Play (x.y.z)" and "version x.y.z" of the app in
  the READMEs and the Android guides. When android_app_live is true, each
  README must state it.

A number after "since" / "depuis" names when a feature started, not the current
version, and is not compared.

--live reads, without signing in to anything:

* the Chrome Web Store listing page (the "Version" in its details);
* the latest release of this repository, madriz/homegadgets-tools, through
  `gh` (Price Now has been published here since 0.4.2612; the earlier
  repository madriz/homegadgets-downloads is archived and its latest release
  only says Price Now has moved, which is printed for information);
* with HG_PRIVATE_REPO set to a checkout of the private repository, the
  extension manifest of record (extension/manifest.json) and the Android app
  version (mobile/app.json).
The Android app has no public listing until it is live on Google Play.

Standard library only. Python 3.9 or later.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V = json.loads((ROOT / "versions.json").read_text(encoding="utf-8"))

SEMVER = r"(\d+\.\d+\.\d+)"
CWS = "https://chromewebstore.google.com/detail/homegadgets-price-check/lfmjfgondkackobifkklnajlinilaeel?hl=en"

READMES = ["README.md", "README.fr.md"]
EXT_FILES = READMES + ["docs/browser-extension.md", "docs/fr/installation.md"]
PN_FILES = READMES + ["docs/price-now.md", "docs/fr/installation.md"]
ANDROID_FILES = READMES + ["docs/android-app.md", "docs/fr/application-android.md"]

PATTERNS = {
    "chrome_extension": [
        rf"\bChrome \({SEMVER}\)",
        rf"Price Check\**,? version {SEMVER}",
        rf"Chrome Web Store, version {SEMVER}",
    ],
    "price_now": [r"(?<![\d.])(0\.\d+\.\d{4})(?![\d.])"],
    "android_app": [
        rf"Google Play \({SEMVER}\)",
        rf"(?:Android app|application Android|app)\**,? version {SEMVER}",
    ],
}
FILES = {"chrome_extension": EXT_FILES, "price_now": PN_FILES, "android_app": ANDROID_FILES}


def mentions(text: str, key: str) -> list[tuple[int, str]]:
    out = []
    for pat in PATTERNS[key]:
        for m in re.finditer(pat, text):
            before = text[max(0, m.start() - 25):m.start()].lower()
            if re.search(r"\b(since|depuis)\b[^\n]*$", before):
                continue
            out.append((text.count("\n", 0, m.start()) + 1, m.group(1)))
    return out


def check_files() -> list[str]:
    errors = []
    counted = {k: 0 for k in PATTERNS}
    for key, files in FILES.items():
        for f in files:
            p = ROOT / f
            if not p.is_file():
                if f in READMES:
                    errors.append(f"{f} is missing")
                continue
            ms = mentions(p.read_text(encoding="utf-8"), key)
            counted[key] += len(ms)
            for line, ver in ms:
                if ver != V[key]:
                    errors.append(f"{f}:{line}: {key} {ver}, but versions.json says {V[key]}")
            if f in READMES:
                need = 0 if key == "android_app" and not V["android_app_live"] else 1
                if len(ms) < need:
                    errors.append(f"{f}: states no {key} version (expected {V[key]})")
    # Rule 133: the check reads real mentions, not an empty population.
    if counted["chrome_extension"] < 4:
        errors.append(f"only {counted['chrome_extension']} extension version mentions found; the patterns no longer match the READMEs")
    if counted["price_now"] < 2:
        errors.append(f"only {counted['price_now']} Price Now version mentions found")
    print(f"versions.json: extension {V['chrome_extension']}, Android {V['android_app']} "
          f"(live: {V['android_app_live']}), Price Now {V['price_now']}. "
          f"Mentions read: {counted}.")
    return errors


def gh_json(args: list[str]):
    r = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip())
    return json.loads(r.stdout)


def check_live() -> list[str]:
    errors = []
    req = urllib.request.Request(CWS, headers={"User-Agent": "Mozilla/5.0 (homegadgets-tools version check)"})
    page = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    flat = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", page))
    m = re.search(rf"Version {SEMVER} Updated", flat)
    if not m:
        errors.append("live: the Chrome Web Store page shows no version")
    else:
        print(f"live: Chrome Web Store version {m.group(1)}")
        if m.group(1) != V["chrome_extension"]:
            errors.append(f"live: Chrome Web Store has {m.group(1)}, versions.json says {V['chrome_extension']}")
    rel = gh_json(["release", "view", "--repo", "madriz/homegadgets-tools", "--json", "tagName"])
    tag = rel["tagName"].lstrip("v")
    print(f"live: latest release of madriz/homegadgets-tools is {rel['tagName']}")
    if tag != V["price_now"]:
        errors.append(f"live: latest Price Now release is {tag}, versions.json says {V['price_now']}")
    try:
        old = gh_json(["release", "view", "--repo", "madriz/homegadgets-downloads", "--json", "tagName,name"])
        print(f"live (information): latest release of madriz/homegadgets-downloads is {old['tagName']} ({old['name']})")
    except RuntimeError as e:
        print(f"live (information): madriz/homegadgets-downloads not read: {e}")
    root = os.environ.get("HG_PRIVATE_REPO")
    if root:
        man = json.loads((Path(root) / "extension" / "manifest.json").read_text(encoding="utf-8"))
        app = json.loads((Path(root) / "mobile" / "app.json").read_text(encoding="utf-8"))["expo"]
        print(f"private: extension manifest {man['version']}, Android app {app['version']} (versionCode {app['android'].get('versionCode')})")
        if man["version"] != V["chrome_extension"]:
            errors.append(f"private: extension manifest is {man['version']}, versions.json says {V['chrome_extension']}")
        if app["version"] != V["android_app"]:
            errors.append(f"private: Android app is {app['version']}, versions.json says {V['android_app']}")
    else:
        print("private: HG_PRIVATE_REPO not set; the manifests of record were not read")
    return errors


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    errors = check_files()
    if "--live" in argv:
        errors += check_live()
    if errors:
        print("\n".join(errors))
        print(f"RED: {len(errors)} finding(s)")
        return 1
    print("GREEN: every stated version matches")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
