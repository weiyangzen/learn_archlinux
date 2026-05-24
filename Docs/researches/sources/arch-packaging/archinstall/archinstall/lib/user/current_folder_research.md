# Folder Research: sources/arch-packaging/archinstall/archinstall/lib/user

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/user/__init__.py`

- Status: `OK`
- This file is an empty package marker for `archinstall.lib.user`. Its primary role is structural: it ensures Python treats `lib/user` as a package in environments that still rely on explicit `__init__.py` files.
- - No symbols, constants, or executable code.

### `sources/arch-packaging/archinstall/archinstall/lib/user/user_menu.py`

- Status: `OK`
- Implements async TUI workflows for managing installer users (add user, change password, toggle sudo, delete) and exposes `select_users()` as the public entrypoint.
- - `class UserList(ListManager[User])`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
