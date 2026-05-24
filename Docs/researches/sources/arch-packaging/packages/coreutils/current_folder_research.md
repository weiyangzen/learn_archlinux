# Folder Research: sources/arch-packaging/packages/coreutils

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 8
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/coreutils/LICENSES`
- `sources/arch-packaging/packages/coreutils/keys`

## Direct File Signals

### `sources/arch-packaging/packages/coreutils/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata snapshot generated from `PKGBUILD` for Arch packaging workflows. It is consumed by tooling (e.g., repo infrastructure, AUR-style parsers, CI checks) without executing shell code.
- - `pkgbase = coreutils`, `pkgname = coreutils`

### `sources/arch-packaging/packages/coreutils/.git`

- Status: `OK`
- Git submodule pointer file that redirects this directory’s Git metadata to the superproject’s `.git/modules/...` storage.
- - Content: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/coreutils`

### `sources/arch-packaging/packages/coreutils/.nvchecker.toml`

- Status: `OK`
- Defines upstream version tracking for automation (`nvchecker`) to detect new coreutils releases from the authoritative Git source.
- - Table: `[coreutils]`

### `sources/arch-packaging/packages/coreutils/LICENSE`

- Status: `OK`
- Repository-level license text for packaging files in this directory, granting permissive reuse rights for the Arch-maintained packaging scripts/metadata.
- - Copyright holder: `Arch Linux Contributors`

### `sources/arch-packaging/packages/coreutils/PKGBUILD`

- Status: `OK`
- Canonical Arch package build recipe for `coreutils` defining sources, trust material, build/test/package steps, and localization handling.
- - Identity/version:

### `sources/arch-packaging/packages/coreutils/REUSE.toml`

- Status: `OK`
- Declares REUSE compliance annotations for packaging-repo files, mapping common file patterns to SPDX copyright and license metadata.
- - `version = 1`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
