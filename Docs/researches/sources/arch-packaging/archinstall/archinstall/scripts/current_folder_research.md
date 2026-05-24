# Folder Research: sources/arch-packaging/archinstall/archinstall/scripts

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 4
- Recursive files: 4
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/scripts/__init__.py`

- Status: `OK`
- This file is an empty package marker for `archinstall.scripts`. It establishes the Python package boundary but declares no runtime behavior.
- - No symbols, constants, or configuration entries.

### `sources/arch-packaging/archinstall/archinstall/scripts/guided.py`

- Status: `OK`
- Primary guided-install entrypoint for `archinstall`. It drives menu collection, configuration persistence/confirmation, filesystem mutation, and full OS provisioning through `Installer`.
- - `show_menu(...)`: builds `GlobalMenu`, includes upgrade notice from `check_version_upgrade()`, exits on cancel.

### `sources/arch-packaging/archinstall/archinstall/scripts/minimal.py`

- Status: `OK`
- Provides a reduced/demo installation flow that installs a minimal Arch system with a fixed profile and predefined credentials.
- - `perform_installation(...)`: mounts layout, runs `minimal_installation()`, sets hostname `minimal-arch`, installs `Bootloader.Systemd`, adds `nano/wget/git`, applies `MinimalProfile`, creates user `devel` with plain...

### `sources/arch-packaging/archinstall/archinstall/scripts/only_hd.py`

- Status: `OK`
- Implements a disk-only preparation workflow: collect minimal disk-related choices, apply filesystem operations, mount layout, and prepare `/etc/fstab` path without performing base package installation.
- - `show_menu(...)`: starts `GlobalMenu`, disables everything, then enables only:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
