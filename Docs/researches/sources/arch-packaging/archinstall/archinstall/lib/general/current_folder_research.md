# Folder Research: sources/arch-packaging/archinstall/archinstall/lib/general

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/general/__init__.py`

- Status: `OK`
- This package initializer re-exports selected menu helper functions from sibling modules so callers can import from `archinstall.lib.general` without knowing internal file boundaries.
- - Imported from `general_menu`:

### `sources/arch-packaging/archinstall/archinstall/lib/general/general_menu.py`

- Status: `OK`
- Implements interactive TUI selection flows for general installer configuration and post-installation action selection. All functions are async and return typed values derived from user input.
- - `PostInstallationAction(Enum)`:

### `sources/arch-packaging/archinstall/archinstall/lib/general/system_menu.py`

- Status: `OK`
- Implements async TUI selection for system-level install decisions: kernel set, unified kernel image usage, GPU driver profile, and zram swap configuration.
- - `select_kernel(preset: list[Kernel]=[]) -> list[Kernel]`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
