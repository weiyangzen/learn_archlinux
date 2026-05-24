# Folder Research: sources/arch-packaging/devtools/test/fixture/version/setup/pypi.org

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/test/fixture/version/setup/pypi.org/PKGBUILD`

- Status: `OK`
- Fixture `PKGBUILD` used by `devtools` version-check tests to model an Arch package whose upstream source/version comes from PyPI (`bleach`). It provides realistic package metadata while keeping `package()` inert for t...
- - `pkgname=python-bleach`

### `sources/arch-packaging/devtools/test/fixture/version/setup/pypi.org/nvchecker.assert.toml`

- Status: `OK`
- Assertion fixture declaring expected nvchecker configuration for the paired `PKGBUILD`: package `python-bleach` should be tracked via PyPI project `bleach`.
- - TOML table: `[python-bleach]`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
