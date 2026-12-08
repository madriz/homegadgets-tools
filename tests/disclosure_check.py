"""The disclosure rule for this public repository (owner, 2026-12-08, item C).

No public text may describe HOW prices are collected or checked, and none may
list WHICH retailers or maker stores are covered or excluded. Counts such as
"140+ retailers" are fine.

Run from the repository root:

    python tests/disclosure_check.py            # scan every text file
    python tests/disclosure_check.py --self-test  # prove the detector fires

It scans every text file tracked by git in this repository (README, docs,
release notes, changelog, licences), in English and French. It exits 1 on any
finding and prints the file, the line and the sentence.

Two halves:

1. The terms in this file (TERMS below). They are general words, so the file
   can be public.
2. The full term list and the retailer names, which are not published here,
   because a list of covered retailers in a public file is exactly what the
   rule forbids. They are read at run time from the private repository of
   record when the environment variable HG_PRIVATE_REPO points at a checkout
   of it: the term list from frontend-homegadgets/lib/disclosure-rule.test.ts
   and the retailer names from backend/app/mcp/fulfillment_data.py, with the
   same rules as that test (a maker's store counts only by its full store name
   or its web address, never by the brand alone; two or more retailer names in
   one sentence is a list). Without it the run says PARTIAL; with
   --require-private a missing private source fails the run.

Standard library only. Python 3.9 or later.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent

# Files that hold the patterns themselves, or are not text, are not scanned.
SKIP = {"tests/disclosure_check.py"}
TEXT_SUFFIXES = {".md", ".txt", ".json", ".html", ".yml", ".yaml", ".py", ".js", ".mjs", ""}

# (label, pattern). Case-insensitive. English and Canadian French.
TERMS: list[tuple[str, re.Pattern[str]]] = [(l, re.compile(p, re.I)) for l, p in [
    # how prices are collected
    ("scrape / scraper / scraping", r"\bscrap(e|es|ed|er|ers|ing)\b"),
    ("grattage / moissonnage", r"\b(grattage|moissonnage|moissonneur)\b"),
    ("crawl / crawler", r"\bcrawl(s|ed|er|ers|ing)?\b|\brobot d'indexation\b"),
    ("headless", r"\bheadless\b"),
    ("browser automation tools", r"\b(playwright|puppeteer|selenium|chromium)\b"),
    ("browser automation", r"\b(browser automation|automated browsers?|navigateurs? (automatisés?|sans interface))\b"),
    # how a live check works (item C)
    ("reads the retailer's page",
     r"\b(reads?|reading|read from|opens?|loads?|fetch(es|ed)?)\s+(the\s+|each\s+|a\s+)?retailers?'?(s)?'?\s+(own\s+)?(web\s*)?pages?\b"),
    ("lit la page du détaillant",
     r"\b(lit|lisent|lire|ouvre|ouvrent|charge|chargent)\s+(la|les)\s+pages?\s+(du|des)\s+détaillants?\b"),
    ("automated page reads", r"\b(automated|automatic)\s+(page\s+)?(reads?|requests?|visits?)\b|\blectures? automatisées?\b"),
    ("refused the read", r"\brefus(ed|es)?\s+the\s+read\b|\brefuse(nt)? la lecture\b"),
    ("what the retailer's page says", r"\bretailer'?s'?\s+page\s+says\b"),
    ("read from the retailer", r"\bread\s+from\s+the\s+retailers?\b|\blu(e|s|es)?\s+(chez|sur le site d[ue]s?)\s+(le\s+)?détaillants?\b"),
    ("retailer pages (the live check's input)", r"\bretailer\s+pages\b|\bpages\s+des\s+détaillants\b"),
    ("concurrency (N at a time)", r"\b\d+\s+(at a time|in parallel|concurrent(ly)?|à la fois|en parallèle|simultanément)\b"),
    ("timeout in seconds", r"\b\d+\s*(seconds?|secondes?|secs?)\b"),
]]

PRIVATE_TEST = "frontend-homegadgets/lib/disclosure-rule.test.ts"
PRIVATE_REGISTRY = "backend/app/mcp/fulfillment_data.py"
GENERIC_WORDS = {"Appliance", "Camera"}


# ------------------------------------------------------------------ private half

def js_regex(body: str, flags: str) -> re.Pattern[str]:
    return re.compile(body, re.I if "i" in flags else 0)


def private_terms(root: Path) -> list[tuple[str, re.Pattern[str]]]:
    src = (root / PRIVATE_TEST).read_text(encoding="utf-8")
    at = src.index("const METHOD_TERMS")
    block = src[at:src.index("];", at)]
    out = []
    for m in re.finditer(r"\[\s*'([^']+)'\s*,\s*/((?:\\/|[^/\n])+)/([a-z]*)\s*\]", block):
        out.append((m.group(1), js_regex(m.group(2).replace("\\/", "/"), m.group(3))))
    if len(out) < 15:
        raise SystemExit(f"read only {len(out)} terms from {PRIVATE_TEST}; the parser no longer matches it")
    return out


def private_names(root: Path) -> list[tuple[str, str, re.Pattern[str]]]:
    """(display form, slug, regex), with the rules of the private test."""
    src = (root / PRIVATE_REGISTRY).read_text(encoding="utf-8")
    meta_at = src.index("RETAILER_METADATA:")
    meta = src[meta_at:src.index("\n}\n", meta_at)]
    ful_at = src.index("RETAILER_FULFILLMENT:")
    ful = src[ful_at:src.index("\n}\n", ful_at)]
    oem = set(re.findall(r'^\s+"([a-z0-9_]+)":\s+_oem\(', ful, re.M))
    out = []
    slugs = 0
    for m in re.finditer(r'^\s+"([a-z0-9_]+)":\s+\(\s*"([^"]+)",\s*"([^"]+)"', meta, re.M):
        slug, display, url = m.groups()
        slugs += 1
        host = re.sub(r"^www\.", "", urlparse(url).hostname or "")
        forms = {host, ".".join(host.split(".")[-2:])}
        is_oem = slug in oem
        if not is_oem or re.search(r"\b(Canada|Store)\b", display):
            forms.add(display)
        short = re.sub(r"\s+Canada$", "", display)
        if not is_oem and short not in GENERIC_WORDS:
            forms.add(short)
        for f in forms:
            if len(f) >= 3:
                out.append((f, slug, re.compile(r"(?<![\w.])" + re.escape(f) + r"(?![\w])")))
    if slugs < 150 or len(oem) < 50:
        raise SystemExit(f"read {slugs} retailers and {len(oem)} maker stores from {PRIVATE_REGISTRY}; too few")
    return out


# ------------------------------------------------------------------ scanning

def text_files() -> list[str]:
    files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", check=True).stdout.split("\n")
    # Untracked, not ignored files too, so a new file is scanned before its first commit.
    files += subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], cwd=ROOT,
                            capture_output=True, text=True, encoding="utf-8", check=True).stdout.split("\n")
    out = []
    for f in sorted({x for x in files if x}):
        p = ROOT / f
        if f in SKIP or not p.is_file() or p.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if f.startswith("DIFF_") and f.endswith(".patch"):
            continue
        out.append(f)
    return out


def units(text: str) -> list[tuple[int, str]]:
    """(line number, sentence). HTML comments removed; lines joined into paragraphs."""
    text = re.sub(r"<!--[\s\S]*?-->", lambda m: "\n" * m.group(0).count("\n"), text.replace("\r\n", "\n"))
    out = []
    para, start = [], 1
    for i, line in enumerate(text.split("\n") + [""], 1):
        if line.strip() == "" or line.lstrip().startswith(("|", "#", "```", "* ", "- ", "> ")) or re.match(r"\s*\d+\.\s", line):
            if para:
                out.append((start, " ".join(para)))
            para, start = [], i
            if line.strip():
                para, start = [line.strip()], i
            continue
        if not para:
            start = i
        para.append(line.strip())
    res = []
    for ln, p in out:
        for s in re.split(r"(?<=[.!?])\s+", p):
            if s.strip():
                res.append((ln, re.sub(r"\s+", " ", s).strip()))
    return res


def findings(rel: str, text: str, terms, names) -> list[str]:
    out = []
    for ln, s in units(text):
        for label, rx in terms:
            if rx.search(s):
                out.append(f"{rel}:{ln}: method term \"{label}\" in: {s[:180]}")
        if names:
            hit = {}
            for form, slug, rx in names:
                if slug not in hit and form in s and rx.search(s):
                    hit[slug] = form
            if len(hit) >= 2:
                out.append(f"{rel}:{ln}: retailer list ({len(hit)} names) in: {s[:180]}")
    return sorted(set(out))


def load(require_private: bool):
    terms, names, note = list(TERMS), [], "PARTIAL: HG_PRIVATE_REPO is not set, so the private term list and the retailer names were not read"
    root = os.environ.get("HG_PRIVATE_REPO")
    if root:
        r = Path(root)
        got = []
        if (r / PRIVATE_TEST).is_file():
            seen = {l for l, _ in terms}
            terms += [(l, p) for l, p in private_terms(r) if l not in seen]
            got.append("private term list")
        if (r / PRIVATE_REGISTRY).is_file():
            names = private_names(r)
            got.append(f"{len({s for _, s, _ in names})} retailer names")
        missing = [x for x, f in (("term list", PRIVATE_TEST), ("registry", PRIVATE_REGISTRY)) if not (r / f).is_file()]
        note = "FULL: read " + " and ".join(got) if not missing else f"PARTIAL: read {', '.join(got) or 'nothing'}; missing in HG_PRIVATE_REPO: {', '.join(missing)}"
    if require_private and not note.startswith("FULL"):
        raise SystemExit(f"--require-private: {note}")
    return terms, names, note


def self_test(terms, names) -> int:
    bad = [
        "A live check reads the retailer's own page, so it can take a while.",
        "Some retailers refuse automated page reads.",
        "It checks 8 at a time and gives up after 90 seconds.",
        "We scrape prices with a headless browser.",
        "La vérification lit la page du détaillant.",
    ]
    good = [
        "Install the browser extension.",
        "macOS and Linux will come soon.",
        "We track prices from 140+ Canadian retailers.",
        "A live check runs on your computer and your own internet connection.",
        "X-RateLimit-Reset (seconds until reset).",
    ]
    ok = True
    for s in bad:
        if not findings("self-test", s, terms, names):
            print(f"SELF-TEST FAIL: not flagged: {s}")
            ok = False
    for s in good:
        f = findings("self-test", s, terms, names)
        if f:
            print(f"SELF-TEST FAIL: flagged: {f}")
            ok = False
    if names:
        if not findings("self-test", f"Prices from {names[0][0]} and {names[-1][0]}.", terms, names):
            print("SELF-TEST FAIL: a two-name retailer list was not flagged")
            ok = False
    print("self-test", "OK" if ok else "FAILED")
    return 0 if ok else 1


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    terms, names, note = load("--require-private" in argv)
    if "--self-test" in argv:
        return self_test(terms, names)
    files = text_files()
    # Rule 133: the population is not empty.
    assert len(files) >= 10, f"only {len(files)} text files found"
    assert any(f == "README.md" for f in files) and any(f == "README.fr.md" for f in files), "READMEs not scanned"
    all_f = []
    for f in files:
        all_f += findings(f, (ROOT / f).read_text(encoding="utf-8", errors="replace"), terms, names)
    print(f"disclosure: {len(files)} files, {len(terms)} terms. {note}.")
    if all_f:
        print("\n".join(all_f))
        print(f"RED: {len(all_f)} finding(s)")
        return 1
    print("GREEN: no finding")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
