# Research: sources/arch-packaging/archinstall/archinstall/lib/packages/packages.py

## Purpose
Implements package-query and package-selection workflows for Archinstall. It wraps `pacman` commands, parses output into typed models, caches expensive lookups, and powers TUI-based additional package selection.

## Important Symbols / Config
- `installed_package(package)`: reads local package metadata via `pacman -Q --info` and returns `LocalPackage | None`.
- `check_package_upgrade(package)`: cached lookup for upgrades via `pacman -Qu <pkg>`.
- `package_group_info(package)`: cached package-group query via `pacman -Sg`.
- `available_package(package)`: cached remote package metadata via `pacman -S --info <pkg>`.
- `list_available_packages(repositories)`: cached full repo package catalog using `pacman -Sy` then `pacman -S --info`, filtering by repo values.
- `_normalize_key_name(key)`: cached normalizer for mapping pacman metadata keys to model fields.
- `_parse_package_output(package_meta, cls)`: generic parser converting pacman key/value text into `AvailablePackage` or `LocalPackage` model instances.
- `select_additional_packages(...)`: async TUI flow that loads package data, builds package/group menu items, applies preset selections, and returns selected package names or skip/reset behavior.

## Dependencies
- Internal modules:
  - `archinstall.lib.pacman.pacman.Pacman` for command execution.
  - `archinstall.lib.models.packages` models: `AvailablePackage`, `LocalPackage`, `PackageGroup`, `Repository`.
  - TUI layers: `Loading`, `Notify`, `Selection`, `MenuItem`, `MenuItemGroup`, `ResultType`.
  - Logging and i18n: `debug`, `tr`.
  - Error path: `SysCallError`.
- Standard library: `functools.lru_cache`.

## Integration Role
This module is the core adapter between raw package manager data and higher-level installer UX:
- Data layer: shell output -> typed package models.
- Performance layer: caches repeated package and group lookups.
- UI layer: provides selectable package/group lists in installer menus.
- Policy layer: ensures `core` and `extra` repos are always included for additional package selection.

## Risks
- Parser sentinel coupling: `list_available_packages` finalizes each package block when a line starts with `Validated`; pacman output format changes could silently break parsing.
- Cache staleness: multiple `@lru_cache` uses can retain stale package state within long-lived processes after repo/package changes.
- Mutable default arguments: `preset=[]` and `repositories=set()` in `select_additional_packages` are shared defaults (currently not heavily mutated, but still a Python footgun).
- Typo debt: local names `respos_text` and `selected_pacakges` reduce readability and can hide future mistakes.
- Error visibility: several `SysCallError` branches swallow details, which can complicate diagnostics.

## Study Notes
- The parser handles multi-line values by appending indented continuation lines to the last key.
- Package groups are merged into the same selection menu as individual packages, with preview actions routed to each model’s `info()`.
- `select_additional_packages` returns different outputs based on TUI result type:
  - `Skip` -> preset passthrough.
  - `Reset` -> empty list.
  - `Selection` -> selected model names.
