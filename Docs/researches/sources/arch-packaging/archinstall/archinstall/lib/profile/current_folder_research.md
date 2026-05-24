# Folder Research: sources/arch-packaging/archinstall/archinstall/lib/profile

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/profile/__init__.py`

- Status: `OK`
- This file is an empty package initializer for `archinstall.lib.profile`. It marks the directory as a Python package and currently exposes no symbols.
- - None defined.

### `sources/arch-packaging/archinstall/archinstall/lib/profile/profile_menu.py`

- Status: `OK`
- Defines the interactive TUI submenu for profile configuration (`ProfileMenu`) and helper selection routines (`select_profile`, `select_greeter`). It orchestrates user choices for top-level profile, graphics driver, an...
- - `class ProfileMenu(AbstractSubMenu[ProfileConfiguration])`

### `sources/arch-packaging/archinstall/archinstall/lib/profile/profiles_handler.py`

- Status: `OK`
- Implements profile lifecycle management via `ProfileHandler`: discovery/import, serialization/deserialization, selection reset behavior, and installation-time application of profile, greeter, and GPU driver choices.
- - `ProfileSerialization(TypedDict)`: schema for persisted profile config (`main`, `details`, `custom_settings`, `path`).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
