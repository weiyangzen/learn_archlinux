# Research: sources/arch-packaging/pacman/src/pacman/check.c

## Purpose
Implements package verification for `-Qk` and `-Qkk`: fast existence/type checks and full mtree-based property/integrity checks.

## Important Symbols
- Entry points: `check_pkg_fast`, `check_pkg_full`.
- File-level validators:
  - `check_file_exists`, `check_file_type`, `check_file_permissions`
  - `check_file_time`, `check_file_link`, `check_file_size`
  - `check_file_sha256sum` (uses digest where supported)
- Uses `llstat` to avoid symlink trailing-slash dereference pitfalls.

## Dependencies
- libalpm package filelists, backup metadata, mtree traversal APIs.
- libarchive mtree entry metadata and digest API (SHA256 path gated by `ARCHIVE_VERSION_NUMBER`).
- Global config for output mode (`quiet`) and exclusion logic (`NoExtract` via `alpm_option_match_noextract`).

## Integration Role
- Called by query display path (`query.c:display`) when `op_q_check` is set.
- Provides both user-facing output and exit-status semantics for integrity checks.

## Risks
- Full checks are relatively expensive (filesystem I/O + checksums), especially on large installs.
- Compatibility behavior depends on archive/libarchive capabilities at build time.
- Path assembly uses `PATH_MAX`; overlong paths are skipped with warnings.

## Study Notes
- Backup-file mismatches are informationally downgraded in full mode (reported but not treated as hard errors).
