# Folder Research: sources/arch-packaging/archinstall/archinstall/lib/locale

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/locale/__init__.py`

- Status: `OK`
- This module is a package-level export surface for locale-related helpers. It centralizes selected utility functions from `archinstall.lib.locale.utils` so callers can import from `archinstall.lib.locale` without refer...
- - Re-exported names (imported from `utils.py`):

### `sources/arch-packaging/archinstall/archinstall/lib/locale/locale_menu.py`

- Status: `OK`
- Implements the interactive TUI submenu for locale configuration in Archinstall. It exposes selection flows for keyboard layout, locale language, locale encoding, and console font, returning updated `LocaleConfiguratio...
- - `LocaleMenu(AbstractSubMenu[LocaleConfiguration])`

### `sources/arch-packaging/archinstall/archinstall/lib/locale/utils.py`

- Status: `OK`
- Provides core locale/keymap/timezone utility functions used by Archinstall for discovery, validation, and runtime keyboard layout changes. This module is the system-command and filesystem-facing backend for locale wor...
- - Discovery functions:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
