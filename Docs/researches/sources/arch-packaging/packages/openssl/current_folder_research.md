# Folder Research: sources/arch-packaging/packages/openssl

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 8
- Recursive files: 15
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/openssl/LICENSES`
- `sources/arch-packaging/packages/openssl/keys`

## Direct File Signals

### `sources/arch-packaging/packages/openssl/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata exported from `PKGBUILD` for Arch tooling (repo automation, dependency graphing, package DB ingestion).
- - `pkgbase/pkgname`: `openssl`.

### `sources/arch-packaging/packages/openssl/.git`

- Status: `OK`
- Gitdir pointer file indicating this package directory is a Git submodule/worktree-like linked repository location rather than a standalone `.git` directory.
- - Content: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/openssl`.

### `sources/arch-packaging/packages/openssl/.gitignore`

- Status: `OK`
- Excludes generated build/check/package logs and package artifacts from version control in the OpenSSL package workspace.
- - Ignores per-step logs: `*-build.log`, `*-check.log`, `*-prepare.log`, `*-pkgver.log`, `*-package*.log`.

### `sources/arch-packaging/packages/openssl/.nvchecker.toml`

- Status: `OK`
- Defines automated upstream version tracking rules for OpenSSL package maintenance.
- - Tracker section: `[openssl]`.

### `sources/arch-packaging/packages/openssl/LICENSE`

- Status: `OK`
- Repository-level license for packaging metadata/scripts in this package directory.
- - Copyright holder: `Arch Linux Contributors`.

### `sources/arch-packaging/packages/openssl/PKGBUILD`

- Status: `OK`
- Primary Arch packaging script for building, testing, and installing `openssl` version `3.6.2-2`.
- - Package identity: `pkgname=openssl`, `pkgver=3.6.2`, `pkgrel=2`, `arch=('x86_64')`.

### `sources/arch-packaging/packages/openssl/REUSE.toml`

- Status: `OK`
- Declares SPDX licensing metadata for files in this package directory under REUSE compliance rules.
- - `version = 1` (REUSE spec file format indicator).

### `sources/arch-packaging/packages/openssl/ca-dir.patch`

- Status: `OK`
- Distro patch that changes OpenSSL default CA/TSA directory references from local `./demoCA` to system path `/etc/ssl`.
- - Patches `apps/CA.pl.in`: `CATOP` default becomes `/etc/ssl`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
