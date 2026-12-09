# Contributing to fbxosctrl

🇬🇧 **English** | 🇫🇷 **[Français](#contribuer-à-fbxosctrl)**

Thank you for contributing to **fbxosctrl** (fork of `skimpax/fbxosctrl`).

## Setup

```bash
git clone https://github.com
cd fbxosctrl
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install flake8 pytest
```

## Checks before opening a PR

```bash
flake8 . --count --show-source --statistics
pytest -v
```

- Keep `flake8` clean with zero warnings.
- Add or update `pytest` tests for CLI flags, parsers, and Freebox API calls (mock network requests; never commit credentials, tokens, or local `fbxosctrl.db` files).
- Do not break `--csv`, `--yaml`, or `-j` machine-readable output: route diagnostics through `log()` instead of `print()`.

## Commit conventions

Use **Conventional Commits** (`<type>(<scope>): <subject>`), in English, imperative mood, lowercase, no trailing period (≤ 72 chars):

| Type | Usage |
| --- | --- |
| `feat` | New CLI flag or capability |
| `fix` | Bug fix |
| `docs` | `README*`, `CONTRIBUTING.md`, comments |
| `test` | `pytest` additions or updates |
| `refactor` | Code restructuring without behavior change |
| `ci` | `.github/workflows/` changes |
| `chore` | Packaging, dependencies, cleanup |

- Common scopes: `cli`, `pfwd`, `dhcp`, `wifi`, `ipv6`, `archive`, `wrapper`, `changelog`.
- Mark breaking changes with `!` (`feat(cli)!: ...`) and a `BREAKING CHANGE:` footer.
- Examples: `feat(ipv6): add --ipv6 delegation inspection`, `fix(pfwd): use rule id in --disable-all-pfwds`.

## Docs & Changelogs

- Update both `README.md` and `README.fr.md` when adding or changing CLI options.
- Do **not** edit `CHANGELOG.md` or `CHANGELOG.fr.md` for an upcoming release: `.github/workflows/sync-changelog.yml` updates both files when a GitHub release is published or edited.
- Format release notes with `### English` and `### Français` sections, without repeating `## <version>` in the body.

## Pull Requests

- Target `master` with focused commits.
- Note whether changes were tested against real Freebox hardware (and which model: Révolution, Pop, Delta, Ultra) or mocks only.
- Contributions are licensed under the project's **GPL-3.0** license.

---

# Contribuer à fbxosctrl

🇬🇧 **[English](#contributing-to-fbxosctrl)** | 🇫🇷 **Français**

Merci de contribuer à **fbxosctrl** (fork de `skimpax/fbxosctrl`).

## Installation

```bash
git clone https://github.com
cd fbxosctrl
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install flake8 pytest
```

## Vérifications avant une PR

```bash
flake8 . --count --show-source --statistics
pytest -v
```

- Garder `flake8` sans erreur ni avertissement.
- Ajouter ou mettre à jour des tests `pytest` pour les options CLI, parseurs et appels à l'API Freebox (mocker le réseau ; ne jamais commiter d'identifiants, jetons ou fichier `fbxosctrl.db` local).
- Préserver les sorties exploitables par script (`--csv`, `--yaml`, `-j`) : passer par `log()` plutôt que `print()`.

## Convention de commits

Utiliser **Conventional Commits** (`<type>(<portée>): <résumé>`), en anglais, à l'impératif, en minuscules, sans point final (≤ 72 caractères) :

| Type | Usage |
| --- | --- |
| `feat` | Nouvelle option CLI ou fonctionnalité |
| `fix` | Correction de bug |
| `docs` | `README*`, `CONTRIBUTING.md`, commentaires |
| `test` | Ajout ou mise à jour de tests `pytest` |
| `refactor` | Refactorisation sans changement de comportement |
| `ci` | Modifications dans `.github/workflows/` |
| `chore` | Empaquetage, dépendances, nettoyage |

- Portées courantes : `cli`, `pfwd`, `dhcp`, `wifi`, `ipv6`, `archive`, `wrapper`, `changelog`.
- Signaler un changement incompatible avec `!` (`feat(cli)!: ...`) et un pied `BREAKING CHANGE:`.
- Exemples : `feat(ipv6): add --ipv6 delegation inspection`, `fix(pfwd): use rule id in --disable-all-pfwds`.

## Documentation et changelogs

- Mettre à jour `README.md` **et** `README.fr.md` lors de l'ajout ou de la modification d'une option CLI.
- Ne **pas** modifier `CHANGELOG.md` ni `CHANGELOG.fr.md` pour une version à venir : `.github/workflows/sync-changelog.yml` les met à jour à la publication ou à l'édition d'une release GitHub.
- Structurer les notes de release avec `### English` et `### Français`, sans répéter `## <version>` dans le corps.

## Pull Requests

- Cibler `master` avec des commits ciblés.
- Préciser si le changement a été testé sur une vraie Freebox (et quel modèle : Révolution, Pop, Delta, Ultra) ou uniquement avec des mocks.
- Les contributions sont placées sous la licence **GPL-3.0** du dépôt.
