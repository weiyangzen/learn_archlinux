# Folder Research: sources/arch-packaging/archinstall/examples

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 9
- Recursive files: 9
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/examples/auto_discovery_mounted.py`

- Status: `OK`
- Tiny example that builds a `DiskLayoutConfiguration` from already-mounted filesystems under `/mnt/archinstall`. It demonstrates pre-mounted install discovery instead of partitioning from scratch.
- - `root_mount_dir = Path('/mnt/archinstall')`

### `sources/arch-packaging/archinstall/examples/config-sample.json`

- Status: `OK`
- Comprehensive sample configuration for guided/silent archinstall runs, covering disk layout, mirrors, network, locale, profile, swap, and package behavior.
- - Top-level script selector: `"script": "guided"`.

### `sources/arch-packaging/archinstall/examples/creds-sample.json`

- Status: `OK`
- Credential companion sample containing user account definitions and root password hash for non-interactive installs.
- - `users` array with:

### `sources/arch-packaging/archinstall/examples/custom-command-sample.json`

- Status: `OK`
- Legacy-style sample config emphasizing post-install `custom_commands` execution and common system options.
- - `custom_commands` array executes shell commands after installation steps.

### `sources/arch-packaging/archinstall/examples/disk_layouts-sample.json`

- Status: `OK`
- Disk-layout sample focused on explicit partitioning and filesystem setup, including encrypted Btrfs root with subvolumes.
- - Device key `/dev/loop0` with `wipe: true`.

### `sources/arch-packaging/archinstall/examples/full_automated_installation.py`

- Status: `OK`
- End-to-end scripted installation example that manually constructs disk model objects, performs filesystem operations, and runs a minimal installation with optional profile/user provisioning.
- - Disk object acquisition: `device_handler.get_device(Path('/dev/sda'))`.

### `sources/arch-packaging/archinstall/examples/interactive_installation.py`

- Status: `OK`
- This manifest entry is a symlink to `../archinstall/scripts/guided.py`, the primary guided installer script. It orchestrates TUI configuration, validation, filesystem mutation, package/bootstrap steps, and post-instal...
- - UI entrypoints: `show_menu(...)`, `GlobalMenu`, `tui.run(...)`.

### `sources/arch-packaging/archinstall/examples/minimal_installation.py`

- Status: `OK`
- This manifest entry is a symlink to `../archinstall/scripts/minimal.py`, a reduced installer flow that still performs partitioning, base install, bootloader setup, optional networking, and simple user/profile provisio...
- - `perform_installation(...)` mounts layout, runs `minimal_installation()`, sets hostname, and installs `Bootloader.Systemd`.

### `sources/arch-packaging/archinstall/examples/only_hd_installation.py`

- Status: `OK`
- This manifest entry is a symlink to `../archinstall/scripts/only_hd.py`, a disk-only workflow that configures and applies storage layout without performing package/bootstrap installation.
- - `show_menu(...)` restricts `GlobalMenu` to limited options (`archinstall_language`, `disk_config`, `swap`, `__config__`).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
