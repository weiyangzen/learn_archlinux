# Folder Research: sources/arch-packaging/packages/curl

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 7
- Recursive files: 10
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/curl/LICENSES`
- `sources/arch-packaging/packages/curl/keys`

## Direct File Signals

### `sources/arch-packaging/packages/curl/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata exported from `PKGBUILD` for Arch tooling (`makepkg`, repository infrastructure, dependency resolution).
- - `pkgbase=curl`, `pkgver=8.20.0`, `pkgrel=7`, `arch=x86_64`, `license=MIT`.

### `sources/arch-packaging/packages/curl/.git`

- Status: `OK`
- Git submodule/worktree pointer file, not a normal repository directory.
- - Content: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/curl`.

### `sources/arch-packaging/packages/curl/.nvchecker.toml`

- Status: `OK`
- Automated version-check configuration for tracking upstream curl releases.
- - Table `[curl]` with `source='git'` and `git='https://github.com/curl/curl.git'`.

### `sources/arch-packaging/packages/curl/0000-dummy.keep`

- Status: `OK`
- Placeholder file retained for licensing/compliance annotation coverage.
- - Single comment: `Keep this file to have licensing in place!`.

### `sources/arch-packaging/packages/curl/LICENSE`

- Status: `OK`
- Repository-local license text for Arch packaging contributions in this package directory.
- - 0BSD-style grant: permission to use/copy/modify/distribute without fee.

### `sources/arch-packaging/packages/curl/PKGBUILD`

- Status: `OK`
- Primary Arch build recipe for curl, producing three split packages: `curl`, `libcurl-compat`, and `libcurl-gnutls`.
- - Core metadata: `pkgver=8.20.0`, `pkgrel=7`, `arch=('x86_64')`, `license=('MIT')`.

### `sources/arch-packaging/packages/curl/REUSE.toml`

- Status: `OK`
- REUSE specification mapping SPDX license/copyright metadata onto package files.
- - `version = 1`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
