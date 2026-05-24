# Folder Research: sources/arch-packaging/packages/linux

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 8
- Recursive files: 12
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/linux/LICENSES`
- `sources/arch-packaging/packages/linux/keys`

## Direct File Signals

### `sources/arch-packaging/packages/linux/.SRCINFO`

- Status: `OK`
- Machine-readable Arch package metadata generated from `PKGBUILD` for tooling (`makepkg`, repository automation, dependency resolution).
- - `pkgbase=linux`, `pkgver=7.0.9.arch1`, `pkgrel=1`, `arch=x86_64`.

### `sources/arch-packaging/packages/linux/.git`

- Status: `OK`
- Git submodule pointer file that redirects this directory to a gitdir stored in the superproject’s `.git/modules/...` hierarchy.
- - Single line: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/linux`.

### `sources/arch-packaging/packages/linux/.gitignore`

- Status: `OK`
- Prevents patch-reject/backups from polluting version control during patch application and rebases.
- - Ignores root-level `/*.old`, `/*.orig`, `/*.rej`.

### `sources/arch-packaging/packages/linux/.nvchecker.toml`

- Status: `OK`
- Defines automated upstream version tracking rules for Arch’s release-check tooling (`nvchecker`).
- - `[linux]` entry uses `source = "git"` and `git = "https://github.com/archlinux/linux.git"`.

### `sources/arch-packaging/packages/linux/LICENSE`

- Status: `OK`
- Repository/package-level license text for packaging-side files in this directory.
- - Copyright holder: `Arch Linux Contributors`.

### `sources/arch-packaging/packages/linux/PKGBUILD`

- Status: `OK`
- Primary Arch packaging build script for producing split kernel packages: runtime kernel, headers, and documentation.
- - Core identity: `pkgbase=linux`, `pkgver=7.0.9.arch1`, `pkgrel=1`.

### `sources/arch-packaging/packages/linux/REUSE.toml`

- Status: `OK`
- Declares REUSE-compliant SPDX annotations for packaging files in this directory.
- - `version = 1` (REUSE spec version marker).

### `sources/arch-packaging/packages/linux/config.x86_64`

- Status: `OUT_OF_SCOPE`
- Excluded from the active research scope.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
