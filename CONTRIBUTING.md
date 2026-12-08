# Contributing

[Français](#contribuer)

Issues are welcome. If something in these tools or this documentation is
wrong, unclear or broken, open an issue with:

* which tool (Android app, Chrome extension, Price Now, MCP server, API) and which version;
* what you did, what you expected, and what happened;
* for a price question, the product's model number and the retailer.

A wrong price or a missing product is also welcome as an issue, or through
<https://www.homegadgets.ca/contact>.

**Pull requests:** this repository holds documentation only. There is no source
code for the tools here and no data. We do not accept pull requests that add or change price
data, product data or retailer data. Corrections to the documentation are
welcome as an issue first.

**Security problems:** do not open a public issue. See [SECURITY.md](SECURITY.md).

Do not put personal information in an issue.

## Checks

Two checks run on this documentation, with Python 3.9 or later and nothing to
install. Run them from the repository root before every push:

```
python tests/disclosure_check.py
python tests/version_check.py
```

* `tests/disclosure_check.py` fails when any text file in the repository
  (README, guides, release notes, changelog) describes how prices are collected
  or checked, or lists which retailers or maker stores are covered. Counts are
  fine. `--self-test` proves the detector fires. The full term list and the
  retailer names are not published here; they are read at run time from the
  private repository when `HG_PRIVATE_REPO` points at a checkout of it, and
  `--require-private` makes a run without them fail.
* `tests/version_check.py` fails when a README or a guide states a version
  other than the one in `versions.json`. Update `versions.json` at each
  release, in the same commit as the README. `--live` also compares
  `versions.json` with the Chrome Web Store listing and the latest release of
  this repository, and, with `HG_PRIVATE_REPO` set, with the extension manifest
  and the Android app version of record.

---

## Contribuer

Les signalements de problèmes (issues) sont les bienvenus : indiquez l'outil,
sa version, ce que vous avez fait et ce qui s'est passé. Ce dépôt ne contient
que de la documentation, ni code source ni données. Nous n'acceptons aucune
demande de fusion (pull request) qui ajoute ou modifie des données de prix, de
produits ou de détaillants. Pour un problème de sécurité, voir
[SECURITY.md](SECURITY.md).

### Vérifications

Deux vérifications portent sur cette documentation (Python 3.9 ou plus récent,
rien à installer). Lancez-les depuis la racine du dépôt avant chaque envoi :
`python tests/disclosure_check.py` (aucun texte ne décrit comment les prix sont
recueillis ou vérifiés, ni ne dresse la liste des détaillants ou des boutiques
de fabricants couverts ; les nombres sont permis) et
`python tests/version_check.py` (chaque version indiquée est celle de
`versions.json`, à mettre à jour à chaque version publiée). Les détails sont
dans la section anglaise ci-dessus.
