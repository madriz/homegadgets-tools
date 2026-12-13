# Journal des modifications

Les modifications notables du dépôt HomeGadgets.ca Tools et des outils qu'il
documente sont listées ici. Les dates sont en UTC. [English](CHANGELOG.md)

## 2026-12-12

- 2026-12-12 : ajout de `server.json` : la fiche du registre MCP pour le serveur distant `https://mcp.homegadgets.ca/mcp` (nom `ca.homegadgets/prices`, HTTP diffusable, à distance seulement), selon le schéma officiel du registre du 2025-12-11.
- 2026-12-12 : section « Pour les agents » ajoutée aux deux README : liens vers `/llms.txt`, la description OpenAPI, le manifeste de plugiciel, le point d'accès MCP et `server.json`, et les limites d'utilisation citées telles que publiées sur <https://www.homegadgets.ca/api> et <https://www.homegadgets.ca/fr/api>.
- 2026-12-12 : page d'accueil du dépôt fixée à <https://www.homegadgets.ca> et sujets (topics) ajoutés pour la recherche sur GitHub.
- 2026-12-12 : `versions.json` comparé à ce qui est publié : application Android 1.1.0 sur Google Play, extension Chrome 0.5.0 dans le Chrome Web Store, Price Now 0.4.2612 comme dernière version ici. Aucun changement nécessaire.

## 2026-12-10

### Application Android 1.1.0

Sur Google Play depuis le 2026-12-10. Nouveautés de la version 1.1.0, comme sur la fiche Google Play :

- Jusqu'à 10 offres neuves par produit, triées par prix. Boîte ouverte, remis à neuf, égratigné/bosselé, usagé : chaque état a sa section.
- Graphique des prix neufs sur 90 jours.
- Lien vers la fiche complète sur HomeGadgets.ca.
- Présentation au démarrage, avec le contrat de licence. Sans votre accord, les liens sont ordinaires, sans commission.
- Commentaires depuis l'écran À propos.
- Les deux orientations et les tablettes, zones tactiles plus grandes.

### Ce dépôt

- 2026-12-10 : application Android 1.1.0 sur Google Play : la ligne du tableau, la section du README et le badge Google Play (anglais et français canadien), liés à la fiche.
- 2026-12-10 : ajout de `docs/android-app.md` et de `docs/fr/application-android.md` : installation, utilisation, autorisations, confidentialité (Android 7.0 ou plus récent, Canada seulement, aucun compte).
- 2026-12-10 : `versions.json` indique que l'application Android est publiée ; `tests/version_check.py` exige donc sa version dans les deux README.

## 2026-12-08

- 2026-12-08 : version de l'extension Chrome changée de 0.4.5 à 0.5.0 dans les README, `docs/browser-extension.md` et `docs/fr/installation.md`.
- 2026-12-08 : écran de licence de l'extension Chrome documenté : les liens de commission (liens d'affiliation) ne sont utilisés qu'après l'acceptation du contrat de licence, à <https://www.homegadgets.ca/fr/extension/licence> ; des liens ordinaires sinon.
- 2026-12-08 : l'autorisation `storage` et le texte de confidentialité de l'extension Chrome indiquent maintenant que votre réponse à l'écran de licence est conservée sur votre appareil et qu'après votre acceptation, un lien vers un détaillant porte une courte marque.
- 2026-12-08 : Price Now : « Aucune version pour Mac ni pour Linux » remplacé par « macOS et Linux arriveront bientôt » dans le README, `docs/fr/installation.md` et les notes de version 0.4.2612.
- 2026-12-08 : taille du programme d'installation de Price Now indiquée : 94,7 Mo.
- 2026-12-08 : version actuelle de Price Now (0.4.2612, cesse de fonctionner le 2027-01-31) indiquée dans les deux README.
- 2026-12-08 : le texte sur le fonctionnement d'une vérification en direct est retiré du README, de `docs/price-now.md` et des notes de version 0.4.2612 et 0.4.2611 ; la durée du niveau Live est retirée du README et de `docs/public-api.md`.
- 2026-12-08 : les cinq outils (application Android, extension Chrome, Price Now pour Windows, serveur MCP, API) sont nommés dans le paragraphe d'ouverture et le tableau des deux README.
- 2026-12-08 : notes de version françaises de Price Now 0.4.2612 (`releases/price-now/RELEASE_NOTES-v0.4.2612.fr.md`) et journal des modifications en français (ce fichier).
- 2026-12-08 : ajout de `tests/disclosure_check.py`, qui échoue quand un fichier texte décrit comment les prix sont recueillis ou vérifiés, ou dresse la liste des détaillants couverts.
- 2026-12-08 : ajout de `tests/version_check.py` et de `versions.json`, qui échouent quand un README indique une version autre que la version publiée. Les deux vérifications sont décrites dans `CONTRIBUTING.md`.

## [Non publié]

Préparation de la publication (branche `release-prep`). Rien ici n'est publié
tant que le propriétaire ne l'a pas approuvé.

### Ajouts

- README en anglais et en français : ce qu'est chaque outil, son état et un
  lien vers sa page sur homegadgets.ca.
- Avis de risque de Price Now en haut du README, en anglais
  (`NOTICE_PRICE_NOW.md`) et en français (`docs/fr/NOTICE_PRICE_NOW.md`), le
  seul texte que chaque surface copie mot pour mot.
- Guides dans `docs/` : serveur MCP, API publique, extension de navigateur,
  Price Now (installation, utilisation, dépannage, confidentialité, FAQ), et
  étapes d'installation en français dans `docs/fr/installation.md`.
- Licence de Price Now, `PRICE_NOW_LICENSE.md` et `PRICE_NOW_LICENSE.fr.md`. La
  licence MIT de `LICENSE` couvre seulement la documentation.
- `SECURITY.md` et `CONTRIBUTING.md`.
- Notes de version et fichier de sommes de contrôle de Price Now dans
  `releases/price-now/`.

### Modifications

- Le README ne dit plus que le serveur MCP arrive « bientôt » : il est en
  service à `https://mcp.homegadgets.ca/mcp` depuis avant cette publication.
- Le README ne dit plus que l'extension fait des « vérifications de prix en
  direct » : elle affiche les prix que nous avons relevés, avec leur date.

### Versions des outils documentées

- Serveur MCP : Beta 0.9 (quatre outils : `search_products`, `get_price`,
  `compare_retailers`, `server_info`).
- Extension de navigateur : HomeGadgets Price Check 0.4.5, Chrome Web Store.
- Price Now pour Windows : 0.4.2612 construite le 2026-12-04 (expérimental),
  programme d'installation non signé numériquement. Son programme
  d'installation affiche le contrat de licence, qu'il faut accepter pour
  installer. Il cesse de fonctionner le 2027-01-31.

## Téléchargements de Price Now

Un seul lieu de téléchargement : la page des versions publiées de ce dépôt,
<https://github.com/madriz/homegadgets-tools/releases/latest>. Seule la version
actuelle peut être téléchargée. Les versions antérieures sont listées ci-dessous
pour l'historique ; leurs programmes d'installation ne sont pas offerts.

Le lien de mise à jour de l'application pointe vers la même adresse. L'ancien
dépôt, `madriz/homegadgets-downloads`, est archivé et son README renvoie ici.

### Historique des versions

| Version | Date (UTC) | État |
|---|---|---|
| 0.4.2612 | 2026-12-04 | Publication. Expérimental, programme d'installation non signé numériquement. Le programme d'installation affiche le contrat de licence (un témoin de commission peut être placé seulement lorsque vous cliquez sur un lien vers un détaillant dans l'application) et ne peut pas installer sans lui. Envoie des notes d'utilisation (voir le README). Cesse de fonctionner le 2027-01-31. Actuelle. |
| 0.4.2611 | 2026-11-30 | Préparée comme brouillon, jamais publiée. Remplacée par la 0.4.2612. |
| 0.4.2611 | 2026-11-18 | Version d'essai (préversion). Cesse de fonctionner le 2026-12-06. Remplacée par la version du 2026-11-30. |
| 0.4.2610 | 2026-10-10 | Version d'essai (préversion). Price Now ne figeait plus la fenêtre pendant une recherche. Remplacée par la 0.4.2611. |
| 0.3.2610 | 2026-10-09 | Première version. Retirée en préversion. Remplacée par la 0.4.2610. |

## 2026-07-29

- Structure du dépôt : README, CHANGELOG, LICENSE.
