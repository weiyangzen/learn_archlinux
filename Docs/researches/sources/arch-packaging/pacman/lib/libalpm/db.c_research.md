# db.c Research

## Purpose
Implements database registration/unregistration, server URL management, package/group cache lifecycle, and database search/query operations.

## Important Symbols And Config
- Registration: `alpm_register_syncdb`, `alpm_db_unregister`, `alpm_unregister_all_syncdbs`.
- Server config: add/remove/set cache servers and servers.
- Query: `alpm_db_get_pkg`, `alpm_db_get_pkgcache`, `alpm_db_get_groupcache`, `alpm_db_s- Query: `alpm_db_get__alpm_db_new`, `_alpm_db_free`, `_a- Query: `alpm_db_get_pkg`, `kgcache_hash`.
- Lazy state flags: `DB_STATUS_VALID`, `DB_STATUS_PKGCACHE`, `DB_STATUS_GRPCACHE`.

## Dependencies
- `db.h` struct/ops contract, `pkghash` for indexed pkg cache, `group` helpers.
- Regex engine (`regcomp`, `regexec`) for user search needles.
- Handle/log utilities for error propagation and diagnostics.

## Integration Role
- Central repository abstraction used by dependency resolution, hook matching, conflict checks, and frontend queries.
- Maintains consistent in-memory cache view for local and sync databases.

## Risks
- Invalid regex search input aborts with `ALPM_ERR_INVALID_REGEX`.
- Cache invalidation coupling (package cache mutations invalidate group cache) is easy to break with new mutation paths.
- Lazy path construction depends on valid handle options (`dbpath`, `dbext`).

## Study Notes
- Search behavior is AND-style across needles by repeatedly filtering prior results.
- Group cache is derived from package cache, not authoritative storage.
- Server URL normalization strips trailing slash for deterministic concatenation.
