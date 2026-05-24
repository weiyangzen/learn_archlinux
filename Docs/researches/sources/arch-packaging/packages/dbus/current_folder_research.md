# Folder Research: sources/arch-packaging/packages/dbus

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 8
- Recursive files: 12
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/dbus/LICENSES`
- `sources/arch-packaging/packages/dbus/keys`

## Direct File Signals

### `sources/arch-packaging/packages/dbus/.SRCINFO`

- Status: `OK`
- Generated Arch package metadata snapshot for `pkgbase=dbus`. It exposes package identity, split package outputs, dependencies, and source integrity data for tooling that does not parse `PKGBUILD` directly.
- - `pkgbase = dbus`, `pkgver = 1.16.2`, `pkgrel = 1`, `arch = x86_64`.

### `sources/arch-packaging/packages/dbus/.git`

- Status: `OK`
- Gitlink pointer file for a submodule-style checkout. It maps this package directory to a gitdir stored under the superproject’s `.git/modules/...` tree.
- - Single line: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/dbus`.

### `sources/arch-packaging/packages/dbus/.nvchecker.toml`

- Status: `OK`
- Version-tracking rule set for nvchecker to discover new upstream dbus tags suitable for Arch packaging.
- - Section `[dbus]` uses `source = "git"` with upstream repo URL.

### `sources/arch-packaging/packages/dbus/0001-Arch-Linux-tweaks.patch`

- Status: `OK`
- Arch-specific downstream patch applied during `prepare()` to align upstream dbus build outputs with Arch policy and system layout.
- - Patch subject: `Arch Linux tweaks` (dated 2024-12-17).

### `sources/arch-packaging/packages/dbus/LICENSE`

- Status: `OK`
- Repository-local license file (0BSD text) for Arch packaging contributions in this package directory.
- - Copyright holder: `Arch Linux Contributors`.

### `sources/arch-packaging/packages/dbus/PKGBUILD`

- Status: `OK`
- Primary Arch packaging recipe for dbus, defining build/test/install flow and split package outputs: `dbus`, `dbus-daemon-units`, and `dbus-docs`.
- - Core metadata: `pkgver=1.16.2`, `pkgrel=1`, `arch=(x86_64)`, dual-license expression.

### `sources/arch-packaging/packages/dbus/REUSE.toml`

- Status: `OK`
- REUSE compliance mapping for SPDX metadata across packaging files in this directory.
- - `version = 1`.

### `sources/arch-packaging/packages/dbus/dbus-reload.hook`

- Status: `OK`
- Pacman ALPM transaction hook to reload the system dbus service when bus configuration/service files are installed, upgraded, or removed.
- - Trigger type: `Type = Path`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
