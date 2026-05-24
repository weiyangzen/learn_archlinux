# Research: sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h/chunk-2ffc49e0cca1-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h/chunk-2ffc49e0cca1-00002-of-00003_research.md` |
| 3 | 524288-690206 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h/chunk-2ffc49e0cca1-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2ffc49e0cca1-00001-of-00003`

## `sqlite3-binding.h` (chunk `2ffc49e0cca1-00001-of-00003`)

### Purpose
Vendored SQLite public C API header (amalgamation-facing) used by `go-sqlite3` in Podman’s vendor tree.  
This chunk defines core ABI surface: versioning, connection lifecycle, VFS/file I/O interfaces, configuration APIs, statement prepare/bind APIs, and many constants/error codes.

### Important symbols and configuration
- Build/ABI macros:
  - `USE_LIBSQLITE3` gate (header content only active when not using system sqlite).
  - Calling/linkage macros: `SQLITE_API`, `SQLITE_EXTERN`, `SQLITE_CDECL`, `SQLITE_APICALL`, `SQLITE_CALLBACK`, `SQLITE_SYSAPI`.
  - Marker macros: `SQLITE_DEPRECATED`, `SQLITE_EXPERIMENTAL`.
- Version identity:
  - `SQLITE_VERSION "3.53.0"`, `SQLITE_VERSION_NUMBER 3053000`.
  - `SQLITE_SOURCE_ID` and SCM metadata (`BRANCH`, `TAGS`, `DATETIME`).
- Core opaque types:
  - `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vfs`, `sqlite3_file`, `sqlite3_io_methods`, `sqlite3_mutex`.
- Result/extended result codes:
  - Base: `SQLITE_OK`, `SQLITE_BUSY`, `SQLITE_LOCKED`, `SQLITE_CONSTRAINT`, etc.
  - Extended families: `SQLITE_IOERR_*`, `SQLITE_CANTOPEN_*`, `SQLITE_CONSTRAINT_*`, etc.
- Open/VFS flags:
  - Open: `SQLITE_OPEN_READONLY/READWRITE/CREATE/URI/MEMORY/NOMUTEX/FULLMUTEX/NOFOLLOW/EXRESCODE`.
  - VFS behavior: I/O capability flags (`SQLITE_IOCAP_*`), locks (`SQLITE_LOCK_*`), sync flags (`SQLITE_SYNC_*`), SHM lock flags (`SQLITE_SHM_*`).
- File-control opcodes:
  - Large matrix of `SQLITE_FCNTL_*` values (`MMAP_SIZE`, `PERSIST_WAL`, `DATA_VERSION`, `BEGIN_ATOMIC_WRITE`, etc.).
- Global and per-DB configuration:
  - `sqlite3_config()` options (`SQLITE_CONFIG_*`).
  - `sqlite3_db_config()` options (`SQLITE_DBCONFIG_*`), including security-relevant toggles (`DEFENSIVE`, `TRUSTED_SCHEMA`, `ENABLE_LOAD_EXTENSION`, attach controls).
- Statement lifecycle/binding:
  - Prepare APIs (`sqlite3_prepare_v2/v3`, UTF-16 variants), prepare flags (`SQLITE_PREPARE_*`).
  - Bind APIs (`sqlite3_bind_*`), parameter inspection APIs.
- Runtime control hooks:
  - Interrupt/progress/busy handlers, authorizer APIs, tracing (`sqlite3_trace_v2` + `SQLITE_TRACE_*`).

### Dependencies
- Direct include: `<stdarg.h>`.
- Expects platform/compiler environment for integer typedef paths (`_MSC_VER`, `SQLITE_INT64_TYPE`).
- Tight coupling to SQLite core implementation and optional compile-time features (`SQLITE_ENABLE_*`, `SQLITE_OMIT_*`, `SQLITE_THREADSAFE`, etc.).

### Integration role in repo
- Acts as the authoritative C API contract for vendored SQLite in `github.com/mattn/go-sqlite3`.
- Provides constants/types/functions that cgo bindings rely on for ABI-compatible calls.
- The `USE_LIBSQLITE3` guard indicates dual mode: bundled SQLite vs external system SQLite.

### Risks
- Header/library mismatch risk:
  - If compiled against this header but linked with a different SQLite runtime, behavior may diverge despite same symbols.
- Threading/mutex misconfiguration:
  - `SQLITE_THREADSAFE`, `NOMUTEX/FULLMUTEX`, and global `sqlite3_config()` choices can create subtle race bugs.
- Security-footgun APIs:
  - `ENABLE_LOAD_EXTENSION`, `WRITABLE_SCHEMA`, URI params like `nolock`/`immutable`, attach-write/create toggles.
- VFS contract strictness:
  - Incorrect `xRead` short-read zero-fill, lock semantics, or file-control handling can corrupt databases.
- Legacy/deprecated APIs still present:
  - `sqlite3_trace`, `sqlite3_profile`, `sqlite3_get_table` remain callable and easy to misuse in new code.

### Study notes
- This chunk ends mid-section (comment truncation near declared datatype docs); remaining chunks are needed for full API coverage.
- For repository-focused research, next step is mapping which of these APIs/flags are actually used by `go-sqlite3` glue code and Podman call paths.
- Pay special attention to compile flags in build scripts/cgo directives, as they materially change behavior documented here.

### Chunk 2: `chunk-2ffc49e0cca1-00002-of-00003`

### `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h` (chunk `2ffc49e0cca1-00002-of-00003`)

**Purpose**
- This chunk is the central SQLite C API surface for statement execution, value extraction/conversion, user-defined SQL functions/collations, virtual tables, BLOB I/O, VFS/mutex/page-cache hooks, backup/WAL controls, and runtime status telemetry.
- It is mostly declarations plus authoritative behavioral contracts in comments (lifetime rules, threading rules, return-code semantics, and security warnings).

**Important symbols / configuration**
- Statement lifecycle and row access: `sqlite3_step`, `sqlite3_data_count`, `sqlite3_column_*`, `sqlite3_finalize`, `sqlite3_reset`.
- Type/encoding constants: `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`, `SQLITE_UTF8/UTF16*`, `SQLITE_UTF8_ZT`.
- UDF creation and safety flags: `sqlite3_create_function*`, `sqlite3_create_window_function`, flags `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`.
- Value/result APIs: `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_result_subtype`, `SQLITE_STATIC`, `SQLITE_TRANSIENT`.
- Collation APIs: `sqlite3_create_collation*`, `sqlite3_collation_needed*`.
- Connection/file globals and platform knobs: `sqlite3_temp_directory`, `sqlite3_data_directory`, `sqlite3_win32_set_directory*`.
- Hooks and transactional introspection: `sqlite3_commit_hook`, `sqlite3_rollback_hook`, `sqlite3_update_hook`, `sqlite3_wal_hook`, `sqlite3_wal_checkpoint_v2`, `sqlite3_txn_state`.
- Virtual table core: `sqlite3_module`, `sqlite3_index_info`, constraint opcodes (`SQLITE_INDEX_CONSTRAINT_*`), module registration, `sqlite3_vtab_*` helper APIs (distinct/in/rhs/collation/on_conflict/nochange).
- Low-level extension points: VFS (`sqlite3_vfs_*`), mutex (`sqlite3_mutex_*`, `sqlite3_mutex_methods`), page cache (`sqlite3_pcache_methods2`), backup API (`sqlite3_backup_*`), unlock notify.
- Build/feature guards and deprecations appear throughout (`SQLITE_OMIT_DEPRECATED`, `SQLITE_ENABLE_CEROD`, `SQLITE_ENABLE_UNLOCK_NOTIFY`, shared-cache caveats, deprecated APIs).

**Dependencies**
- Heavy internal type coupling: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vtab`, `sqlite3_vfs`, `sqlite3_blob`, `sqlite3_backup`, `sqlite3_mutex`, `sqlite3_pcache`.
- Uses SQLite compile-time options and version-gated fields/behavior (`estimatedRows`, `idxFlags`, strict subtype behavior, shared-cache semantics).
- Assumes caller obeys strict thread and lifetime contracts around connection-owned buffers/pointers.

**Integration role (in this repo context)**
- From path, this is a vendored amalgamation header for `go-sqlite3` under Podman’s vendor tree.
- It defines ABI/contracts that the C portion of the binding and cgo boundary depend on; mistakes here propagate into Go-level DB behavior (error handling, type conversion, threading safety, extension/vtab capability).

**Key risks / pitfalls**
- Undefined behavior zones are frequent: wrong call order (`step/reset/finalize`), out-of-range columns, cross-thread access, use-after-finalize, invalid pointer lifetime after type conversion.
- Security-sensitive toggles: extension loading (`sqlite3_enable_load_extension`), schema-triggered function execution (lack of `DIRECTONLY`/careless `INNOCUOUS`), client-data APIs.
- Callback reentrancy restrictions: commit/rollback/update hooks, autovacuum callback, unlock-notify callback.
- Global mutable state hazards: `sqlite3_temp_directory`/`sqlite3_data_directory` are not thread-safe to mutate during active DB use.
- Virtual table contracts are subtle; incorrect `xBestIndex` outputs (`orderByConsumed`, constraint handling, uniqueness flags) can produce wrong results or rollback anomalies.
- Incremental BLOB handles can become expired on row changes and then return `SQLITE_ABORT`; write semantics are non-obvious around transaction boundaries.
- Shared-cache mode is explicitly discouraged and platform-sensitive.

**Study notes**
- Treat this header as behavioral spec, not just declarations; comments define correctness requirements.
- For wrapper work, prioritize: pointer lifetime rules, conversion invalidation rules, and per-API thread affinity.
- For extension/UDF work, audit all function flags and conflict with trusted-schema settings.
- For virtual tables, study `sqlite3_module` + `sqlite3_index_info` + `sqlite3_vtab_*` helpers together as one planning/execution contract.
- Chunk ends mid-document (scanstatus section continues in next chunk).

### Chunk 3: `chunk-2ffc49e0cca1-00003-of-00003`

## Chunk Notes: `sqlite3-binding.h` (bytes 524288–690206)

### Purpose
This tail section of the vendored SQLite amalgamation header defines advanced/optional C APIs for:
- statement scan-status and cache flushing,
- pre-update hooks and snapshots,
- serialization/deserialization and `carray` binding,
- R-Tree extension callbacks,
- Session/Changeset/Changegroup/Rebaser APIs (including streaming variants),
- FTS5 extension APIs (auxiliary functions and custom tokenizers).

It also closes global compile guards (`SQLITE3_H`, `USE_LIBSQLITE3`) and includes platform tweaks (notably `__wasi__`).

### Important symbols and configuration
- Scan status:
  - `SQLITE_SCANSTAT_*`, `sqlite3_stmt_scanstatus[_v2]()`, `SQLITE_SCANSTAT_COMPLEX`.
  - Requires `SQLITE_ENABLE_STMT_SCANSTATUS`.
- Hooks/snapshots:
  - `sqlite3_preupdate_hook()` family requires `SQLITE_ENABLE_PREUPDATE_HOOK`.
  - `sqlite3_snapshot_*()` requires `SQLITE_ENABLE_SNAPSHOT`; WAL-specific semantics.
- Serialization:
  - `sqlite3_serialize()`, `sqlite3_deserialize()`,
  - flags: `SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_*`,
  - omitted if `SQLITE_OMIT_DESERIALIZE`.
- `carray` binding:
  - `sqlite3_carray_bind[_v2]()` and `SQLITE_CARRAY_*` type flags.
- R-Tree:
  - `sqlite3_rtree_geometry_callback()`, `sqlite3_rtree_query_callback()`,
  - structs `sqlite3_rtree_geometry`, `sqlite3_rtree_query_info`,
  - `SQLITE_RTREE_INT_ONLY` changes coordinate type.
- Session module (guarded by `SQLITE_ENABLE_SESSION`):
  - `sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`,
  - conflict constants (`SQLITE_CHANGESET_*`) and apply/start flags.
- FTS5 extension surface:
  - `Fts5ExtensionApi`, `fts5_api`,
  - tokenizer contracts (`fts5_tokenizer_v2`, legacy `fts5_tokenizer`),
  - tokenization flags (`FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`).
- WASI block:
  - forces `SQLITE_WASI=1`, disables load-extension, defaults `SQLITE_THREADSAFE=0` if unset.

### Dependencies
- Tight coupling to SQLite core types (`sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_int64`).
- Many APIs rely on runtime DB state (transaction mode, WAL mode, active statements, savepoints, FK behavior).
- Heavy callback-based integration with application code (filters, conflict handlers, tokenizer callbacks, destructor ownership).

### Integration role in this repo
As vendored `go-sqlite3` header surface, this chunk defines ABI/function declarations available to cgo bindings when corresponding SQLite compile options are enabled. It is the contract layer for optional advanced DB sync/search/introspection features that higher-level Go code may expose conditionally.

### Risks / footguns
- Frequent “undefined behavior” on API misuse (wrong callback context, out-of-range indices, wrong iterator lifecycle).
- Ownership/lifetime hazards (`sqlite3_free()` requirements, destructor callbacks, transient/static buffer semantics).
- Feature mismatch risk: symbol present in header but unavailable in linked SQLite build if compile flags differ.
- Snapshot/session APIs are sensitive to transaction/WAL/checkpoint timing and can fail with subtle state-dependent errors.
- Several session APIs are explicitly marked experimental and may change behavior/signature expectations.

### Study notes
- Treat this chunk as three embedded modules: core advanced APIs, `sqlite3session.h`, `fts5.h`.
- For implementation review, prioritize:
  1. compile-time feature gating in build scripts,
  2. callback error-path handling,
  3. memory ownership discipline (`free`/destructors),
  4. WAL/transaction preconditions for snapshot/session flows.
