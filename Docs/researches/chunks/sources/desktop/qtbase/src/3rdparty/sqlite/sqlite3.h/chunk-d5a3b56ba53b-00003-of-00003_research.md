### `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.h` (chunk `d5a3b56ba53b-00003-of-00003`)

**Purpose**
- This tail section exposes advanced/optional SQLite C APIs: query scan instrumentation, pre-update hooks, WAL snapshots, (de)serialization, carray binding, R-Tree callbacks, Sessions/Changesets/Rebaser/streaming replication APIs, and FTS5 extension/tokenizer interfaces.
- It also includes embedded headers (`sqlite3rtree.h`, `sqlite3session.h`, `fts5.h`) inside the amalgamated header.

**Important symbols and configuration**
- Scan status: `sqlite3_stmt_scanstatus[_v2]`, `sqlite3_stmt_scanstatus_reset`, `SQLITE_SCANSTAT_*`, `SQLITE_SCANSTAT_COMPLEX`; gated by `SQLITE_ENABLE_STMT_SCANSTATUS`.
- Pre-update hook: `sqlite3_preupdate_hook`, `sqlite3_preupdate_old/new/count/depth/blobwrite`; gated by `SQLITE_ENABLE_PREUPDATE_HOOK`.
- Snapshot/WAL APIs: `sqlite3_snapshot_get/open/free/cmp/recover`; gated by `SQLITE_ENABLE_SNAPSHOT`.
- Serialization: `sqlite3_serialize`, `sqlite3_deserialize`, flags `SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_*`; omitted by `SQLITE_OMIT_DESERIALIZE`.
- C-array binding: `sqlite3_carray_bind[_v2]`, `SQLITE_CARRAY_*` and legacy `CARRAY_*`.
- Platform toggles near end: `__wasi__` forces `SQLITE_WASI=1`, disables loadable extensions, sets `SQLITE_THREADSAFE=0` if unset.
- R-Tree API types: `sqlite3_rtree_geometry`, `sqlite3_rtree_query_info`, callback registration APIs.
- Session module (`SQLITE_ENABLE_SESSION`): `sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`, plus `_strm` streaming variants and flags like `SQLITE_CHANGESETAPPLY_*`.
- FTS5 extension API: `Fts5ExtensionApi` (versioned function table), tokenizer contracts (`fts5_tokenizer_v2`, legacy `fts5_tokenizer`), registration API `fts5_api`.

**Dependencies and integration role**
- Strong dependency on SQLite core opaque handles: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`.
- Session module explicitly depends on pre-update machinery and conflicts with user-installed preupdate hooks on same DB handle.
- Snapshot APIs integrate with WAL mode transaction/checkpoint behavior.
- FTS5 and R-Tree expose plugin-like extension points for custom query behavior/tokenization/geometry predicates.
- This header is the ABI contract layer used by Qt’s bundled SQLite build options.

**Risks / caveats**
- Many APIs are compile-time optional; calling unavailable features requires build-time feature checks.
- Multiple docs mark undefined behavior conditions (wrong callback context, invalid iterator state, wrong flag/type combinations).
- Several APIs are marked experimental (`*_v2` apply/start behavior notes, rebaser workflow details).
- Lifetime/ownership pitfalls are frequent (`sqlite3_free` responsibilities, transient/static destructor semantics, auxiliary data lifetime).
- Snapshot and deserialize misuse can fail subtly (autocommit/WAL state requirements, active statements, TEMP/WAL restrictions).

**Study notes**
- Track feature gates first (`SQLITE_ENABLE_*`, `SQLITE_OMIT_*`) before tracing call sites.
- For replication/conflict flows, study in order: `session -> changeset/patchset -> apply(_v2/_v3) -> rebase`.
- For FTS5 extension work, focus on `Fts5ExtensionApi` versioned fields and tokenizer `xTokenize` contracts/flags (`FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`).
- For performance diagnostics, `SCANSTAT_*` and `sqlite3_stmt_scanstatus_v2(..., SQLITE_SCANSTAT_COMPLEX)` are key observability hooks.
