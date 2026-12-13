# Outils HomeGadgets.ca

[English](README.md)

> [!CAUTION]
> **Logiciel expérimental. Utilisation à vos propres risques. Fourni tel quel, sans garantie. HomeGadgets n'accepte aucune responsabilité quant à son utilisation.**
>
> Cela vise Price Now, l'application Windows. Son programme d'installation n'est pas signé numériquement, donc Windows affiche un avertissement. Les prix qu'elle donne peuvent être erronés, incomplets ou périmés : vérifiez auprès du détaillant avant d'acheter.

**[Télécharger la dernière version de Price Now](https://github.com/madriz/homegadgets-tools/releases/latest)** (Windows 10 ou 11, 64 bits).

[HomeGadgets.ca](https://www.homegadgets.ca/fr) compare les prix des
détaillants canadiens pour l'électronique et les électroménagers, en dollars
canadiens. Ce dépôt est la page publique des cinq outils qui utilisent ces
données hors du site : l'application Android, l'extension Chrome, Price Now
pour Windows, le serveur MCP et l'API. Pour chacun : ce que c'est, où il en
est, comment l'installer et ce qu'il envoie.

Ce dépôt ne contient aucun code source des outils ; `tests/` contient deux
petites vérifications de cette documentation (voir
[CONTRIBUTING.md](CONTRIBUTING.md#contribuer)). Le serveur MCP et l'API sont des
services hébergés, l'extension s'installe depuis le Chrome Web Store, et le
programme d'installation de Price Now est joint aux
[versions publiées](https://github.com/madriz/homegadgets-tools/releases/latest) de ce
dépôt.

## Les outils

| Outil | État | Ce que c'est | Page sur homegadgets.ca |
|-------|------|--------------|-------------------------|
| **Application Android** | Sur Google Play (1.1.0) | Cherchez, lisez un code-barres, voyez les 10 meilleures offres neuves et un graphique des prix sur 90 jours, et suivez des produits avec des alertes de prix. Aucun compte. | [/fr/apps/android](https://www.homegadgets.ca/fr/apps/android) |
| **Extension Chrome** | Offerte dans Chrome (0.5.0). Pas encore dans Edge Add-ons. | Cliquez-la sur la page d'un produit chez un détaillant canadien pour voir le prix le plus bas que nous avons relevé. | [/fr/extension](https://www.homegadgets.ca/fr/extension) |
| **Price Now pour Windows** | **Expérimental** | Une application Windows qui vérifie le prix d'un produit en direct, depuis votre propre ordinateur. | [/fr/apps/price-now](https://www.homegadgets.ca/fr/apps/price-now) |
| **Serveur MCP** | En service | Un serveur MCP distant qu'un assistant IA peut appeler pour obtenir des prix canadiens. Aucune clé. | [/fr/mcp](https://www.homegadgets.ca/fr/mcp) |
| **API** | En service | Une API REST en lecture seule pour les prix canadiens : anonyme, clé gratuite ou niveau Live. | [/fr/api](https://www.homegadgets.ca/fr/api) |

Chaque outil est en lecture seule : il donne des prix et des liens, et ne passe
jamais de commande. Chaque prix vient d'un détaillant canadien ou d'une
boutique de marque, en dollars canadiens.

## Pour les agents

Points d'entrée lisibles par machine pour les agents IA et les autres
programmes. Aucune clé, aucun compte.

| Quoi | Où |
|------|----|
| Résumé du site pour les modèles de langage (en anglais) | <https://www.homegadgets.ca/llms.txt> |
| Description OpenAPI 3.1 de l'API publique | <https://www.homegadgets.ca/public/v1/openapi.json> |
| Manifeste de plugiciel | <https://www.homegadgets.ca/.well-known/ai-plugin.json> |
| Serveur MCP (HTTP diffusable, sans authentification) | `https://mcp.homegadgets.ca/mcp` |
| Fiche de ce serveur pour le registre MCP | [server.json](server.json) (`ca.homegadgets/prices`) |

**Limites d'utilisation, telles que publiées sur <https://www.homegadgets.ca/fr/api> :**

* « 25 recherches par jour par appelant, au plus 5 produits par réponse. La
  même question reposée dans l'heure est gratuite. »
* « Une même adresse obtient au plus 100 recherches par jour, quel que soit le
  nombre de clients qu'elle présente. »
* Clé gratuite : « 500 recherches par jour par clé, réinitialisées à 00 h 00
  UTC. »
* « Un quota quotidien épuisé ne se libérera pas avant 00:00 UTC. » Dites à
  votre utilisateur quand la limite sera réinitialisée au lieu de réessayer.

Le serveur MCP et l'API ont chacun leur propre quota. Détails :
[Serveur MCP](#serveur-mcp) et [API publique](#api-publique) ci-dessous.

## Serveur MCP

Un serveur [Model Context Protocol](https://modelcontextprotocol.io) distant,
en HTTP diffusable (streamable HTTP). Il n'y a rien à installer.

```
https://mcp.homegadgets.ca/mcp
```

* **Aucune clé, aucun compte, aucune inscription.** Laissez l'authentification
  vide.
* **Lecture seule.** Il donne des prix et des liens. Il ne peut pas passer de
  commande.
* **Canada seulement.** Une demande qui nomme un lieu hors du Canada est
  refusée avant toute recherche.
* **Des prix relevés, pas des prix en direct.** Chaque prix porte la date où
  nous l'avons relevé. Une offre que nous n'avons pas confirmée depuis 14 jours
  n'est pas retournée.

**L'ajouter à un client :** dans tout client qui accepte les serveurs MCP
distants, ajoutez un serveur (certains clients disent « connecteur »), collez
l'adresse ci-dessus et laissez l'authentification vide. Le client affiche alors
les quatre outils. Un client qui n'accepte que les serveurs locaux qu'il lance
lui-même ne peut pas utiliser cette adresse.

**Les quatre outils :** `search_products` (recherche dans le catalogue),
`get_price` (la meilleure offre pour un produit, avec un lieu canadien
obligatoire), `compare_retailers` (meilleur prix, moyenne, prix le plus élevé
et nombre de détaillants pour un produit) et `server_info` (version et
capacités du serveur).

**Limites (gratuit, anonyme) :** 25 recherches par jour par appelant, et au
plus 100 par jour depuis une même adresse ; au plus 5 produits par réponse ; la
même question dans l'heure ne compte pas ; la connexion et la liste des outils
ne comptent jamais. Le compte repart à 0 h UTC. Une fois la limite atteinte,
l'outil donne une réponse normale qui indique l'heure de remise à zéro, jamais
une erreur HTTP.

## API publique

Une API REST en lecture seule. Référence complète :
<https://www.homegadgets.ca/fr/api>.

| Accès | Comment l'obtenir | Allocation | Ce qu'elle retourne |
|-------|-------------------|------------|---------------------|
| Anonyme | Rien à demander | 25 recherches par jour par appelant, au plus 5 produits par réponse | Prix relevés : les deux offres en stock les moins chères et le nombre de détaillants |
| Clé gratuite | Le formulaire de [/fr/api](https://www.homegadgets.ca/fr/api) (nom et courriel) | 500 recherches par jour par clé | Comme l'accès anonyme |
| Niveau Live | Remise à la main aux partenaires approuvés, par [/fr/contact](https://www.homegadgets.ca/fr/contact) | Par clé | Un prix vérifié au moment de la demande, avec la liste complète par détaillant |

```bash
curl "https://www.homegadgets.ca/public/v1/search?q=lg%2065%20inch%20tv&limit=5"
curl "https://www.homegadgets.ca/public/v1/price?mpn=98UT9000PUA&province=ON"
```

Avec une clé gratuite, envoyez-la dans l'en-tête `X-API-Key`.

## Extension Chrome

**HomeGadgets Price Check**, version 0.5.0, dans le
[Chrome Web Store](https://chromewebstore.google.com/detail/homegadgets-price-check/lfmjfgondkackobifkklnajlinilaeel).
Elle n'est pas encore dans la boutique Microsoft Edge Add-ons.

Sur la page d'un produit chez un détaillant canadien que nous suivons,
cliquez son icône. Si nous avons ce produit, le panneau affiche le prix le plus
bas que nous avons relevé pour un appareil neuf, le détaillant et la date. Une
offre de boîte ouverte ou de retour moins chère est affichée à part, avec son
étiquette. Ce sont des prix relevés, pas des prix en direct : vérifiez auprès
du détaillant avant d'acheter.

Elle ne fait rien avant que vous cliquiez, ne lit pas les pages que vous
visitez, ne modifie pas la page et n'a aucune fonction de coupons.

**Écran de licence (depuis la 0.5.0) :** la première fois que vous ouvrez le
panneau, il vous demande d'accepter le
[contrat de licence](https://www.homegadgets.ca/fr/extension/licence). Les liens
de commission (liens d'affiliation) ne sont utilisés qu'après votre
acceptation. D'ici là, le panneau affiche quand même les prix, et ses liens
vers les détaillants sont des liens ordinaires sans étiquette d'affiliation. Un
témoin de commission (cookie) peut être placé seulement lorsque vous cliquez
sur un lien vers un détaillant dans le panneau. L'extension ne place jamais de
témoin elle-même et ne modifie jamais un lien sur une page.

**Autorisations :** `activeTab` (l'onglet que vous avez cliqué, après le clic),
`scripting` (pour lire les détails du produit que cette page publie, après le
clic) et `storage` (votre choix de langue, votre réponse à l'écran de licence
et un nombre aléatoire servant aux statistiques d'utilisation anonymes,
conservés sur votre appareil). Elle ne demande accès à aucun site Web.

**Confidentialité :** après un clic sur le site d'un détaillant que nous
suivons, elle envoie l'adresse de la page, les détails du produit que la page
publie et un numéro de modèle si la page en affiche un. Elle compte cinq
événements d'utilisation anonymes, chacun déclenché par un clic. Votre réponse
à l'écran de licence n'est jamais envoyée seule ; après votre acceptation, un
lien vers un détaillant porte une courte marque qui l'indique. Certains liens
sont des liens d'affiliation. Politique complète :
<https://www.homegadgets.ca/fr/extension#privacy>.

## Price Now (Windows) : expérimental

Lisez l'avis de mise en garde en haut de cette page avant de le télécharger.

Price Now cherche dans le catalogue de HomeGadgets et vérifie le prix d'un
produit en direct, depuis votre propre ordinateur et votre propre connexion
Internet, au moment où vous le demandez.

**Configuration requise :** Windows 10 ou Windows 11, 64 bits ; Microsoft Edge
WebView2 (déjà présent dans Windows 11 ; le programme d'installation le
télécharge s'il manque) ; 94,7 Mo pour le programme d'installation ; une
connexion Internet chaque fois que vous utilisez l'application. macOS et Linux
arriveront bientôt.

**Version actuelle :** 0.4.2612, construite le 2026-12-04. Elle cesse de
fonctionner le 2027-01-31.

**Installation :**

1. Téléchargez `HomeGadgets-windows-x64-setup.exe` depuis les
   [versions publiées](https://github.com/madriz/homegadgets-tools/releases/latest).
2. Vérifiez le SHA-256 dans PowerShell, depuis le dossier où vous l'avez
   enregistré :
   `Get-FileHash .\HomeGadgets-windows-x64-setup.exe -Algorithm SHA256`.
   Comparez-le à la valeur des notes de version. **Si la somme de contrôle ne
   correspond pas, ne l'exécutez pas.**
3. Lancez-le. Le programme d'installation n'est pas signé numériquement ;
   Windows affiche donc « Windows a protégé votre ordinateur ». Choisissez
   **Informations complémentaires**, puis **Exécuter quand même**. Étape par
   étape : [docs/fr/installation.md](docs/fr/installation.md).
4. Lisez l'avis du premier écran du programme d'installation et cochez
   **J'accepte** pour continuer.

**Limites :** 50 vérifications en direct par jour ; 100 recherches dans le
catalogue par jour pour chaque installation. Chaque version cesse de
fonctionner à une date fixe, indiquée dans ses notes de version, puis vous
demande d'installer la nouvelle depuis les
[versions publiées](https://github.com/madriz/homegadgets-tools/releases/latest).

**Désinstallation :** Paramètres > Applications > Applications installées >
HomeGadgets > Désinstaller.

**Ce qu'elle envoie :** au serveur de HomeGadgets (`mcp.homegadgets.ca`), ce
que vous avez tapé ou le produit visé par une vérification en direct, un
identifiant d'installation aléatoire créé sur votre ordinateur, ainsi que le
nom, la version, la date de construction et l'identifiant de l'application.
Depuis la version 0.4.2612 (construite le 2026-12-04), elle envoie aussi des
notes d'utilisation : premier lancement, chaque lancement, chaque recherche (le
texte tapé), chaque produit consulté et, pour une vérification en direct, le
nombre de détaillants qui ont répondu, la durée et le résultat. Jamais un prix.
Elle n'envoie jamais de compte, nom, courriel, emplacement ni historique de
navigation, et le serveur ne garde aucune adresse IP pour ces notes. Une
vérification en direct se fait sur votre ordinateur et votre propre connexion
Internet ; les détaillants concernés voient donc votre adresse IP, comme pour
toute visite. Confidentialité : <https://www.homegadgets.ca/fr/privacy>.

**Licence :** Price Now est gratuit et n'est pas un logiciel libre. Il est
distribué sous sa propre licence :
[PRICE_NOW_LICENSE.fr.md](PRICE_NOW_LICENSE.fr.md).

## Application Android

<a href="https://play.google.com/store/apps/details?id=ca.homegadgets.app&hl=fr_CA"><img src="docs/images/badges/google-play-fr-ca.png" alt="Disponible sur Google Play" height="80"></a>

**HomeGadgets** pour Android, version 1.1.0, sur Google Play. Canada
seulement.

**Ce qu'elle fait :**

* Chercher dans le catalogue de HomeGadgets par nom, marque ou numéro de
  modèle.
* Lire le code-barres d'un produit avec l'appareil photo. L'image reste sur
  votre téléphone ; seul le numéro du code-barres est envoyé.
* Pour un produit, les 10 meilleures offres neuves que nous avons relevées,
  chacune avec son détaillant et sa date, et un graphique des prix sur 90 jours.
* Une liste de suivi, avec des alertes de prix affichées dans l'application.
* Un lien vers la page complète du produit sur homegadgets.ca.
* En anglais et en français.
* Aucun compte : il n'y a rien à quoi se connecter.

**Configuration requise :** Android 7.0 ou plus récent (niveau d'API 24) et une
connexion Internet.

**Ce qu'elle envoie :** vos recherches (le texte tapé ou le numéro du
code-barres lu), les produits que vous suivez et vos choix d'alertes, ainsi
qu'un identifiant aléatoire créé sur votre téléphone. Elle n'envoie jamais
votre nom, votre courriel ni votre emplacement.

**Licence :** <https://www.homegadgets.ca/fr/apps/android/licence>.
**Confidentialité :** <https://www.homegadgets.ca/fr/apps/android/privacy>.

Guide : [docs/fr/application-android.md](docs/fr/application-android.md).

## Sécurité, contributions, modifications

* Signaler une vulnérabilité : [SECURITY.md](SECURITY.md).
* Les signalements de problèmes sont les bienvenus :
  [CONTRIBUTING.md](CONTRIBUTING.md).
* Modifications : [CHANGELOG.fr.md](CHANGELOG.fr.md).
* Nous joindre : <https://www.homegadgets.ca/fr/contact>.

## Licence

La licence MIT du fichier [LICENSE](LICENSE) couvre seulement la documentation
de ce dépôt. Elle ne couvre pas le programme Price Now ni son programme
d'installation ([PRICE_NOW_LICENSE.fr.md](PRICE_NOW_LICENSE.fr.md)), ni le nom
et le logo de HomeGadgets, ni les données de prix fournies par le serveur MCP
et l'API (voir <https://www.homegadgets.ca/fr/terms>).

HomeGadgets est indépendant et n'est affilié à aucun détaillant ni fabricant,
ni approuvé par eux. Les noms de produits, de marques et de détaillants
appartiennent à leurs propriétaires.
