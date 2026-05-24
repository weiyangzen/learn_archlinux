# Folder Research: sources/arch-packaging/devtools/src/lib/db

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/src/lib/db/move.sh`

- Status: `OK`
- Implements `pkgctl_db_move`, a thin CLI wrapper that moves one or more package bases from one binary repository to another by invoking remote dbscripts over SSH.
- - `DEVTOOLS_INCLUDE_DB_MOVE_SH`: include guard to prevent double sourcing.

### `sources/arch-packaging/devtools/src/lib/db/remove.sh`

- Status: `OK`
- Provides `pkgctl_db_remove`, the repository-removal command for package bases or partial package names. Default mode expands pkgbase inputs to all matching split packages and then calls remote `db-remove`.
- - Include guard: `DEVTOOLS_INCLUDE_DB_REMOVE_SH`.

### `sources/arch-packaging/devtools/src/lib/db/update.sh`

- Status: `OK`
- Defines `pkgctl_db_update`, a minimal command that triggers final binary-repository database update on the release host.
- - `DEVTOOLS_INCLUDE_DB_UPDATE_SH`: include guard.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
