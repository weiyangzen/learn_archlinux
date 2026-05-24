# Folder Research: sources/arch-packaging/archinstall/archinstall

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 224
- Direct child folders: 6

## Direct Child Folders

- `sources/arch-packaging/archinstall/archinstall/applications`
- `sources/arch-packaging/archinstall/archinstall/default_profiles`
- `sources/arch-packaging/archinstall/archinstall/lib`
- `sources/arch-packaging/archinstall/archinstall/locales`
- `sources/arch-packaging/archinstall/archinstall/scripts`
- `sources/arch-packaging/archinstall/archinstall/tui`

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/__init__.py`

- Status: `OK`
- Defines the package-level public export for `archinstall` by re-exporting a plugin object.
- - `plugin` (imported from `archinstall.lib.plugins`): exposed as public API.

### `sources/arch-packaging/archinstall/archinstall/__main__.py`

- Status: `OK`
- Implements module execution behavior (`python -m archinstall`) and exits with the status code returned by main runtime logic.
- - Imports `main` from `archinstall.main`.

### `sources/arch-packaging/archinstall/archinstall/main.py`

- Status: `OK`
- Primary runtime orchestrator for archinstall CLI startup: argument handling, environment checks, network/package-db preparation, script dispatch, and top-level error/log/reporting flow.
- - `_log_sys_info()`: logs hardware and pre-install disk layout for diagnostics.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
