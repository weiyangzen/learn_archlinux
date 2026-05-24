# Folder Research: sources/arch-packaging/packages/linux-firmware

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 8
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/linux-firmware/LICENSES`
- `sources/arch-packaging/packages/linux-firmware/keys`

## Direct File Signals

### `sources/arch-packaging/packages/linux-firmware/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata generated from `PKGBUILD` for Arch tooling (`makepkg --printsrcinfo`, repo automation, dependency solvers). It defines the `linux-firmware` split-package family and package relationsh...
- - `pkgbase = linux-firmware`, `pkgver = 20260519`, `pkgrel = 1`.

### `sources/arch-packaging/packages/linux-firmware/.git`

- Status: `OK`
- Gitlink pointer showing this directory is a submodule worktree rather than a standalone repository root.
- - Single line: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/linux-firmware`.

### `sources/arch-packaging/packages/linux-firmware/.nvchecker.toml`

- Status: `OK`
- Defines update-tracking configuration for `nvchecker` so maintainers can detect new upstream linux-firmware revisions from git.
- - Table key `[linux-firmware]` identifies the package stream.

### `sources/arch-packaging/packages/linux-firmware/LICENSE`

- Status: `OK`
- Repository-level license text for the packaging code in this directory (not the upstream firmware blobs themselves).
- - Copyright holder: `Arch Linux Contributors`.

### `sources/arch-packaging/packages/linux-firmware/PKGBUILD`

- Status: `OK`
- Primary build-and-split script for Arch’s `linux-firmware` packaging. It fetches signed upstream sources, produces AMD microcode image, installs compressed firmware, and partitions content into multiple vendor/device-...
- - Core identity: `pkgbase=linux-firmware`, `pkgver=20260519`, `pkgrel=1`, `arch=(any)`.

### `sources/arch-packaging/packages/linux-firmware/REUSE.toml`

- Status: `OK`
- REUSE compliance annotation file mapping packaging-side files to SPDX metadata for automated license scanning.
- - `version = 1` REUSE manifest format.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
