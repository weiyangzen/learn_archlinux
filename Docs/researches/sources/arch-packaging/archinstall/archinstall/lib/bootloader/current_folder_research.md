# Folder Research: sources/arch-packaging/archinstall/archinstall/lib/bootloader

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/bootloader/__init__.py`

- Status: `OK`
- This file is an empty package marker for the `bootloader` module namespace in `archinstall`.
- - Path: `sources/arch-packaging/archinstall/archinstall/lib/bootloader/__init__.py`

### `sources/arch-packaging/archinstall/archinstall/lib/bootloader/bootloader_menu.py`

- Status: `OK`
- Implements the interactive bootloader configuration UI for `archinstall` TUI flows. It presents bootloader choice, Unified Kernel Image (UKI) toggle, and removable-media install toggle, while dynamically enabling/disa...
- - `class BootloaderMenu(AbstractSubMenu[BootloaderConfiguration])`

### `sources/arch-packaging/archinstall/archinstall/lib/bootloader/utils.py`

- Status: `OK`
- Defines bootloader-layout validation logic that checks whether selected bootloader settings are compatible with detected disk layout and firmware constraints before installation.
- - `enum BootloaderValidationFailureKind`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
