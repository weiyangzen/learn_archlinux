# Folder Research: sources/arch-packaging/packages/btrfs-progs

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 11
- Recursive files: 13
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/btrfs-progs/LICENSES`
- `sources/arch-packaging/packages/btrfs-progs/keys`

## Direct File Signals

### `sources/arch-packaging/packages/btrfs-progs/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata generated from `PKGBUILD` for Arch tooling (repo automation, package introspection, CI checks).
- - `pkgbase/pkgname`: `btrfs-progs`.

### `sources/arch-packaging/packages/btrfs-progs/.git`

- Status: `OK`
- Git submodule/worktree pointer file that redirects git metadata lookup to the superproject module storage.
- - Single line: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/btrfs-progs`.

### `sources/arch-packaging/packages/btrfs-progs/.nvchecker.toml`

- Status: `OK`
- Version-tracking config for automated upstream release checks.
- - Section `[btrfs-progs]`.

### `sources/arch-packaging/packages/btrfs-progs/LICENSE`

- Status: `OK`
- Repository-side license covering packaging-layer files in this directory.
- - Copyright: Arch Linux Contributors.

### `sources/arch-packaging/packages/btrfs-progs/PKGBUILD`

- Status: `OK`
- Primary Arch package build script for `btrfs-progs`; defines metadata, source retrieval, build/test/package steps, and installed auxiliary files.
- - Core package identity: `pkgname=btrfs-progs`, `pkgver=7.0`, `pkgrel=1`, `arch=('x86_64')`.

### `sources/arch-packaging/packages/btrfs-progs/REUSE.toml`

- Status: `OK`
- REUSE compliance manifest assigning SPDX copyright and license metadata to packaging files.
- - `version = 1`.

### `sources/arch-packaging/packages/btrfs-progs/btrfs-progs.install`

- Status: `OK`
- Pacman install-scriptlet that prints upgrade migration notices for specific legacy version thresholds.
- - Defines `post_upgrade()` using `vercmp` checks.

### `sources/arch-packaging/packages/btrfs-progs/btrfs-scrub@.service`

- Status: `OK`
- Systemd template service unit to run foreground Btrfs scrub on a specific mountpoint instance.
- - `Description=Btrfs scrub on %f` uses escaped path instance formatting.

### `sources/arch-packaging/packages/btrfs-progs/btrfs-scrub@.timer`

- Status: `OK`
- Systemd template timer scheduling monthly Btrfs scrub jobs for per-mount service instances.
- - `OnCalendar=monthly` baseline cadence.

### `sources/arch-packaging/packages/btrfs-progs/initcpio-hook-btrfs`

- Status: `OK`
- mkinitcpio runtime hook script to scan Btrfs devices during early boot.
- - Shebang: `#!/usr/bin/ash` for initramfs shell environment.

### `sources/arch-packaging/packages/btrfs-progs/initcpio-install-btrfs`

- Status: `OK`
- mkinitcpio install script defining what must be included in initramfs for Btrfs multi-device support.
- - `build()` adds kernel module `btrfs` and binaries `btrfs`, `btrfsck`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
