# Folder Research: sources/arch-packaging/packages/bluez

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 7
- Recursive files: 9
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/bluez/LICENSES`
- `sources/arch-packaging/packages/bluez/keys`

## Direct File Signals

### `sources/arch-packaging/packages/bluez/.SRCINFO`

- Status: `OK`
- Machine-readable Arch package metadata for the `bluez` split package set. This file mirrors `PKGBUILD` values for repository tooling (`makepkg --printsrcinfo`, CI, dependency indexing).
- - `pkgbase = bluez`, `pkgver = 5.86`, `pkgrel = 6`, `arch = x86_64`.

### `sources/arch-packaging/packages/bluez/.git`

- Status: `OK`
- Git submodule pointer file for the `sources/arch-packaging/packages/bluez` checkout.
- - Single directive: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/bluez`.

### `sources/arch-packaging/packages/bluez/.nvchecker.toml`

- Status: `OK`
- Automated version-tracking configuration for `nvchecker`, used to monitor upstream BlueZ releases.
- - Table: `[bluez]`.

### `sources/arch-packaging/packages/bluez/LICENSE`

- Status: `OK`
- Repository-local license text for packaging-side files contributed by Arch Linux maintainers.
- - Grants broad permission to use/copy/modify/distribute with or without fee.

### `sources/arch-packaging/packages/bluez/PKGBUILD`

- Status: `OK`
- Primary Arch build recipe for BlueZ 5.86 (`pkgrel=6`) producing eight split packages covering daemon, utilities, legacy components, mesh, HID conversion helpers, CUPS backend, and OBEX.
- - Core package identity:

### `sources/arch-packaging/packages/bluez/REUSE.toml`

- Status: `OK`
- REUSE specification mapping that declares SPDX licensing metadata for packaging-managed files in this directory.
- - `version = 1` (REUSE TOML schema version).

### `sources/arch-packaging/packages/bluez/bluetooth.modprobe`

- Status: `OK`
- Modprobe configuration snippet installed by the `bluez` package to set default behavior for the `btusb` kernel module.
- - Comment states `reset=1` is considered safe for recent devices and mitigates multiple issues.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
