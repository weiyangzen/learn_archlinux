# Research: sources/arch-packaging/pacman/lib/libalpm/be_local.c

## Purpose
Backend implementation for local package database (installed package metadata), including validation, population, lazy loading, read/write/remove operations.

## Important Symbols / Config
- `ALPM_LOCAL_DB_VERSION = 9`: on-disk format guard.
- `local_db_validate/populate`: ensure DB structure/version and build package cache from entries.
- `local_pkg_ops`: accessor table implementing lazy field loading via `LAZY_LOAD`.
- `local_db_read`: parses `desc`, `files`, `install` segments into `alpm_pkg_t`.
- `_alpm_local_db_write`: serializes package metadata back into DB files.
- `_alpm_local_db_prepare` / `_alpm_local_db_remove`: entry directory lifecycle.
- `_alpm_db_register_local`: creates/validates/registers the `local` DB.

## Dependencies
- Filesystem and dir APIs (`opendir/readdir/stat/mkdir/unlink/rmdir`).
- Internal modules: package/deps/filelist/log/util/db helpers.
- libarchive for mtree accessors.

## Integration Role
- Authoritative installed-state store; transaction commit in `add.c` writes through here.
- Provides lazy access model to reduce startup/memory overhead for package metadata.

## Risks
- Format drift risk if `ALPM_LOCAL_DB_VERSION` and parser/writer semantics diverge.
- Corrupt local entries are tolerated as warnings in some paths, which improves operability but can hide metadata inconsistencies.
- Parsing macros and fixed-size read buffers require careful maintenance to avoid truncation/edge bugs.

## Study Notes
- Handles filesystem differences (e.g., directory link-count behavior on BTRFS/HFS+).
- Separates `INFRQ_BASE/DESC/FILES/SCRIPTLET` loading for performance and correctness.
