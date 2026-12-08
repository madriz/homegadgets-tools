> [!CAUTION]
> **Logiciel expérimental. Utilisation à vos propres risques. Fourni tel quel, sans garantie. HomeGadgets n'accepte aucune responsabilité quant à son utilisation.**

## Ce qu'il fait

Price Now cherche dans le catalogue de HomeGadgets des prix canadiens de l'électronique et des électroménagers, puis vérifie le prix d'un produit en direct, depuis votre propre ordinateur, au moment où vous le demandez. Chaque résultat affiche le prix que nous avons relevé et sa date, et la vérification en direct affiche le prix que chaque détaillant demande maintenant.

![La fenêtre de Price Now](https://raw.githubusercontent.com/madriz/homegadgets-tools/main/docs/images/price-now-app-window.png)

## Pour qui

Windows 10 ou Windows 11, 64 bits. Le programme d'installation fait 94,7 Mo. macOS et Linux arriveront bientôt.

## Installation

1. Téléchargez `HomeGadgets-windows-x64-setup.exe` ci-dessous.
2. Vérifiez le fichier (section suivante). Si le SHA-256 ne correspond pas, ne l'exécutez pas.
3. Lancez-le. Windows affiche « Windows a protégé votre ordinateur » : choisissez **Informations complémentaires**, puis **Exécuter quand même**.
4. Lisez l'avis et le contrat de licence au premier écran du programme d'installation, cochez **J'accepte** et terminez l'installation. Vous ne pouvez pas installer Price Now sans les accepter.

Le programme d'installation n'est pas signé numériquement ; c'est pourquoi Windows affiche cet avertissement.

![La page de licence du programme d'installation](https://raw.githubusercontent.com/madriz/homegadgets-tools/main/docs/images/price-now-installer-licence.png)

## Vérifier le fichier

SHA-256 de `HomeGadgets-windows-x64-setup.exe` (aussi dans `SHA256SUMS.txt`) :

```
a39fc2428c3abd127bfc3fdc17d74b0b66e5ddf9f99bffab39204d706f749194
```

Dans PowerShell, depuis le dossier où vous l'avez enregistré :

```powershell
Get-FileHash .\HomeGadgets-windows-x64-setup.exe -Algorithm SHA256
```

## Les données qu'il envoie

Au serveur de HomeGadgets (`mcp.homegadgets.ca`) :

- Ce que vous tapez dans la zone de recherche, et le produit visé par une vérification en direct.
- Un identifiant d'installation aléatoire créé sur votre ordinateur, ainsi que la version et la date de construction de l'application.
- Des notes d'utilisation : premier lancement, chaque lancement, chaque recherche (le texte tapé), chaque produit consulté et, pour une vérification en direct, le nombre de détaillants qui ont répondu, la durée et le résultat.

Il n'envoie jamais votre nom, votre courriel, un compte, votre emplacement, votre historique de navigation ni aucun prix que vous voyez, et le serveur ne garde aucune adresse IP pour les notes d'utilisation. Une vérification en direct se fait sur votre ordinateur et votre propre connexion Internet ; les détaillants concernés voient donc votre adresse IP, comme pour toute visite.

## Quand cette version cesse de fonctionner

Cette version (0.4.2612, construite le 2026-12-04) cesse de fonctionner le **2027-01-31** à 0 h, heure locale de votre ordinateur. Elle affiche alors « Cette version est expirée » avec un bouton qui ouvre la dernière version publiée sur cette page : <https://github.com/madriz/homegadgets-tools/releases/latest>.

## Désinstallation

Paramètres > Applications > Applications installées > HomeGadgets > Désinstaller.

## Liens

- <https://www.homegadgets.ca/fr/apps>
- Politique de confidentialité : <https://www.homegadgets.ca/fr/price-now/privacy>
