# Changelog

All notable changes to this project will be documented in this file.
---

## [Unreleased]

---

## [2.7.0] - 2026-12-07

### IPv6 Configuration & Delegations (`--ipv6`) & Project Changelog

#### New Features
- **IPv6 Configuration & Delegations (`--ipv6`):** Added the `--ipv6` CLI command (and `-j` JSON support) to inspect IPv6 status, firewall state, link-local address, and delegated prefixes assigned to the Freebox router.

#### Documentation
- Added `CHANGELOG.md` consolidating the full release history from `2.4.6` to `2.7.0`.
- Updated `README.md` and `README.fr.md` with usage examples and CLI reference entries for `--ipv6`.

#### Testing & CI
- Expanded the `pytest` unit test suite to **21 passing tests**, adding coverage for `get_ipv6_delegations()` (text output, JSON mode, empty delegations, and CLI argument parsing).

---

## [2.6.2] - 2026-12-03

#### New Features
- **Targeted Port Forwarding Controls (`--enable-pfwd`, `--disable-pfwd`, `--delete-pfwd`):** Enable, disable, or delete one or multiple port forwarding rules individually using either their numeric Freebox ID or exact comment (e.g., `fbxosctrl --disable-pfwd 3 "Web Server (HTTPS)"`).
- **YAML Port Forwarding Export (`--yaml`):** Export port forwardings (`--pfwd --yaml`) in a structured YAML format directly compatible with `--load-yaml` (also supported offline with `--archive`).
- **Convenience Shell Wrapper (`fbxosctrl.sh`):** Added a shell wrapper that automatically detects `.venv/bin/python`, defaults to `~/.fbxosctrl` as the configuration directory, and adds the `--ip` shortcut for compact DHCP lease listing.

#### Bug Fixes & Cleanups
- Removed legacy `free.sh` script, cleaned up duplicate method definitions in `FbxServicePortForwarding`, and removed the obsolete `add_pfwds` handler reference.

#### Documentation
- Added complete French documentation (`README.fr.md`) with a bilingual language switcher at the top of both `README.md` and `README.fr.md`.
- Updated CLI options reference tables and usage examples for `fbxosctrl.sh`, `--ip`, `--yaml`, `--enable-pfwd`, `--disable-pfwd`, and `--delete-pfwd`.

#### Testing & CI
- Expanded the `pytest` unit test suite to **19 passing tests**, covering targeted port forwarding resolution by ID/comment, unknown target error handling, and YAML export.


---

## [2.6.1] - 2026-12-03

#### New Features
- **Targeted Port Forwarding Actions (`--enable-pfwd`, `--disable-pfwd`, `--delete-pfwd`):** Enable, disable, or delete one or multiple port forwarding rules individually using either their numeric Freebox ID or exact comment (e.g. `fbxosctrl --disable-pfwd 3 "Web Server (HTTPS)"`).
- **YAML Port Forwarding Export (`--yaml`):** Added the `--yaml` CLI flag to export port forwardings (`--pfwd --yaml`) in a structured YAML format directly compatible with `--load-yaml` (also works offline with `--archive`).
- **Convenience Shell Wrapper (`fbxosctrl.sh`):** Added a shell wrapper script that automatically detects `.venv/bin/python` and defaults to `~/.fbxosctrl` as the configuration directory.

#### Bug Fixes & Cleanups
- Removed an obsolete `add_pfwds` handler reference in `FreeboxOSCli` and cleaned up duplicate method definitions in `FbxServicePortForwarding`.

#### Documentation
- Updated `README.md` with setup instructions for `fbxosctrl.sh`, examples for `--yaml`, `--enable-pfwd`, `--disable-pfwd`, and `--delete-pfwd`, and an updated CLI options reference table.

#### Testing & CI
- Expanded the `pytest` unit test suite to **19 passing tests**, covering targeted port forwarding resolution by ID/comment, unknown target error handling, and YAML export.

---

## [2.6.0] - 2026-12-02

#### New Features
- **YAML Port Forwarding Export (`--yaml`):** Added the `--yaml` CLI flag to export port forwardings (`--pfwd --yaml`) in a structured YAML format directly compatible with `--load-yaml` (also works offline with `--archive`).

#### Documentation
- Updated `README.md` to document the `--yaml` export flag, added usage examples (`--pfwd --yaml > port_forwardings.yaml`), and updated the CLI options reference table.

#### Testing & CI
- Added unit tests in `tests/test_fbxosctrl.py` verifying YAML export formatting and compatibility with `--load-yaml`.


---

## [2.5.1] - 2026-12-02

#### Bug Fixes & Safety Improvements
- **Bulk Port Forwarding (`--disable-all-pfwds` / `--enable-all-pfwds`):** Fixed `disable_all_port_forwardings()` calling `enable_port()` instead of `disable_port()`, corrected the inverted state filter, and updated both commands to query live Freebox rules by default using their actual Freebox rule IDs (`pfwd.id`).
- **Safer YAML Import (`--load-yaml`):** Added strict validation of the YAML structure and required fields (`comment`, `wan_port_start`, `lan_ip`) **before** deleting existing port forwardings on the Freebox Server.

#### Documentation
- **Upstream Attribution:** Added explicit credits and links to the original upstream repository [skimpax/fbxosctrl](https://github.com) in `README.md`.
- **Complete CLI Reference:** Documented all command-line flags and options in `README.md`.
- **YAML Configuration Example:** Updated `example_ports.yaml` and added usage instructions and safety warnings for `--load-yaml`.

#### Testing & CI
- Expanded the `pytest` unit test suite (now **14 passing tests**) to cover bulk port forwarding operations and YAML validation edge cases.

---

## [2.5.0] - 2026-11-30

#### ✨ New Features
- **Native CSV Export (`--csv`)**: Export lists directly to semicolon-delimited CSV format (`--dhcpleases`, `--dhcpstleases`, `--pfwd`, `--contacts`, `--clist`, `--cnew`).
- **Strictly Offline `--archive` Mode**: Updated `FbxObjList` subclasses to honor `empty=True`, allowing `--archive` (including `--archive --csv` and `--archive -j`) to run completely offline without querying the Freebox Server.

#### 🐛 Bug Fixes
- **Session Logout**: Fixed a duplicated base URL issue in `FbxHttp._logout()` when closing an authenticated session.
- **API Version Parsing**: Replaced fragile string slicing with `.split('.')` in `FbxConfiguration.api_address()` to reliably support multi-digit API versions (e.g., v10+).
- **Certificate Chain Path**: Dynamically generate `fbxosctrl_certificates.txt` inside the configured `conf_path` (`-c`) instead of the current working directory.
- **Session Expiration Retries**: Reset session tokens cleanly on HTTP `403` errors without re-running `__init__()`.
- **Port Forwarding Archive Restore**: Fixed an undefined reference to `load_from_archive()` in `FbxServicePortForwarding`.

#### 🧹 Code Quality & Maintenance
- **Clean Machine-Readable Output**: Moved leftover debug `print()` statements to `log()` (visible only with `-v`) so `--csv` and `-j` outputs remain strictly clean on `stdout`.
- **PEP 8 / `flake8` Compliance**: Achieved 100% `flake8` compliance across the entire repository.

---

## [2.4.7] - 2026-11-30

#### ✨ New Features
- **Native CSV Export (`--csv`)**: Added a `--csv` CLI option to export lists directly to semicolon-delimited CSV format (`--dhcpleases`, `--dhcpstleases`, `--pfwd`, `--contacts`, `--clist`, `--cnew`).
- **Strictly Offline `--archive` Mode**: Updated object list initializers to honor `empty=True`, allowing `--archive` (including `--archive --csv` and `--archive -j`) to run completely offline without querying the Freebox Server.

#### 🐛 Bug Fixes
- **Session Logout**: Fixed a duplicated base URL issue in `FbxHttp._logout()` when closing an authenticated session.
- **API Version Parsing**: Replaced fragile string slicing with `.split('.')[0]` in `FbxConfiguration.api_address()` to reliably support multi-digit API versions (e.g., v10+).
- **Certificate Chain Handling**: Dynamically generate `fbxosctrl_certificates.txt` inside the configured `conf_path` (`-c`) instead of the current working directory.
- **Session Expiration Retries**: Fixed HTTP `403` retry logic to reset session tokens cleanly without re-running `__init__()`.
- **Port Forwarding Archive Restore**: Fixed an undefined reference to `load_from_archive()` in `FbxServicePortForwarding`.

#### 🧹 Code Quality & Maintenance
- **Clean Machine-Readable Output**: Moved leftover debug `print()` statements to `log()` (visible only with `-v`) so `--csv` and `-j` outputs remain strictly valid on `stdout`.
- **PEP 8 / `flake8` Compliance**: Cleaned up formatting, indentation, unused imports, and trailing whitespace across the entire repository.

---

## [2.4.6] - 2026-11-30

- Add port forwarding management by @afer92 in https://github.com/afer92/fbxosctrl/pull/1
- Fbxcall by @afer92 in https://github.com/afer92/fbxosctrl/pull/2
- Ajout de la fonction récupération by @afer92 in https://github.com/afer92/fbxosctrl/pull/3
- Bug fix by @afer92 in https://github.com/afer92/fbxosctrl/pull/4
- Contact by @afer92 in https://github.com/afer92/fbxosctrl/pull/5
- Ftth by @afer92 in https://github.com/afer92/fbxosctrl/pull/6
- Merge mjbright fork by @afer92 in https://github.com/afer92/fbxosctrl/pull/7

## New Contributors
- @afer92 made their first contribution in https://github.com/afer92/fbxosctrl/pull/1

**Full Changelog**: https://github.com/afer92/fbxosctrl/compare/2.4.2...2.4.6

[Unreleased]: https://github.com/afer92/fbxosctrl/compare/2.7.0...HEAD
[2.7.0]: https://github.com/afer92/fbxosctrl/compare/2.6.2...2.7.0
[2.6.2]: https://github.com/afer92/fbxosctrl/compare/2.6.1...2.6.2
[2.6.1]: https://github.com/afer92/fbxosctrl/compare/2.6.0...2.6.1
[2.6.0]: https://github.com/afer92/fbxosctrl/compare/2.5.1...2.6.0
[2.5.1]: https://github.com/afer92/fbxosctrl/compare/2.5.0...2.5.1
[2.5.0]: https://github.com/afer92/fbxosctrl/compare/2.4.7...2.5.0
[2.4.7]: https://github.com/afer92/fbxosctrl/compare/2.4.6...2.4.7
[2.4.6]: https://github.com/afer92/fbxosctrl/compare/2.4.2...2.4.6
