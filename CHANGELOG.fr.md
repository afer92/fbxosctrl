# Journal des modifications (Changelog)

🇬🇧 **[English](CHANGELOG.md)** | 🇫🇷 **Français**

Toutes les modifications notables apportées à ce projet sont documentées dans ce fichier.

## [Unreleased]

---

## [2.7.0] - 2026-12-07

### Configuration et délégations IPv6 (`--ipv6`) & journal des modifications

#### Nouvelles fonctionnalités
- **Configuration et délégations IPv6 (`--ipv6`) :** ajout de la commande CLI `--ipv6` (ainsi que la prise en charge JSON `-j`) pour inspecter l'état IPv6, l'état du pare-feu, l'adresse link-local et les préfixes délégués attribués au routeur Freebox.

#### Documentation
- Ajout de `CHANGELOG.md` regroupant l'historique complet des versions de `2.4.6` à `2.7.0`.
- Mise à jour de `README.md` et `README.fr.md` avec des exemples d'utilisation et les entrées de référence CLI pour `--ipv6`.

#### Tests et CI
- Extension de la suite de tests unitaires `pytest` à **21 tests réussis**, avec couverture de `get_ipv6_delegations()` (sortie texte, mode JSON, délégations vides et analyse des arguments CLI).

---

## [2.6.2] - 2026-12-03

#### Nouvelles fonctionnalités
- **Actions ciblées sur les redirections de ports (`--enable-pfwd`, `--disable-pfwd`, `--delete-pfwd`) :** activation, désactivation ou suppression d'une ou plusieurs règles par identifiant numérique Freebox ou commentaire exact (ex. `fbxosctrl --disable-pfwd 3 "Web Server (HTTPS)"`).
- **Export YAML des redirections de ports (`--yaml`) :** export des redirections (`--pfwd --yaml`) dans un format YAML structuré directement compatible avec `--load-yaml` (également pris en charge hors ligne avec `--archive`).
- **Script shell compagnon (`fbxosctrl.sh`) :** ajout d'un wrapper qui détecte automatiquement `.venv/bin/python`, utilise `~/.fbxosctrl` comme répertoire de configuration par défaut et ajoute le raccourci `--ip` pour lister les baux DHCP de façon compacte.

#### Corrections et nettoyage
- Suppression de l'ancien script `free.sh`, nettoyage des définitions de méthodes en double dans `FbxServicePortForwarding` et retrait de la référence obsolète au gestionnaire `add_pfwds`.

#### Documentation
- Ajout de la documentation française complète (`README.fr.md`) avec un sélecteur de langue bilingue en haut de `README.md` et `README.fr.md`.
- Mise à jour des tableaux de référence des options CLI et des exemples pour `fbxosctrl.sh`, `--ip`, `--yaml`, `--enable-pfwd`, `--disable-pfwd` et `--delete-pfwd`.

#### Tests et CI
- Extension de la suite de tests unitaires `pytest` à **19 tests réussis**, couvrant la résolution ciblée par ID/commentaire, la gestion d'erreur sur cible inconnue et l'export YAML.

---

## [2.6.1] - 2026-12-03

#### Nouvelles fonctionnalités
- **Actions ciblées sur les redirections de ports (`--enable-pfwd`, `--disable-pfwd`, `--delete-pfwd`) :** activation, désactivation ou suppression d'une ou plusieurs règles par identifiant numérique Freebox ou commentaire exact (ex. `fbxosctrl --disable-pfwd 3 "Web Server (HTTPS)"`).
- **Export YAML des redirections de ports (`--yaml`) :** ajout de l'option CLI `--yaml` pour exporter les redirections (`--pfwd --yaml`) dans un format YAML structuré directement compatible avec `--load-yaml` (fonctionne aussi hors ligne avec `--archive`).
- **Script shell compagnon (`fbxosctrl.sh`) :** ajout d'un wrapper qui détecte automatiquement `.venv/bin/python` et utilise `~/.fbxosctrl` comme répertoire de configuration par défaut.

#### Corrections et nettoyage
- Retrait d'une référence obsolète au gestionnaire `add_pfwds` dans `FreeboxOSCli` et nettoyage des définitions de méthodes en double dans `FbxServicePortForwarding`.

#### Documentation
- Mise à jour de `README.md` avec les instructions d'installation de `fbxosctrl.sh`, des exemples pour `--yaml`, `--enable-pfwd`, `--disable-pfwd` et `--delete-pfwd`, ainsi qu'un tableau de référence des options CLI mis à jour.

#### Tests et CI
- Extension de la suite de tests unitaires `pytest` à **19 tests réussis**, couvrant la résolution ciblée par ID/commentaire, la gestion d'erreur sur cible inconnue et l'export YAML.

---

## [2.6.0] - 2026-12-02

#### Nouvelles fonctionnalités
- **Export YAML des redirections de ports (`--yaml`) :** ajout de l'option CLI `--yaml` pour exporter les redirections (`--pfwd --yaml`) dans un format YAML structuré directement compatible avec `--load-yaml` (fonctionne aussi hors ligne avec `--archive`).

#### Documentation
- Mise à jour de `README.md` pour documenter l'option d'export `--yaml`, ajout d'exemples d'utilisation (`--pfwd --yaml > port_forwardings.yaml`) et mise à jour du tableau de référence des options CLI.

#### Tests et CI
- Ajout de tests unitaires dans `tests/test_fbxosctrl.py` vérifiant le formatage de l'export YAML et la compatibilité avec `--load-yaml`.

---

## [2.5.1] - 2026-12-02

#### Corrections et sécurité
- **Actions groupées sur les redirections de ports (`--disable-all-pfwds` / `--enable-all-pfwds`) :** correction de `disable_all_port_forwardings()` qui appelait `enable_port()` au lieu de `disable_port()`, correction du filtre d'état inversé et mise à jour des deux commandes pour interroger par défaut les règles actives de la Freebox avec leurs véritables identifiants (`pfwd.id`).
- **Import YAML sécurisé (`--load-yaml`) :** ajout d'une validation stricte de la structure YAML et des champs obligatoires (`comment`, `wan_port_start`, `lan_ip`) **avant** de supprimer les redirections existantes sur le Freebox Server.

#### Documentation
- **Attribution amont :** ajout des crédits explicites et liens vers le dépôt d'origine [skimpax/fbxosctrl](https://github.com) dans `README.md`.
- **Référence CLI complète :** documentation de toutes les options et drapeaux en ligne de commande dans `README.md`.
- **Exemple de configuration YAML :** mise à jour de `example_ports.yaml` et ajout d'instructions d'utilisation ainsi que d'avertissements de sécurité pour `--load-yaml`.

#### Tests et CI
- Extension de la suite de tests unitaires `pytest` (désormais **14 tests réussis**) pour couvrir les opérations groupées sur les redirections de ports et les cas limites de validation YAML.

---

## [2.5.0] - 2026-11-30

#### ✨ Nouvelles fonctionnalités
- **Export CSV natif (`--csv`)** : export direct des listes au format CSV séparé par des points-virgules (`--dhcpleases`, `--dhcpstleases`, `--pfwd`, `--contacts`, `--clist`, `--cnew`).
- **Mode `--archive` strictement hors ligne** : mise à jour des sous-classes de `FbxObjList` pour respecter `empty=True`, permettant à `--archive` (y compris `--archive --csv` et `--archive -j`) de fonctionner entièrement hors ligne sans interroger le Freebox Server.

#### 🐛 Corrections
- **Déconnexion de session** : correction d'une URL de base dupliquée dans `FbxHttp._logout()` lors de la fermeture d'une session authentifiée.
- **Analyse de la version d'API** : remplacement du découpage de chaîne fragile par `.split('.')` dans `FbxConfiguration.api_address()` pour prendre en charge de façon fiable les numéros de version à plusieurs chiffres (ex. v10+).
- **Chemin de la chaîne de certificats** : génération dynamique de `fbxosctrl_certificates.txt` dans le répertoire `conf_path` configuré (`-c`) au lieu du répertoire courant.
- **Nouvelles tentatives après expiration de session** : réinitialisation propre des jetons de session sur erreur HTTP `403` sans réexécuter `__init__()`.
- **Restauration d'archive des redirections de ports** : correction d'une référence non définie à `load_from_archive()` dans `FbxServicePortForwarding`.

#### 🧹 Qualité de code et maintenance
- **Sortie exploitable par des scripts** : déplacement des `print()` de débogage restants vers `log()` (visible uniquement avec `-v`) afin que `--csv` et `-j` gardent une sortie strictement propre sur `stdout`.
- **Conformité PEP 8 / `flake8`** : conformité `flake8` à 100 % sur l'ensemble du dépôt.

---

## [2.4.7] - 2026-11-30

#### ✨ Nouvelles fonctionnalités
- **Export CSV natif (`--csv`)** : ajout de l'option CLI `--csv` pour exporter les listes au format CSV séparé par des points-virgules (`--dhcpleases`, `--dhcpstleases`, `--pfwd`, `--contacts`, `--clist`, `--cnew`).
- **Mode `--archive` strictement hors ligne** : mise à jour des initialiseurs de listes d'objets pour respecter `empty=True`, permettant à `--archive` (y compris `--archive --csv` et `--archive -j`) de fonctionner entièrement hors ligne sans interroger le Freebox Server.

#### 🐛 Corrections
- **Déconnexion de session** : correction d'une URL de base dupliquée dans `FbxHttp._logout()` lors de la fermeture d'une session authentifiée.
- **Analyse de la version d'API** : remplacement du découpage de chaîne fragile par `.split('.')[0]` dans `FbxConfiguration.api_address()` pour prendre en charge de façon fiable les numéros de version à plusieurs chiffres (ex. v10+).
- **Gestion de la chaîne de certificats** : génération dynamique de `fbxosctrl_certificates.txt` dans le répertoire `conf_path` configuré (`-c`) au lieu du répertoire courant.
- **Nouvelles tentatives après expiration de session** : correction de la logique de reprise sur HTTP `403` pour réinitialiser proprement les jetons de session sans réexécuter `__init__()`.
- **Restauration d'archive des redirections de ports** : correction d'une référence non définie à `load_from_archive()` dans `FbxServicePortForwarding`.

#### 🧹 Qualité de code et maintenance
- **Sortie exploitable par des scripts** : déplacement des `print()` de débogage restants vers `log()` (visible uniquement avec `-v`) afin que `--csv` et `-j` restent strictement valides sur `stdout`.
- **Conformité PEP 8 / `flake8`** : nettoyage du formatage, de l'indentation, des imports inutilisés et des espaces en fin de ligne sur tout le dépôt.

---

## [2.4.6] - 2026-11-30

- Ajout de la gestion des redirections de ports par @afer92 dans https://github.com/afer92/fbxosctrl/pull/1
- Fbxcall par @afer92 dans https://github.com/afer92/fbxosctrl/pull/2
- Ajout de la fonction récupération par @afer92 dans https://github.com/afer92/fbxosctrl/pull/3
- Correction de bug par @afer92 dans https://github.com/afer92/fbxosctrl/pull/4
- Contacts par @afer92 dans https://github.com/afer92/fbxosctrl/pull/5
- FTTH par @afer92 dans https://github.com/afer92/fbxosctrl/pull/6
- Fusion du fork mjbright par @afer92 dans https://github.com/afer92/fbxosctrl/pull/7

## Nouveaux contributeurs
- @afer92 a effectué sa première contribution dans https://github.com/afer92/fbxosctrl/pull/1

**Journal complet des modifications** : https://github.com/afer92/fbxosctrl/compare/2.4.2...2.4.6

[Unreleased]: https://github.com/afer92/fbxosctrl/compare/2.7.0...HEAD
[2.7.0]: https://github.com/afer92/fbxosctrl/compare/2.6.2...2.7.0
[2.6.2]: https://github.com/afer92/fbxosctrl/compare/2.6.1...2.6.2
[2.6.1]: https://github.com/afer92/fbxosctrl/compare/2.6.0...2.6.1
[2.6.0]: https://github.com/afer92/fbxosctrl/compare/2.5.1...2.6.0
[2.5.1]: https://github.com/afer92/fbxosctrl/compare/2.5.0...2.5.1
[2.5.0]: https://github.com/afer92/fbxosctrl/compare/2.4.7...2.5.0
[2.4.7]: https://github.com/afer92/fbxosctrl/compare/2.4.6...2.4.7
[2.4.6]: https://github.com/afer92/fbxosctrl/compare/2.4.2...2.4.6
