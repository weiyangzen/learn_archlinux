# Folder Research: sources/arch-packaging/archinstall/archinstall/lib/packages

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/packages/__init__.py`

- Status: `OK`
- This file is empty (`0` bytes) and functions as a package marker/namespace anchor for `archinstall.lib.packages`.
- No symbols, constants, imports, or runtime configuration are defined.

### `sources/arch-packaging/archinstall/archinstall/lib/packages/packages.py`

- Status: `OK`
- Implements package-query and package-selection workflows for Archinstall. It wraps `pacman` commands, parses output into typed models, caches expensive lookups, and powers TUI-based additional package selection.
- - `installed_package(package)`: reads local package metadata via `pacman -Q --info` and returns `LocalPackage | None`.

### `sources/arch-packaging/archinstall/archinstall/lib/packages/util.py`

- Status: `OK`
- Provides a focused helper to check whether the `archinstall` package itself has an available upgrade.
- - `check_version_upgrade()`: cached wrapper that logs progress, queries `check_package_upgrade('archinstall')`, and returns upgrade info string or `None`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
