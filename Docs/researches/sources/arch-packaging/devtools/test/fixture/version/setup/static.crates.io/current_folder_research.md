# Folder Research: sources/arch-packaging/devtools/test/fixture/version/setup/static.crates.io

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/test/fixture/version/setup/static.crates.io/PKGBUILD`

- Status: `OK`
- This fixture PKGBUILD is a controlled test input for devtools version-checking logic. It intentionally points `source` at a crates.io crate tarball while the package metadata (`pkgname=shotgun`) resembles an Arch pack...
- - `pkgname=shotgun`, `pkgver=0.3.5`, `pkgrel=8`: baseline version tuple used by tests.

### `sources/arch-packaging/devtools/test/fixture/version/setup/static.crates.io/nvchecker.assert.toml`

- Status: `OK`
- This fixture assertion file defines nvchecker source mapping for `shotgun`, used to validate that version lookup from crates.io matches expectations in the devtools version-test fixture.
- - `[shotgun]`: table key aligning assertion entry with fixture package identity.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
