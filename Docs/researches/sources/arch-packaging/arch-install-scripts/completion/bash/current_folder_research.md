# Folder Research: sources/arch-packaging/arch-install-scripts/completion/bash

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/arch-install-scripts/completion/bash/arch-chroot`

- Status: `OK`
- Bash completion definition for `arch-chroot`. It guides users toward valid flags first, then a directory argument (the new root), and conditionally suggests usernames for `-u`.
- - `_arch_chroot()`: completion function bound to `arch-chroot`.

### `sources/arch-packaging/arch-install-scripts/completion/bash/genfstab`

- Status: `OK`
- Bash completion script for `genfstab`, offering flag completion, constrained value completion for `-t`, and directory handling for the target mountpoint input.
- - `_genfstab()`: function registered via `complete -F _genfstab genfstab`.

### `sources/arch-packaging/arch-install-scripts/completion/bash/pacstrap`

- Status: `OK`
- Bash completion for `pacstrap` that combines option completion, directory completion for the target root, and package-name completion by reusing pacman completion helpers.
- - Preload guard:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
