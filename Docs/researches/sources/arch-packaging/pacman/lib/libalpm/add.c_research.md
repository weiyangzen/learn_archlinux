# Research: sources/arch-packaging/pacman/lib/libalpm/add.c

## Purpose
Core package add/upgrade commit path for libalpm transactions. Handles archive extraction, config-file merge policy (`.pacnew` behavior), DB entry writes, scriptlet execution, and progress/event signaling.

## Important Symbols / Config
- `alpm_add_pkg`: validates transaction state and queues package into `trans->add`.
- `commit_single_pkg`: performs one install/upgrade/downgrade/reinstall operation end-to-end.
- `extract_single_file`: conflict-sensitive per-entry extraction logic with NoExtract/NoUpgrade/backup semantics.
- `extract_db_file`: installs package metadata files (`.INSTALL`, `.CHANGELOG`, `.MTREE`) into local DB entry.
- `_alpm_upgrade_packages`: iterates all queued targets and finalizes with `ldconfig` unless interrupted.
- `get_install_time`: respects `SOURCE_DATE_EPOCH` (fallback to `time(NULL)`).

## Dependencies
- libarchive (`archive_read_next_header`, `archive_read_extract2`, entry metadata).
- Transaction and DB internals: `trans.h`, `db.h`, `remove.h`, `package.h`.
- Backup/hash logic: `backup.h`, `alpm_compute_md5sum`.
- Callback/log systems: progress and event macros, `alpm_logaction`.

## Integration Role
- Central write path that converts validated package archives into filesystem + local DB state.
- Bridges removal path (`_alpm_remove_single_package`) for upgrades.
- Drives frontend UX via progress percentages and pacnew events.

## Risks
- Path-length edge handling is present but many operations still rely on fixed `PATH_MAX` buffers.
- Archive extraction correctness depends on current `handle->root` chdir/fchdir lifecycle.
- Partial failures can leave mixed filesystem state; transaction is interrupted but side effects may already exist.
- Backup merge logic is subtle; wrong hash provenance can create unexpected pacnew behavior.

## Study Notes
- Clear matrix-based overwrite policy is implemented and documented inline.
- `ALPM_TRANS_FLAG_DBONLY` short-circuits content extraction and only writes metadata.
- Strong point for audits around privilege, path handling, and interruption recovery.
