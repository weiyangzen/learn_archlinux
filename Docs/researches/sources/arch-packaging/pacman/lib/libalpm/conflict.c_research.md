# conflict.c Research

## Purpose
Implements dependency conflict and filesystem conflict detection for transactions. Produces `alpm_conflict_t` and `alpm_fileconflict_t` records consumed during transaction preparation/commit.

## Important Symbols And Config
- Public entries: `alpm_checkconflicts`, `alpm_conflict_free`, `alpm_fileconflict_free`.
- Internal APIs: `_alpm_innerconflicts`, `_alpm_outerconflicts`, `_alpm_db_find_fileconflicts`, `_alpm_conflict_dup`.
- Helpers: `check_conflict`, `add_conflict`, `dir_belongsto_pkgs`, `_alpm_can_overwrite_file`.
- Emits progress `ALPM_PROGRESS_CONFLICTS_START` through `PROGRESS(...)`.
- Honors overwrite globs via `handle->overwrite_files` pattern checks.

## Dependencies
- Internal: `deps.h`, `db.h`, `filelist.h`, `trans.h`, `handle.h`, `util.h`, `log.h`.
- System: directory/stat APIs (`opendir`, `readdir`, `lstat`, `stat`).
- Requires loaded package metadata (`conflicts`, `files`).

## Integration Role
- Transaction conflict gate: target-target and target-vs-installed conflict checks.
- File conflict reconciliation with remove/upgrade ownership handoff handling.
- Writes remove-skip decisions into `handle->trans->skip_remove`.

## Risks
- File conflict routine includes TODO note indicating partial overlap with extraction-time logic.
- Dense branching across dir/file replacement and remove/upgrade cases can regress subtly.
- Large transactions may incur expensive filesystem traversal.

## Study Notes
- Dependency conflict detection and file conflict detection are separate passes.
- Conflict type classification (`TARGET` vs `FILESYSTEM`) depends on owner and package origin.
- Recursive dire- Recursive dire- Recursive dire- Recursive dire- Recursive dire- Reents are owned by removable packages.
