# Research: sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h/chunk-c686fc2496b6-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h/chunk-c686fc2496b6-00002-of-00003_research.md` |
| 3 | 524288-690206 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h/chunk-c686fc2496b6-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c686fc2496b6-00001-of-00003`

## `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h` (chunk `00001/00003`, bytes `0-262144`)

### Purpose
This chunk is the front half of SQLite’s public C API header (vendored via `go-sqlite3`), defining ABI contracts, core types, constants, and function prototypes used by the binding layer and any C/CGo callers.

### Important symbols and configuration
- Version/identity macros: `SQLITE_VERSION` = `3.53.0`, `SQLITE_VERSION_NUMBER`, `SQLITE_SOURCE_ID`, SCM metadata.
- Linkage/calling-convention macros: `SQLITE_API`, `SQLITE_EXTERN`, `SQLITE_CDECL`, `SQLITE_APICALL`, `SQLITE_CALLBACK`, `SQLITE_SYSAPI`.
- Core opaque types: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_mutex`, `sqlite3_vfs`, `sqlite3_file`, `sqlite3_io_methods`.
- Global/connection config entrypoints: `sqlite3_config()`, `sqlite3_db_config()` and large option sets:
  - `SQLITE_CONFIG_*` (threading, allocators, page cache, URI, mmap, logging, etc.)
  - `SQLITE_DBCONFIG_*` (FKs, triggers, trusted schema, defensive mode, attach controls, comments, FP digits, etc.)
- Result code model:
  - Primary: `SQLITE_OK`, `SQLITE_BUSY`, `SQLITE_ERROR`, etc.
  - Extended: `SQLITE_IOERR_*`, `SQLITE_CONSTRAINT_*`, `SQLITE_CANTOPEN_*`, etc.
- Open/VFS and file-control ecosystem:
  - `SQLITE_OPEN_*` flags (including `SQLITE_OPEN_EXRESCODE`, `SQLITE_OPEN_NOFOLLOW`)
  - `SQLITE_FCNTL_*` opcodes
  - I/O capability, lock, sync, shared-memory flags.
- Statement lifecycle and execution APIs:
  - open/close: `sqlite3_open*`, `sqlite3_close*`
  - prepare: `sqlite3_prepare*` + `SQLITE_PREPARE_*`
  - bind: `sqlite3_bind_*`
  - metadata/introspection: `sqlite3_sql`, `sqlite3_expanded_sql`, column-name/origin APIs, readonly/explain checks.
- Runtime controls/hooks: busy handler/timeout, setlk timeout, interrupt/progress callbacks, tracing (`sqlite3_trace_v2`), authorizer.

### Dependencies
- Direct include: `<stdarg.h>` for varargs APIs.
- C/C++ compatibility via `extern "C"`.
- Conditional compilation gates many features (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_THREADSAFE`, `SQLITE_ENABLE_COLUMN_METADATA`, etc.), so API availability varies by build.

### Integration role
- Serves as the canonical interface boundary between vendored SQLite implementation and Go’s `go-sqlite3` CGO glue.
- Encodes compile-time feature surface and ABI expectations that the surrounding vendored package depends on.
- Also defines contracts custom VFS/extension code must follow if enabled in this dependency tree.

### Risks and gotchas
- Header/library mismatch risk: documented need for version/source-id alignment between compile-time header and runtime library.
- Threading pitfalls: compile-time `SQLITE_THREADSAFE` vs runtime mode (`sqlite3_config`) can diverge from assumptions.
- Reentrancy constraints: busy handler, authorizer, progress callbacks must not mutate the same connection in unsafe ways.
- Memory lifetime hazards:
  - bind destructor semantics (`SQLITE_STATIC`/`SQLITE_TRANSIENT`)
  - ownership of strings from `sqlite3_mprintf`/`sqlite3_expanded_sql`
  - invalid pointer use in `sqlite3_free`, URI filename helpers, VFS filename translators.
- VFS contract strictness: incorrect `xRead` short-read zero-fill, bad lock/state handling, or unsupported `xFileControl` behavior can corrupt DBs or cause subtle failures.
- Security posture depends on opting into controls (`TRUSTED_SCHEMA` off, defensive mode on, extension loading rules, URI parameters like `immutable`/`nolock`).

### Study notes
- This chunk is API-heavy and normative; comments are effectively spec text.
- For follow-up chunks, track:
  - remaining statement/column/value APIs and execution engine details,
  - extension/module APIs,
  - transaction/WAL/checkpoint and virtual table interfaces,
  - any repo-local patches diverging from upstream SQLite semantics.

### Chunk 2: `chunk-c686fc2496b6-00002-of-00003`

## `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h` (chunk 2/3)

- **Purpose:** Mid-section of the SQLite C API header defining core runtime interfaces for statement execution, value extraction/conversion, user-defined SQL functions/collations, virtual tables, BLOB I/O, VFS/mutex/page-cache hooks, backup/WAL/checkpointing, and runtime status/introspection.

- **Important symbols/configuration:**
  - **Statement/result APIs:** `sqlite3_step`, `sqlite3_data_count`, `sqlite3_column_*`, `sqlite3_finalize`, `sqlite3_reset`; datatype constants `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`.
  - **Function registration + safety flags:** `sqlite3_create_function*`, `sqlite3_create_window_function`; flags `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`; encoding constants `SQLITE_UTF8/UTF16*`.
  - **Function argument/result handling:** `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_result_subtype`, `sqlite3_aggregate_context`, `sqlite3_get/set_auxdata`, `sqlite3_get/set_clientdata`.
  - **Extension/collation:** `sqlite3_load_extension`, `sqlite3_enable_load_extension`, `sqlite3_auto_extension`, `sqlite3_create_collation*`, collation-needed callbacks.
  - **Virtual tables:** `sqlite3_module`, `sqlite3_index_info`, `sqlite3_create_module*`, `sqlite3_vtab_*`, `SQLITE_INDEX_CONSTRAINT_*`, `SQLITE_VTAB_*`, distinct/IN/RHS helpers.
  - **Storage/runtime systems:** incremental BLOB APIs (`sqlite3_blob_*`), VFS registration (`sqlite3_vfs_*`), mutex API/types (`sqlite3_mutex_*`, `sqlite3_mutex_methods`), page-cache plugin API (`sqlite3_pcache_methods2`), backup API (`sqlite3_backup_*`), WAL hooks/checkpoint APIs.
  - **Status/limits:** `sqlite3_status`, `sqlite3_db_status`, `sqlite3_stmt_status`, heap limit APIs, memory release APIs.
  - **Platform/deprecated/global knobs:** `sqlite3_temp_directory`, `sqlite3_data_directory`, Win32 directory setters, deprecated APIs guarded by `SQLITE_OMIT_DEPRECATED`.

- **Dependencies and integration role:**
  - This vendored header is the ABI contract consumed by `go-sqlite3` CGO bindings.
  - Behavior is strongly affected by SQLite compile-time options (`SQLITE_ENABLE_*`, `SQLITE_OMIT_*`, debug flags), so runtime capability depends on build configuration, not just header presence.
  - Many callbacks depend on SQLite-owned lifetimes and same-thread execution guarantees.

- **Risks and gotchas:**
  - **Undefined behavior traps:** calling column/value accessors outside valid `SQLITE_ROW` window; using statements after finalize/reset misuse; cross-thread misuse of unprotected values/callback contexts.
  - **Pointer lifetime invalidation:** `sqlite3_column_text/blob/...` and `sqlite3_value_text/blob/...` buffers can be invalidated by later conversion/size calls.
  - **Security exposure:** enabling extension loading, permissive app-defined SQL functions without `DIRECTONLY`, misuse of clientdata interfaces.
  - **Reentrancy constraints:** commit/rollback/update/autovacuum/unlock callbacks explicitly non-reentrant for DB-modifying operations.
  - **Version-sensitive structs:** `sqlite3_index_info` fields (`estimatedRows`, `idxFlags`, `colUsed`) require minimum SQLite versions.
  - **Global mutable state:** temp/data directory globals are thread-unsafe and legacy-biased.

- **Study notes:**
  - Prefer `prepare_v2/v3` semantics (better error propagation from `sqlite3_step`).
  - Follow safe extraction order: `column_text/blob` first, then `column_bytes`; avoid mixed UTF-8/UTF-16 byte-count calls.
  - For virtual tables, understand `xBestIndex` contract deeply (`argvIndex`, `omit`, ordering, DISTINCT modes, IN all-at-once flow).
  - This chunk ends mid-documentation of scanstatus opcodes, so related definitions continue in the next chunk.

### Chunk 3: `chunk-c686fc2496b6-00003-of-00003`

### `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h` (chunk `c686fc2496b6-00003-of-00003`)

**Purpose**
This tail chunk defines advanced SQLite C APIs exposed through the vendored amalgamation header used by `go-sqlite3`: query scan metrics, pre-update hooks, snapshots, serialize/deserialize, carray binding, R-Tree extension hooks, session/changeset APIs, and FTS5 extension/tokenizer interfaces.

**Important symbols / configuration**
- Scan status: `sqlite3_stmt_scanstatus[_v2]`, `sqlite3_stmt_scanstatus_reset`, `SQLITE_SCANSTAT_*`, `SQLITE_SCANSTAT_COMPLEX` (gated by `SQLITE_ENABLE_STMT_SCANSTATUS`).
- Cache/system: `sqlite3_db_cacheflush`, `sqlite3_system_errno`.
- Pre-update hook: `sqlite3_preupdate_hook`, `sqlite3_preupdate_old/new/count/depth/blobwrite` (gated by `SQLITE_ENABLE_PREUPDATE_HOOK`).
- Snapshots (WAL history): `sqlite3_snapshot_*` family (gated by `SQLITE_ENABLE_SNAPSHOT`).
- In-memory DB transfer: `sqlite3_serialize`, `sqlite3_deserialize`, `SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_*`.
- CARRAY TVF binding: `sqlite3_carray_bind[_v2]`, `SQLITE_CARRAY_*` plus legacy `CARRAY_*`.
- WASI platform tweak: sets `SQLITE_WASI=1`, disables loadable extensions, forces `SQLITE_THREADSAFE=0` unless already set.
- Embedded `sqlite3rtree.h`: geometry/query callback registration and `sqlite3_rtree_query_info`.
- Embedded `sqlite3session.h` (under `SQLITE_ENABLE_SESSION`): session capture, changeset/patchset iteration, apply/merge/rebase, streaming APIs, conflict constants and flags.
- Embedded `fts5.h`: `Fts5ExtensionApi`, tokenizer APIs (`fts5_tokenizer`, `fts5_tokenizer_v2`), registration API (`fts5_api`), tokenization flags.

**Dependencies and integration role**
- Heavy use of core SQLite opaque types: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_int64`.
- Many APIs are compile-time optional; downstream Go bindings must match SQLite build flags or symbols are absent.
- Session module depends on preupdate hook semantics; docs explicitly warn about incompatibility with user preupdate hooks on same connection.
- This header is the ABI contract for CGO calls in vendored `go-sqlite3`, enabling optional advanced features without separate system headers.

**Risks / sharp edges**
- Misuse-prone lifecycle rules: many APIs only valid inside callbacks/iterators; violating this is undefined or `SQLITE_MISUSE`.
- Snapshot APIs require strict WAL/autocommit/read-transaction state; snapshot invalidation/checkpoint timing can break assumptions.
- `serialize/deserialze` ownership flags (`FREEONCLOSE`, `NOCOPY`, `RESIZEABLE`) can cause leaks or invalid memory access if misapplied.
- Session/changegroup error paths often leave objects in undefined state after failure.
- FTS5 tokenizer contracts are strict (must implement all methods; callback ordering/flags matter); wrong synonym strategy can cause correctness/perf issues.
- Experimental notes in sessions APIs (`*_v2`, rebasing) imply potential behavior/interface instability across SQLite versions.

**Study notes**
- Treat this chunk as “advanced extension surface” rather than core SQL execution API.
- If auditing feature availability, map each API to its compile-time macro and verify build tags/options in `go-sqlite3`.
- For runtime correctness, focus on transaction-state preconditions, callback-only APIs, and ownership/destructor contracts.
- For performance work, prioritize scanstatus metrics, session streaming chunk size (`SQLITE_SESSION_CONFIG_STRMSIZE`), and FTS5 `detail/columnsize/insttoken` tradeoffs.
