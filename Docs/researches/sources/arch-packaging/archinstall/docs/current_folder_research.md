# Folder Research: sources/arch-packaging/archinstall/docs

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 27
- Direct child folders: 8

## Direct Child Folders

- `sources/arch-packaging/archinstall/docs/_static`
- `sources/arch-packaging/archinstall/docs/_templates`
- `sources/arch-packaging/archinstall/docs/archinstall`
- `sources/arch-packaging/archinstall/docs/cli_parameters`
- `sources/arch-packaging/archinstall/docs/examples`
- `sources/arch-packaging/archinstall/docs/flowcharts`
- `sources/arch-packaging/archinstall/docs/help`
- `sources/arch-packaging/archinstall/docs/installing`

## Direct File Signals

### `sources/arch-packaging/archinstall/docs/Makefile`

- Status: `OK`
- Minimal Sphinx wrapper Makefile for local documentation builds in `archinstall/docs`. It delegates all targets to `sphinx-build` in make-mode.
- - `SPHINXOPTS ?=`: optional extra Sphinx flags from environment/CLI.

### `sources/arch-packaging/archinstall/docs/README.md`

- Status: `OK`
- Contributor-facing quickstart for building documentation locally.
- - Declares required packages: `sphinx-doc` and `sphinx-rtd-theme`.

### `sources/arch-packaging/archinstall/docs/conf.py`

- Status: `OK`
- Central Sphinx configuration for the `archinstall` documentation site, including autodoc processing hook and HTML/man/texinfo output settings.
- - Path injection: `sys.path.insert(0, os.path.abspath('..'))` to import project modules from repo parent.

### `sources/arch-packaging/archinstall/docs/index.rst`

- Status: `OK`
- Top-level documentation landing page and toctree router for `archinstall` docs.
- - Title: `archinstall Documentation`.

### `sources/arch-packaging/archinstall/docs/logo.png`

- Status: `OK`
- Binary image asset in docs directory, likely brand/logo artwork for documentation or repository presentation.
- - Path: `sources/arch-packaging/archinstall/docs/logo.png`

### `sources/arch-packaging/archinstall/docs/pull_request_template.md`

- Status: `OK`
- Pull request checklist/template fragment to standardize contribution descriptions and testing confirmation.
- - Issue linkage prompt: `This fix issue: <!-- #13, #15 ... -->`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
