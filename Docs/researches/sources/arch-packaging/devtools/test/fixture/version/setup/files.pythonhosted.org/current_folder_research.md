# Folder Research: sources/arch-packaging/devtools/test/fixture/version/setup/files.pythonhosted.org

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/test/fixture/version/setup/files.pythonhosted.org/PKGBUILD`

- Status: `OK`
- Fixture `PKGBUILD` used by `devtools` version-check test setup to model a Python package (`ipyparallel`) whose source tarball is hosted on `files.pythonhosted.org`.
- - `_pyname=ipyparallel`: canonical upstream PyPI name used to construct package metadata.

### `sources/arch-packaging/devtools/test/fixture/version/setup/files.pythonhosted.org/nvchecker.assert.toml`

- Status: `OK`
- Assertion fixture for nvchecker configuration, defining how the `python-ipyparallel` package should be tracked from PyPI.
- - `[python-ipyparallel]`: table key matching Arch package identifier expected by the test.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
