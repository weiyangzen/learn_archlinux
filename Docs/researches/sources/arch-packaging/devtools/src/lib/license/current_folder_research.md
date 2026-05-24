# Folder Research: sources/arch-packaging/devtools/src/lib/license

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/src/lib/license/check.sh`

- Status: `OK`
- `pkgctl_license_check` validates Arch package repository licensing state. It enforces two layers:
- 1. Arch-specific local license file conventions (`LICENSE`, `LICENSES/0BSD.txt`, expected 0BSD text).

### `sources/arch-packaging/devtools/src/lib/license/setup.sh`

- Status: `OK`
- `pkgctl_license_setup` bootstraps REUSE-related licensing files for Arch packaging repos by reading `PKGBUILD` metadata and generating:
- - `LICENSE` with Arch-specific 0BSD text.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
