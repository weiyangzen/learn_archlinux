# Research: sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.h`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.h/chunk-d5a3b56ba53b-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.h/chunk-d5a3b56ba53b-00002-of-00003_research.md` |
| 3 | 524288-690047 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.h/chunk-d5a3b56ba53b-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d5a3b56ba53b-00001-of-00003`

## `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.h` (Chunk `00001/00003`)

### Purpose
This chunk is the front half of SQLite’s public C API header. It defines ABI/linkage macros, version metadata, core opaque types, major API entry points (open/close/prepare/bind/config), VFS interfaces, result/error codes, and many compile-time/runtime configuration constants. It is the authoritative contract between SQLite library binaries and callers.

### Important symbols and configuration
- **ABI/calling convention macros**: `SQLITE_API`, `SQLITE_EXTERN`, `SQLITE_CDECL`, `SQLITE_APICALL`, `SQLITE_CALLBACK`, `SQLITE_SYSAPI`.
- **Version identity**: `SQLITE_VERSION`, `SQLITE_VERSION_NUMBER`, `SQLITE_SOURCE_ID`, SCM metadata (`3.53.1` in this header).
- **Core handles/types**: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_file`, `sqlite3_io_methods`, `sqlite3_vfs`, `sqlite3_mem_methods`.
- **Result codes**: base (`SQLITE_OK`, `SQLITE_BUSY`, `SQLITE_MISUSE`, etc.) and many **extended** codes (`SQLITE_IOERR_*`, `SQLITE_CONSTRAINT_*`, etc.).
- **Open/config flags**:
  - open flags: `SQLITE_OPEN_*` (notably `EXCLUSIVE` is VFS-only/no-op for `sqlite3_open_v2()`).
  - global config: `SQLITE_CONFIG_*`.
  - per-DB config: `SQLITE_DBCONFIG_*`.
  - prepare flags: `SQLITE_PREPARE_*`.
- **VFS/file-control constants**: `SQLITE_FCNTL_*`, lock/sync/io-capability constants, SHM lock flags.

### Dependencies
- C standard: `<stdarg.h>` for varargs APIs.
- Build-time feature macros gate behavior/API availability (`SQLITE_THREADSAFE`, `SQLITE_ENABLE_NORMALIZE`, `SQLITE_OMIT_COMPILEOPTION_DIAGS`, etc.).
- Heavy coupling to SQLite internals via VFS, pager, mutex, allocator, and statement engine contracts.

### Integration role
In this repo, this vendored header is the single public interface definition for the bundled SQLite copy under Qt’s third-party tree. Any module linking to that bundled SQLite must match this header’s ABI and compile-time feature set. It also documents behavior relied on by wrappers/adapters (open modes, authorizer, busy handler, tracing, limits, URI handling).

### Risks / sharp edges
- **Header/library mismatch** can cause subtle ABI/runtime failures (version/source-id checks are explicitly recommended).
- **Threading misuse**: `sqlite3_threadsafe()` reports compile-time mode only; runtime mode can differ via `sqlite3_config()`.
- **Lifetime rules** are strict (bind destructors, `sqlite3_exec()` errmsg ownership, `sqlite3_expanded_sql()` must be freed).
- **VFS contracts are strict** (e.g., short-read zero-fill requirement; undefined behavior if filename utility APIs get invalid pointers).
- **Security-sensitive toggles**: `trusted_schema`, extension loading, URI parameters (`nolock`, `immutable`) can weaken safety if misused.

### Study notes
- This chunk is API-surface heavy and comment-dense; treat it as a spec, not just declarations.
- Group for follow-up reading by subsystem:
  1. Connection lifecycle/open flags
  2. VFS and file-control layer
  3. Config (`sqlite3_config`, `sqlite3_db_config`)
  4. Prepare/step/bind path and statement metadata
  5. Error/reporting and tracing hooks
- Chunk ends mid-documentation (near column declared-type section), so remaining APIs are in later chunks.

### Chunk 2: `chunk-d5a3b56ba53b-00002-of-00003`

### `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.h` (chunk `d5a3b56ba53b-00002-of-00003`)
This chunk is a large middle section of SQLite’s public C API contract, focused on statement execution, value/result conversion, user-defined SQL extensions, virtual tables, blob I/O, VFS/mutex/page-cache plumbing, backup/WAL hooks, and runtime status/telemetry.

**Purpose**
- Defines callable API surface and behavioral rules (including many “undefined behavior” boundaries) for embedding SQLite.
- Encodes lifecycle contracts: `prepare -> step -> column access -> reset/finalize`, plus callback-driven extension points.
- Documents security-sensitive features (extension loading, function flags, vtab flags).

**Important symbols / configuration**
- Datatype and encoding constants: `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`, `SQLITE_UTF8/UTF16*`, `SQLITE_UTF8_ZT`.
- Function registration flags: `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`.
- Statement/value APIs: `sqlite3_step`, `sqlite3_column_*`, `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_reset`, `sqlite3_finalize`.
- Virtual table core structs/APIs: `sqlite3_module`, `sqlite3_vtab`, `sqlite3_vtab_cursor`, `sqlite3_index_info`, `sqlite3_create_module*`, `sqlite3_vtab_*`.
- Hooks/ops: commit/rollback/update hooks, WAL hooks/checkpoint APIs, autovacuum callback.
- Storage/runtime subsystems: incremental blob APIs, VFS registration, mutex APIs, custom page cache (`sqlite3_pcache_methods2`), backup API.
- Status families: `sqlite3_status*`, `sqlite3_db_status*`, `sqlite3_stmt_status` with `SQLITE_STATUS_*`, `SQLITE_DBSTATUS_*`, `SQLITE_STMTSTATUS_*`.
- Compile-time gates seen in docs/macros: `SQLITE_OMIT_DEPRECATED`, `SQLITE_OMIT_AUTORESET`, `SQLITE_ENABLE_CEROD`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_ENABLE_MEMORY_MANAGEMENT`, `SQLITE_ENABLE_UNLOCK_NOTIFY`, `SQLITE_ENABLE_ORDERED_SET_AGGREGATES`, `SQLITE_STRICT_SUBTYPE`.

**Dependencies**
- Heavy use of opaque core handles: `sqlite3*`, `sqlite3_stmt*`, `sqlite3_value*`, `sqlite3_context*`, `sqlite3_vfs*`.
- Tight coupling to SQLite compile-time options and runtime config (`sqlite3_config`, pragma behavior, VFS/mutex/pagecache implementations).
- ABI-sensitive structs with versioned fields (`sqlite3_module.iVersion`, `sqlite3_index_info` fields added across versions).

**Integration role**
- This header is the integration boundary for Qt’s bundled SQLite copy: wrappers/drivers must obey these exact ownership, threading, and callback contracts.
- Enables advanced embedding: custom SQL functions/collations/vtabs, extension loading policy, custom memory + VFS backends, backup/checkpoint orchestration, runtime diagnostics.

**Risks / footguns**
- Frequent undefined behavior edges: wrong call order, using finalized statements, cross-thread misuse, invalid pointer lifetimes after conversion.
- Pointer invalidation risks in `sqlite3_column_*`/`sqlite3_value_*` conversion paths.
- Security exposure if enabling `sqlite3_enable_load_extension()` broadly; docs recommend narrower `SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION`.
- Global mutable directory vars (`sqlite3_temp_directory`, `sqlite3_data_directory`) are explicitly thread-unsafe and legacy-prone.
- Hook callbacks are often non-reentrant; modifying same connection inside callbacks can deadlock/corrupt behavior.
- Virtual table planner contracts (`orderByConsumed`, DISTINCT modes, constraint handling flags) can silently cause wrong query results if misused.
- Version-compat hazards when using newer struct fields without runtime gating (`sqlite3_libversion_number` checks).

**Study notes**
- Treat this file as normative behavioral spec, not just declarations.
- Prioritize mastering:
  1. Statement/value/result lifetime rules.
  2. UDF registration flags + subtype semantics.
  3. Virtual table `xBestIndex` protocol (`aConstraintUsage`, IN handling, `rhs_value`, `distinct`).
  4. WAL/backup concurrency semantics.
  5. Status APIs for observability.
- This chunk ends mid `sqlite3_stmt_scanstatus` docs, so scanstatus metrics are incomplete in this excerpt.

### Chunk 3: `chunk-d5a3b56ba53b-00003-of-00003`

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
