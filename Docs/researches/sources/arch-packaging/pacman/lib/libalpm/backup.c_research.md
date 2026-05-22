# Research: sources/arch-packaging/pacman/lib/libalpm/backup.c

## Purpose
Helper routines for package backup metadata entries (`name` + hash) used during upgrades and config-file merge decisions.

## Important Symbols / Config
- `_alpm_split_backup`: parses `"file\thash"` line into `alpm_backup_t` fields.
- `_alpm_needbackup`: finds backup entry by filename in package backup list.
- `_alpm_backup_free`, `_alpm_backup_dup`: memory lifecycle helpers.

## Dependencies
- Uses `alpm_pkg_get_backup` from package API.
- Used by extraction/merge logic in `add.c` and local DB parsing.

## Integration Role
- Provides normalized backup-entry handling for read/write flows and upgrade conflict logic.

## Risks
- Parsing assumes tab-delimited format; malformed input handling is minimal but returns errors.
- Caller must provide initialized `alpm_backup_t` storage for `_alpm_split_backup` contract.

## Study Notes
- Small but high-impact for `.pacnew` decisions and user config preservation behavior.
