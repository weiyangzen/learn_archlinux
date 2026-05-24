# Folder Research: sources/arch-packaging/devtools/test/fixture/version/setup/pkgbase-with-dot

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/test/fixture/version/setup/pkgbase-with-dot/PKGBUILD`

- Status: `OK`
- Fixture PKGBUILD used by devtools version-check tests to validate handling of package bases and names containing a dot (`pkgname=git.smash`). It models a real Arch package metadata shape while keeping `package()` inert.
- - `pkgname=git.smash`, `pkgver=0.1.0`, `pkgrel=1`: canonical version tuple and dot-containing name under test.

### `sources/arch-packaging/devtools/test/fixture/version/setup/pkgbase-with-dot/nvchecker.assert.toml`

- Status: `OK`
- Fixture assertion/config for nvchecker-based version lookup, targeting the same dotted package identity as the companion PKGBUILD (`git.smash`).
- - TOML table key: `["git.smash"]`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
