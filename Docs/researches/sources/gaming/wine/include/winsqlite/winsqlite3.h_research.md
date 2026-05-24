# Research: sources/gaming/wine/include/winsqlite/winsqlite3.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/include/winsqlite/winsqlite3.h`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/include/winsqlite/winsqlite3.h/chunk-4d6ca357a436-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/include/winsqlite/winsqlite3.h/chunk-4d6ca357a436-00002-of-00003_research.md` |
| 3 | 524288-681310 | `Docs/researches/chunks/sources/gaming/wine/include/winsqlite/winsqlite3.h/chunk-4d6ca357a436-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4d6ca357a436-00001-of-00003`

## `sources/gaming/wine/include/winsqlite/winsqlite3.h` (CHUNK `chunk-4d6ca357a436-00001-of-00003`)

### Purpose
Public C API header for SQLite (Windows-flavored build surface used by Wine’s `winsqlite` area).  
This chunk defines core ABI contracts: calling conventions, version macros, error/result codes, open/config flags, VFS interfaces, and a large set of connection/statement APIs.

### Important symbols and configuration in this chunk
- **ABI/linkage macros**
  - `SQLITE_API`, `SQLITE_EXTERN`, `SQLITE_CDECL`, `SQLITE_APICALL`, `SQLITE_CALLBACK`, `SQLITE_SYSAPI`
  - Critical for binary compatibility on Windows calling conventions (`__cdecl`, `__stdcall`, `WINAPI`).
- **Version identity**
  - `SQLITE_VERSION "3.51.1"`, `SQLITE_VERSION_NUMBER 3051001`, `SQLITE_SOURCE_ID`, SCM metadata.
- **Core opaque types**
  - `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_mutex`, `sqlite3_file`, `sqlite3_vfs`.
- **Major constants/enums**
  - Primary + extended result codes (`SQLITE_OK`, `SQLITE_BUSY`, `SQLITE_IOERR_*`, etc.).
  - Open flags (`SQLITE_OPEN_*`), lock levels (`SQLITE_LOCK_*`), sync flags (`SQLITE_SYNC_*`), shared-mem lock flags.
  - File-control opcodes (`SQLITE_FCNTL_*`), config verbs (`SQLITE_CONFIG_*`), DB config verbs (`SQLITE_DBCONFIG_*`), prepare flags (`SQLITE_PREPARE_*`), runtime limits (`SQLITE_LIMIT_*`).
- **Key structs**
  - `sqlite3_io_methods`: VFS file-operation virtual table.
  - `sqlite3_vfs`: full OS abstraction surface.
  - `sqlite3_mem_methods`: pluggable allocator contract.
- **Major API families present**
  - Library init/shutdown/config (`sqlite3_initialize`, `sqlite3_config`, `sqlite3_db_config`).
  - Open/close (`sqlite3_open*`, `sqlite3_close*`).
  - Exec/prepare/bind (`sqlite3_exec`, `sqlite3_prepare*_v*`, `sqlite3_bind_*`).
  - Error/diagnostic/tracing/authorizer/progress handlers.
  - Memory APIs (`sqlite3_malloc/free/realloc/msize`), metadata/query helpers.

### Dependencies
- Direct include: `<stdarg.h>` for varargs APIs.
- Assumes Windows-compatible calling-convention macros and types (`__cdecl`, `__stdcall`, `WINAPI`).
- Relies on compile-time feature toggles (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_THREADSAFE`, etc.) that alter API behavior/availability.

### Integration role
- Serves as the **contract boundary** between SQLite implementation and consumers in this repo.
- For Wine, likely provides Windows-expected SQLite symbols/ABI so Windows-targeted code can compile/link consistently.
- VFS/memory/config hooks here are the extension points for platform adaptation and runtime behavior tuning.

### Risks and sharp edges
- **ABI break risk** if calling-convention macros differ from implementation build.
- **Header/library mismatch** risk (version/source-id mismatch) can cause subtle runtime issues.
- Many APIs have strict lifetime/reentrancy rules (busy handler, authorizer, progress callback, bind destructors).
- Numerous “undefined behavior if misused” cases (invalid pointers, wrong flag combos, improper filename objects).
- Threading mode/config interactions can invalidate assumptions (`sqlite3_threadsafe` compile-time vs runtime config).
- Security-sensitive toggles (`writable_schema`, extension loading, trusted schema, URI parameters like `nolock`/`immutable`).

### Study notes
- This chunk is heavily documentation-driven; comments are effectively normative API spec.
- Focus review on:
  1. Calling convention macros and exported symbol expectations.
  2. VFS (`sqlite3_io_methods`/`sqlite3_vfs`) contracts.
  3. Config/DBCONFIG verbs used by this repo.
  4. Error + extended error handling paths.
- Chunk ends mid-comment near column declared-type docs, so remaining APIs are in later chunks.

### Chunk 2: `chunk-4d6ca357a436-00002-of-00003`

## CHUNK Notes — `sources/gaming/wine/include/winsqlite/winsqlite3.h` (chunk `00002/00003`)

### Purpose
This chunk documents and declares a large mid-section of the SQLite C API surface exposed via `winsqlite3.h` (Windows/Wine-facing header). It is primarily contract/spec text plus macros and function prototypes for runtime behavior, threading, virtual tables, extension loading, WAL, backup, BLOB I/O, memory/status, and function/collation registration.

### Important symbols and configuration
- Statement execution and result access lifecycle:
  - `sqlite3_step`, `sqlite3_data_count`, `sqlite3_column_*`, `sqlite3_finalize`, `sqlite3_reset`
  - Datatype macros: `SQLITE_INTEGER`, `SQLITE_FLOAT`, `SQLITE_TEXT`, `SQLITE_BLOB`, `SQLITE_NULL`
- Application-defined SQL functions:
  - `sqlite3_create_function*`, `sqlite3_create_window_function`
  - Function property flags: `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`
- Value/context APIs for UDFs:
  - `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_aggregate_context`, `sqlite3_get/set_auxdata`, `sqlite3_get/set_clientdata`
- Collations:
  - `sqlite3_create_collation*`, `sqlite3_collation_needed*`
- Global/Win32 path controls:
  - `sqlite3_temp_directory`, `sqlite3_data_directory`
  - `sqlite3_win32_set_directory*`, `SQLITE_WIN32_*_DIRECTORY_TYPE`
- Hooks/callbacks:
  - commit/rollback/update/WAL hooks, autovacuum pages callback, unlock notify
- Virtual tables:
  - Core structs: `sqlite3_module`, `sqlite3_vtab`, `sqlite3_vtab_cursor`, `sqlite3_index_info`
  - Registration and planner interfaces: `sqlite3_create_module*`, `sqlite3_vtab_*`, constraint/operator macros
- Low-level/platform/runtime:
  - VFS registration (`sqlite3_vfs_*`), mutex APIs/types (`sqlite3_mutex_*`, `sqlite3_mutex_methods`)
  - File control/testing (`sqlite3_file_control`, `sqlite3_test_control`)
  - Status telemetry (`sqlite3_status*`, `sqlite3_db_status*`, `sqlite3_stmt_status`)
- Storage/transfer APIs:
  - Incremental BLOB I/O (`sqlite3_blob_*`)
  - Online backup (`sqlite3_backup_*`)
  - WAL checkpoint/autocheckpoint (`sqlite3_wal_checkpoint*`, `SQLITE_CHECKPOINT_*`)

### Dependencies and coupling
- Heavy dependency on core SQLite opaque types and callback ABI (`sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vfs`, etc.).
- API semantics are gated by compile-time options and version features (e.g., shared-cache settings, subtype strictness, ordered-set aggregates, unlock notify, pcache hooks).
- Thread-safety and ownership rules are deeply coupled to calling context (`xBestIndex`, `xFilter`, UDF callbacks, statement state transitions).

### Integration role
- Acts as the integration boundary between Wine/Windows consumers and SQLite runtime behavior.
- Defines both user-facing API contracts and extension/plugin interfaces (virtual tables, custom functions, collations, VFS/mutex/page-cache substitutions).
- Serves as authoritative behavior documentation for error handling, memory ownership, callback constraints, and lifecycle sequencing.

### Risks and failure modes
- Misordered statement lifecycle calls (`step/reset/finalize`) can yield undefined behavior or misuse errors.
- Pointer lifetime hazards (`sqlite3_column_*`, `sqlite3_value_*`, `sqlite3_str_value`) due to conversion, reset/finalize, or subsequent calls.
- Threading hazards:
  - Many APIs are valid only in specific callback/thread contexts.
  - Hook callbacks are often explicitly non-reentrant.
- Security-sensitive surfaces:
  - Extension loading (`sqlite3_load_extension`/`sqlite3_enable_load_extension`)
  - Function exposure without `DIRECTONLY`/`INNOCUOUS` discipline
  - Client data APIs explicitly warn about abuse potential.
- Version/feature mismatch risks for structs/fields added in later SQLite versions (`estimatedRows`, `idxFlags`, etc.).
- Global mutable path variables (`sqlite3_temp_directory`, `sqlite3_data_directory`) are race-prone and legacy.

### Study notes
- Treat this header as a behavioral spec, not just declarations.
- Track APIs by subsystem for comprehension: statement/value APIs, UDF/collation, vtab planner contract, WAL/backup, mutex/VFS/pcache, status/diagnostics.
- For virtual tables and UDFs, pay special attention to:
  - what is input vs output in structs,
  - ownership/destructor rules,
  - “only callable from X method” constraints,
  - flags that alter planner/security behavior.

### Chunk 3: `chunk-4d6ca357a436-00003-of-00003`

## CHUNK Notes: `sources/gaming/wine/include/winsqlite/winsqlite3.h` (bytes `524288-681310`)

### Purpose
This chunk is the tail of a bundled SQLite public header inside Wine’s `winsqlite` shim. It exposes advanced/optional APIs for query instrumentation, hooks, snapshots, serialization, session/changeset replication, R-Tree extension hooks, and FTS5 extension/tokenizer interfaces.

### Important symbols and configuration gates
- Scan status:
  - `SQLITE_SCANSTAT_*` (`NLOOP`, `NVISIT`, `EST`, `NAME`, `EXPLAIN`, `SELECTID`, `PARENTID`, `NCYCLE`)
  - `sqlite3_stmt_scanstatus()`, `_v2()`, `_reset()`
  - Flag: `SQLITE_SCANSTAT_COMPLEX`
  - Compile gate: `SQLITE_ENABLE_STMT_SCANSTATUS`
- Cache/system/hook utilities:
  - `sqlite3_db_cacheflush()`
  - `sqlite3_system_errno()`
  - Pre-update APIs (`sqlite3_preupdate_hook`, `_old`, `_new`, `_count`, `_depth`, `_blobwrite`)
  - Compile gate: `SQLITE_ENABLE_PREUPDATE_HOOK`
- Snapshot APIs:
  - `sqlite3_snapshot` + `sqlite3_snapshot_get/open/free/cmp/recover`
  - Compile gate: `SQLITE_ENABLE_SNAPSHOT`
  - WAL-mode assumptions are explicit
- Serialize/deserialize:
  - `sqlite3_serialize()`, `sqlite3_deserialize()`
  - Flags: `SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_FREEONCLOSE|RESIZEABLE|READONLY`
  - Omission gate: `SQLITE_OMIT_DESERIALIZE`
- C array binding:
  - `sqlite3_carray_bind()`
  - Type flags: `SQLITE_CARRAY_INT32/INT64/DOUBLE/TEXT/BLOB` (+ legacy `CARRAY_*`)
- Platform tweak:
  - `__wasi__` block forces `SQLITE_WASI=1`, disables load extension, sets `SQLITE_THREADSAFE=0` if unset.
- RTree extension interface (`sqlite3rtree.h` inline):
  - Geometry/query callbacks and `sqlite3_rtree_query_info`
  - `SQLITE_RTREE_INT_ONLY` alters `sqlite3_rtree_dbl` type.
- Session/changeset framework (`sqlite3session.h`, gated by `SQLITE_ENABLE_SESSION`):
  - Core objects: `sqlite3_session`, `sqlite3_changeset_iter`, `sqlite3_changegroup`, `sqlite3_rebaser`
  - Session config/object config constants
  - Changeset/patchset create, iterate, merge, apply (`apply`, `apply_v2`, `apply_v3`)
  - Conflict/result constants: `SQLITE_CHANGESET_*`
  - Streaming `*_strm` variants and global session config (`SQLITE_SESSION_CONFIG_STRMSIZE`)
  - Several APIs marked experimental in comments.
- FTS5 extension surface (`fts5.h` inline):
  - `Fts5ExtensionApi` (versioned, `iVersion` currently 4 in struct comment)
  - Custom aux functions, tokenizers (`fts5_tokenizer_v2` and legacy `fts5_tokenizer`)
  - Tokenization/query flags: `FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`
  - Registration API `fts5_api` (tokenizers/functions, including v2 tokenizer methods)

### Dependencies and coupling
- Strong dependency on SQLite compile-time feature matrix; many declarations exist only under `#if defined(...)`.
- Session module depends on pre-update hook semantics (documented incompatibility/undefined behavior if both app hook and session try to own preupdate).
- Snapshot APIs depend on WAL mode state and connection transaction state.
- FTS5 interfaces depend on virtual table extension machinery and callback contracts.
- Wine consumers likely include this header to emulate Windows `winsqlite3` API compatibility over SQLite core.

### Integration role in repository
- Acts as an API contract layer, not implementation logic.
- Enables consumers to compile against a wide SQLite surface (including optional subsystems) from a single vendor header.
- Inline inclusion of `sqlite3rtree.h`, `sqlite3session.h`, and `fts5.h` indicates this file is a monolithic amalgamated SDK header.

### Risks and sharp edges
- Many “undefined behavior if misused” contracts (wrong callback context, wrong iterator state, illegal flag combinations, invalid indices).
- Feature-gated APIs may compile out depending on build flags; callers need robust `#ifdef`/runtime feature handling.
- Snapshot/deserialize/WAL interactions are subtle; misuse can cause runtime errors like `SQLITE_ERROR_SNAPSHOT`/`SQLITE_CANTOPEN`.
- Session apply/merge/rebase APIs are complex; conflict handler return values must be exact or risk rollback/`SQLITE_MISUSE`.
- Streaming APIs reduce memory pressure but increase callback correctness burden and error-propagation complexity.
- WASI block modifies threading and extension assumptions; portability behavior differs from default builds.

### Study notes
- Treat this chunk as API semantics documentation; implementation behavior must be verified in SQLite source/tests for edge cases.
- For learning path:
  1. Read session lifecycle first (`create -> attach -> changeset/patchset -> apply/conflict`).
  2. Then study changegroup/rebaser for distributed sync workflows.
  3. Separately map FTS5 extension callbacks and tokenizer contracts.
- When building wrappers, encode compile-time gates and callback-state preconditions explicitly to avoid UB.
