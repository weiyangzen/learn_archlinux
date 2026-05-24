# Folder Research: sources/arch-packaging/devtools/test/fixture/version/setup/github-tarball-as-platform

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/test/fixture/version/setup/github-tarball-as-platform/PKGBUILD`

- Status: `OK`
- This `PKGBUILD` is a test fixture for devtools version-detection workflows. It models a package (`git-smash`) where the primary source tarball comes from a GitHub archive URL path (`/archive/${pkgver}/...`) while sign...
- - `pkgname=git-smash`, `pkgver=0.1.0`, `pkgrel=1`: core package identity and version under test.

### `sources/arch-packaging/devtools/test/fixture/version/setup/github-tarball-as-platform/nvchecker.assert.toml`

- Status: `OK`
- This assertion file defines the expected nvchecker configuration outcome for the paired PKGBUILD fixture. It encodes the canonical upstream source and tag handling rules that test code should derive.
- - `[git-smash]`: package key aligned with `pkgname` in PKGBUILD.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
