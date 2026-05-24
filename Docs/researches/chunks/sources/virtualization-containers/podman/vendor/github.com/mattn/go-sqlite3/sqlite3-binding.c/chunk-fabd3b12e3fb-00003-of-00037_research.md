## `sqlite3-binding.c` (chunk-fabd3b12e3fb-00003-of-00037)

### Purpose
This chunk is mostly SQLite amalgamation interface surface and configuration glue, not algorithmic runtime code. It documents and declares:
- Advanced public C APIs (`sqlite3.h`, plus `sqlite3rtree.h`, `sqlite3session.h`, `fts5.h` sections).
- Internal engine compile-time limits and platform macros (`sqliteInt.h` / `sqliteLimit.h`).
- Core internal subsystem interfaces (`hash.h`, parser token IDs in `parse.h`, OS VFS interface in `os.h`, pager interface in `pager.h`).

### Important symbols/configuration
- Virtual table planning APIs: `sqlite3_vtab_distinct`, `sqlite3_vtab_in`, `sqlite3_vtab_in_first/next`, `sqlite3_vtab_rhs_value`.
- Scan instrumentation: `SQLITE_SCANSTAT_*`, `sqlite3_stmt_scanstatus[_v2]`, `SQLITE_SCANSTAT_COMPLEX`.
- Preupdate hooks (gated): `SQLITE_ENABLE_PREUPDATE_HOOK`, `sqlite3_preupdate_hook`, `sqlite3_preupdate_old/new/...`.
- Snapshot APIs (gated): `SQLITE_ENABLE_SNAPSHOT`, `sqlite3_snapshot_get/open/free/cmp/recover`.
- Serialization APIs: `sqlite3_serialize`, `sqlite3_deserialize`, `SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_*`.
- CARRAY binding: `sqlite3_carray_bind[_v2]`, `SQLITE_CARRAY_*`.
- RTree extension callbacks: `sqlite3_rtree_geometry_callback`, `sqlite3_rtree_query_callback`, `sqlite3_rtree_query_info`.
- Sessions/changesets (gated by `SQLITE_ENABLE_SESSION`): session creation/attach/diff, changeset iteration/apply, conflict codes, rebaser, streaming `*_strm`.
- FTS5 extension API: `Fts5ExtensionApi`, tokenizer v1/v2, `fts5_api` registration functions, tokenization flags.
- Internal limits/tuning macros: `SQLITE_MAX_LENGTH`, `SQLITE_MAX_COLUMN`, `SQLITE_MAX_SQL_LENGTH`, `SQLITE_MAX_VARIABLE_NUMBER`, page/cache/thread defaults.
- Portability/runtime macros: endianness detection, pointer-size/int casts, atomic load/store, `ALWAYS/NEVER/testcase`.
- Internal subsystems: parser token enum (`TK_*`), hash table structs/APIs, OS lock constants (`SHARED_LOCK`..`EXCLUSIVE_LOCK`), pager modes/flags (`PAGER_JOURNALMODE_*`, sync flags).

### Dependencies and integration role
- This file is a vendored SQLite amalgamation consumed by `go-sqlite3` in Podman’s vendor tree; CGO bindings depend on these declarations and compile-time macros.
- Feature availability is compile-option driven (`SQLITE_ENABLE_*`, `SQLITE_OMIT_*`, `SQLITE_THREADSAFE`, OS macros), so downstream behavior depends heavily on build flags.
- Interfaces here connect high-level SQL features (FTS5, virtual tables, sessions, snapshots) to low-level storage/VFS/pager internals.

### Risks
- Many APIs are context-restricted (“only in xBestIndex/xFilter/preupdate callback”); misuse is explicitly “undefined and probably harmful”.
- Flag/mode misuse can produce wrong query results (notably `orderByConsumed` with virtual tables).
- Sessions/changegroup APIs can enter undefined state on schema mismatch or add failures; conflict handler return values must be exact.
- Snapshot APIs are WAL-only and state-sensitive (autocommit/read-tx/checkpoint interactions); easy to misuse.
- `serialize/deserialize` and carray destructor ownership rules are memory-lifetime sensitive.
- Internal limits and parser/token constants are compatibility-critical; changing them in forks can break behavior/ABI expectations.

### Study notes
- Treat this chunk as API contract + compile-time policy map.
- For virtual table work, focus first on `xBestIndex`/`xFilter` call contracts and IN/all-at-once flow.
- For replication/sync features, trace `session -> changeset -> apply_v2 -> rebase`.
- For performance introspection, pair `scanstatus` docs with build flag `SQLITE_ENABLE_STMT_SCANSTATUS`.
- For portability/build debugging, prioritize the `SQLITE_MAX_*`, threading, endian, VFS, and pager macro sections.
