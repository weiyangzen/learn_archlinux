# Folder Research: sources/arch-packaging/archinstall/archinstall/lib/pacman

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 4
- Recursive files: 4
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/pacman/__init__.py`

- Status: `OK`
- This file is an empty package marker for `archinstall.lib.pacman`. It allows the directory to be imported as a Python package in environments that still rely on explicit `__init__.py` files.
- - No runtime symbols are defined.

### `sources/arch-packaging/archinstall/archinstall/lib/pacman/config.py`

- Status: `OK`
- Defines `PacmanConfig`, responsible for enabling optional repositories and applying pacman settings (`ParallelDownloads`, `Color`) to installation-target configuration files.
- - `PacmanConfig.__init__(target)`: stores target-side config path as `target / etc/pacman.conf` using `PACMAN_CONF.relative_to_root()`.

### `sources/arch-packaging/archinstall/archinstall/lib/pacman/pacman.py`

- Status: `OK`
- Implements `Pacman`, a thin operational wrapper around package synchronization and `pacstrap`, with retry handling and pacman lock coordination.
- - `Pacman.run(args, default_cmd='pacman')`:

### `sources/arch-packaging/archinstall/archinstall/lib/pacman/pacman_menu.py`

- Status: `OK`
- Provides interactive TUI submenu (`PacmanMenu`) for pacman-related user options: parallel downloads and colored output.
- - `PacmanMenu(AbstractSubMenu[PacmanConfiguration])`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
