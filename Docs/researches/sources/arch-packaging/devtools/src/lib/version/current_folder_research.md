# Folder Research: sources/arch-packaging/devtools/src/lib/version

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/src/lib/version/check.sh`

- Status: `OK`
- Implements `pkgctl version check` behavior: compares local `PKGBUILD` `pkgver` values against upstream versions resolved via `nvchecker`, then reports up-to-date / out-of-date / failure groups in either pretty text or...
- - `PKGCTL_VERSION_CHECK_EXIT_UP_TO_DATE=0`, `..._OUT_OF_DATE=2`, `..._FAILURE=3`: explicit exit contract for callers and CI.

### `sources/arch-packaging/devtools/src/lib/version/setup.sh`

- Status: `OK`
- Implements `pkgctl version setup`: auto-generates `.nvchecker.toml` from `PKGBUILD` source metadata (or explicit URL), with heuristics for common upstream ecosystems, then optionally runs version checks.
- - `pkgctl_version_setup_usage()`: CLI usage and options.

### `sources/arch-packaging/devtools/src/lib/version/upgrade.sh`

- Status: `OK`
- Implements `pkgctl version upgrade`: checks each package against upstream, updates `PKGBUILD` (`pkgver`, reset `pkgrel`), and refreshes checksums, while reporting upgraded/up-to-date/failure outcomes.
- - `pkgctl_version_upgrade_usage()`: CLI help and options.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
