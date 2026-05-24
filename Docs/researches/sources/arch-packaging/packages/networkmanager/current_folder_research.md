# Folder Research: sources/arch-packaging/packages/networkmanager

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 19
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/networkmanager/LICENSES`
- `sources/arch-packaging/packages/networkmanager/keys`

## Direct File Signals

### `sources/arch-packaging/packages/networkmanager/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata generated from `PKGBUILD` for Arch tooling (repo pipelines, package indexers, dependency resolvers).
- - `pkgbase=networkmanager`, split `pkgname`: `networkmanager`, `libnm`, `nm-cloud-setup`, `networkmanager-docs`.

### `sources/arch-packaging/packages/networkmanager/.git`

- Status: `OK`
- Gitdir indirection file for a submodule-style working tree location.
- - Single directive: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/networkmanager`.

### `sources/arch-packaging/packages/networkmanager/.nvchecker.toml`

- Status: `OK`
- Version-tracking configuration for automated upstream release detection (`nvchecker`).
- - `[networkmanager]` entry uses `source = "git"` and upstream URL `https://gitlab.freedesktop.org/NetworkManager/NetworkManager.git`.

### `sources/arch-packaging/packages/networkmanager/LICENSE`

- Status: `OK`
- Repository-level license text for Arch packaging-side files in this directory.
- - Copyright holder: `Arch Linux Contributors`.

### `sources/arch-packaging/packages/networkmanager/PKGBUILD`

- Status: `OK`
- Primary Arch packaging recipe for NetworkManager, defining source retrieval, build/test flags, and split-package installation layout.
- - Identity/version: `pkgbase=networkmanager`, `pkgver=1.56.1`, `pkgrel=1`, `arch=(x86_64)`.

### `sources/arch-packaging/packages/networkmanager/REUSE.toml`

- Status: `OK`
- REUSE compliance mapping file that assigns SPDX copyright/license metadata to packaging-related files.
- - `version = 1` REUSE config schema.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
