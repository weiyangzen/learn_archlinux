# Research: sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c`
Chunk count: 37

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00001-of-00037_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00002-of-00037_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00003-of-00037_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00004-of-00037_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00005-of-00037_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00006-of-00037_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00007-of-00037_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00008-of-00037_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00009-of-00037_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00010-of-00037_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00011-of-00037_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00012-of-00037_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00013-of-00037_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00014-of-00037_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00015-of-00037_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00016-of-00037_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00017-of-00037_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00018-of-00037_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00019-of-00037_research.md` |
| 20 | 4980736-5242880 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00020-of-00037_research.md` |
| 21 | 5242880-5505024 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00021-of-00037_research.md` |
| 22 | 5505024-5767168 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00022-of-00037_research.md` |
| 23 | 5767168-6029312 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00023-of-00037_research.md` |
| 24 | 6029312-6291456 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00024-of-00037_research.md` |
| 25 | 6291456-6553600 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00025-of-00037_research.md` |
| 26 | 6553600-6815744 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00026-of-00037_research.md` |
| 27 | 6815744-7077888 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00027-of-00037_research.md` |
| 28 | 7077888-7340032 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00028-of-00037_research.md` |
| 29 | 7340032-7602176 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00029-of-00037_research.md` |
| 30 | 7602176-7864320 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00030-of-00037_research.md` |
| 31 | 7864320-8126464 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00031-of-00037_research.md` |
| 32 | 8126464-8388608 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00032-of-00037_research.md` |
| 33 | 8388608-8650752 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00033-of-00037_research.md` |
| 34 | 8650752-8912896 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00034-of-00037_research.md` |
| 35 | 8912896-9175040 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00035-of-00037_research.md` |
| 36 | 9175040-9437184 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00036-of-00037_research.md` |
| 37 | 9437184-9488898 | `Docs/researches/chunks/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-3dd963b4dcf8-00037-of-00037_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3dd963b4dcf8-00001-of-00037`

## Chunk Notes: `sqlite3-binding.c` (bytes 0-262144)

### Purpose
This chunk is the front matter and early API surface of the SQLite amalgamation (`3.53.0`) embedded in `go-sqlite3`. It sets platform/compiler feature macros, pulls in internal headers (`sqliteInt.h`, `msvc.h`, `vxworks.h`), then inlines the public `sqlite3.h` declarations and documentation.

### Important symbols / configuration
- Build gating:
  - `#ifndef USE_LIBSQLITE3` means this file provides bundled SQLite when not linking a system library.
  - `SQLITE_CORE`, `SQLITE_AMALGAMATION`, `SQLITE_PRIVATE`.
- Version identity:
  - `SQLITE_VERSION "3.53.0"`, `SQLITE_VERSION_NUMBER 3053000`, `SQLITE_SOURCE_ID ...`.
- Platform/compiler setup:
  - LFS macros (`_FILE_OFFSET_BITS 64`, `_LARGEFILE_SOURCE`) unless `SQLITE_DISABLE_LFS`.
  - `GCC_VERSION`, `MSVC_VERSION`, C99 math gating, `_GNU_SOURCE`, `_BSD_SOURCE`.
  - MinGW handling (`_USE_32BIT_TIME_T`), optional `SQLITE_CUSTOM_INCLUDE`.
- Core ABI and API macros:
  - `SQLITE_API`, `SQLITE_EXTERN`, calling convention macros.
- Major constant groups introduced:
  - Result/extended error codes (`SQLITE_OK`, `SQLITE_IOERR_*`, etc.).
  - Open flags (`SQLITE_OPEN_*`), I/O capability flags (`SQLITE_IOCAP_*`).
  - File control opcodes (`SQLITE_FCNTL_*`).
  - Global config (`SQLITE_CONFIG_*`) and per-DB config (`SQLITE_DBCONFIG_*`).
  - Limits (`SQLITE_LIMIT_*`) and prepare flags (`SQLITE_PREPARE_*`).

### Key interfaces/types in this chunk
- Connection lifecycle: `sqlite3_open*`, `sqlite3_close*`, `sqlite3_initialize/shutdown`, `sqlite3_config`, `sqlite3_db_config`.
- Execution and statements: `sqlite3_exec`, `sqlite3_prepare*`, `sqlite3_step`-related docs, `sqlite3_stmt*` metadata helpers.
- Error/reporting: `sqlite3_errcode`, `sqlite3_errmsg`, `sqlite3_extended_result_codes`.
- Concurrency/locking controls: busy handlers/timeouts, setlk timeout, interrupt API.
- VFS boundary:
  - `sqlite3_file`, `sqlite3_io_methods`, `sqlite3_vfs`.
  - URI filename helpers and filename translation helpers.
- Memory subsystem:
  - `sqlite3_malloc/realloc/free`, `sqlite3_mem_methods`, memory stats APIs.
- Security/inspection hooks:
  - Authorizer (`sqlite3_set_authorizer`), tracing/profiling (`sqlite3_trace_v2`), progress handler.

### Dependencies
- Standard/system headers: `stdarg.h`, optional `vxWorks.h`, `pthread.h`, MinGW headers.
- Heavy reliance on compile-time feature flags to shape behavior and ABI details.
- VFS and OS interactions are abstracted through function-pointer tables, not direct syscalls in this section.

### Integration role in repo
- This is vendored upstream SQLite C code inside `vendor/github.com/mattn/go-sqlite3`.
- In this project tree, it likely provides the embedded SQL engine for Go/cgo consumers when external `libsqlite3` is not selected.
- It forms a low-level dependency layer; most project code should consume it indirectly via Go APIs, not by editing this file.

### Risks / cautions
- High upgrade/patch risk: manual edits are likely to be lost on vendor refresh.
- Behavior depends strongly on compile flags; mismatches can change thread-safety, URI handling, locking, memory, and extension loading behavior.
- Security-sensitive toggles exist (`TRUSTED_SCHEMA`, extension loading, comments/attach controls, `writable_schema` paths).
- VFS/file-control misuse can cause subtle data corruption or locking issues.

### Study notes
- Treat this chunk mainly as ABI/config contract reference.
- For behavior debugging, map symptoms to:
  1. compile-time macros,
  2. VFS/open flags and file controls,
  3. db/global config verbs.
- Next chunks should contain implementations behind these declarations; correlate API docs here with actual code paths later.

### Chunk 2: `chunk-3dd963b4dcf8-00002-of-00037`

## `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `262144-524288`)

### Purpose
This chunk is a large SQLite C API declaration/documentation block (amalgamation style) covering statement execution, value conversion, user-defined SQL functions, virtual tables, BLOB I/O, WAL/checkpointing, hooks, mutex/VFS, memory/status APIs, and backup APIs. It is primarily interface contract text plus macros/prototypes, not core algorithm implementation.

### Important symbols and configuration
- Statement/binding lifecycle: `sqlite3_bind_*`, `sqlite3_step`, `sqlite3_reset`, `sqlite3_finalize`, `sqlite3_clear_bindings`, `sqlite3_column_*`, `sqlite3_data_count`.
- Type/encoding constants: `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`, `SQLITE_UTF8/UTF16*`, `SQLITE_UTF8_ZT`.
- Function registration and safety flags: `sqlite3_create_function*`, `sqlite3_create_window_function`, flags `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`.
- Pointer/result/value interfaces: `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_result_pointer`, `sqlite3_bind_pointer`, subtype APIs.
- Virtual table contract: `sqlite3_module`, `sqlite3_index_info`, constraint op constants (`SQLITE_INDEX_CONSTRAINT_*`), scan flags (`SQLITE_INDEX_SCAN_*`), `sqlite3_vtab_*` helpers/config.
- Blob incremental I/O: `sqlite3_blob_open/read/write/reopen/close/bytes`.
- Runtime plumbing: VFS registration, mutex APIs/types, file control, status/db_status/stmt_status, page-cache extension interfaces.
- WAL/transaction callbacks: `sqlite3_wal_hook`, `sqlite3_wal_autocheckpoint`, `sqlite3_wal_checkpoint_v2`, commit/rollback/update hooks.
- Compile-time feature gates called out in docs: `SQLITE_ENABLE_COLUMN_METADATA`, `SQLITE_ENABLE_UNLOCK_NOTIFY`, `SQLITE_OMIT_DEPRECATED`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_ENABLE_MEMORY_MANAGEMENT`, `SQLITE_ENABLE_ORDERED_SET_AGGREGATES`, `SQLITE_STRICT_SUBTYPE`, plus Windows-only APIs/macros.

### Dependencies
- Depends on SQLite core types and allocator/threading subsystems (`sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vfs`, mutex/pagecache structs).
- Uses host platform behavior for VFS, sleep, file locking, mutex semantics, shared-cache, and WAL checkpointing.
- Heavily coupled to compile-time options that enable/disable parts of this surface.

### Integration role
In the vendored `go-sqlite3` context, this defines the C ABI/behavior contracts that the Go driver calls through cgo. This chunk is the canonical reference for correct call ordering, ownership/destructor rules, thread constraints, and feature availability expectations.

### Risks and sharp edges
- Extensive undefined-behavior zones: using finalized statements, wrong thread, wrong call order, invalid encoding flags, stale column/value pointers after conversions.
- Lifetime hazards: `SQLITE_STATIC` vs `SQLITE_TRANSIENT`, auxdata/clientdata destructors may fire immediately in some paths.
- Security-sensitive APIs: extension loading (`sqlite3_load_extension`, `sqlite3_enable_load_extension`) and user functions without `DIRECTONLY`/`INNOCUOUS`.
- Reentrancy restrictions in hooks/callbacks (commit/update/autovacuum/unlock-notify/etc.) can cause deadlocks or corruption if violated.
- Feature/version sensitivity in virtual table fields (`estimatedRows`, `idxFlags`) and newer APIs (e.g., clientdata availability notes).

### Study notes
- Treat this chunk as an API contract map: focus on lifecycle triads (`prepare/bind/step/reset/finalize`, `blob_open/read-write/close`, `backup_init/step/finish`).
- Memorize pointer/encoding invariants and “valid until” boundaries for column/value text/blob access.
- For extension/UDF work, prioritize flag correctness (`DETERMINISTIC`, `DIRECTONLY`, subtype flags) and destructor semantics.
- For virtual tables, internalize `xBestIndex` input/output responsibilities and constraint/operator mapping before implementing modules.

### Chunk 3: `chunk-3dd963b4dcf8-00003-of-00037`

## Chunk Notes: `sqlite3-binding.c` (bytes 524288-786432)

### Purpose
This chunk is primarily the SQLite amalgamation’s API/declaration layer, not runtime algorithm code. It spans:
- Public extension APIs (virtual tables, scanstatus, snapshots, serialize/deserialize, carray, rtree, session/changeset, FTS5).
- Transition from `sqlite3.h` into internal headers (`sqliteInt.h`, `sqliteLimit.h`, `hash.h`, `parse.h`, `os.h`, `pager.h`), defining compile-time limits/macros, token IDs, platform setup, and subsystem interfaces.

### Important Symbols and Configuration
- Virtual table optimization/control:
  - `sqlite3_vtab_distinct`, `sqlite3_vtab_in`, `sqlite3_vtab_in_first`, `sqlite3_vtab_in_next`, `sqlite3_vtab_rhs_value`.
  - Key correctness contract: `orderByConsumed` is only valid under strict ordering/distinct conditions.
- Scan metrics:
  - `sqlite3_stmt_scanstatus[_v2]`, `sqlite3_stmt_scanstatus_reset`.
  - Opcodes `SQLITE_SCANSTAT_*`, flag `SQLITE_SCANSTAT_COMPLEX`.
  - Gated by `SQLITE_ENABLE_STMT_SCANSTATUS`.
- Snapshot/WAL history APIs:
  - `sqlite3_snapshot_get/open/free/cmp/recover`.
  - Gated by `SQLITE_ENABLE_SNAPSHOT`.
- Serialization APIs:
  - `sqlite3_serialize` + `SQLITE_SERIALIZE_NOCOPY`.
  - `sqlite3_deserialize` + `SQLITE_DESERIALIZE_FREEONCLOSE/RESIZEABLE/READONLY`.
- Session/changeset subsystem:
  - Session lifecycle/config (`sqlite3session_create`, `sqlite3session_object_config`, `SQLITE_SESSION_OBJCONFIG_*`).
  - Changeset apply/merge/rebase APIs (`sqlite3changeset_apply_v2/v3`, `sqlite3changegroup_*`, `sqlite3rebaser_*`, streaming `*_strm` variants).
  - Apply flags `SQLITE_CHANGESETAPPLY_*`, conflict codes `SQLITE_CHANGESET_*`.
  - Gated by `SQLITE_ENABLE_SESSION`.
- FTS5 extension surface:
  - `Fts5ExtensionApi`, tokenizer structs (`fts5_tokenizer`, `fts5_tokenizer_v2`), flags `FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`.
- Platform/build toggles:
  - `SQLITE_WASI` path forces `SQLITE_OMIT_LOAD_EXTENSION`, `SQLITE_THREADSAFE 0`.
  - Many compile-time limits in `sqliteLimit.h` (`SQLITE_MAX_LENGTH`, `SQLITE_MAX_COLUMN`, `SQLITE_MAX_PAGE_SIZE`, etc.).
  - Internal threading/memory/endianness and debug/trace macros in `sqliteInt.h`.
- Parser tokens:
  - Large `TK_*` enum block (`parse.h`) used by generated parser.
- OS/pager interfaces:
  - Lock constants (`SHARED_LOCK`, `EXCLUSIVE_LOCK`, etc.), VFS wrappers in `os.h`.
  - Pager API contracts in `pager.h` (`sqlite3PagerOpen/Get/Write/Begin/Commit/Rollback...`).

### Dependencies
- Heavy dependence on compile-time feature macros to include/exclude APIs.
- Internal headers (`sqliteInt.h` stack) depend on previously defined core SQLite types/macros from amalgamation.
- Session module explicitly depends on preupdate hooks semantics.
- Snapshot APIs depend on WAL mode and transaction state constraints.

### Integration Role in This Repo
- This vendored `sqlite3-binding.c` is the embedded SQLite core for `github.com/mattn/go-sqlite3`.
- Chunk content defines what capabilities the Go driver can expose based on build flags, and establishes ABI/contracts for extensions, VFS, pager, and advanced replication/sync features.

### Risks
- Many APIs are context-restricted (“only in xBestIndex/xFilter/preupdate callback”); misuse yields undefined behavior.
- Feature-flag mismatch can silently remove APIs expected by callers.
- Ownership/lifetime pitfalls:
  - `serialize/deserialize` buffer ownership flags,
  - snapshot invalidation after checkpoint/writer activity,
  - changeset iterator/value lifetimes.
- Conflict-handler misuse in changeset apply paths can force rollback or `SQLITE_MISUSE`.
- Altering compile-time limits/macros may create compatibility divergence across builds.

### Study Notes
- Treat this chunk as contract/spec material: function semantics, flags, preconditions, and memory ownership are the main value.
- No core algorithm bodies here; follow-up chunks are needed for behavioral implementation details in pager/os/session internals.

### Chunk 4: `chunk-3dd963b4dcf8-00004-of-00037`

## Chunk Notes: `sqlite3-binding.c` (bytes `786432-1048576`)

### Purpose
This chunk is mostly **SQLite internal interface surface** from the amalgamation: it stitches together parts of `pager.h`, `btree.h`, `vdbe.h` (including generated `opcodes.h`), `pcache.h`, `mutex.h`, and a large span of `sqliteInt.h` core structs/prototypes.  
It defines contracts and compile-time behavior more than runtime logic.

### Important symbols/configuration
- **Pager/BTREE boundary**
  - Pager query/manipulation APIs (`sqlite3Pager*`) and WAL hooks.
  - B-tree public-internal API (`sqlite3Btree*`) for transactions, cursors, metadata, vacuum/checkpoint, and table/index operations.
  - Flag families: `BTREE_*`, cursor hints (`BTREE_BULKLOAD`, `BTREE_SEEK_EQ`, `BTREE_FORDELETE`), delete/insert flags (`BTREE_SAVEPOSITION`, etc.).

- **VDBE VM contract**
  - Core VM instruction shape: `VdbeOp`, `SubProgram`, `SubrtnSig`.
  - `P4_*` typing and ownership semantics.
  - Generated opcode map (`OP_*`) plus opcode property bits (`OPFLG_*`), and `SQLITE_MX_JUMP_OPCODE`.
  - VDBE construction/edit APIs (`sqlite3VdbeAddOp*`, label resolution, explain, coverage helpers).

- **Page cache layer**
  - `PgHdr` and `PCache` interface.
  - Dirty/clean/write-sync flagging (`PGHDR_*`) and cache lifecycle APIs (`sqlite3Pcache*`).

- **Threading/mutex selection**
  - Compile-time mutex backend selection:
    - `SQLITE_MUTEX_OMIT`, `SQLITE_MUTEX_NOOP`, `SQLITE_MUTEX_PTHREADS`, `SQLITE_MUTEX_W32`.
  - Macro no-op substitution when mutexes are omitted.

- **Core engine state (`sqliteInt.h`)**
  - Main objects: `sqlite3`, `Db`, `Schema`, `Table`, `Index`, `Column`, `Expr`, `Select`, `Parse`, `Trigger`, `Window`, `With/Cte`.
  - Huge flag ecosystems:
    - Connection/runtime flags (`SQLITE_*` high/low bits),
    - optimizer toggles (`SQLITE_QueryFlattener`, `SQLITE_Stat4`, etc.),
    - parse/AST flags (`EP_*`, `NC_*`, `SF_*`),
    - opcode P5 flags (`OPFLAG_*`) with explicit equivalence constraints.

- **Compile defaults/features**
  - Defaults: `SQLITE_DEFAULT_SYNCHRONOUS`, `SQLITE_DEFAULT_WAL_SYNCHRONOUS`, autovacuum defaults.
  - Feature guards heavily used: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_THREADSAFE`, `SQLITE_DEBUG`, etc.

### Dependencies
- Strong layering:
  - **Parser/AST (`Parse`, `Expr`, `Select`) → VDBE codegen (`sqlite3Vdbe*`) → B-tree (`sqlite3Btree*`) → Pager/PCache/VFS**.
- Many structures cross-reference each other (`Expr`↔`Table`/`AggInfo`, `Index`↔`Table`, `sqlite3`↔`Db`↔`Btree`↔`Schema`).
- Requires generated artifacts (`opcodes.h`) consistency with VM implementation.

### Integration role
- This chunk acts as the **internal schema of the engine**: it defines type layouts, flags, and function contracts that all SQLite subsystems in the amalgamation must obey.
- In vendored context (Skopeo dependency), this is foundational for any SQLite behavior used by Go bindings via cgo.

### Risks
- **Flag-coupling fragility**: many “must-equal” bit constraints; mismatch can silently break planner/VM behavior.
- **Build-option combinatorics**: heavy `#ifdef` branching changes ABI/behavior; easy to misconfigure.
- **Struct-layout sensitivity**: internal code assumes exact field layout and reduced/full Expr representations.
- **Opcode contract drift**: `opcodes.h` must match VM implementation and property tables.
- **Partial-view caveat**: this chunk ends mid-prototype list (`sqlite3ErrStr(i...`), so full declarations continue outside this view.

### Study notes
- Best learning path for this chunk:
  1. Trace one SQL statement lifecycle: `Parse`/`Expr`/`Select` → `sqlite3VdbeAddOp*` → `OP_*` execution.
  2. Map cursor ops (`OpenRead/Seek/Idx*`) to `sqlite3Btree*` APIs and flags.
  3. Track durability/locking defaults (`synchronous`, WAL, mutex mode) under different compile flags.
  4. Keep a quick-reference table of major flag families (`EP_*`, `NC_*`, `SF_*`, `OPFLAG_*`, `BTREE_*`).

### Chunk 5: `chunk-3dd963b4dcf8-00005-of-00037`

## Chunk Research Notes: `sqlite3-binding.c` (bytes `1048576-1310720`)

### Purpose
This chunk is core SQLite runtime infrastructure from the amalgamation: internal API surface (`sqliteInt.h` tail), global configuration/constants, VDBE internals, status/reporting APIs, date/time SQL functions, OS/VFS wrappers, fault-injection hooks, memory allocator backends, and mutex plumbing.

### Important symbols and configuration
- `sqlite3Config` (in `global.c`): process-wide defaults for mutexing, URI handling, lookaside, mmap, pager/cache, sorter, limits.
- Character/opcode tables: `sqlite3UpperToLower`, `sqlite3CtypeMap`, `sqlite3OpcodeProperty`, plus `sqlite3aLTb/sqlite3aEQb/sqlite3aGTb` compare lookup slices.
- Compile option diagnostics: `sqlite3azCompileOpt[]` and `sqlite3CompileOptions()`.
- VDBE internals (`vdbeInt.h`): `Vdbe`, `VdbeCursor`, `VdbeFrame`, `sqlite3_value` (`Mem`) flags (`MEM_*`), execution/prototype surface for bytecode engine.
- Status interfaces: `sqlite3_status64/sqlite3_status`, `sqlite3_db_status64/sqlite3_db_status`, lookaside/cache/schema/stmt/fk counters.
- Date/time engine (`date.c`): parser (`parseDateOrTime`, `parseModifier`), conversion (`computeJD`, `computeYMD/HMS`), SQL functions (`date`, `time`, `datetime`, `strftime`, `unixepoch`, `julianday`, `timediff`).
- OS abstraction (`os.c`): `sqlite3Os*` wrappers, VFS registry (`sqlite3_vfs_register/find/unregister`), `sqlite3OsCurrentTimeInt64`.
- Allocator backends:
  - `mem0.c` (`SQLITE_ZERO_MALLOC`) no-op allocator.
  - `mem1.c` (`SQLITE_SYSTEM_MALLOC`) libc allocator.
  - `mem2.c` (`SQLITE_MEMDEBUG`) guard/backtrace allocator.
  - `mem3.c` (`SQLITE_ENABLE_MEMSYS3`) pool allocator.
  - `mem5.c` (`SQLITE_ENABLE_MEMSYS5`) buddy allocator.
- Mutex framework (`mutex.c`, `mutex_noop.c`): runtime-selected mutex methods, debug misuse wrappers, noop/debug-noop implementations.

### Dependencies
- Heavy compile-time feature gating via `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_THREADSAFE`, allocator and platform macros.
- Standard C runtime/time APIs (`time.h`, `localtime_r/localtime_s`, malloc family), plus VFS-provided file/time primitives.
- Tight coupling with pager, btree, parser, and VDBE modules declared in the same amalgamation.

### Integration role
In `go-sqlite3` vendoring, this chunk is foundational runtime behavior, not application logic. It governs thread safety mode, memory model, file-system interaction, SQL date semantics, and introspection/status APIs exposed indirectly through SQLite C APIs used by the Go driver.

### Risks and sharp edges
- Macro combinations can silently remove functionality (`OMIT_*`) or alter semantics (`USE_URI`, lookaside, mmap, WAL).
- Thread-safety hazards if mutex mode is noop/misconfigured versus actual concurrent use.
- Date/time behavior is SQLite-specific (Gregorian-only assumptions, range handling, `localtime` conversion edge paths, `auto`/`unixepoch` modifier pitfalls).
- Allocator backend mismatch can change OOM behavior, diagnostics, and performance characteristics.
- `sqlite3_db_status()` 32-bit wrappers truncate 64-bit counters.

### Study notes
- Read in this order for comprehension: `global.c` defaults -> `mutex.c`/`os.c` runtime substrate -> `vdbeInt.h` data model -> `status.c` observability -> `date.c` SQL-visible behavior -> allocator variants.
- Track active build defines first; most behavior here is compile-time selected.

### Chunk 6: `chunk-3dd963b4dcf8-00006-of-00037`

## Chunk `3dd963b4dcf8-00006` Research Notes (`sqlite3-binding.c`, partial)

### Purpose
This chunk is a cross-cutting core slice of SQLite internals inside the amalgamation: mutex backends (POSIX/Win32), memory allocation and OOM policy, internal printf/string builder, debug tree rendering, PRNG, internal thread abstraction, UTF conversion, utility numeric/string helpers, hash table implementation, and the start of VDBE opcode-name tables.

### Important symbols and configuration switches
- Mutex backends:
  - `sqlite3DefaultMutex()`, `pthreadMutex*`, `winMutex*`, `sqlite3MemoryBarrier()`.
  - Compile gates: `SQLITE_MUTEX_PTHREADS`, `SQLITE_MUTEX_W32`, `SQLITE_HOMEGROWN_RECURSIVE_MUTEX`, `SQLITE_DEBUG`, `SQLITE_ENABLE_API_ARMOR`.
- Memory subsystem:
  - `mem0` (`mutex`, `alarmThreshold`, `hardLimit`, `nearlyFull`), `sqlite3Malloc*`, `sqlite3DbMalloc*`, `sqlite3OomFault`, `sqlite3ApiExit`.
  - Lookaside paths (`isLookaside`, `sqlite3DbFreeNN`, `sqlite3DbRealloc`).
  - Compile gates: `SQLITE_ENABLE_MEMORY_MANAGEMENT`, `SQLITE_MAX_MEMORY`, `SQLITE_OMIT_LOOKASIDE`.
- Formatting/string accumulation:
  - `sqlite3_str_vappendf`, `StrAccum` lifecycle (`sqlite3StrAccumEnlarge`, `sqlite3StrAccumFinish`, `sqlite3_str_*`), extended format types (`%q/%Q/%w/%T/%S/%r/%z`).
  - Limits: `SQLITE_PRINTF_PRECISION_LIMIT`, `SQLITE_PRINT_BUF_SIZE`.
- Debug tree view (`SQLITE_DEBUG`): `sqlite3TreeView*`, `sqlite3Show*`.
- Randomness:
  - Global ChaCha20 state `sqlite3Prng`, `sqlite3_randomness`, `chacha_block`.
- Thread abstraction (`SQLITE_MAX_WORKER_THREADS>0`):
  - `sqlite3ThreadCreate`, `sqlite3ThreadJoin` with pthread/Win32/single-thread fallbacks.
- UTF/text conversion:
  - `sqlite3Utf8Read`, `sqlite3AppendOneUtf8Character`, `sqlite3VdbeMemTranslate`, `sqlite3VdbeMemHandleBom`.
- Utility primitives:
  - numeric parsing/formatting (`sqlite3Atoi64`, `sqlite3AtoF`, `sqlite3Int64ToText`, varint get/put),
  - arithmetic overflow checks (`sqlite3AddInt64`, `sqlite3SubInt64`, `sqlite3MulInt64`),
  - error plumbing (`sqlite3Error*`, `sqlite3ProgressCheck`),
  - decimal/float conversion helpers (`powerOfTen`, `sqlite3FpDecode`).
- Hash table:
  - `sqlite3HashInit/Clear/Find/Insert`, `rehash`, `strHash`.

### Dependencies and coupling
- Heavy dependence on platform APIs:
  - POSIX: `pthread_*`.
  - Windows: `CRITICAL_SECTION`, interlocked ops, `_beginthreadex`.
- Uses global SQLite config/state:
  - `sqlite3GlobalConfig`, `sqlite3Status*`, `sqlite3_initialize()`, VFS randomness (`sqlite3_vfs_find`, `sqlite3OsRandomness`).
- Tight coupling with parser/VDBE structures:
  - `Parse`, `Expr`, `SrcItem`, `Select`, `Mem`, `Token`, `Window`, etc.
- Memory/printf subsystems are foundational and consumed almost everywhere else.

### Integration role in the whole system
- This chunk defines core runtime behavior guarantees:
  - thread safety mechanics,
  - allocator accounting and limits,
  - deterministic error propagation (`mallocFailed`, parser error state),
  - SQL-facing and internal string formatting,
  - random bytes for rowid/temp names/other features,
  - encoding correctness between UTF-8/UTF-16,
  - low-level serialization (`varint`, big-endian reads),
  - internal symbol lookup and hash storage.
- Because this is amalgamated vendor code, behavior changes here propagate globally across all SQLite features used by `go-sqlite3`.

### Risks and edge cases visible in this chunk
- Homegrown recursive mutex mode relies on assumptions explicitly called out (atomic `pthread_equal`, coherent cache); unsafe on platforms that violate them.
- Debug-only held/notheld checks can race on platforms with non-atomic thread ID comparisons.
- `sqlite3_mutex_try()` on some Win32 paths intentionally behaves as “often busy” (optimization omitted on old platforms).
- OOM handling is sticky per-connection (`db->mallocFailed`) and can interrupt running VDBEs; callers must respect this contract.
- `sqlite3_log()` must avoid allocation while memory mutex held; format usage in log paths is constrained.
- Floating-point text conversion is approximate in extreme precision cases (documented limitation around >~19 significant digits).
- UTF conversion behavior for invalid surrogate sequences changes with `SQLITE_REPLACE_INVALID_UTF`.
- Hash rehash allocation failure is non-fatal but degrades performance.

### Study notes
- Follow these call chains first:
  - `sqlite3_initialize` → mutex/malloc init,
  - `sqlite3_malloc/sqlite3_free` → `sqlite3GlobalConfig.m.*`,
  - SQL API exit paths → `sqlite3ApiExit`/`sqlite3Error*`,
  - `sqlite3_str_vappendf` format extensions used by parser/planner diagnostics.
- For concurrency audits, compare pthread vs Win32 semantics around recursive and static mutexes.
- For correctness/perf investigations, prioritize `mallocWithAlarm`, `sqlite3DbMallocRawNN` lookaside branches, and varint/float conversion helpers.
- Chunk ends mid-`opcodes.c` table; opcode mapping content is partial here.

### Chunk 7: `chunk-3dd963b4dcf8-00007-of-00037`

## Chunk Notes: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `00007/00037`)

### Purpose in this chunk
This segment transitions from VDBE opcode name metadata into two major SQLite VFS implementations:
- `os_kv.c`: an experimental key/value-backed VFS (`kvvfs`), mainly aimed at WASM/browser-style storage.
- `os_unix.c`: the core Unix VFS, including locking strategies, syscall indirection, shared-memory/WAL plumbing, mmap I/O, and file-control logic.

### Important symbols and configuration
- VDBE opcode table tail: opcode names like `AggStep`, `VOpen`, `TableLock`, etc., used for explain/debug/introspection mapping.
- `#if SQLITE_OS_KV || (SQLITE_OS_UNIX && defined(SQLITE_OS_KV_OPTIONAL))`: gates `kvvfs`.
- `KVVfsFile`, `sqlite3OsKvvfsObject`, `sqlite3KvvfsMethods`: core KV-VFS state and method indirection layer (swappable in WASM).
- KV storage helpers: `kvrecordRead/Write/Delete`, `kvvfsEncode`, `kvvfsDecode`, `kvvfsDecodeJournal`.
- Unix VFS core structs: `unixFile`, `unixInodeInfo`, `unixShmNode`, `unixShm`.
- Locking mode implementations: POSIX (`unixLock`), no-lock, dotfile, flock, VxWorks semaphore, AFP/NFS (Apple).
- Compile-time pivots:
  - `SQLITE_ENABLE_LOCKING_STYLE`, `SQLITE_WASI`, `SQLITE_ENABLE_SETLK_TIMEOUT`
  - `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`
  - platform guards (`__APPLE__`, `__linux__`, `OS_VXWORKS`).

### Dependencies
- Heavy POSIX/syscall surface: `open/close/fcntl/fstat/pread/pwrite/mmap/munmap/mremap/ioctl/flock`.
- Filesystem/time APIs: `stat`, `gettimeofday`, `fsync/fdatasync`, `utime`, `statfs`.
- SQLite core mutex/logging/error macros and VFS/io-method interfaces.

### Integration role
- In this vendored `go-sqlite3` amalgamation, this chunk provides the portability/storage substrate beneath pager/WAL.
- `os_kv.c` is optional/specialized, while `os_unix.c` is the mainstream backend for Linux/macOS builds.
- The syscall indirection table (`aSyscall`) enables testing/fault injection/sandbox overrides without changing higher layers.

### Risks and edge cases to watch
- KV-VFS is explicitly “experimental”; weaker durability/concurrency semantics than standard file VFS.
- KV encoding/decoding and journal text format are compact but subtle; malformed/truncated data paths can yield `IOERR`.
- Multiple lock styles have different concurrency guarantees (`dotlock`/`flock` collapse to coarse exclusive behavior).
- POSIX lock semantics are tricky across threads/processes; code uses inode-level bookkeeping to mitigate.
- Shared-memory (`-shm`) lifecycle and DMS lock logic are correctness-critical for WAL safety.
- Extensive platform `#ifdef` branching increases risk of less-tested combinations.

### Study notes
- Read in this order for comprehension:
  1. `unixFile`/`unixInodeInfo` data model.
  2. `unixLock`/`posixUnlock` state transitions.
  3. WAL shared-memory path: `unixOpenSharedMemory` → `unixShmMap` → `unixShmLock`.
  4. `unixFileControl` and `fcntl` operations used by pager.
  5. KV-VFS encode/decode + journal sync path for contrast.
- Chunk ends mid-`unixOpen`; full open-path behavior needs next chunk for completion.

### Chunk 8: `chunk-3dd963b4dcf8-00008-of-00037`

### `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk view)

**Purpose**
- This chunk is the SQLite VFS/OS layer implementation boundary: end of Unix VFS (`os_unix.c`), full proxy-locking block for macOS, Unix VFS registration, then large early/mid Windows VFS implementation (`os_win.c`).
- It translates SQLite file/lock/time/random/path operations into platform syscalls.

**Important symbols / configuration**
- Unix open/delete/path/time/load-ext: `unixOpen`, `unixDelete`, `unixAccess`, `unixFullPathname`, `unixDlOpen/unixDlSym`, `unixRandomness`, `unixSleep`, `unixCurrentTimeInt64`.
- Proxy locking (macOS only): `proxyLockingContext`, `proxyTakeConch`, `proxyConchLock`, `proxyBreakConchLock`, `proxyTransformUnixFile`, `proxyFileControl`, `proxyLock/proxyUnlock/proxyClose`.
- Unix VFS registration: `sqlite3_os_init`, `UNIXVFS(...)`, variants like `unix`, `unix-none`, `unix-dotfile`, `unix-afp`, `unix-proxy`.
- Windows capability gates/macros: `SQLITE_OS_WIN*`, `SQLITE_WIN32_HAS_ANSI/WIDE`, `SQLITE_WIN32_CREATEFILEMAPPINGA`, `SQLITE_ENABLE_SETLK_TIMEOUT`.
- Win syscall indirection table: `aSyscall[]`, `winSetSystemCall`, `winGetSystemCall`, `winNextSystemCall`.
- Win file I/O + locking: `winOpen`, `winRead`, `winWrite`, `winSync`, `winLock`, `winUnlock`, `winFileControl`.
- WAL shared memory on Windows: `winShmNode`, `winShm`, `winShmMap`, `winShmLock`, `winShmUnmap`.
- Optional Win allocator path: `SQLITE_WIN32_MALLOC`, `winMem*`.

**Dependencies**
- POSIX APIs: `open`, `unlink`, `stat/lstat/readlink`, `gettimeofday`, `nanosleep`, `dlopen/dlsym`.
- macOS-specific FS/locking behavior: `statfs`, AFP/NFS logic, conch/proxy lock files.
- Win32 APIs: `CreateFile*`, `LockFileEx`, `MapViewOfFile`, `FormatMessage`, `GetTempPath`, heap APIs, etc.
- SQLite core hooks: VFS method tables, `sqlite3_vfs_register`, `sqlite3_file_control`, URI params, WAL locking constants.

**Integration role**
- This is the critical portability shim used by SQLite core; `go-sqlite3` vendors it so container tooling (here via skopeo dependency tree) gets stable cross-platform DB behavior without external SQLite linkage assumptions.
- Locking mode selection and VFS variant registration here directly control runtime concurrency semantics.

**Risks / sharp edges**
- Very high compile-time branching means behavior differs substantially by platform/build flags.
- Proxy-locking/conch recovery can return `BUSY` or break stale locks; correctness depends on host-ID and file timestamps.
- “No-lock” modes (`unix-none`, `winIoNolockMethod`) can corrupt DB under concurrent writers.
- Windows retry logic for AV/share violations may hide intermittent filesystem contention and increase latency.
- Mmap + truncate interaction is conservative (truncate no-op with outstanding fetch refs), affecting vacuum/shrink expectations.
- Path canonicalization and symlink resolution have subtle security/consistency implications (`O_NOFOLLOW`, symlink expansion).

**Study notes**
- This chunk starts/ends mid-function; review adjacent chunks for full control flow of `unixOpen` and `winFullPathnameNoMutex`.
- For lock debugging, trace `xLock/xUnlock/xCheckReservedLock` method bindings per VFS name.
- For WAL issues on Windows, focus on `winShmLock` masks and `WIN_SHM_*` byte ranges plus timeout config (`SQLITE_ENABLE_SETLK_TIMEOUT`).

### Chunk 9: `chunk-3dd963b4dcf8-00009-of-00037`

## Chunk Notes: `sqlite3-binding.c` (Windows VFS + memdb/bitvec/pcache/rowset/pager internals)

### Scope in this chunk
This chunk crosses multiple embedded SQLite source regions inside the amalgamation:
- end of `os_win.c`
- full/large parts of `memdb.c`, `bitvec.c`, `pcache.c`, `pcache1.c`, `rowset.c`
- beginning of `pager.c` plus embedded `wal.h`

### Purpose
- Implements core storage/runtime plumbing:
  - Windows VFS pathing, dynamic loading, randomness, time, VFS registration.
  - In-memory DB VFS (`memdb`) and `sqlite3_serialize` / `sqlite3_deserialize`.
  - Sparse/dense bitset (`Bitvec`) used by journaling/savepoint bookkeeping.
  - Generic page-cache layer (`pcache`) and default backend (`pcache1`).
  - `RowSet` structure for rowid sets used by VM operations.
  - Pager state machine, journaling/wal interfaces, rollback/commit invariants.

### Important symbols and configuration
- Windows VFS:
  - `winFullPathnameNoMutex`, `winDlOpen/winDlSym/...`, `winRandomness`, `winCurrentTimeInt64`, `sqlite3_os_init`.
  - Registers `win32`, `win32-longpath`, `win32-none`, `win32-longpath-none`.
- memdb:
  - `MemStore`, `MemFile`, global `memdb_g`.
  - `memdb_vfs`, `memdb_io_methods`.
  - APIs: `sqlite3_serialize`, `sqlite3_deserialize`, `sqlite3MemdbInit`.
  - Flags: `SQLITE_DESERIALIZE_*` (`READONLY`, `RESIZEABLE`, `FREEONCLOSE`).
- Bitvec:
  - `BITVEC_SZ`, `BITVEC_NBIT`, hash/subdivision logic.
  - `sqlite3BitvecSet/Test/Clear/Destroy`.
- pcache/pcache1:
  - `PCache`, `PgHdr`, dirty-list ops (`pcacheManageDirtyList`), spill path (`sqlite3PcacheFetchStress`).
  - Backend methods: `pcache1Fetch`, `pcache1Unpin`, `pcache1Rekey`, `pcache1Truncate`.
  - Global allocator state: `pcache1_g`, `SQLITE_CONFIG_PAGECACHE`.
- rowset:
  - `RowSet`, `RowSetEntry`, `sqlite3RowSetInsert/Test/Next`.
  - Batch-aware test semantics (`iBatch`).
- pager/wal:
  - WAL API contract in `wal.h` (`sqlite3Wal*` interface).
  - Pager states: `PAGER_OPEN` .. `PAGER_ERROR`.
  - Critical helpers: `pagerUnlockDb`, `pagerLockDb`, `writeJournalHdr`, `readJournalHdr`, `pager_end_transaction`, `pager_error`.

### Dependencies and integration role
- Heavy dependence on SQLite core abstractions:
  - `sqlite3_vfs`, `sqlite3_file`, `sqlite3_io_methods`, `Pager`, `PgHdr`, `sqlite3_pcache_methods2`.
- OS dependence:
  - Windows API wrappers in VFS (`GetFullPathName`, `LoadLibrary`, timing/random primitives).
- Layering:
  - `pager` uses `pcache` + `bitvec` + VFS + (optional) WAL.
  - `memdb` delegates non-file services (dlopen/random/sleep/time) to lower/original VFS via `ORIGVFS`.
  - `pcache` is middleware over pluggable `pcache2`; `pcache1` is default implementation.

### Risks / sharp edges
- Concurrency correctness:
  - `memdb_g` and shared `MemStore` rely on strict mutex rules; refcount/mutex ordering bugs would be severe.
- Journal/pager crash safety:
  - Subtle invariants around sync order, `NEED_SYNC`, sector/page alignment, hot-journal handling.
- Error-state handling:
  - `PAGER_ERROR` and `UNKNOWN_LOCK` logic is defensive but complex; regressions can cause corruption or lock confusion.
- Memory-pressure behavior:
  - `pcache1` recycling and mixed allocators (`SQLITE_CONFIG_PAGECACHE` vs heap) can be hard to reason about under OOM.
- Serialization/deserialization:
  - `sqlite3_deserialize` directly adopts buffer ownership/flags; misuse of `FREEONCLOSE` or size fields can leak/corrupt.

### Study notes
- Best reading order for this chunk:
  1. `pcache` + `pcache1` (page lifecycle and eviction),
  2. `bitvec` (journal/savepoint membership tracking),
  3. `pager` state machine + transaction/journal flow,
  4. `memdb` (special VFS path and serialize/deserialize),
  5. Windows VFS details for platform behavior.
- Key mental model: durability/correctness in SQLite is enforced by pager invariants; cache/bitvec/vfs modules exist mainly to uphold those invariants under concurrency, OOM, and crash recovery.

### Chunk 10: `chunk-3dd963b4dcf8-00010-of-00037`

### Chunk Notes: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (pager.c tail + wal.c start)

**Purpose**
- This chunk covers SQLite’s durability/concurrency core: rollback-journal playback, WAL transaction handling, pager cache/page lifecycle, lock transitions, savepoint rollback, and the start of WAL file/index format and recovery logic.
- It includes both high-level transaction phases (`CommitPhaseOne/Two`, rollback, shared-lock acquisition) and low-level page/journal/WAL frame operations.

**Important symbols and configuration**
- Pager rollback/journal path:
  - `pager_playback()`, `pager_playback_one_page()`, `pager_delsuper()`, `pager_truncate()`, `syncJournal()`, `pager_write_pagelist()`, `sqlite3PagerCommitPhaseOne()`, `sqlite3PagerCommitPhaseTwo()`, `sqlite3PagerRollback()`.
- WAL path:
  - `pagerRollbackWal()`, `pagerWalFrames()`, `pagerBeginReadTransaction()`, `sqlite3PagerOpenWal()`, `sqlite3PagerCloseWal()`.
- Page acquisition/write path:
  - `getPageNormal()`, `getPageMMap()`, `sqlite3PagerGet()`, `sqlite3PagerWrite()`, `pagerWriteLargeSector()`, `pagerAddPageToRollbackJournal()`.
- Locking/hot journal detection:
  - `sqlite3PagerSharedLock()`, `hasHotJournal()`, `pager_wait_on_lock()`.
- Savepoints/sub-journal:
  - `pagerPlaybackSavepoint()`, `subjournalPage()`, `sqlite3PagerSavepoint()`, `pagerOpenSavepoint()`.
- Runtime tuning/config:
  - `sqlite3PagerSetFlags()` (`synchronous`, `fullfsync`, spill controls), `sqlite3PagerSetPagesize()`, `sqlite3PagerSetMmapLimit()`, `sqlite3PagerSetJournalMode()`.
- Compile-time feature gates are central:
  - `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_ATOMIC_WRITE`, `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`, `SQLITE_TEST`, `SQLITE_DEBUG`, `SQLITE_USE_SEH`, `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_ENABLE_SETLK_TIMEOUT`.
- WAL format/constants introduced:
  - `WAL_HDRSIZE`, `WAL_FRAME_HDRSIZE`, `WAL_MAGIC`, `WAL_MAX_VERSION`, `WALINDEX_MAX_VERSION`, `Wal`, `WalIndexHdr`, `WalCkptInfo`, hash-table layout constants.

**Dependencies**
- Heavy reliance on VFS/file APIs: `sqlite3OsOpen/Read/Write/Sync/Truncate/Delete/Access/FileSize/ShmLock/ShmMap/FileControl`.
- Cache/bitvec/backup/wal subsystems:
  - `sqlite3Pcache*`, `sqlite3Bitvec*`, `sqlite3Backup*`, `sqlite3Wal*`.
- Pager state/flags invariants (`PAGER_*` states, lock levels, `PGHDR_*` flags) are enforced with many asserts.

**Integration role**
- This is the consistency boundary between B-Tree operations and OS persistence primitives.
- It coordinates:
  - when data is journaled or WAL-logged,
  - when pages are spillable/writeable,
  - when and how locks are promoted/demoted,
  - how crash recovery/hot-journal playback is triggered,
  - and how backup/snapshot/checkpoint flows stay coherent.

**Risks and sharp edges**
- Correctness depends on subtle ordering (journal sync before DB writes, lock sequencing, change-counter updates).
- Multi-mode complexity (rollback journal vs WAL, temp/mem DB, exclusive mode, mmap) increases regression risk.
- Super-journal handling (`pager_delsuper`) loads full file into memory (explicit TODO); large namesets can stress memory.
- Several paths treat short reads and partial writes specially; behavior under IO faults is delicate.
- WAL index/shared-memory recovery and locking are concurrency-sensitive; small mistakes can cause stale reads or corruption.
- The chunk ends mid-`walIndexRecover()`, so recovery loop details are partial here.

**Study notes**
- Best reading order for understanding flow:
  1. `sqlite3PagerSharedLock()` + `hasHotJournal()`
  2. write path: `sqlite3PagerBegin()` -> `sqlite3PagerWrite()` -> `syncJournal()` -> `sqlite3PagerCommitPhaseOne/Two()`
  3. rollback path: `sqlite3PagerRollback()` -> `pager_playback()` / `pagerRollbackWal()`
  4. WAL internals start: WAL format comments -> `walEncodeFrame()/walDecodeFrame()` -> wal-index hash helpers.
- Track key invariants while reading:
  - `pPager->eState`, `pPager->eLock`, `pPager->journalOff/journalHdr`, `pPager->dbSize/dbFileSize/dbOrigSize`, and `PGHDR_NEED_SYNC/WRITEABLE/DIRTY`.

### Chunk 11: `chunk-3dd963b4dcf8-00011-of-00037`

## Chunk Notes: `sqlite3-binding.c` (WAL + B-Tree internals segment)

### Purpose
This chunk is core SQLite storage-engine logic inside the amalgamation:
- Tail of `wal.c`: WAL recovery, open/close, read/write transactions, checkpointing, frame lookup/write, snapshot handling.
- `btreeInt.h` definitions: on-disk B-Tree format, in-memory structs/macros (`MemPage`, `Btree`, `BtShared`, `BtCursor`, flags/states).
- `btmutex.c`: shared-cache B-Tree mutex/lock orchestration.
- Early `btree.c`: page parsing, free-space management, cursor save/restore, pointer-map/autovacuum helpers, B-Tree open/bootstrap.

### Important symbols/configuration
- WAL lifecycle/API: `sqlite3WalOpen`, `sqlite3WalClose`, `sqlite3WalBeginReadTransaction`, `sqlite3WalBeginWriteTransaction`, `sqlite3WalFrames`, `sqlite3WalCheckpoint`.
- WAL internals: `walIndexReadHdr`, `walIndexTryHdr`, `walIndexRecover`, `walCheckpoint`, `walTryBeginRead`, `walFindFrame`, `walRewriteChecksums`.
- Sorting/iteration used by checkpoint backfill: `walIteratorInit`, `walIteratorNext`, `walMerge`, `walMergesort`.
- Compile-time feature gates:
  - `SQLITE_ENABLE_SETLK_TIMEOUT` (blocking lock timeouts),
  - `SQLITE_USE_SEH` (structured exception handling around SHM faults),
  - `SQLITE_ENABLE_SNAPSHOT`,
  - `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_THREADSAFE`, `SQLITE_OMIT_AUTOVACUUM`.
- B-Tree core structs/constants:
  - structs: `MemPage`, `BtLock`, `Btree`, `BtShared`, `BtCursor`, `CellInfo`.
  - page/cell flags: `PTF_*`, cursor states `CURSOR_*`, lock types `READ_LOCK`/`WRITE_LOCK`, `BTS_*` flags.
  - file/page format helpers: `get2byte`, `get2byteNotZero`, `PTRMAP_*`.

### Dependencies
- Pager/VFS/OS abstraction: heavy use of `sqlite3Os*`, `sqlite3Pager*`, SHM mapping/locking, fsync/truncate/file-control hints.
- Global DB state: mutexes, busy handler, schema/index metadata, snapshot objects.
- Utility subsystems: varint decode, checksums, bitvec (`pHasContent`), fault-sim/test macros, atomic load/store barriers.

### Integration role
- This code is the durability/concurrency backbone for SQLite in the vendored `go-sqlite3` C amalgamation.
- WAL path coordinates readers/writer/checkpointer safety with SHM lock protocol and header checksums.
- B-Tree path handles physical page layout, cell packing/overflow, freelist accounting, and shared-cache table locks.
- Together these paths implement transactional correctness exposed through SQL operations used by higher layers.

### Risks / sharp edges
- Concurrency-heavy code paths: lock ordering, WAL retry protocol, and read-mark races are subtle; regressions can cause `SQLITE_BUSY(_RECOVERY/_SNAPSHOT)` or protocol failures.
- Compile-flag-dependent behavior significantly changes runtime semantics (timeouts, SEH, shared-cache, snapshots).
- Corruption-handling is strict; malformed headers/free-lists quickly map to `SQLITE_CORRUPT*`.
- WAL checksum rewrite path (`walRewriteChecksums`) and overwrite-in-place logic are correctness-critical for partial frame rewrites.
- `memcpy`-based wal-index page copy has an explicitly documented atomicity caveat; safer fallback exists behind `SQLITE_SAFER_WALINDEX_RECOVERY`.

### Study notes
- Best WAL reading path entry points: `walTryBeginRead` -> `walIndexReadHdr` -> `walFindFrame`.
- Best WAL write path: `sqlite3WalBeginWriteTransaction` -> `walFrames` -> `walIndexAppend`/`walIndexWriteHdr`.
- Checkpoint flow: `sqlite3WalCheckpoint` -> `walCheckpoint` -> `walIteratorInit/Next`.
- B-Tree memory/page correctness hotspots: `btreeInitPage`, `btreeComputeFreeSpace`, `allocateSpace`, `freeSpace`, `defragmentPage`.
- Shared-cache locking behavior is concentrated in `btmutex.c` (`sqlite3BtreeEnter/Leave`, lock ordering to prevent deadlocks).

### Chunk 12: `chunk-3dd963b4dcf8-00012-of-00037`

## `sqlite3-binding.c` (chunk `00012/00037`) — B-tree core lifecycle, transactions, pages, cursors, balancing

### Purpose in this chunk
This segment implements a large portion of SQLite’s B-tree engine behavior: database open/close cleanup, transaction begin/commit/rollback, page-1/header validation, auto-vacuum/incremental-vacuum, cursor navigation/payload access, page allocation/free-list management, and rebalancing/insert/delete table operations.

### Important symbols and configuration
- Lifecycle/config APIs: `sqlite3BtreeClose`, `sqlite3BtreeSetPageSize`, `sqlite3BtreeSetCacheSize`, `sqlite3BtreeSetSpillSize`, `sqlite3BtreeSetPagerFlags`, `sqlite3BtreeSetAutoVacuum`.
- Transaction flow: `btreeBeginTrans`, `sqlite3BtreeCommitPhaseOne/Two`, `sqlite3BtreeRollback`, `sqlite3BtreeSavepoint`, `sqlite3BtreeBeginStmt`.
- File/header bootstrap: `lockBtree`, `newDatabase`, `sqlite3BtreeNewDb`.
- Cursor core: `sqlite3BtreeCursor`, `sqlite3BtreeCloseCursor`, `moveToRoot/Child/Parent`, `sqlite3BtreeFirst/Last/Next/Previous`, `sqlite3BtreeTableMoveto`, `sqlite3BtreeIndexMoveto`.
- Payload/overflow handling: `accessPayload`, `getOverflowPage`, `fillInCell`, `clearCellOverflow`, `btreeOverwriteCell`.
- Space management: `allocateBtreePage`, `freePage2`, `insertCell`, `dropCell`, `rebuildPage`, `editPage`.
- Balancing algorithms: `balance_quick`, `balance_deeper`, `balance_nonroot`, dispatcher `balance`.
- Compile-time feature gates seen here: `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_WAL`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_DIRECT_OVERFLOW_READ`, `SQLITE_OMIT_INCRBLOB`, debug-only paths.

### Dependencies and coupling
- Heavy dependency on Pager layer: `sqlite3Pager*` (locks, writes, savepoints, commit phases, rollback, mmap/cache/spill tuning, WAL integration).
- Depends on page-format helpers and invariants: varints, `findCell*`, `xParseCell`, page headers, ptrmap metadata.
- Synchronization assumptions are explicit: frequent `assert(sqlite3_mutex_held(...))`, `sqlite3BtreeEnter/Leave`.
- Shared-cache and WAL behavior are intertwined with lock acquisition and transaction state transitions.

### Integration role
- This is central glue between SQL/VDBE operations and on-disk B-tree format.
- It enforces consistency boundaries before/after structural mutations.
- It converts high-level operations (insert/delete/moveto/commit) into low-level page edits, overflow chain maintenance, free-list updates, and pointer-map rewrites.

### Risks and fragility points
- High complexity and many state flags (`BTCF_*`, `BTS_*`, transaction states) increase regression risk.
- Corruption-handling paths are numerous; subtle mistakes can turn recoverable corruption into bad page reuse.
- Auto-vacuum pointer-map correctness is critical during relocate/balance/free; stale mappings can cascade corruption.
- Cursor validity and overflow cache invalidation are easy to break when modifying write paths.
- Behavior differs significantly by compile-time options, making test coverage matrix important.

### Study notes
- Read in this order for comprehension: `lockBtree/newDatabase` -> transaction functions -> cursor movement -> payload/overflow -> page alloc/free -> balance -> insert/delete.
- Track invariants while reading: `pPage1` ownership, `nPage`, `nFree`, `nOverflow`, cursor `eState`, and mutex/lock preconditions.
- Use this chunk as the “mechanics layer”; schema/sql semantics are above it, pager/VFS durability below it.

### Chunk 13: `chunk-3dd963b4dcf8-00013-of-00037`

## Chunk `chunk-3dd963b4dcf8-00013-of-00037` Notes  
Source: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (partial)

### Purpose
This chunk spans several major SQLite subsystems inside the amalgamation file:

1. **B-tree management/integrity** (tail of `btree.c`)
2. **Online backup API** (`backup.c`)
3. **VDBE value container/memory semantics** (`vdbemem.c`)
4. **VDBE program construction/lifecycle utilities** (start of `vdbeaux.c`)

Together, this code covers low-level page/tree mutation, consistency checking, online copy semantics, runtime value representation, and VM opcode assembly/execution state transitions.

### Important Symbols and Configuration
- B-tree/table ops:
  - `sqlite3BtreeClearTable`, `btreeDropTable`, `sqlite3BtreeDropTable`
  - `sqlite3BtreeGetMeta`, `sqlite3BtreeUpdateMeta`, `sqlite3BtreeCount`
- Integrity-check path (`#ifndef SQLITE_OMIT_INTEGRITY_CHECK`):
  - `checkRef`, `checkPtrmap`, `checkList`, `checkTreePage`, `sqlite3BtreeIntegrityCheck`
  - helper heap: `btreeHeapInsert`, `btreeHeapPull`
- Backup API:
  - `sqlite3_backup_init/step/finish`, `backupOnePage`, `backupUpdate`, `sqlite3BackupRestart`
- VDBE Mem/value handling:
  - conversion/allocation: `sqlite3VdbeMemGrow`, `sqlite3VdbeMemStringify`, `sqlite3VdbeMemSetStr`, `sqlite3VdbeMemFromBtree`, `sqlite3ValueText`, `sqlite3ValueFromExpr`
  - numeric coercion: `sqlite3VdbeIntValue`, `sqlite3VdbeRealValue`, `sqlite3VdbeMemNumerify`, `sqlite3VdbeMemCast`
- VDBE assembly/lifecycle:
  - opcode builders: `sqlite3VdbeAddOp*`, `sqlite3VdbeChangeP*`, `sqlite3VdbeChangeP4`
  - finalize/resolve flow: `resolveP2Values`, `sqlite3VdbeMakeReady`, `sqlite3VdbeHalt`, `sqlite3VdbeReset`
- Key compile-time gates visible in this chunk:
  - `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_INTEGRITY_CHECK`, `SQLITE_OMIT_WAL`
  - `SQLITE_OMIT_INCRBLOB`, `SQLITE_ENABLE_STAT4`, `SQLITE_DEBUG`
  - `SQLITE_ENABLE_EXPLAIN_COMMENTS`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_ENABLE_CURSOR_HINTS`

### Dependencies and Interactions
- Strong coupling with **pager layer** (`sqlite3Pager*`) for page IO, journaling, checkpointing, data-version, and backup copy logic.
- Shared-cache/locking interactions via `querySharedCacheTableLock`, `setSharedCacheTableLock`, transaction state checks.
- Backup flow depends on both source/destination `Btree`, journal mode, page-size compatibility, and pending-byte page handling.
- VDBE value code bridges parser/expression layer and runtime values (`Expr` -> `sqlite3_value`), including STAT4-specific extraction paths.

### Integration Role (in this repo context)
This vendored SQLite core powers `go-sqlite3` behavior under CGO. Changes here affect:
- correctness of table drops/autovacuum movement,
- integrity-check outcomes,
- backup reliability under concurrency and mixed page sizes,
- SQL value coercion semantics,
- prepared statement bytecode generation/execution and transaction finalization.

### Risks / Fragility Areas
- **Page-size and WAL constraints** in backup (`SQLITE_READONLY` paths) are subtle.
- **Autovacuum root-page relocation** (`btreeDropTable`) can corrupt metadata if invariants break.
- **Integrity-check recursion/coverage** is complex; false positives/negatives possible if page-init assumptions change.
- **Mem flag invariants** (`MEM_*`) are delicate; incorrect transitions can cause leaks/UAF/type confusion.
- **Opcode P2 resolution and P4 ownership** are lifecycle-critical; wrong ownership or unresolved labels can crash or misexecute.

### Study Notes
- Trace transaction boundaries first: B-tree write asserts, pager writes, commit/rollback in `sqlite3VdbeHalt`.
- For backup behavior, follow `sqlite3_backup_step` branches by:
  1. lock state,
  2. page-size/journal mode,
  3. completion path (`SQLITE_DONE`) commit sequence.
- For value semantics, map `Mem.flags` transitions during:
  - string/blob adoption (`xDel` modes),
  - numeric conversion (`Numerify`/`Cast`),
  - ownership changes (`MEM_Dyn`/`MEM_Ephem`/`MEM_Static`).
- For bytecode correctness, inspect `resolveP2Values` + `sqlite3VdbeMakeReady` + `sqlite3VdbeRewind` as one pipeline.

### Chunk 14: `chunk-3dd963b4dcf8-00014-of-00037`

## CHUNK Research Notes: `sqlite3-binding.c` (partial: `vdbeaux.c` -> `vdbeapi.c` -> `vdbetrace.c` -> start of `vdbe.c`)

**Purpose**
- This chunk covers the core VDBE runtime plumbing: record serialization/deserialization, key comparison, cursor/index helpers, statement lifecycle APIs (`step/reset/finalize`), host parameter binding/result APIs, SQL trace expansion, and the beginning of the opcode interpreter loop.
- It is the bridge between SQLite’s public statement/value APIs and low-level bytecode execution.

**Important symbols/configuration**
- Record/serialization: `sqlite3VdbeSerialGet`, `sqlite3VdbeSerialTypeLen`, `sqlite3SmallTypeSizes`, `serialGet`, `serialGet7`.
- Key compare/unpack: `sqlite3VdbeAllocUnpackedRecord`, `sqlite3VdbeRecordUnpack`, `sqlite3VdbeRecordCompareWithSkip`, `vdbeRecordCompareInt`, `vdbeRecordCompareString`, `sqlite3VdbeFindCompare`.
- Cursor/index helpers: `sqlite3VdbeIdxRowid`, `sqlite3VdbeIdxKeyCompare`, `sqlite3VdbeFindIndexKey`.
- Statement lifecycle/API core: `sqlite3_finalize`, `sqlite3_reset`, `sqlite3_step`, `sqlite3Step`, `vdbeUnbind`, `bindText`, many `sqlite3_bind_*`, `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_column_*`.
- Hooks/specials: `sqlite3VdbePreUpdateHook`, `sqlite3NotPureFunc`, `sqlite3VtabImportErrmsg`, scanstatus APIs, `sqlite3VdbeExpandSql`.
- Compile-time feature gates heavily shape behavior: `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_API_ARMOR`, `SQLITE_OMIT_TRACE`, `SQLITE_ENABLE_NORMALIZE`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_OMIT_UTF16`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_OMIT_FLOATING_POINT`.

**Dependencies**
- B-tree/pager/WAL internals: `sqlite3Btree*`, `sqlite3PagerWalCallback`.
- Memory/value subsystem: `Mem`, `sqlite3VdbeMem*`, `sqlite3Value*`.
- Collation and comparison: `CollSeq`, `sqlite3MemCompare`.
- Connection state + mutex discipline: `sqlite3`, `sqlite3_mutex_enter/leave`.
- Opcode metadata/executor scaffolding: `Op`, `Vdbe`, `sqlite3OpcodeProperty`.

**Integration role**
- `sqlite3_step()` -> `sqlite3Step()` -> `sqlite3VdbeExec()` is the main execution pipeline.
- Bind/result/value/column APIs are thin wrappers around `Mem` operations and VDBE state.
- Record compare helpers are central to index seeks and ordering correctness/performance.
- SQL expansion/trace code integrates debugging/observability without changing execution semantics.

**Risks and sensitive areas**
- Memory ownership is subtle: auxdata destructors, `MEM_Ephem`/`MEM_Static`/`MEM_Dyn`, `xDel` callback contracts.
- Corruption handling relies on strict bounds checks and some deliberate near-overread assumptions (with padding) in hot paths.
- Numeric semantics are nuanced: `MEM_Int` vs `MEM_Real` vs `MEM_IntReal`, NaN treated as NULL in key places.
- Fast-path compare routines depend on structural assumptions (header varint size, field limits); regressions here can silently corrupt ordering behavior.
- Many APIs require strict mutex/state preconditions; misuse paths intentionally return `SQLITE_MISUSE`.

**Study notes**
- Follow control flow in order: `sqlite3_step` -> reprepare loop -> `sqlite3VdbeExec`.
- Learn SQLite record serial-type table first; it unlocks unpack/compare code.
- Compare generic vs optimized compare routines to understand performance tradeoffs.
- Track feature-macro branches before changing behavior; this code is highly configuration-dependent.
- Chunk ends mid-`OP_Column`; remaining opcode semantics are in subsequent chunk(s).

### Chunk 15: `chunk-3dd963b4dcf8-00015-of-00037`

## Chunk Notes: `sqlite3-binding.c` (bytes `3670016-3932160`)

### Purpose in this chunk
This segment is the heart of SQLite’s VDBE execution engine plus the start of incremental BLOB I/O and sorter internals. It covers:
- Row decoding/encoding (`OP_Column`, `OP_MakeRecord`)
- Type enforcement/affinity (`OP_TypeCheck`, `OP_Affinity`)
- Cursor/seek/scan primitives (`OP_Open*`, `OP_Seek*`, `OP_Next/Prev`, `OP_Found/NotFound`, `OP_DeferredSeek`)
- Transaction/schema control (`OP_Savepoint`, `OP_AutoCommit`, `OP_Transaction`, `OP_SetCookie`, `OP_ParseSchema`)
- DML/index ops (`OP_Insert`, `OP_Delete`, `OP_IdxInsert`, `OP_IdxDelete`)
- Virtual table opcodes (`OP_V*`)
- Aggregate/function execution (`OP_AggStep*`, `OP_AggFinal`, `OP_Function`, `OP_PureFunc`)
- Error/abort path (`abort_due_to_error`, `too_big`, `no_mem`)
- `vdbeblob.c` entry (`Incrblob`, `sqlite3_blob_open/read/write/reopen`)
- `vdbesort.c` setup (`VdbeSorter`, PMA readers/writers, merge model)

### Important symbols and configuration
- Core VM data types: `VdbeCursor`, `Mem`, `UnpackedRecord`, `BtreePayload`.
- Record format logic: serial types (`0..11`, `>=12`), varint headers, `aOffset[]`, `aType[]`.
- Cursor classes: `CURTYPE_BTREE`, `CURTYPE_PSEUDO`, `CURTYPE_SORTER`, `CURTYPE_VTAB`.
- Compile-time feature gates seen throughout:
  - `SQLITE_ENABLE_NULL_TRIM`
  - `SQLITE_ENABLE_PREUPDATE_HOOK`
  - `SQLITE_OMIT_*` blocks (VIRTUALTABLE, INCRBLOB, WAL, TRIGGER, AUTOINCREMENT, etc.)
  - `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_DEBUG`
- Behavioral flags with high impact:
  - Opcode flags (`OPFLAG_*`: `USESEEKRESULT`, `SEEKEQ`, `FORDELETE`, `P2ISREG`, `SAVEPOSITION`, `ISUPDATE`, etc.)
  - Btree flags (`BTREE_*`) and pager journal modes.

### Dependencies
- B-tree layer heavily used: `sqlite3Btree*` APIs for cursor movement, payload fetch, insert/delete, transactions, savepoints, metadata.
- VDBE memory/runtime helpers: `sqlite3VdbeMem*`, `applyAffinity`, `sqlite3VdbeSerialGet`, `sqlite3VdbeRecordCompareWithSkip`.
- Schema/parse subsystems: `sqlite3Init*`, `sqlite3Reset*Schema*`, `sqlite3LocateTable`.
- Virtual table module callbacks: `xOpen/xFilter/xNext/xColumn/xUpdate/xIntegrity/...`.
- Pager/WAL/journal mode machinery.
- Mutex and error plumbing via `sqlite3_mutex_enter`, `sqlite3ApiExit`, `sqlite3ErrorWithMsg`.

### Integration role
This chunk is the execution-path glue between SQL bytecode and storage engines:
- Converts logical SQL operations into low-level B-tree cursor actions.
- Enforces typing and strict-table semantics at runtime.
- Maintains transaction/savepoint semantics and statement invalidation on schema changes.
- Exposes extension points (virtual tables, user functions, hooks).
- Bridges high-level incremental blob API to a small VDBE program and borrowed cursor.
- Initializes external merge-sort infrastructure for large ORDER BY / CREATE INDEX workloads.

### Risks and tricky areas
- `OP_Column` has deliberate tolerance of malformed headers (historical behavior, possible bounded overread on corrupt pages); correctness depends on many invariants.
- Numerous fast-path assumptions and flag-dependent branches; misuse of opcode flags can cause subtle mispositioning or stale cache issues.
- Error handling is centralized and stateful (`abort_due_to_error`), so missed state resets can cascade.
- Schema-cookie/generation checks can expire statements mid-execution.
- Incremental blob handles can become invalid (`SQLITE_ABORT`) when underlying statement/cursor state changes.
- Sorter code introduces threading, temp files, and merge-state complexity; careful around PMA boundaries and memory limits.

### Study notes
- Read opcode families in groups: record (`Column/MakeRecord`), seek (`Seek*/Idx*`), DML (`Insert/Delete/Idx*`), txn/schema (`Transaction/Savepoint/SetCookie/ParseSchema`), vtab (`V*`).
- Track cursor state fields across opcodes: `nullRow`, `deferredMoveto`, `seekResult`, `cacheStatus`, `movetoTarget`.
- For blob API, follow: `sqlite3_blob_open` -> generated mini-VDBE program -> `blobSeekToRow` -> `blobReadWrite`.
- For sorter, focus on PMA lifecycle and `MergeEngine` tree semantics before diving into thread paths.

### Chunk 16: `chunk-3dd963b4dcf8-00016-of-00037`

## Chunk Notes: `sqlite3-binding.c` (chunk-3dd963b4dcf8-00016-of-00037)

This chunk is part of SQLite’s amalgamation and spans the end of `vdbesort.c`, all of `vdbevtab.c`, `memjournal.c`, `walker.c`, large parts of `resolve.c`, and start of `expr.c`.

### 1) Sorter/PMA pipeline (`vdbesort.c` tail)
- **Purpose:** External sort implementation for VDBE: in-memory record accumulation, flush to PMA temp files, multi-way merge, incremental merge, and row iteration.
- **Key symbols:** `PmaReader`, `PmaWriter`, `MergeEngine`, `IncrMerger`, `VdbeSorter`, `SortSubtask`, `sqlite3VdbeSorterInit/Write/Rewind/Next/Rowkey/Compare/Reset/Close`.
- **Config gates:** `SQLITE_MAX_WORKER_THREADS`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_MAX_PMASZ`, `SQLITE_CONFIG_SMALL_MALLOC`, `SORTER_MAX_MERGE_COUNT`.
- **Dependencies:** VFS/file APIs (`sqlite3OsOpen/Read/Write/Fetch/Unfetch`), varint codecs, record unpack/compare (`sqlite3VdbeRecordUnpack/Compare`), threading (`sqlite3ThreadCreate/Join`), B-tree page size.
- **Integration role:** Core execution path for `ORDER BY`, temp indexes, and unique index build validation (`OP_SorterCompare` path).
- **Risks:** Complex thread/file handoff, subtle EOF/swap logic in incremental merges, memory-map fallback correctness, and comparator specialization assumptions (`TEXT BINARY`, integer serial types).

### 2) Bytecode inspection virtual tables (`vdbevtab.c`)
- **Purpose:** Implements `bytecode()` and `tables_used()` virtual tables for introspection of prepared statements.
- **Key symbols:** `bytecodevtab`, `bytecodevtab_cursor`, module callbacks (`xConnect/xBestIndex/xFilter/xNext/xColumn`), `sqlite3VdbeBytecodeVtabInit`.
- **Config gates:** `SQLITE_ENABLE_BYTECODE_VTAB`, `SQLITE_OMIT_VIRTUALTABLE`, optional `SQLITE_ENABLE_STMT_SCANSTATUS`.
- **Dependencies:** VDBE internals (`sqlite3VdbeNextOpcode`, opcode metadata, schema hash tables for table/index lookup).
- **Integration role:** Diagnostic/debug surface, not core query execution.
- **Risks:** Tight coupling to VDBE internal representation and schema internals; feature availability is compile-time dependent.

### 3) In-memory journal (`memjournal.c`)
- **Purpose:** Journal backend that buffers rollback journal data in memory and optionally spills to disk.
- **Key symbols:** `MemJournal`, `FileChunk`, `FilePoint`, `memjrnlRead/Write/Truncate/CreateFile`, `sqlite3JournalOpen`, `sqlite3JournalCreate`, `sqlite3JournalIsInMemory`.
- **Config behavior:** `nSpill==0` uses real VFS file immediately; `nSpill<0` always memory; `nSpill>0` memory-then-spill.
- **Dependencies:** VFS I/O methods, chunked linked-list buffering.
- **Integration role:** Used by `:memory:` DBs, `journal_mode=MEMORY`, statement journals, and atomic write flows.
- **Risks:** Read/write offset bookkeeping over chunk list, spill transition correctness, and truncate behavior under append-only assumptions.

### 4) AST walker utilities (`walker.c`)
- **Purpose:** Generic traversal framework for `Expr`/`Select` trees with callback-controlled pruning/abort.
- **Key symbols:** `sqlite3WalkExpr/ExprNN`, `sqlite3WalkExprList`, `sqlite3WalkSelect`, `sqlite3WalkSelectExpr/From`, `WRC_Continue/Prune/Abort`.
- **Config gates:** window-function traversal under `!SQLITE_OMIT_WINDOWFUNC`.
- **Dependencies:** Parser tree structures (`Expr`, `Select`, `Window`, `SrcList`).
- **Integration role:** Shared infrastructure used by resolver, analysis, rewrite, and validation passes.
- **Risks:** Callback contracts are strict; misuse of return codes can silently skip needed traversal.

### 5) Name resolution and semantic checks (`resolve.c`)
- **Purpose:** Resolve identifiers to columns/tables/registers, enforce context rules, validate functions/aggregates/windows, resolve `ORDER BY`/`GROUP BY`.
- **Key symbols:** `lookupName`, `resolveExprStep`, `resolveSelectStep`, `sqlite3ResolveExprNames`, `sqlite3ResolveSelectNames`, `resolveAlias`, `resolveCompoundOrderBy`.
- **Notable behaviors:** alias-in-WHERE compatibility extension, FULL JOIN `USING` coalesce handling, trigger `old/new`, UPSERT `excluded`, double-quoted string fallback policy.
- **Config gates:** many (`SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_UPSERT`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_ENABLE_UNKNOWN_SQL_FUNCTION`, etc.).
- **Dependencies:** walker framework, schema/source lists, function registry/auth hooks, window subsystem.
- **Integration role:** Critical semantic phase before planning/codegen.
- **Risks:** High-complexity ambiguity handling, legacy compatibility quirks (double-quoted identifiers as strings), and context-flag interactions (`NC_*`) that can change legality of syntax.

### 6) Expression core (start of `expr.c`)
- **Purpose:** Expression metadata and constructors/duplication/deletion utilities; affinity/collation/type inference; vector comparison codegen support.
- **Key symbols:** `sqlite3ExprAffinity`, `sqlite3ExprDataType`, `sqlite3ExprCollSeq`, `sqlite3ExprAlloc/PExpr/ExprDup/ExprDelete`, vector helpers, function expression builders.
- **Dependencies:** parser, VDBE codegen, collation registry, select/expr list duplication paths.
- **Integration role:** Foundation layer used everywhere from parsing through bytecode generation.
- **Risks:** Memory ownership and reduced-expression duplication paths are subtle; vector/subquery handling requires careful register/lifetime discipline.

### Study Notes
- Track lifecycle end-to-end for sorter: `Write -> FlushPMA -> Rewind -> SetupMerge -> Next`.
- Map `NC_*` flags in resolver to exact prohibitions (`CHECK`, partial index, generated columns, etc.).
- For debugging behavior differences, always check compile-time gates first (`SQLITE_MAX_WORKER_THREADS`, `SQLITE_ENABLE_BYTECODE_VTAB`, `SQLITE_OMIT_*`).

### Chunk 17: `chunk-3dd963b4dcf8-00017-of-00037`

## Chunk Research Notes (`sqlite3-binding.c`, bytes 4,194,304–4,456,448)

### Scope
This chunk spans the end of SQLite `expr.c` logic and the beginning of `alter.c` (within the amalgamated `sqlite3-binding.c`). It includes core expression analysis/codegen paths and early ALTER TABLE rename/add-column machinery.

### Purpose
- Implements expression-tree normalization, constness analysis, and semantic checks.
- Generates VDBE bytecode for scalar/vector expressions, comparisons, `IN`, subqueries, CASE, functions, aggregates, and boolean branching.
- Optimizes `IN (...)` by reusing existing indexes/tables or materializing ephemeral RHS tables.
- Provides planner-facing implication/nonnull/coverage checks used for join and predicate optimizations.
- Starts ALTER TABLE support: table/column rename and add-column rewrite/validation pipeline.

### Important Symbols and Configuration
- Key expression/codegen functions: `sqlite3ExprCodeTarget`, `sqlite3ExprIfTrue`, `sqlite3ExprIfFalse`, `sqlite3ExprCodeIN`, `sqlite3FindInIndex`, `sqlite3CodeRhsOfIN`, `sqlite3CodeSubselect`, `sqlite3ExprCompare`, `sqlite3ExprImpliesExpr`.
- Aggregate analysis path: `analyzeAggregate`, `findOrCreateAggInfoColumn`, `sqlite3ExprAnalyzeAggregates`.
- Register allocator utilities: `sqlite3GetTempReg`, `sqlite3ReleaseTempReg`, `sqlite3GetTempRange`, `sqlite3ClearTempRegCache`.
- ALTER entry points shown: `sqlite3AlterRenameTable`, `sqlite3AlterBeginAddColumn`, `sqlite3AlterFinishAddColumn`, `sqlite3AlterRenameColumn`, plus rename-token mapping helpers.
- Feature gates heavily shape behavior: `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_OMIT_ALTERTABLE`, `SQLITE_OMIT_VIRTUALTABLE`.

### Dependencies and Integration Role
- Tight coupling with parser/planner/codegen structs: `Parse`, `Expr`, `ExprList`, `Walker`, `Select`, `SrcList`, `Table`, `Index`, `AggInfo`, `Vdbe`.
- Emits VM ops (`OP_*`) and relies on expression flags (`EP_*`) and join flags (`JT_*`) for correctness.
- ALTER flow uses nested SQL rewrites (`sqlite3NestedParse`) and schema reload/verification routines to keep catalog text and parsed schema consistent.

### Risks and Hotspots
- Correctness-critical conservative analysis: implication/constness/nonnull checks must avoid false positives.
- `IN` optimization path is complex (affinity/collation/vector order/null semantics); subtle regressions can change query results.
- Subroutine/materialization reuse for RHS and subselects is stateful (`EP_Subrtn`, signatures, registers).
- Rename-token remapping and SQL text surgery are fragile; parse/token mismatch can corrupt schema SQL.
- Temporary register cache discipline is essential around subroutines to avoid register aliasing bugs.

### Study Notes
- Best trace for `IN`: `sqlite3ExprCodeIN` → `sqlite3FindInIndex` → `sqlite3CodeRhsOfIN`.
- Best trace for boolean codegen: `sqlite3ExprCodeTarget` with `sqlite3ExprIfTrue/False`.
- Best trace for ALTER rename: parse SQL into AST, collect rename tokens via walkers, rewrite SQL text, reload schema, re-validate.
- This chunk ends mid-`renameTableFunc`; full rename-table rewrite logic continues in the next chunk.

### Chunk 18: `chunk-3dd963b4dcf8-00018-of-00037`

## CHUNK `chunk-3dd963b4dcf8-00018-of-00037` (partial of `sqlite3-binding.c`)

### Scope in this chunk
This byte range spans the tail of `alter.c`, then major parts of `analyze.c`, `attach.c`, `auth.c`, and early/mid `build.c` inside the SQLite amalgamation.

### Purpose
This slice implements core schema-changing and metadata workflows:

- `ALTER TABLE` rewrite/validation internals (rename, drop column/constraint, set/add constraints).
- `ANALYZE` statistics collection (`sqlite_stat1`, optionally `sqlite_stat4`) and loading into planner structures.
- `ATTACH`/`DETACH` database management.
- Authorization hook plumbing (`sqlite3_set_authorizer` and compile-time checks during parse).
- Parser/build-time schema object creation/drop/fix-up and VDBE finalization.

### Important symbols and configuration knobs
- ALTER internals:
  - `renameQuotefixFunc`, `renameTableTest`, `dropColumnFunc`
  - `sqlite3AlterDropColumn`, `sqlite3AlterDropConstraint`, `sqlite3AlterSetNotNull`, `sqlite3AlterAddConstraint`
  - token surgery helpers: `getConstraintToken`, `getConstraint`, `quotedCompare`, `skipCreateTable`
  - internal functions registered by `sqlite3AlterFunctions()`: `sqlite_drop_column`, `sqlite_drop_constraint`, `sqlite_add_constraint`, etc.
- ANALYZE internals:
  - `openStatTable`, `analyzeOneTable`, `analyzeDatabase`, `sqlite3Analyze`
  - accumulator pipeline: `stat_init` / `stat_push` / `stat_get` (`StatAccum`, `StatSample`)
  - load path: `decodeIntArray`, `analysisLoader`, `sqlite3AnalysisLoad`, `loadStat4`
- ATTACH/DETACH:
  - `attachFunc`, `detachFunc`, `codeAttach`, `sqlite3Attach`, `sqlite3Detach`
- Authorization:
  - `sqlite3_set_authorizer`, `sqlite3AuthReadCol`, `sqlite3AuthRead`, `sqlite3AuthCheck`, auth context push/pop
- Build/parser plumbing:
  - table/index lookup: `sqlite3FindTable`, `sqlite3LocateTable`, `sqlite3FindIndex`
  - DDL assembly: `sqlite3StartTable`, `sqlite3AddColumn`, `sqlite3AddPrimaryKey`, `sqlite3EndTable`, `sqlite3DropTable`
  - without-rowid conversion: `convertToWithoutRowidTable`
  - statement finalization: `sqlite3FinishCoding`, `sqlite3NestedParse`

Compile-time gates seen here include `SQLITE_ALTER_TABLE`, `SQLITE_ENABLE_STAT4`, `SQLITE_OMIT_*` feature strips, `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_COSTMULT`, `SQLITE_ENABLE_GENERATED_COLUMNS`, `SQLITE_OMIT_AUTHORIZATION`, etc.

### Dependencies and integration role
- Heavy coupling to parser/AST (`Parse`, `Expr`, `Select`, `Trigger`, `SrcList`), schema structs (`Table`, `Index`, `Schema`), and VDBE opcode generation.
- ALTER logic uses internal SQL UDFs + `sqlite3NestedParse()` to rewrite `sqlite_schema` text, then reload/retest schema.
- ANALYZE writes and later reads `sqlite_stat*`; planner estimates (`aiRowLogEst`, STAT4 samples) are updated from these tables.
- ATTACH/DETACH integrates VFS/Btree open/close, schema re-init, and statement expiration.
- Authorization hooks are consulted during parse/compile paths (unless explicitly suppressed for internal operations).

### Risks / sharp edges
- SQL text surgery (`dropConstraintFunc`, `dropColumnFunc`) is tokenizer-driven and sensitive to malformed/corrupt DDL text.
- Multiple paths intentionally disable auth callbacks (`db->xAuth = 0`) for internal parsing/rewrites; this is necessary but security-sensitive.
- `writable_schema` mode can suppress hard failures and return original SQL, potentially masking schema issues.
- STAT4 sampling/allocation paths are memory-intensive and complex; mistakes affect planner quality and stability.
- Many routines rely on schema mutex/Btree lock invariants; misuse can cause subtle corruption/race bugs.

### Study notes
- Follow ALTER execution chain: parser entry (`sqlite3Alter*`) -> internal UDF rewrite -> `renameReloadSchema`/`renameTestSchema`.
- For planner behavior, trace `stat_push` accumulation and `stat_get` outputs into `sqlite_stat1/stat4`.
- For connection state changes, trace `codeAttach` -> `attachFunc`/`detachFunc` and subsequent schema reset/reload paths.
- `build.c` in this range is foundational: most higher-level DDL features eventually pass through these helpers.

### Chunk 19: `chunk-3dd963b4dcf8-00019-of-00037`

## Chunk Notes: `sqlite3-binding.c` (build/callback/delete/func/fkey sections)

**Scope in this chunk**
- This slice of the SQLite amalgamation covers:
  - End of `build.c` (index creation/rebuild/drop, schema/transaction prep, CTE helpers)
  - `callback.c` (collation + function lookup/registration + schema object lifecycle)
  - Start of `delete.c` (DELETE codegen, read-only checks, row/index delete helpers)
  - Large part of `func.c` (core scalar/aggregate/window SQL functions and registration)
  - Start of `fkey.c` (foreign key enforcement model + parent-index lookup/check scaffolding)

### Purpose
- Implements core compiler/runtime plumbing for:
  - DDL index lifecycle (`CREATE INDEX`, `DROP INDEX`, `REINDEX`)
  - FROM-clause/source-list AST management
  - Transaction/savepoint opcode emission
  - Collation and SQL function resolution/registration
  - DELETE statement VDBE generation (including triggers/FK/view/one-pass paths)
  - Built-in SQL function implementations (string/numeric/pattern/aggregate/window)
  - Foreign-key validation strategy (immediate vs deferred)

### Important symbols and configuration
- Index lifecycle and planner metadata:
  - `sqlite3CreateIndex`, `sqlite3RefillIndex`, `sqlite3DropIndex`
  - `sqlite3AllocateIndexObject`, `sqlite3DefaultRowEst`, `sqlite3KeyInfoOfIndex`
- Source-list and parser AST utilities:
  - `sqlite3SrcList*`, `sqlite3IdList*`, `sqlite3SrcItemAttachSubquery`
- Transaction/schema control:
  - `sqlite3BeginTransaction`, `sqlite3EndTransaction`, `sqlite3Savepoint`
  - `sqlite3BeginWriteOperation`, `sqlite3MultiWrite`, `sqlite3MayAbort`
  - `sqlite3CodeVerifySchema*`, `sqlite3OpenTempDatabase`
- DELETE codegen path:
  - `sqlite3DeleteFrom`, `sqlite3GenerateRowDelete`, `sqlite3GenerateRowIndexDelete`, `sqlite3GenerateIndexKey`
- Function/collation infrastructure:
  - `sqlite3FindCollSeq`, `sqlite3GetCollSeq`, `sqlite3LocateCollSeq`
  - `sqlite3FindFunction`, `sqlite3RegisterBuiltinFunctions`, `sqlite3RegisterLikeFunctions`
- FK subsystem entry points:
  - `sqlite3FkLocateIndex`, `fkLookupParent` (and `fkScanChildren` begins but is truncated)

- Key compile-time gates seen repeatedly:
  - `SQLITE_OMIT_*` (e.g. `FOREIGN_KEY`, `TRIGGER`, `VIEW`, `REINDEX`, `CTE`, `LOAD_EXTENSION`)
  - `SQLITE_ENABLE_*` (e.g. `UPDATE_DELETE_LIMIT`, `WINDOWFUNC`, `MATH_FUNCTIONS`, `PERCENTILE`, `FILESTAT`)
  - Behavior toggles: `SQLITE_CASE_SENSITIVE_LIKE`, `SQLITE_LIKE_DOESNT_MATCH_BLOBS`

### Dependencies
- Heavy coupling to SQLite internals:
  - Parser/AST (`Parse`, `Expr`, `SrcList`, `With`, `Cte`)
  - Schema/catalog (`Table`, `Index`, `Schema`, hash tables)
  - VDBE opcode layer (`sqlite3VdbeAddOp*`, `OP_*` instructions)
  - Storage/pager (`Btree`, `Pager`, `sqlite3_file`, VFS hooks)
- Cross-module expectations:
  - Collation/function registries influence planning and execution semantics.
  - FK/delete/index codegen relies on consistent cursor/register contracts.

### Integration role in the vendored project
- This vendored file is the embedded SQLite engine used by `go-sqlite3`; it is foundational runtime code, not app-specific logic.
- Any behavior in SQL parsing/planning/execution, DDL, constraints, or built-in SQL functions in the consuming project ultimately flows through these routines.

### Risks and sharp edges
- Very high complexity and macro-gated branching; behavior varies significantly by build flags.
- FK deferred-counter model is explicitly documented with known limitations (diagnostic ambiguity, sensitivity to pre-existing violations).
- Delete/index codegen has fragile register/cursor and one-pass optimizations; trigger/FK/view interactions are easy regression points.
- Missing collations can mark indexes `bNoQuery`, altering planner behavior until schema reload.
- Pattern matching (`LIKE/GLOB`) can degrade; guard exists via pattern-length limit.
- Some window/percentile paths trade algorithmic optimality for simplicity (notably inverse/window maintenance costs).

### Study notes
- Read this chunk as “compiler + runtime glue,” not isolated helpers.
- Good trace points:
  - DDL: `sqlite3CreateIndex` → `sqlite3RefillIndex`
  - DML delete: `sqlite3DeleteFrom` → `sqlite3GenerateRowDelete`/`sqlite3GenerateRowIndexDelete`
  - Function resolution: `sqlite3FindFunction` + `matchQuality`
  - Collation resolution: `sqlite3LocateCollSeq` → `sqlite3GetCollSeq`
- Chunk ends mid-`fkScanChildren`; full FK child-scan behavior is incomplete in this excerpt and needs next chunk for full control flow.

### Chunk 20: `chunk-3dd963b4dcf8-00020-of-00037`

## Chunk `chunk-3dd963b4dcf8-00020-of-00037` (from `sqlite3-binding.c`)

### 1) Foreign-key enforcement and action machinery (`fkey.c` tail)
- Purpose: Generates VDBE bytecode for FK checks/counters on INSERT/UPDATE/DELETE, builds FK action triggers (CASCADE/SET NULL/SET DEFAULT/RESTRICT), and manages FK trigger cache/lifecycle.
- Important symbols/configuration: `sqlite3FkCheck`, `sqlite3FkActions`, `fkScanChildren`, `fkLookupParent`, `fkActionTrigger`, `sqlite3FkRequired`, `sqlite3FkOldmask`, `sqlite3FkDropTable`, `sqlite3FkDelete`; flags `SQLITE_ForeignKeys`, `SQLITE_DeferFKs`, `SQLITE_FkNoAction`; actions `OE_*`; opcodes `OP_FkCounter`, `OP_FkIfZero`.
- Dependencies/integration role: Tightly coupled to parser/codegen (`Parse`, `Expr`, `SrcList`, `WhereBegin/End`), trigger subsystem, and DML paths (especially `INSERT`/`UPDATE`/`DELETE` compile flow).
- Risks: Self-referential FK handling and deferred/immediate counters are error-prone; trigger cache invalidation on schema change must be correct; behavior differs under `disableTriggers` (drop-table path) and authorization callbacks (`SQLITE_IGNORE`).
- Study notes: Track control flow for one UPDATE through `sqlite3FkRequired` -> `sqlite3FkCheck` -> `fkScanChildren`/action triggers; compare deferred vs immediate branches.

### 2) INSERT pipeline, constraints, generated columns, autoincrement, xfer-opt (`insert.c` large span)
- Purpose: Main INSERT compiler (`sqlite3Insert`) plus helper routines for opening tables/cursors, applying affinity/type checks, generated column computation, autoincrement bookkeeping, constraint checking, and final writes.
- Important symbols/configuration:  
  `sqlite3Insert`, `sqlite3GenerateConstraintChecks`, `sqlite3CompleteInsertion`, `sqlite3OpenTableAndIndices`, `sqlite3TableAffinity`, `sqlite3ComputeGeneratedColumns`, `sqlite3AutoincrementBegin/End`, `sqlite3MultiValues`, `xferOptimization`; flags/macros `TF_Strict`, `TF_HasGenerated`, `COLFLAG_*`, `OPFLAG_*`, `SQLITE_RecTriggers`, `SQLITE_ForeignKeys`, `SQLITE_CountRows`, `SQLITE_OMIT_*`.
- Dependencies/integration role: Central DML codegen hub integrating select engine (co-routines/temp table), trigger engine, FK checker, upsert logic, index subsystem, and VDBE opcode emission.
- Risks: Very high branch complexity (UPSERT + REPLACE + triggers + FK + WITHOUT ROWID); two-pass NOT NULL/generated-column interactions can regress subtly; uniqueness recheck after replace-triggers is delicate; xfer optimization correctness depends on strict schema/index compatibility checks.
- Study notes:  
  1. Read `sqlite3Insert` in template order (single-row, xfer-opt, coroutine direct, coroutine+temp).  
  2. Then follow `sqlite3GenerateConstraintChecks` conflict-order rules (`OE_Update` before others, `OE_Replace` last).  
  3. Validate where affinity/type-check is applied vs where records are materialized.

### 3) Legacy convenience API (`legacy.c`)
- Purpose: Implements `sqlite3_exec` wrapper over prepare/step/finalize loop with callback dispatch and error-message allocation.
- Important symbols/configuration: `sqlite3_exec`, `sqlite3_prepare_v2`, `sqlite3_step`, `sqlite3VdbeFinalize`, `sqlite3ApiExit`, `SQLITE_NullCallback`.
- Dependencies/integration role: Public API facade; bridges SQL text execution to statement engine while preserving legacy callback behavior.
- Risks: Callback abort semantics (`return non-zero -> SQLITE_ABORT`) and OOM paths (`column_text` conversion) are key behavior points.
- Study notes: Confirm ownership/lifetime of `azCols`/`pzErrMsg` and finalize paths on both normal and abort exits.

### 4) Extension loading and extension ABI table (`loadext.c` + `sqlite3ext.h` excerpt)
- Purpose: Defines extension-facing API jump table (`sqlite3_api_routines`), dynamic loader (`sqlite3LoadExtension`), enable/disable controls, and auto-extension registration/cancellation/reset/autoload.
- Important symbols/configuration: `sqlite3Apis`, `sqlite3_load_extension`, `sqlite3_enable_load_extension`, `sqlite3_auto_extension`, `sqlite3_cancel_auto_extension`, `sqlite3_reset_auto_extension`; compile guards `SQLITE_OMIT_LOAD_EXTENSION`, `SQLITE_CORE`, many `SQLITE_OMIT_*` pointer-null substitutions.
- Dependencies/integration role: Connects runtime VFS dynamic loader (`sqlite3OsDlOpen/DlSym/DlClose`) to stable extension ABI; used by both explicit and automatic extension loading.
- Risks: Security-sensitive feature (disabled by default unless enabled); entry-point name fallback logic is complex; ABI compatibility depends on append-only ordering in `sqlite3_api_routines`.
- Study notes: Focus on two invariants: load authorization flags (`SQLITE_LoadExtension`) and API-table backward compatibility contract.

### 5) PRAGMA registry table generation start (`pragma.c` + generated `pragma.h` excerpt)
- Purpose: Enumerates pragma types, flags, result-column metadata, and static pragma name table used for lookup/dispatch.
- Important symbols/configuration: `PragTyp_*`, `PragFlg_*`, `pragCName[]`, `aPragmaName[]`; build-time feature gating via many `#if !defined(SQLITE_OMIT_...)`.
- Dependencies/integration role: Feeds pragma command parser/executor with compact metadata-driven dispatch behavior.
- Risks: Table is auto-generated; manual edits are unsafe; compile-time feature combinations can remove pragma handlers unexpectedly.
- Study notes: Treat `pragma.h` as generated artifact from `tool/mkpragmatab.tcl`; debugging pragma availability should start from compile flags and generated entries.

### Chunk 21: `chunk-3dd963b4dcf8-00021-of-00037`

## `sqlite3-binding.c` (chunk `5242880-5505024`) — PRAGMA/Prepare/Select core paths

### Purpose
This chunk is a high-impact core slice of SQLite’s amalgamation implementing:
- `PRAGMA` parsing/execution (`sqlite3Pragma`) plus pragma virtual-table exposure (`pragma_*` eponymous vtabs).
- Schema/bootstrap and statement compilation pipeline (`sqlite3Init*`, `sqlite3Prepare*`, `sqlite3LockAndPrepare`, `sqlite3Reprepare`).
- Early SELECT planning/execution machinery (`DistinctCtx`, `SortCtx`, join normalization, sorter/distinct pipelines, compound/recursive SELECT handling start).

### Important symbols and configuration
- `SQLITE_DEFAULT_OPTIMIZE_LIMIT` (default `2000`): caps `ANALYZE` work during `PRAGMA optimize` when mask bit `0x10` is active.
- Parse helpers: `getSafetyLevel`, `sqlite3GetBoolean`, `getLockingMode`, `getAutoVacuum`, `getTempStore`.
- PRAGMA dispatch core: `pragmaLocate`, `setPragmaResultColumnNames`, `returnSingleInt`, `returnSingleText`, big `switch(pPragma->ePragTyp)`.
- Safety/flags: `setAllPagerFlags`, defensive checks blocking risky modes (`journal_mode=OFF`, `schema_version` writes in defensive mode).
- Integrity infrastructure: `integrityCheckResultRow`, `tableSkipIntegrityCheck`, large `PragTyp_INTEGRITY_CHECK` VDBE program generator.
- Prepare pipeline: `sqlite3Prepare`, `sqlite3LockAndPrepare`, `sqlite3Prepare16`, `sqlite3Reprepare`, `schemaIsValid`.
- Select execution scaffolding: `sqlite3ProcessJoin`, `selectInnerLoop`, `pushOntoSorter`, `codeDistinct`, `generateSortTail`, compound-select helpers.
- Heavy compile-time feature gates: `SQLITE_OMIT_PRAGMA`, `SQLITE_OMIT_PAGER_PRAGMAS`, `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_WAL`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_SORTER_REFERENCES`, `SQLITE_ENABLE_COLUMN_METADATA`, etc.

### Dependencies
- Deeply coupled to core internals: `Parse`, `Vdbe`, `Btree`, `Pager`, `Schema`, `Table`, `Index`, `Expr`, `Select`, `sqlite3_file_control`.
- Emits low-level opcodes (`OP_*`) rather than executing behavior directly; runtime behavior depends on VDBE engine.
- Uses global/static SQLite state in places (`sqlite3_temp_directory`, mutex-protected temp-dir settings, connection flags).

### Integration role
- This is the control plane between SQL text and executable VM bytecode.
- PRAGMA path configures durability, cache, mmap, WAL, schema headers, diagnostics, and optimization behavior at connection/database scope.
- Prepare path enforces schema consistency and retry/reprepare semantics under schema churn/locking.
- Select path starts the relational execution plan lowering (join rewrite, DISTINCT/order handling, recursive CTE and compound select orchestration).

### Risks and sharp edges
- Behavior is highly build-configuration dependent; omitted features alter SQL surface and side effects.
- PRAGMA side effects can be global or cross-schema (`locking_mode`, `cache_spill`, temp/data directory), with transactional restrictions.
- Integrity check and optimize can be expensive on large schemas; runtime capped partly by analysis-limit logic.
- Defensive-mode branches prevent dangerous operations; disabling defensive protections in embeddings increases corruption risk.
- Complex VDBE-generation branches (especially joins, DISTINCT/sorter refs, recursive/compound SELECT) are regression-prone with subtle semantic constraints.

### Study notes
- Read this chunk as three modules: `pragma.c` tail, `prepare.c` core, `select.c` prologue.
- Track dataflow as: SQL text → parser structures → VDBE op emission (`sqlite3VdbeAddOp*`) → runtime.
- For PRAGMA analysis, follow `pragmaLocate` + `ePragTyp` cases and note mask/flag semantics.
- For correctness debugging, prioritize schema init/validation (`sqlite3InitOne`, `schemaIsValid`) and join rewrite (`sqlite3ProcessJoin`) paths.

### Chunk 22: `chunk-3dd963b4dcf8-00022-of-00037`

### Chunk Notes: `sqlite3-binding.c` (select/table/trigger segment)
Source: [sqlite3-binding.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c)

**Purpose in this chunk**
- Implements core `SELECT` codegen and optimizer passes (`select.c` portion), then begins legacy result API helpers (`table.c`) and trigger lifecycle logic (`trigger.c`).
- This is a high-centrality compiler/runtime path: AST rewrite, semantic safety checks, VDBE opcode emission, and trigger object creation/deletion.

**Important symbols and configuration**
- Core select/codegen entry points: `sqlite3Select()`, `sqlite3SelectPrep()`, `selectExpander()`, `flattenSubquery()`, `pushDownWhereTerms()`, `propagateConstants()`, `multiSelectByMerge()`, `generateOutputSubroutine()`.
- Aggregate pipeline: `analyzeAggFuncArgs()`, `assignAggregateRegisters()`, `resetAccumulator()`, `updateAccumulator()`, `finalizeAggFunctions()`, `minMaxQuery()`, `isSimpleCount()`.
- Rewrite/normalization helpers: `substExpr*()` (`SubstContext`), `renumberCursors*()`, `recomputeColumnsUsed()`, `havingToWhere()`, `existsToJoin()`, `countOfViewOptimization()`.
- CTE resolution stack: `searchWith()`, `sqlite3WithPush()`, `resolveFromTermToCte()`, `sqlite3SelectPopWith()`.
- Compile-time feature gates heavily shape behavior: `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_CTE`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_OMIT_COMPOUND_SELECT`, `SQLITE_ENABLE_NULL_TRIM`, `SQLITE_ALLOW_ROWID_IN_VIEW`, `SQLITE_OMIT_GET_TABLE`, `SQLITE_OMIT_TRIGGER`.
- Runtime optimization gates: `OptimizationEnabled/Disabled(...)` flags such as `SQLITE_QueryFlattener`, `SQLITE_PushDown`, `SQLITE_Coroutines`, `SQLITE_BalancedMerge`, `SQLITE_CountOfView`, `SQLITE_PropagateConst`.

**Dependencies and integration role**
- Tight coupling to VDBE bytecode layer (`sqlite3VdbeAddOp*`, `OP_*`, coroutine ops, sorter ops, aggregate ops).
- Depends on planner APIs (`sqlite3WhereBegin/End`, distinct/ordering metadata).
- Uses parser/schema/auth layers (`Parse`, `Table`, `SrcList`, `Select`, `Expr`, `sqlite3AuthCheck`, schema hashes).
- Trigger code integrates DDL parsing, schema catalog writes (`sqlite_schema`), and runtime trigger lists (including TEMP schema and RETURNING trigger handling).
- `sqlite3_get_table()` wraps `sqlite3_exec()` with callback-based full materialization into a `char**` table.

**Risks / correctness-sensitive areas**
- Subquery flattening and predicate pushdown have many restrictions; relaxing wrong conditions risks semantic bugs (especially LEFT/RIGHT/FULL joins, recursive CTEs, window partitions).
- Cursor renumbering/substitution logic is fragile; incorrect mapping can misbind columns or ON-clause references.
- Aggregate optimizations (min/max, distinct, ORDER BY aggregates) rely on nuanced affinity/collation behavior.
- `sqlite3_get_table()` is memory-heavy and copies entire result sets; potential OOM/perf issues on large queries.
- Trigger creation/drop paths must keep schema hashes, auth checks, and cleanup in sync; TEMP/orphan trigger behavior is explicitly guarded.
- Chunk ends mid-function (`codeReturningTrigger`), so RETURNING codegen flow is partial in this view.

**Study notes**
- The `tag-select-xxxx` comments in `sqlite3Select()` are the best roadmap for tracing end-to-end compilation stages.
- For understanding query rewrite safety, focus on restriction blocks in `flattenSubquery()` and `pushDownWhereTerms()`.
- For runtime behavior, follow emitted opcode patterns in `generateOutputSubroutine()`, `multiSelectByMerge()`, and aggregate routines.

### Chunk 23: `chunk-3dd963b4dcf8-00023-of-00037`

## Chunk Research Notes (`sqlite3-binding.c`, partial)

### Scope
This chunk spans multiple amalgamated SQLite modules inside one C file: tail of `trigger.c`, most of `update.c`, all of `upsert.c`, most of `vacuum.c`, large parts of `vtab.c`, and start of `wherecode.c` plus embedded `whereInt.h`.

### Trigger codegen (`trigger.c` tail)
- **Purpose:** Build and cache trigger subprograms (`SubProgram`) and emit `OP_Program` calls for row triggers, including RETURNING-trigger support.
- **Key symbols:** `codeTriggerProgram`, `codeRowTrigger`, `getRowTrigger`, `sqlite3CodeRowTrigger`, `sqlite3TriggerColmask`, `codeReturningTrigger`.
- **Dependencies:** VDBE opcode builders (`sqlite3VdbeAddOp*`), name resolution (`sqlite3ResolveExprNames`), expression duplication/deletion, parser state (`Parse`, `NameContext`), trigger metadata (`Trigger`, `TriggerPrg`).
- **Integration role:** Central dispatch between DML operations and trigger VM subprogram execution; also computes old/new column masks for optimization in UPDATE/DELETE paths.
- **Risks:** Recursive trigger behavior depends on `SQLITE_RecTriggers`; subtle error transfer between sub-parse and top parse; RETURNING path tightly coupled to register/cursor allocations.

### UPDATE engine (`update.c`)
- **Purpose:** Full UPDATE compilation pipeline for rowid tables, WITHOUT ROWID tables, views, UPDATE-FROM, triggers, FK checks, constraint handling, and virtual tables.
- **Key symbols:** `sqlite3Update`, `updateFromSelect`, `sqlite3ColumnDefault`, `indexColumnIsBeingUpdated`, `indexWhereClauseMightChange`, `updateVirtualTable`.
- **Dependencies:** WHERE planner (`sqlite3WhereBegin/End`), trigger APIs, FK APIs, index maintenance (`sqlite3GenerateRowIndexDelete`, `sqlite3CompleteInsertion`), generated column computation, VDBE opcode emission.
- **Config flags affecting behavior:**  
  `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_ENABLE_PREUPDATE_HOOK`.
- **Integration role:** Core DML path; coordinates planner output, row materialization, trigger invocation order (BEFORE/AFTER), FK validation/actions, and row-change accounting.
- **Risks:**  
  - Complex one-pass vs two-pass logic can regress correctness/perf if cursor assumptions break.  
  - BEFORE triggers can mutate/delete current row; reload logic is subtle.  
  - UPDATE-FROM and view paths rely on ephemeral tables and column offsets, easy to break in refactors.  
  - Index-update optimization (`aToOpen`, `aXRef`) must avoid false negatives to prevent corruption.

### UPSERT support (`upsert.c`)
- **Purpose:** Manage `Upsert` objects, match conflict targets to unique constraints/indexes, and route DO UPDATE execution.
- **Key symbols:** `sqlite3UpsertAnalyzeTarget`, `sqlite3UpsertOfIndex`, `sqlite3UpsertDoUpdate`, `sqlite3UpsertNextIsIPK`.
- **Dependencies:** expression compare/resolve, index metadata (including partial/expression indexes), `sqlite3Update` reuse for DO UPDATE path.
- **Integration role:** Bridges INSERT conflict detection with UPDATE machinery, including cursor realignment to conflicting row.
- **Risks:** Duplicate ON CONFLICT clauses are intentionally tolerated (`isDup`) for compatibility; conflict-target matching with collations/expressions is fragile and correctness-critical.

### VACUUM (`vacuum.c`)
- **Purpose:** Implement `VACUUM` / `VACUUM INTO` by attaching temp DB, copying schema/data, copying metadata, and replacing/committing.
- **Key symbols:** `sqlite3Vacuum`, `sqlite3RunVacuum`, helpers `execSql`, `execSqlF`.
- **Dependencies:** B-tree/pager layer (`sqlite3Btree*`, pager flags), SQL execution recursion, schema reset, transaction control.
- **Security/behavior controls:** Restricts recursively executed SQL from schema rows to `CREATE*`/`INSERT*` prefixes to mitigate schema-corruption attack vectors.
- **Integration role:** Storage maintenance path interacting with low-level pager and schema internals rather than planner.
- **Risks:** High I/O and temp-space demands; many state saves/restores (`db->flags`, trace, openFlags) must remain balanced; error paths must detach/cleanup safely.

### Virtual table framework (`vtab.c`)
- **Purpose:** Module registration/lifecycle, vtable construction (`xCreate`/`xConnect`), schema declaration (`sqlite3_declare_vtab`), transaction hooks (`xBegin/xSync/xCommit/xRollback`), savepoints, and function overloading.
- **Key symbols:** `sqlite3VtabCreateModule`, `vtabCallConstructor`, `sqlite3VtabCallConnect/Create/Destroy`, `sqlite3_vtab_config`, `sqlite3VtabBegin`, `sqlite3VtabSavepoint`, `sqlite3VtabOverloadFunction`.
- **Dependencies:** module hash (`db->aModule`), parser APIs, schema/table structs, mutex discipline, reference counting (`sqlite3VtabLock/Unlock`).
- **Integration role:** Main extension boundary for virtual tables and associated planner/runtime callbacks.
- **Risks:** Refcount and disconnect-defer semantics are subtle; misuse of `sqlite3_declare_vtab` context can corrupt state; transaction callback ordering (`aVTrans`) is correctness-sensitive.

### WHERE internals and codegen (`whereInt.h` + `wherecode.c` start)
- **Purpose:** Defines core planner/codegen structs and flags (`WhereInfo`, `WhereLoop`, `WhereTerm`, etc.) and starts loop-code generation helpers.
- **Key symbols/macros:** `WO_*`, `WHERE_*`, `WhereLevel`, `WhereLoop`, `sqlite3WhereCodeOneLoopStart`, `codeEqualityTerm`, `codeAllEqualityTerms`, `codeDeferredSeek`, `codeCursorHint`.
- **Dependencies:** VDBE opcodes, expression analyzer, index metadata, virtual table loop metadata.
- **Integration role:** Central representation for join planning and WHERE loop bytecode generation, used by SELECT/UPDATE/DELETE.
- **Risks:** Bitmask/table-count constraints (`Bitmask` width) limit join complexity; many micro-optimizations (IN early-out, seek-scan, LIKE range fixups, bloom filters, deferred seek) are easy to destabilize.

### Study notes
- Trace full UPDATE execution by following: `sqlite3Update` -> trigger masks (`sqlite3TriggerColmask`) -> constraint/FK checks -> trigger calls.
- For virtual table behavior, map lifecycle: module registration -> constructor context (`VtabCtx`) -> transaction callbacks via `aVTrans`.
- For planner internals, start with `WhereLoop.wsFlags` and `WhereLevel` fields; most codegen branches key off these flags.
- This chunk ends mid-`wherecode.c` OR-optimization commentary, so loop-finalization details are incomplete here.

### Chunk 24: `chunk-3dd963b4dcf8-00024-of-00037`

## Chunk Notes: `sqlite3-binding.c` (wherecode/whereexpr/where sections)

### Purpose
This chunk covers core SQLite query-planner internals for `WHERE` processing:
- Code generation for complex scan loops (notably `OR` and `RIGHT/LEFT JOIN` paths).
- Expression/term analysis that rewrites `WHERE` terms into optimizer-friendly virtual terms.
- Index loop construction and cost estimation (btree, auto-index, skip-scan, STAT4-guided range/equality estimates).
- Virtual-table constraint packaging for `xBestIndex`.

### Important symbols and configuration
- Loop/codegen entry points and helpers:
  - `sqlite3WhereRightJoinLoop()`, OR-subclause loop code, duplicate elimination via `RowSet`/ephemeral PK index.
- Term analysis and rewrites:
  - `exprAnalyze()`, `exprAnalyzeOrTerm()`, `whereClauseInsert()`, `whereCombineDisjuncts()`.
  - Rewrites include `BETWEEN` expansion, OR→IN transformation, vector comparison slicing, LIKE range constraints, transitive equality terms.
- Planner scanning/matching:
  - `whereScanInit()/whereScanNext()`, `sqlite3WhereFindTerm()`, equivalence propagation via `WO_EQUIV`.
- Costing/plan construction:
  - `whereLoopAddBtree()`, `whereLoopAddBtreeIndex()`, `whereRangeScanEst()`, `whereLoopOutputAdjust()`.
  - Auto-index builder: `constructAutomaticIndex()`.
- Virtual table integration:
  - `allocateIndexInfo()`, `vtabBestIndex()`, `freeIndexInfo()`.
- Key flags/macros visible in this chunk:
  - Feature gates: `SQLITE_OMIT_OR_OPTIMIZATION`, `SQLITE_OMIT_LIKE_OPTIMIZATION`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_STAT4`, `SQLITE_ENABLE_STMT_SCANSTATUS`.
  - Term/loop flags: `TERM_*`, `WO_*`, `WHERE_*`, join flags `JT_*`, expr flags `EP_*`.

### Dependencies and integration role
- Depends on parser/AST (`Expr`, `ExprList`, `Select`), schema objects (`Table`, `Index`), and VDBE bytecode emission APIs.
- This is the bridge between SQL semantic constraints and executable scan strategy:
  - Analyzes predicates.
  - Chooses/constructs loops and indexes.
  - Emits bytecode and planner metadata (`EXPLAIN`, scanstatus).
- Integrated tightly with collation/affinity logic and virtual table API contracts (`sqlite3_index_info`, `xBestIndex`).

### Risks and correctness-sensitive areas
- High risk of semantic regressions around:
  - Outer join constraint timing/eligibility (`EP_OuterON`/`EP_InnerON`, `JT_RIGHT/JT_LEFT/JT_LTORJ`).
  - OR optimizations with duplicate suppression (rowid vs WITHOUT ROWID PK handling).
  - Expression rewrites that must preserve NULL/collation/affinity behavior.
  - LIKE optimization edge cases (wildcards, UTF handling, numeric-looking prefixes, bound parameters).
- Performance-risk areas:
  - Heuristic constants in cost model (`nOut`, skip-scan thresholds, LIKE pattern penalties).
  - Auto-index and Bloom-filter decisions can strongly affect runtime behavior.

### Study notes
- Read in this order for clarity:
  1. `exprAnalyze()` + helper rewrites (term normalization).
  2. `whereScan*` and `sqlite3WhereFindTerm()` (constraint discovery).
  3. `whereLoopAddBtree*` + range/equality estimators (plan generation/scoring).
  4. `constructAutomaticIndex()` and virtual table path (`allocateIndexInfo()`/`vtabBestIndex()`).
- Pay attention to comments with ticket/forum tags; they document historical bug boundaries and why specific guards exist.

### Chunk 25: `chunk-3dd963b4dcf8-00025-of-00037`

## `sqlite3-binding.c` (chunk `3dd963b4dcf8-00025-of-00037`) — Research Notes

### Purpose in this chunk
This chunk covers the core of SQLite query planning and execution setup (`where.c`), then transitions into window-function rewrite/execution (`window.c`), and finally begins generated parser code (`parse.c` token definitions). It is the planner/executor “decision center” plus window runtime machinery.

### Important symbols and configuration
- `whereLoopAddVirtualOne()`, `whereLoopAddVirtual()`: drives virtual table planning via `xBestIndex`, validates constraint mappings, handles `IN`, `LIMIT/OFFSET`, and plan retry behavior.
- `sqlite3_vtab_collation()`, `sqlite3_vtab_in()`, `sqlite3_vtab_rhs_value()`, `sqlite3_vtab_distinct()`: virtual table helper APIs exposed to `xBestIndex`.
- `whereLoopAddOr()`, `whereLoopAddAll()`: OR optimization and per-table loop generation with join-order constraints.
- `wherePathSatisfiesOrderBy()`, `whereSortingCost()`, `wherePathSolver()`: ORDER BY satisfaction analysis, sort costing, and path search with bounded candidate count.
- `computeMxChoice()`: solver-width heuristic; includes star-schema detection and scan-cost adjustment.
- `whereInterstageHeuristic()`: between first/second solver pass, suppresses risky full scans when trying to satisfy ORDER BY.
- `whereShortCut()`: fast path for simple single-table equality lookups.
- `sqlite3WhereBegin()/sqlite3WhereEnd()`: main codegen entry/exit for WHERE loops, cursor opens, one-pass decisions, right-join handling, opcode rewriting to covering indexes.
- Window subsystem: `sqlite3WindowRewrite()`, `sqlite3WindowCodeInit()`, `sqlite3WindowCodeStep()`, plus built-in functions (`row_number`, `rank`, `dense_rank`, `percent_rank`, `cume_dist`, `ntile`, `lead/lag`, `first/last/nth_value`).
- Compile-time/feature gates seen here: `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_STAT4`, `SQLITE_OmitNoopJoin`, `SQLITE_BloomFilter`, `SQLITE_StarQuery`, `SQLITE_OrderBySubq`, `SQLITE_ReverseOrder`, `SQLITE_OnePass`, `SQLITE_IndexedExpr`, `SQLITE_OMIT_WINDOWFUNC`.

### Dependencies
- Heavy internal coupling to planner structs: `WhereInfo`, `WhereLoop`, `WhereClause`, `WhereTerm`, `WherePath`.
- Depends on VDBE opcode layer (`OP_OpenRead`, `OP_AggStep`, `OP_Gosub`, `OP_Next`, `OP_Seek*`, etc.) for generated execution.
- Virtual table path depends on extension-provided `xBestIndex` correctness; planner enforces safety checks and raises “xBestIndex malfunction” on invalid mappings.
- Window path depends on prior SELECT rewrite producing subquery/co-routine shape and ephemeral cursors.

### Integration role
- This code selects join order, access paths, sort strategy, and index usage, then emits VM programs to execute them.
- It bridges declarative SQL semantics to low-level cursor and opcode plans.
- Window code rewrites SELECTs and injects a partition/frame engine using temp tables and aggregate/window callbacks, integrated with `select.c` and `where.c`.

### Risks and edge cases
- High algorithmic complexity; small heuristic changes can cause major plan regressions.
- `xBestIndex` contract violations are caught, but extension quality directly impacts correctness/performance.
- ORDER BY/GROUP BY satisfaction logic is subtle (collations, NULL ordering, reverse scans, co-routines, DISTINCT interactions).
- Star-query and interstage heuristics are intentionally opinionated; can trade planner optimality for stability.
- Window frame code has many frame-shape branches (`ROWS/GROUPS/RANGE`, PRECEDING/FOLLOWING/UNBOUNDED, EXCLUDE modes), making boundary bugs possible.
- Chunk ends mid `parse.c` token table (`TK_QNUMBER...`), so parser section is only partial context.

### Study notes
- Read `wherePathSolver()` together with `wherePathSatisfiesOrderBy()` to understand two-pass planning.
- For virtual tables, trace `allocateIndexInfo` → `whereLoopAddVirtualOne` → `xBestIndex` usage validation.
- For windows, start from `sqlite3WindowRewrite()` comment block, then follow `sqlite3WindowCodeInit()` and `sqlite3WindowCodeStep()` pseudo-code to map frame semantics to VM loops.
- Keep macro gates in mind; behavior changes significantly with build options.

### Chunk 26: `chunk-3dd963b4dcf8-00026-of-00037`

## Chunk Notes: `sqlite3-binding.c` (parser tables, parser runtime, tokenizer start, keyword hash)

### Purpose
This chunk is the core SQL front-end for embedded SQLite in the vendored amalgamation:
- Lemon-generated parser configuration/tables/runtime (`yy_action`, `yy_lookahead`, shift/reduce logic).
- SQL grammar reduction actions that build/transform SQLite AST and invoke compile-time statement handlers.
- Start of tokenizer (`tokenize.c`) and generated keyword recognizer (`keywordhash.h`).

### Important symbols and configuration
- Parser sizing/control:
  - `YYNSTATE=600`, `YYNRULE=412`, `YYNTOKEN=187`, `YYSTACKDEPTH=50`
  - `YYDYNSTACK=1` with `YYREALLOC=parserStackRealloc`, `YYFREE=parserStackFree`
  - `YYSIZELIMIT=parserStackSizeLimit`
- Fallback/wildcard behavior:
  - `YYFALLBACK=1` and `yyFallback[]` map many keywords to `ID` in parse-retry paths.
  - `YYWILDCARD=102`
- Parser data types:
  - `YYMINORTYPE` union carries semantic values (`Expr*`, `Select*`, `SrcList*`, `Window*`, etc.).
  - `yyStackEntry`, `yyParser` hold parser stack/state/context (`Parse *pParse`).
- Debug/coverage facilities:
  - `sqlite3ParserTrace`, `yyTokenName[]`, `yyRuleName[]`
  - Optional `YYCOVERAGE` matrix and `sqlite3ParserCoverage()`.
- Tokenizer classes:
  - `CC_*` enum + `aiClass[]` fast character classification table.
  - `keywordCode()` and generated keyword hash arrays (`aKWHash`, `aKWNext`, `aKWCode`, etc.).

### Dependencies
- Heavy reliance on SQLite internal APIs/types: `Parse`, `Expr`, `Select`, `SrcList`, `Window`, `IdList`, `TriggerStep`, and many `sqlite3*` builder/cleanup helpers.
- Generated artifacts from:
  - Lemon grammar (`parse.y` -> parser tables/actions)
  - `mkkeywordhash.c` (`keywordhash.h`).
- Compile-time behavior gates: `NDEBUG`, `YYCOVERAGE`, `SQLITE_ASCII`/`SQLITE_EBCDIC`, `YYNOERRORRECOVERY`, `YYERRORSYMBOL`.

### Integration role
- This is the SQL parse/tokenize layer bridging raw SQL text to internal AST/bytecode generation.
- In this vendored context (`mattn/go-sqlite3`), it is part of SQLite’s embedded C engine used by the Go SQLite driver.
- Handles broad SQL surface: DDL/DML, CTEs, UPSERT, window functions, triggers, pragma, alter table, virtual table syntax.

### Risks and maintenance concerns
- Generated dense tables/actions are hard to manually review; direct edits are brittle.
- Parser stack overflow path reports `"Recursion limit"`; deep/complex SQL can hit this limit depending on size constraints.
- Fallback keyword-to-identifier behavior can produce context-sensitive parse surprises.
- Destructor correctness is critical; mismatches can leak/free wrong AST objects.
- Tokenizer behavior is encoding-class dependent (`ASCII` vs `EBCDIC`) and tightly coupled to class tables.

### Study notes
- To understand grammar behavior, map `yyRuleName[]` indices to `yy_reduce` switch cases.
- For parser debugging, enable non-`NDEBUG` builds and use `sqlite3ParserTrace()`.
- Prefer tracing from grammar source (`parse.y`) and generator tools over hand-editing this amalgamated output.
- Keyword handling path: `sqlite3GetToken()` classifies text, `keywordCode()` decides `TK_*` keyword vs `TK_ID`, parser fallback may still reinterpret certain keywords as identifiers.

### Chunk 27: `chunk-3dd963b4dcf8-00027-of-00037`

## `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `00027/00037`)

### Purpose
This chunk covers core SQLite front-end plumbing inside the amalgamation:
- SQL tokenization and parser driving (`tokenize.c` tail).
- Statement completeness checks (`complete.c`).
- Large portions of public C API lifecycle/config/runtime hooks (`main.c`).
- Unlock-notify concurrency support (`notify.c`, gated).
- Start of FTS3/FTS4 implementation docs and internal types (`fts3.c` / `fts3Int.h`).

### Important symbols / configuration
- Tokenization/keywords:
  - `sqlite3KeywordCode`, `sqlite3_keyword_*`, `IdChar`, `sqlite3GetToken`, `sqlite3RunParser`.
  - Window keyword disambiguation: `analyzeWindowKeyword`, `analyzeOverKeyword`, `analyzeFilterKeyword`.
  - Normalize support under `SQLITE_ENABLE_NORMALIZE` (`sqlite3Normalize`).
- Statement completeness:
  - `sqlite3_complete`, `sqlite3_complete16`.
  - Trigger-aware state machine (`;END;` handling) unless `SQLITE_OMIT_TRIGGER`.
- Init/shutdown and global config:
  - `sqlite3_initialize`, `sqlite3_shutdown`, `sqlite3_config`, `sqlite3_limit`.
  - Compile-time gates: `SQLITE_THREADSAFE`, `SQLITE_OMIT_AUTOINIT`, `SQLITE_ENABLE_*` extension macros.
- Connection/runtime APIs:
  - Open/close: `openDatabase`, `sqlite3_open*`, `sqlite3_close*`, zombie close path.
  - Hooks: busy/progress/trace/profile/commit/update/rollback/preupdate/WAL/autovacuum.
  - Error/reporting: `sqlite3_errmsg*`, `sqlite3_errcode*`, `sqlite3_error_offset`, `sqlite3ErrStr`.
  - URI/filename handling: `sqlite3ParseUri`, `sqlite3_uri_*`, `sqlite3_create_filename`.
- Extensions:
  - Built-in extension init array (`sqlite3BuiltinExtensions[]`) includes FTS3/5, RTREE, ICU, etc. by macros.
- Unlock notify (`SQLITE_ENABLE_UNLOCK_NOTIFY`):
  - Global blocked list, `sqlite3_unlock_notify`, `sqlite3ConnectionBlocked/Unlocked/Closed`.
- FTS3 internals (beginning):
  - Constants like `FTS3_MERGE_COUNT`, `FTS3_MAX_PENDING_DATA`, `FTS3_VARINT_MAX`.
  - Core structs: `Fts3Table`, `Fts3Cursor`, `Fts3Expr`, `Fts3Phrase*`, tokenizer/hash interfaces.

### Dependencies
- Heavy reliance on SQLite internal subsystems: parser (lemon), VDBE, Btree, Pager, mutex/atomics, memory allocators, VFS, hash tables, schema/init code.
- Feature-specific compile-time dependencies (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`) materially change code paths and API behavior.
- FTS3 block depends on virtual tables and tokenizer module contracts.

### Integration role
- This is central control-path code: every SQL string is tokenized/parsing here; all DB handles are created/configured/closed here; many public APIs are thin wrappers around these internals.
- URI parsing and filename packing directly shape VFS behavior and open flags.
- Extension bootstrap list determines which optional modules auto-register at open time.
- Unlock-notify logic coordinates cross-connection lock-wait callbacks in shared-cache scenarios.
- FTS3 definitions here establish data model and limits used by later FTS execution code.

### Risks / sharp edges
- Macro complexity: behavior changes significantly with build flags; mismatched assumptions across builds can cause subtle bugs.
- Parser/tokenizer ambiguity handling (WINDOW/OVER/FILTER) is context-sensitive and easy to regress.
- Global init/shutdown and mutex lifecycle are concurrency-critical; misuse can deadlock or leak.
- Close/zombie paths must handle outstanding statements/backups/vtabs correctly; resource ordering is delicate.
- URI option parsing (`mode`, `cache`, `%00`, authority handling) is security- and compatibility-sensitive.
- FTS3 limits and recursion depth (`SQLITE_FTS3_MAX_EXPR_DEPTH`) are important for stack/memory safety.

### Study notes
- Read flow in order: `sqlite3GetToken` → `sqlite3RunParser` → `sqlite3_complete` state machine.
- For connection lifecycle, trace `openDatabase` + `sqlite3Close`/`sqlite3LeaveMutexAndCloseZombie`.
- For config behavior, map `sqlite3_config` and `sqlite3_db_config` opcodes to affected fields/flags.
- For lock behavior, pair `sqlite3InvokeBusyHandler` with `sqlite3_unlock_notify` mechanics.
- FTS3 comment block is highly informative: segment/doclist format and merge strategy are design-critical context for later FTS code.

### Chunk 28: `chunk-3dd963b4dcf8-00028-of-00037`

## `sqlite3-binding.c` (chunk `3dd963b4dcf8-00028-of-00037`)

- **Purpose:** This chunk contains the core of SQLite FTS3/FTS4 virtual table runtime in the amalgamation: table init/connect/create/destroy, query planning (`xBestIndex`), cursor/filter/next/column flow, full-text doclist/poslist merge logic, deferred-token handling, NEAR/phrase evaluation, module registration (`fts3`/`fts4`), plus the start of `fts4aux` and MATCH-expression parser code.
- **Important symbols/configuration:**
  - Query op enums: `FTSQUERY_NEAR/NOT/AND/OR/PHRASE`.
  - Compile-time gates: `SQLITE_ENABLE_FTS3`, `SQLITE_DISABLE_FTS4_DEFERRED`, `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_ENABLE_ICU`, `SQLITE_ENABLE_FTS3_PARENTHESIS`, `SQLITE_TEST`.
  - Vtab modules: `fts3Module`, `fts3aux_module`.
  - Core data paths: `Fts3MultiSegReader`, `Fts3SegFilter`, `Fts3Cursor`, `Fts3Phrase`, `Fts3Expr`.
  - Encoding helpers: `sqlite3Fts3PutVarint/GetVarint/GetVarint32/GetVarintBounded`, delta-varint docid/position utilities.
  - Search strategy constants and flags: fullscan/docid/fulltext modes; segment flags like `FTS3_SEGMENT_REQUIRE_POS`, `FTS3_SEGMENT_PREFIX`, `FTS3_SEGMENT_SCAN`.
- **Dependencies:**
  - Heavy dependence on SQLite VTab and SQL APIs (`sqlite3_create_module_v2`, `sqlite3_prepare`, `sqlite3_step`, `sqlite3_vtab_config`, etc.).
  - Depends on tokenizer modules (`simple`, `porter`, `unicode61`, optional `icu`) and internal FTS3 components declared earlier in `fts3Int.h`.
  - Uses shadow tables `%_content`, `%_segments`, `%_segdir`, `%_docsize`, `%_stat`.
- **Integration role:**
  - Implements end-to-end MATCH execution pipeline: parse query -> build expression tree -> pick search strategy -> iterate segment readers/doclists -> resolve deferred/NEAR semantics -> expose row/column/docid to SQLite.
  - Registers overloaded SQL funcs (`snippet`, `offsets`, `matchinfo`, `optimize`) via `xFindFunction`.
  - Provides transactional hooks (`xBegin/xSync/xCommit/xRollback/xSavepoint/...`) including pending-term flush and incremental merge behavior.
  - `fts4aux` section exposes term-level statistics virtual table (`term`, `col`, `documents`, `occurrences`, `languageid`).
- **Risks / correctness hot spots:**
  - Complex pointer arithmetic and in-place list rewriting in poslist/doclist merge paths; corruption-sensitive boundaries.
  - Many branches depend on sort direction (`ASC/DESC`) and delta-encoding assumptions; subtle off-by-one/ordering bugs are easy here.
  - Deferred-token and NEAR post-filtering can change match semantics after initial candidate selection.
  - Parser behavior differs between legacy and parenthesized syntax modes; precedence changes materially affect results.
- **Study notes:**
  - Trace primary call chain: `fts3FilterMethod` -> `fts3EvalStart` -> `fts3EvalNext` -> `fts3ColumnMethod`.
  - Read merge helpers together (`fts3PoslistMerge`, `fts3PoslistPhraseMerge`, `fts3DoclistOrMerge`, `fts3DoclistPhraseMerge`) to understand boolean/phrase semantics.
  - For query syntax behavior, focus on `getNextNode`, `fts3ExprParse`, `opPrecedence`, and compile flag `sqlite3_fts3_enable_parentheses`.
  - For ops/perf behavior, inspect deferred-token selection (`fts3EvalSelectDeferred`) and incremental reader paths (`sqlite3Fts3MsrIncr*`).

### Chunk 29: `chunk-3dd963b4dcf8-00029-of-00037`

## Chunk `3dd963b4dcf8-00029-of-00037` research notes  
Partial view of `sqlite3-binding.c` (SQLite FTS3/FTS4 internals in amalgamated form).

### Purpose in this chunk
- This chunk spans core FTS3 infrastructure: expression test hooks, generic hash table, tokenizer framework (`simple`, `porter`), tokenizer virtual table (`fts3tokenize`), and a large part of write/merge/index-maintenance logic (`fts3_write.c`).
- It is the “plumbing layer” between SQL-facing FTS operations and low-level segment/doclist storage.

### Important symbols and configuration
- Compile guards: `#if !defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS3)` gate nearly all code.
- Test-only hooks: `SQLITE_TEST` enables tokenizer test SQL functions and tunable node chunk thresholds.
- Tokenizer registration and safety:
  - `sqlite3Fts3InitHashTable`, `fts3TokenizerFunc`, `sqlite3Fts3InitTokenizer`.
  - Runtime gate via `SQLITE_DBCONFIG_ENABLE_FTS3_TOKENIZER` (`fts3TokenizerEnabled`).
- Hash implementation:
  - `sqlite3Fts3HashInit/Clear/Find/Insert`, key modes `FTS3_HASH_STRING` and `FTS3_HASH_BINARY`.
- Tokenizers:
  - `sqlite3Fts3PorterTokenizerModule` (stemming tokenizer).
  - `sqlite3Fts3SimpleTokenizerModule` (ASCII-ish lowercase tokenizer with delimiter table).
- Tokenization vtab:
  - `sqlite3Fts3InitTok` registers `fts3tokenize` module.
- Segment/write path:
  - `sqlite3Fts3PrepareStmt`, `fts3SqlStmt`, `sqlite3Fts3ReadBlock`, `sqlite3Fts3SegmentsClose`.
  - Pending term accumulation: `PendingList`, `fts3PendingTermsAdd`, `sqlite3Fts3PendingTermsFlush`.
  - Segment readers/writers: `Fts3SegReader`, `SegmentWriter`, `fts3SegReaderNext`, `fts3SegWriterAdd/Flush`.
  - Merge and maintenance commands: optimize/rebuild/integrity-check/incrmerge/automerge (`fts3SpecialInsert`, `sqlite3Fts3Incrmerge`).

### Dependencies and coupling
- Heavy dependence on SQLite core APIs (`sqlite3_create_function`, `sqlite3_prepare_v3`, blob I/O, varint helpers, virtual table API).
- Depends on FTS3 internal types/macros (`Fts3Table`, `Fts3HashElem`, `Fts3MultiSegReader`, `FTS3_VARINT_MAX`, `FTS_CORRUPT_VTAB`, etc.) defined elsewhere in amalgamation.
- Optional dependency on Tcl objects for tokenizer test interfaces under `SQLITE_TEST`.

### Integration role
- Bridges SQL operations (`INSERT INTO fts_table(fts_table) VALUES('optimize')`, tokenizer SQL functions, vtab scans) to internal segment tree manipulation and doclist encoding.
- Central for correctness/performance of indexing and query-time term/doclist iteration.
- Provides compatibility pathways for extension/core builds and legacy segment metadata formats.

### Risks and sharp edges
- Very high algorithmic complexity in `fts3_write.c` merge/chomp/promote flows; regressions here can silently corrupt index state.
- Pointer-as-BLOB tokenizer API is dangerous if misconfigured; mitigated by tokenizer-enable checks and bind-origin checks, but still security-sensitive.
- Tokenizer behavior is largely ASCII-centric (`simple`, porter fallback rules); non-ASCII semantics may surprise users.
- Corruption handling is pervasive (`FTS_CORRUPT_VTAB`), but malformed varints/doclists can still create hard-to-debug failures.
- Incremental blob reads and node padding reduce overread risk, but boundary math remains delicate.
- Chunk ends mid-function (`sqlite3Fts3UpdateMethod`), so update-path conclusions are incomplete.

### Study notes
- For understanding flow, trace in order: `fts3PendingTermsAdd` -> `sqlite3Fts3PendingTermsFlush` -> `fts3SegmentMerge` -> `fts3SegWriterFlush`.
- For query-side doclist behavior, pair this with reader/decoder logic in other chunks (`fts3.c` and remaining `fts3_write.c`).
- Pay special attention to `level/idx` invariants in `%_segdir` and absolute-level mapping (`getAbsoluteLevel`), as many merge operations depend on them.

### Chunk 30: `chunk-3dd963b4dcf8-00030-of-00037`

## Chunk Notes: `sqlite3-binding.c` (bytes `7602176-7864320`)

This chunk is a **mid-file slice of SQLite amalgamation code** embedded in `go-sqlite3`, spanning the end of FTS3 write-path logic, full FTS3 snippet/unicode modules, and a large opening portion of `json.c` (including JSONB internals).

### 1) FTS3 write-path tail (`fts3_write.c` ending)
- **Purpose**: Finalizes FTS3 row update/insert/delete handling, conflict behavior, pending term updates, docsize/totals maintenance, and optimize transaction wrapper.
- **Important symbols**:
  - `fts3SpecialInsert`, `fts3InsertData`, `fts3DeleteByRowid`, `fts3InsertTerms`, `fts3InsertDocsize`, `fts3UpdateDocTotals`
  - `sqlite3Fts3Optimize()` wraps `fts3DoOptimize()` in `SAVEPOINT/RELEASE/ROLLBACK TO`.
- **Dependencies**: SQLite vtab conflict mode (`sqlite3_vtab_on_conflict`), rowid/docid semantics, FTS segment lifecycle (`sqlite3Fts3SegmentsClose`).
- **Integration role**: Core mutation path for FTS3/FTS4 indexed data consistency.
- **Risk points**:
  - Subtle conflict-mode branching (`REPLACE` vs insert-then-constraint).
  - Corruption signaling (`FTS_CORRUPT_VTAB`) on impossible states.
  - Memory/error-path density (`aSzDel`/`aSzIns`, many `goto update_out` exits).

### 2) `fts3_snippet.c`
- **Purpose**: Implements FTS3 result formatting and scoring helpers: `snippet()`, `offsets()`, `matchinfo()`.
- **Important symbols/config**:
  - Matchinfo format chars: `p,c,n,a,l,s,x,y,b` and default `"pcx"`.
  - `MatchinfoBuffer` two-slot caching + fallback allocation.
  - Snippet selection: `fts3BestSnippet`, `fts3SnippetDetails`, `fts3SnippetText`, `fts3SnippetShift`.
  - Offset extraction: `sqlite3Fts3Offsets`, `TermOffset` iterators.
- **Dependencies**:
  - FTS expression traversal (`sqlite3Fts3ExprIterate`), phrase poslists/doclists, tokenizer module callbacks (`xNext`, `xClose`), varint position encoding.
- **Integration role**: User-visible FTS SQL functions for ranking diagnostics and highlighted excerpts.
- **Risk points**:
  - Bitmasking uses `u64` and `i%64` phrase mapping; many-phrase queries can alias bits.
  - Heavy reliance on poslist integrity; corruption returns `FTS_CORRUPT_VTAB`.
  - Tokenizer behavior assumptions (notably snippet-mode `xNext` argument convention is explicitly undocumented).

### 3) `fts3_unicode.c`
- **Purpose**: Unicode tokenizer implementation for FTS3/FTS4.
- **Important symbols/config**:
  - Build flags: `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_ENABLE_FTS3`.
  - Options parsed by `unicodeCreate()`:
    - `remove_diacritics=0|1|2`
    - `tokenchars=...`
    - `separators=...`
  - Core methods: `unicodeOpen`, `unicodeNext`, `unicodeClose`, module export `sqlite3Fts3UnicodeTokenizer`.
- **Dependencies**: `sqlite3FtsUnicodeIsalnum`, `sqlite3FtsUnicodeIsdiacritic`, `sqlite3FtsUnicodeFold` (from `fts3_unicode2.c`), tokenizer ABI.
- **Integration role**: Language-aware token boundaries and normalization used during indexing/querying.
- **Risk points**:
  - Exception list maintenance and binary search correctness directly affect tokenization determinism.
  - UTF-8 decode/fold paths are performance critical and error-sensitive.

### 4) `fts3_unicode2.c` (generated tables/code)
- **Purpose**: Generated Unicode classification + case-fold/diacritic-removal logic.
- **Important symbols**:
  - `sqlite3FtsUnicodeIsalnum`, `sqlite3FtsUnicodeIsdiacritic`, `sqlite3FtsUnicodeFold`, `remove_diacritic`.
- **Dependencies**: static range tables, binary searches.
- **Integration role**: Shared low-level Unicode semantics for tokenizer normalization.
- **Risk points**:
  - Large table-driven logic is hard to audit manually; correctness depends on generation pipeline and Unicode data versioning.

### 5) `json.c` (large partial)
- **Purpose**: Core SQLite JSON subsystem, including **JSON text + JSON5 + JSONB** parsing, rendering, mutation, validation, SQL funcs, aggregates, and `json_each/json_tree` vtab support.
- **Important symbols/config**:
  - Feature gate: `SQLITE_OMIT_JSON`.
  - JSONB element tags `JSONB_*` and payload/header encoding logic.
  - Depth control: `JSON_MAX_DEPTH` / `SQLITE_JSON_MAX_DEPTH`.
  - Compatibility flags/macros: `SQLITE_BUG_COMPATIBLE_20250510`, `SQLITE_LEGACY_JSON_VALID`.
  - Cache + ownership: `JsonCache`, RCStr usage, auxdata key `JSON_CACHE_ID`.
  - Core parsers/transformers:
    - `jsonTranslateTextToBlob`, `jsonConvertTextToBlob`
    - `jsonTranslateBlobToText`, pretty variant
    - `jsonbValidityCheck`, `jsonLookupStep`, edit helpers.
- **Dependencies**:
  - SQLite value APIs, auxdata cache, virtual table interfaces, DB allocators, UTF-8 helpers.
- **Integration role**:
  - Powers `json_*` scalar/aggregate/window functions and JSON virtual tables.
  - Central path engine for `json_set/insert/replace/remove`, `json_extract`, `json_valid`, `json_patch`, etc.
- **Risk points**:
  - Highly stateful edits (`delta`, in-place blob surgery, payload-size patching).
  - Extensive malformed-input edge handling; partial JSONB validation modes can trade safety for speed.
  - Deep recursion/large payload cases rely on careful bounds/depth checks.
  - Chunk ends mid-`jsonEachBestIndex`, so planner behavior analysis here is incomplete.

## Study Notes
- Follow call chains from public SQL entrypoints (`sqlite3Fts3Snippet`, `sqlite3Fts3Matchinfo`, `jsonExtractFunc`, `jsonSetFunc`) to internal blob/path helpers.
- For JSON, map three phases: **parse to JSONB → lookup/edit → emit text/blob**.
- For FTS snippets, trace phrase-poslist iteration + scoring (`+1000 first uncovered phrase`, `+1 repeat`) to understand fragment choice behavior.

### Chunk 31: `chunk-3dd963b4dcf8-00031-of-00037`

## CHUNK `chunk-3dd963b4dcf8-00031-of-00037` — `sqlite3-binding.c` (partial)

### Purpose (in this chunk)
This segment is a cross-module slice of SQLite amalgamation code that covers:
- Final JSON virtual table plumbing (`json_each`/`json_tree`) and JSON function registration.
- A large core of `rtree.c` (R-Tree virtual table implementation), including node I/O, search, insert/delete/split/reinsert, integrity checking, and module registration.
- `geopoly.c` (conditionally included inside `rtree.c`) for polygon operations and geopoly virtual table behavior.
- Start of `icu.c` and `fts3_icu.c` integration code (ICU collation/case/regexp/LIKE and ICU tokenizer).
- Start of `sqlite3rbu.c` public interface comments/header.

### Important symbols and configuration
- JSON:
  - `jsonEachFilter`, `jsonEachModule`, `sqlite3RegisterJsonFunctions`, `sqlite3JsonVtabRegister`.
  - Plan selection uses `idxNum` and constraint mapping (`argvIndex`, `omit`).
- R-Tree core types:
  - `Rtree`, `RtreeCursor`, `RtreeNode`, `RtreeCell`, `RtreeConstraint`, `RtreeSearchPoint`.
  - Storage constants: `RTREE_MAX_DIMENSIONS`, `RTREE_MAX_AUX_COLUMN`, `RTREE_MAX_DEPTH`, `RTREE_CACHE_SZ`, `HASHSIZE`.
- R-Tree virtual table API:
  - Module methods: `rtreeCreate/connect/open/filter/next/column/rowid/update/...`.
  - Planning: `rtreeBestIndex` with strategies (rowid lookup vs constrained scan).
- R-Tree algorithms:
  - Node lifecycle: `nodeAcquire/nodeWrite/nodeRelease`, hash cache helpers.
  - Query traversal: priority queue (`rtreeSearchPoint*`, `rtreeStepToLeaf`).
  - Mutations: `ChooseLeaf`, `SplitNode` (R*-tree split via `splitNodeStartree`), `AdjustTree`, delete/reinsert paths.
  - Consistency tools: `rtreecheck`, `rtreeIntegrity`.
- Geopoly:
  - Parsing/format conversion: `geopoly_blob/json/svg/xform/bbox`.
  - Spatial predicates: `geopoly_overlap`, `geopoly_within`, `geopoly_contains_point`.
  - Geopoly VT hooks: `geopolyBestIndex`, `geopolyFilter`, `geopolyUpdate`, function overloading via `geopolyFindFunction`.
- ICU/FTS3 ICU:
  - ICU SQL funcs: `icu_load_collation`, `regexp`, ICU-backed `upper/lower/like`.
  - ICU tokenizer module for FTS3 (`icuTokenizerModule`).
- Key compile-time gates:
  - `SQLITE_OMIT_JSON`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_RTREE`, `SQLITE_ENABLE_GEOPOLY`, `SQLITE_ENABLE_ICU`, `SQLITE_ENABLE_FTS3`, `SQLITE_RTREE_INT_ONLY`.
  - Endianness/intrinsics: `SQLITE_BYTEORDER`, `GCC_VERSION`, `MSVC_VERSION`.

### Dependencies
- SQLite internals/APIs: virtual table API, prepared statements, blob API, function registration, memory allocators.
- ICU libraries: `uregex`, `ucol`, `ustring`, `ubrk`, UTF helpers.
- Optional FTS3 tokenizer API (`sqlite3_tokenizer_module`).
- Heavy dependence on compile-time feature flags to include/exclude behavior.

### Integration role
- This chunk wires several optional SQLite subsystems into one amalgamated C unit:
  - JSON and R-Tree/Geopoly become SQL-visible via module/function registration.
  - ICU enriches string matching/collation/tokenization.
  - RBU section begins documenting resumable bulk update interface.
- R-Tree code here is not standalone utility code; it is tightly integrated with SQLite VT planning/execution and shadow-table persistence (`%_node`, `%_rowid`, `%_parent`).

### Risks and edge cases observed
- Corruption-sensitive paths are explicit (`SQLITE_CORRUPT_VTAB`, `RTREE_IS_CORRUPT`) and numerous.
- Complex reference-count and parent-pointer maintenance in R-Tree nodes; bugs here can leak or corrupt tree state.
- Endianness/alignment/intrinsic branches are performance-critical and architecture-sensitive.
- Query planner coupling (`idxStr` encoding, operator mapping) is brittle if constraints or operator semantics change.
- Geopoly and ICU add significant optional surface area; behavior differences depend on build flags and runtime data types.
- Recursive/iterative geometry logic and overlap sweep-line code are algorithmically dense and high-risk for corner cases.

### Study notes
- Best reading order for this chunk:
  1. `rtreeModule` method table + `rtreeBestIndex/filter/next/column/update`.
  2. Node primitives (`nodeAcquire/write/release`) and shadow-table mapping.
  3. Split/delete/reinsert flows (`SplitNode`, `deleteCell`, `rtreeDeleteRowid`).
  4. Integrity path (`rtreecheck`/`rtreeIntegrity`).
  5. Then geopoly VT specialization and ICU integration sections.
- Keep track of data model invariants:
  - Root node id `1`, depth encoding in root header, cell count bounds, parent/rowid shadow-table consistency.
- For debugging behavior, `rtreenode`, `rtreedepth`, and `rtreecheck` are key observability hooks included in this slice.

### Chunk 32: `chunk-3dd963b4dcf8-00032-of-00037`

## Chunk Notes: `sqlite3-binding.c` (RBU + VTabs + Session start)

### Purpose
This chunk is the core of SQLite’s **RBU (Resumable Bulk Update)** engine plus several built-in virtual table modules (`dbstat`, `sqlite_dbpage`, `carray`) and the beginning of `sqlite3session`.  
The dominant logic here is RBU stateful apply/checkpoint machinery and its custom VFS interception layer.

### Important symbols and configuration
- `RBU_STATE_*` / `RBU_STAGE_*`: persisted state machine for resumable apply (`OAL -> MOVE -> CKPT -> DONE`).
- `sqlite3rbu` struct: central runtime state (db handles, iterators, progress counters, checkpoint frame map, temp-size tracking).
- `RbuObjIter`: table/index iterator that builds per-object SQL (`SELECT/INSERT/DELETE/UPDATE`) and metadata caches.
- `RBU_EXCLUSIVE_CHECKPOINT` URI option: requests exclusive lock behavior during checkpoint.
- `RBU_ENABLE_DELTA_CKSUM`: compile-time toggle for fossil-delta checksum verification.
- `SQLITE_FCNTL_RBU` and `SQLITE_FCNTL_RBUCNT`: file-control hooks used by RBU VFS coordination.
- `sqlite3rbu_*` public APIs: `open`, `vacuum`, `step`, `savestate`, `close`, progress/state getters, temp-size controls.
- `dbstat` vtab schema (`name,path,pageno,pagetype,...`), `dbpage` vtab schema (`pgno,data,schema`), `carray` vtab hidden args (`pointer,count,ctype`).

### Dependencies and interactions
- Heavy dependence on SQLite internals: pager, btree, wal/shm locks, `sqlite_schema`, `PRAGMA` introspection, `sqlite3_test_control(SQLITE_TESTCTRL_IMPOSTER, ...)`.
- RBU uses temp triggers (`rbu_*_tr`) and imposter tables (`rbu_imp_*`, `rbu_imposter2`) to apply table/index changes safely and resumably.
- Fossil delta support is embedded via `rbu_fossil_delta()` SQL function.
- Virtual table modules (`dbstat`, `dbpage`, `carray`) are conditionally compiled by feature macros and registered as SQLite modules.

### Integration role
- Enables large update/vacuum workflows to pause/resume safely across process restarts using `rbu_state`.
- Bridges WAL/OAL lifecycle by moving `*-oal` to `*-wal`, then incremental checkpointing frame-by-frame.
- RBU VFS shim is the critical integration layer that alters lock/shm/wal behavior without changing upper SQL execution paths.
- `dbstat` and `dbpage` provide low-level diagnostics/maintenance surfaces; `carray` provides host-memory table-valued input.

### Risks and edge cases
- VFS lifetime risk: destroying an RBU VFS while handles still use it is explicitly undefined.
- State mismatch/corruption paths (`SQLITE_CORRUPT`, `rbu_state mismatch error`) can abort resume.
- WAL mode constraints: RBU update cannot proceed on pre-existing WAL mode targets in some paths.
- Imposter-table and trigger orchestration is complex; schema oddities (partial indexes, WITHOUT ROWID, virtual tables, external PK) have many branch-specific behaviors.
- Checkpoint safety depends on held shm locks and wal-index checksum stability; concurrent WAL writers can force termination of resumed checkpoint.
- Temp-space control can fail with `SQLITE_FULL` via aggregate temp-size limit.
- `dbpage` allows raw page writes/truncation; misuse can corrupt DB.
- `carray` pointer-based interface relies on correct host binding semantics/lifetimes.

### Study notes
- Follow the control flow: `openRbuHandle()` -> stage init -> `sqlite3rbu_step()` stage switch -> `sqlite3rbu_savestate()/close()`.
- Map each table type (`RBU_PK_*`) to generated SQL paths in `rbuObjIterPrepareAll()`.
- Read VFS hooks (`rbuVfsOpen/Access/Read/Write/ShmLock`) together; behavior is stage-dependent.
- For diagnostics tooling, compare `dbstat` (logical page stats traversal) vs `dbpage` (raw page IO surface).

### Chunk 33: `chunk-3dd963b4dcf8-00033-of-00037`

## `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `3dd963b4dcf8-00033-of-00037`)

### Purpose
This chunk is the core of SQLite **session/changeset machinery** (`sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`) and then transitions into the start of **FTS5 public/internal headers**.  
It handles:
- capturing table changes via preupdate hooks,
- serializing/deserializing changesets/patchsets (including streaming),
- applying/inverting/concatenating/rebasing changesets with conflict handling,
- initializing changegroup operations and schema-aware merging,
- beginning FTS5 extension/tokenizer API declarations.

### Important symbols and configuration
- Change capture and merge helpers: `sessionMergeValue`, `sessionMergeUpdate`, `sessionPreupdateEqual`, `sessionGrowHash`.
- Table/schema introspection: `sessionTableInfo`, `sessionInitTable`, `sessionReinitTable`, `sessionUpdateChanges`.
- Hook plumbing: `xPreUpdate`, `sessionPreupdateHooks`, `sessionDiffHooks`, `sessionStat1*`.
- Changeset generation/output: `sessionGenerateChangeset`, `sessionAppendUpdate`, `sessionAppendDelete`, `sessionAppendTableHdr`.
- Iterator/read path: `sessionChangesetStart`, `sessionChangesetNext*`, `sessionReadRecord`, `sessionChangesetReadTblhdr`.
- Apply/conflict path: `sessionChangesetApply`, `sessionApplyOneOp`, `sessionConflictHandler`, `sessionRetryConstraints`.
- Rebase/invert/group: `sessionChangesetInvert`, `sessionRebase`, `sessionChangeMerge`, `sessionChangesetToHash`.
- Public APIs exposed in this chunk: `sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`.
- Config flags/constants appearing here:
  - session object config: `SQLITE_SESSION_OBJCONFIG_SIZE`, `SQLITE_SESSION_OBJCONFIG_ROWID`
  - apply flags: `SQLITE_CHANGESETAPPLY_*`
  - stream chunking: `sessions_strm_chunk_size`, `SQLITE_SESSION_CONFIG_STRMSIZE`
  - opcodes: `SQLITE_INSERT`, `SQLITE_UPDATE`, `SQLITE_DELETE`
  - special table handling: `sqlite_stat1`, `SESSIONS_ROWID`
- FTS5 header start introduces:
  - `Fts5ExtensionApi`, `fts5_api`, `fts5_tokenizer_v2`,
  - tokenizer/query flags (`FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`),
  - many internal FTS5 constants/types (`FTS5_MAX_TOKEN_SIZE`, `FTS5Config`, `Fts5Buffer`, etc.).

### Dependencies
- Heavy use of SQLite core internals/APIs: `sqlite3_prepare_v2`, `sqlite3_step/reset/finalize`, `sqlite3_preupdate_*`, `sqlite3_value_*`, mutex APIs, `sqlite3_exec`, memory allocators.
- Relies on session-specific helpers defined elsewhere in amalgamation (e.g., `sessionSerialLen`, `sessionVarint*`, `sessionSerializeValue`, `sessionChangeHash/Equal`).
- Uses dynamic SQL generation via `sqlite3_mprintf` and quoted identifiers for table/column-safe statement construction.

### Integration role
- This is the transactional replication/diff layer for SQLite sessions:
  - records local row changes,
  - emits portable change blobs,
  - reapplies changes with conflict callbacks,
  - supports streaming and rebase workflows for sync pipelines.
- Transition to FTS5 section indicates this file is an amalgamated vendor C source combining multiple SQLite subsystems in one compile unit.

### Risks and edge cases
- High complexity state machine across change formats (changeset vs patchset, invert, rebase, deferred constraints).
- Subtle schema-drift behavior (`sessionReinitTable`, default-value backfill) can produce `SQLITE_SCHEMA` or altered matching semantics.
- Conflict resolution depends on callback correctness; invalid return values map to `SQLITE_MISUSE`/abort paths.
- Memory pressure paths are frequent; many guarded OOM branches, but correctness depends on consistent `rc` propagation.
- Stream decoding is corruption-sensitive; malformed varints/record lengths trigger `SQLITE_CORRUPT_BKPT`.
- Special-case `sqlite_stat1` NULL/empty-blob mapping is non-obvious and can surprise consumers.

### Study notes
- Trace one end-to-end path: `xPreUpdate` → hash capture (`sessionPreupdateOneChange`) → `sessionGenerateChangeset` → `sqlite3changeset_apply_v2`.
- Keep format distinctions explicit while reading:
  - changeset UPDATE has old+new records,
  - patchset UPDATE primarily carries changed/new info with PK semantics.
- Pay attention to places that intentionally ignore “non-fatal OOM” for performance-only optimizations (e.g., hash growth).

### Chunk 34: `chunk-3dd963b4dcf8-00034-of-00037`

## Chunk `chunk-3dd963b4dcf8-00034-of-00037` (partial `sqlite3-binding.c`)

### Purpose
This chunk is a dense cross-section of SQLite FTS5 internals in the amalgamated C file. It spans:
- Public/internal FTS5 module interfaces (`storage`, `expr`, `aux`, `tokenizer`, `vocab`, unicode helpers).
- Lemon-generated MATCH parser (`fts5parse.y` output): token defs, parse tables, stack machine, reduce actions.
- Built-in FTS5 auxiliary functions: `highlight()`, `snippet()`, `bm25()`, `fts5_get_locale()`.
- Core utility code (buffer growth, varint/poslist encode/decode, termset dedupe).
- FTS5 config parsing for `CREATE VIRTUAL TABLE ... USING fts5(...)` and `%_config` runtime settings.
- FTS5 expression AST parsing/evaluation (AND/OR/NOT/NEAR, column filters, tokenizer integration, phrase iteration).
- In-memory posting hash-table implementation used before segment flush.
- Start of `%_data` on-disk index format docs and `Fts5Index`/structure types.

### Important symbols/configuration
- Parser/token layer:
  - Token constants: `FTS5_AND`, `FTS5_OR`, `FTS5_NOT`, `FTS5_STRING`, `FTS5_STAR`, etc.
  - Lemon machine constants: `fts5YYNSTATE`, `fts5YYNRULE`, stack depth (`fts5YYSTACKDEPTH` default 100), no recovery via `fts5YYNOERRORRECOVERY`.
- Aux registration:
  - `sqlite3Fts5AuxInit()` registers `snippet`, `highlight`, `bm25`, `fts5_get_locale`.
- Ranking/snippet internals:
  - `Fts5Bm25Data`, IDF floor clamp (`idf<=0 => 1e-6`), `k1=1.2`, `b=0.75`.
  - `CInstIter`, `HighlightContext`, sentence-based snippet scoring (`fts5SentenceFinderCb`).
- Config/defaults:
  - Page/merge defaults: `FTS5_DEFAULT_PAGE_SIZE`, `FTS5_DEFAULT_AUTOMERGE`, `FTS5_DEFAULT_USERMERGE`, `FTS5_DEFAULT_CRISISMERGE`, `FTS5_DEFAULT_HASHSIZE`.
  - Option parsing: `prefix`, `tokenize`, `content`, `contentless_delete`, `contentless_unindexed`, `columnsize`, `locale`, `detail`, `tokendata`, runtime keys like `pgsz`, `automerge`, `rank`, `secure-delete`, `insttoken`.
- Expression engine:
  - Core types: `Fts5Expr`, `Fts5ExprNode`, `Fts5ExprPhrase`, `Fts5ExprNearset`, `Fts5ExprTerm`.
  - Execution methods: `sqlite3Fts5ExprFirst/Next/Eof/Rowid`, node-specific next/test routines.
  - Detail-mode gates (`detail=none/columns/full`) enforce phrase/NEAR/column-query limits.
- Hash/index layer:
  - `Fts5Hash`, `Fts5HashEntry`, posting accumulation via `sqlite3Fts5HashWrite`.
  - Rowid encoding macros for `%_data`: `FTS5_SEGMENT_ROWID`, `FTS5_DLIDX_ROWID`, `FTS5_TOMBSTONE_ROWID`.
  - Structure record version marker `FTS5_STRUCTURE_V2` for contentless-delete format.

### Dependencies
- Heavy use of SQLite core APIs: `sqlite3_malloc64/realloc64/free`, `sqlite3_mprintf/vmprintf`, `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_prepare_v2/step/finalize`.
- FTS extension API callbacks: `xInst`, `xInstCount`, `xPhraseCount`, `xColumnText`, `xColumnLocale`, `xTokenize_v2`, `xColumnSize`, `xRowCount`, `xColumnTotalSize`, `xQueryPhrase`, `xCreateFunction`, auxdata getters/setters.
- Tight coupling with other FTS5 internals referenced here but implemented elsewhere in amalgamation (`fts5_storage`, `fts5_index`, tokenizer loaders, unicode category/fold helpers).

### Integration role
This chunk is the control center that turns user MATCH text into executable query plans and supports result presentation/ranking:
1. Parse MATCH syntax into AST (`Fts5Expr*`).
2. Execute iterators over index postings with boolean/near semantics.
3. Materialize phrase positions for highlighting/snippets.
4. Compute ranking (`bm25`) and expose locale metadata.
5. Parse/create table configuration and runtime config values.
6. Stage token/posting writes in hash form before segment flush to `%_data`.

### Risks / maintenance hotspots
- Memory ownership is intricate (many manual alloc/free paths across parser, AST, synonyms, poslists, hash entries).
- Generated parser section should not be hand-edited; grammar changes must flow from `fts5parse.y`.
- Fixed parser stack depth can trigger overflow on pathological expressions.
- Behavior varies strongly by `detail=` mode; unsupported constructs return parse/runtime errors.
- Tokenizer/version bifurcation (`pApi1` vs `pApi2`, locale-aware tokenization) increases compatibility complexity.
- Posting/poslist varint math and rowid deltas are corruption-sensitive.
- Hash entry growth/resize paths and merged sorted scans are performance-critical under heavy indexing.

### Study notes
- Best entry points to read first:
  - `sqlite3Fts5ExprNew()` (parse pipeline),
  - `sqlite3Fts5ExprFirst()/Next()` (execution),
  - `sqlite3Fts5AuxInit()` + `fts5SnippetFunction()/fts5HighlightFunction()/fts5Bm25Function()`,
  - `sqlite3Fts5ConfigParse()` and `sqlite3Fts5ConfigLoad()`,
  - `sqlite3Fts5HashWrite()` for write-path accumulation.
- This is an amalgamated span; code originates from multiple logical files (`fts5_expr.c`, `fts5_aux.c`, `fts5_config.c`, `fts5_hash.c`, `fts5_index.c`, and generated parser code).

### Chunk 35: `chunk-3dd963b4dcf8-00035-of-00037`

### `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `3dd963b4dcf8-00035-of-00037`)

**Purpose**
- Core FTS5 index backend logic for on-disk segment I/O, iteration, merging, delete handling, and integrity checks.
- Implements how `%_data` and `%_idx` records are read/written and how query iterators are built across segment trees and in-memory hash state.

**Key symbols and config paths**
- Core structs: `Fts5SegIter`, `Fts5Iter`, `Fts5SegWriter`, `Fts5DlidxIter`, `Fts5TombstoneArray`, `Fts5TokenDataIter`.
- Iterator flags: `FTS5_SEGITER_ONETERM`, `FTS5_SEGITER_REVERSE`.
- Corruption paths: `FTS5_CORRUPT_ROWID`, `FTS5_CORRUPT_ITER`, `FTS5_CORRUPT_IDX`.
- Detail modes branch behavior heavily: `FTS5_DETAIL_NONE`, `FTS5_DETAIL_COLUMNS`, `FTS5_DETAIL_FULL`.
- Important config knobs used in logic: `nAutomerge`, `nCrisisMerge`, `nDeleteMerge`, `bContentlessDelete`, `bSecureDelete`, `iVersion`, prefix-index settings, tokendata mode.

**Major functional areas in this chunk**
- **Structure lifecycle**: decode/encode/COW (`fts5StructureDecode`, `fts5StructureWrite`, `fts5StructureMakeWritable`, read/invalidate/refcount helpers).
- **Segment/doclist iteration**: page stepping, term/rowid/poslist decoding, reverse iteration, dlidx-assisted skipping (`fts5SegIter*`, `fts5DlidxIter*`).
- **Merged iterator engine**: tournament-tree winner tracking and dedup (`fts5MultiIterDoCompare`, `fts5MultiIterNext`, `fts5MultiIterFinishSetup`).
- **Write path and merges**: page assembly, prefix compression, dlidx writing, flush, level merge/promote/automerge/crisismerge (`fts5Write*`, `fts5IndexMerge*`, `fts5FlushOneHash`).
- **Delete handling**:
  - secure-delete physical rewrite path (`fts5DoSecureDelete`, overflow cleanup, `%_idx` cleanup).
  - contentless-delete tombstones with hash-page rebuild/rehash (`fts5IndexTombstone*`).
- **Query setup variants**: direct term lookup, prefix scan fallback, tokendata iter composition, per-row token mapping.
- **Integrity check**: segment internal consistency, pgidx/doclist-index consistency, checksum-based validation.

**Dependencies**
- SQLite C APIs: blob I/O (`sqlite3_blob_*`), SQL statements (`sqlite3_prepare_v3`, bind/step/reset/finalize), memory allocators.
- FTS5 internal helpers (outside this chunk): varint/buffer/hash/poslist/config utilities (`sqlite3Fts5*`, `fts5*` helpers/macros).

**Integration role**
- This is the operational core behind FTS5 virtual-table indexing/query behavior in the vendored SQLite amalgamation used by `go-sqlite3`.
- It connects higher-level tokenization/query APIs to physical segment storage, compaction policy, and corruption/error surfaces.

**Risks / audit hotspots**
- Dense varint/offset arithmetic across page boundaries (high corruption/OOB risk if invariants break).
- Complex reverse + dlidx + one-term iterator state transitions.
- Secure-delete rewrite logic mutates term/footer layout in place; subtle invariants (`szLeaf`, rowid pointers, pgidx deltas).
- Tombstone hash rebuild heuristics (load/collision behavior, page-count growth) can affect performance and correctness under heavy deletes.
- Many paths convert underlying SQLite `SQLITE_ERROR` to corruption semantics; operationally important for debugging.

**Study notes**
- Best reading order: structure read/write → single `SegIter` lifecycle → `MultiIter` winner-tree logic → writer/merge pipeline → delete/tombstone paths → integrity-check.
- Track these invariants while reading: `szLeaf <= nn`, `iLeafOffset` semantics, doclist boundary fields (`iEndofDoclist`), and ownership/refcount rules for `Fts5Data`/structure/tombstone arrays.

### Chunk 36: `chunk-3dd963b4dcf8-00036-of-00037`

## `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `00036/00037`)

### Purpose in this chunk
This chunk contains most of SQLite FTS5’s runtime plumbing in the amalgamation build:
- Debug/introspection helpers (`fts5_decode`, `fts5_rowid`, `fts5_structure` vtab) for inspecting on-disk FTS5 records.
- Core FTS5 virtual table lifecycle/query/update paths (`xCreate/xConnect/xBestIndex/xFilter/xNext/xColumn/xUpdate/...`).
- FTS5 extension API surface used by ranking/aux functions (`Fts5ExtensionApi` callbacks).
- FTS5 storage layer (`Fts5Storage`) handling shadow tables (`_content`, `_docsize`, `_config`) and index sync.
- Built-in tokenizer registration and implementations (`unicode61`, `ascii`, `trigram`, `porter`) plus Unicode fold/category tables.

### Important symbols and configuration
- Debug-only gates: `#if defined(SQLITE_TEST) || defined(SQLITE_FTS5_DEBUG)` wrap `fts5_decode`, `fts5_rowid`, `fts5_structure`.
- Global/runtime structs:
  - `Fts5Global`, `Fts5FullTable`, `Fts5Cursor`, `Fts5Storage`, `Fts5TokenizerModule`, `Fts5Auxiliary`.
- Query planning flags:
  - `FTS5_BI_*` (`MATCH`, rowid bounds, ORDER BY rank/rowid/desc).
  - Plan enums `FTS5_PLAN_*` (`MATCH`, `SORTED_MATCH`, `SCAN`, `ROWID`, `SPECIAL`).
- Cursor state flags: `FTS5CSR_*` (`EOF`, `REQUIRE_CONTENT`, `REQUIRE_DOCSIZE`, `REQUIRE_POSLIST`, etc.).
- Content modes heavily branch behavior:
  - `FTS5_CONTENT_NORMAL`, `FTS5_CONTENT_NONE`, `FTS5_CONTENT_UNINDEXED`.
- Locale-enabled text path:
  - `fts5_locale()` marker format (`aLocaleHdr`), `sqlite3Fts5IsLocaleValue()`, locale-aware tokenize/read paths.
- Tokenizer config behavior:
  - `unicode61` options (`categories`, `tokenchars`, `separators`, `remove_diacritics`).
  - `trigram` options (`case_sensitive`, `remove_diacritics`) and LIKE/GLOB pattern support mapping.
- Version/source reporting:
  - `fts5_source_id()` literal reports build source id timestamp/hash (`2026-04-09 ...` in this chunk).

### Dependencies and integration role
- Heavy internal coupling to FTS5 subsystems:
  - `sqlite3Fts5Index*`, `sqlite3Fts5Expr*`, `sqlite3Fts5Config*`, `sqlite3Fts5Storage*`, `sqlite3Fts5Tokenize`.
- Uses SQLite core vtab/function APIs:
  - `sqlite3_module`, `sqlite3_create_module_v2`, `sqlite3_create_function`, `sqlite3_prepare_v3`, `sqlite3_vtab_config`.
- Acts as the integration hub between:
  - SQL planner constraints -> FTS expression/index iterators.
  - Row storage/shadow tables -> tokenizer/index writer.
  - User auxiliary/rank/tokenizer extensions -> cursor execution context.

### Risks and edge cases visible here
- Complexity risk: many stateful branches across content modes, detail modes, locale modes, and query plans.
- Corruption-handling paths are explicit (`FTS5_CORRUPT`) and widespread; malformed blobs can trip many decode/integrity guards.
- Cursor reseek/trip logic (`FTS5CSR_REQUIRE_RESEEK`) is correctness-critical under concurrent writes in same connection.
- Locale wrapper data relies on binary header matching; misuse of plain text vs wrapped blob can produce `SQLITE_MISMATCH`.
- Potential code smell in shown `fts5BestIndexMethod` LIKE/GLOB branch:
  - `idxStr += strlen(&idxStr[iIdxStr]);`
  - This pointer adjustment looks inconsistent with surrounding `iIdxStr` accounting and is worth re-checking in upstream source/context.

### Study notes
- For behavior tracing, follow this call chain first:
  - `fts5BestIndexMethod()` -> `fts5FilterMethod()` -> (`fts5CursorFirst` / `fts5CursorFirstSorted`) -> `fts5NextMethod()` -> `fts5ColumnMethod()`.
- For write-path understanding:
  - `fts5UpdateMethod()` -> `sqlite3Fts5Storage(ContentInsert/IndexInsert/Delete)` -> `sqlite3Fts5IndexBeginWrite/Write/Sync`.
- For extension development:
  - Anchor on `sFts5Api` methods (`xInst`, `xPhraseFirst`, `xColumnText`, `xTokenize_v2`) and cursor auxdata lifecycle (`fts5ApiSetAuxdata/GetAuxdata`).
- For tokenizer behavior validation:
  - Compare `unicode61` vs `trigram` pattern support and locale interactions; `porter` is a wrapper tokenizer over a base tokenizer (default `unicode61`).

### Chunk 37: `chunk-3dd963b4dcf8-00037-of-00037`

## CHUNK: `sqlite3-binding.c` (tail region, FTS5 + stmt vtab + amalgamation epilogue)

### Purpose
This chunk contains three functional areas near the end of the SQLite amalgamation embedded in `go-sqlite3`:

1. FTS5 Unicode/varint helpers used by FTS5 indexing internals.
2. `fts5vocab` virtual table implementation (introspection over an existing FTS5 index).
3. `sqlite_stmt` virtual table implementation (introspection over prepared statements), followed by `sqlite3_sourceid()` and amalgamation end guards.

### Important Symbols / Configuration
- Unicode/token helpers:
  - `sqlite3Fts5UnicodeCategory()`, `sqlite3Fts5UnicodeAscii()`
  - Uses generated tables (`aFts5UnicodeBlock`, `aFts5UnicodeMap`, `aFts5UnicodeData`) for category lookup and ASCII token classification.
- Varint codec:
  - `sqlite3Fts5GetVarint32()`, `sqlite3Fts5GetVarint()`, `fts5PutVarint64()`, `sqlite3Fts5PutVarint()`, `sqlite3Fts5GetVarintLen()`
  - Macros: `SLOT_2_0`, `SLOT_4_2_0`, `FTS5_NOINLINE`.
- `fts5vocab` vtab:
  - Types: `Fts5VocabTable`, `Fts5VocabCursor`
  - Modes: `FTS5_VOCAB_COL`, `FTS5_VOCAB_ROW`, `FTS5_VOCAB_INSTANCE`
  - Planner flags: `FTS5_VOCAB_TERM_EQ/GE/LE`, `FTS5_VOCAB_COLUSED_MASK`
  - Main entry: `sqlite3Fts5VocabInit()` registers module name `"fts5vocab"`.
- `stmt` vtab:
  - Types: `StmtRow`, `stmt_vtab`, `stmt_cursor`
  - Columns: SQL text plus stmt-status metrics (`FULLSCAN_STEP`, `SORT`, `AUTOINDEX`, `VM_STEP`, `REPREPARE`, `RUN`, `MEMUSED`)
  - Registration: `sqlite3StmtVtabInit()` exposes module `"sqlite_stmt"` (extension init via `sqlite3_stmt_init` when not core build).
- Build guards:
  - FTS5 code gated by `!defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS5)`
  - stmt vtab gated by `!defined(SQLITE_CORE) || defined(SQLITE_ENABLE_STMTVTAB)` and `!SQLITE_OMIT_VIRTUALTABLE`.

### Dependencies
- Internal SQLite/FTS5 APIs: `sqlite3Fts5IndexQuery`, `sqlite3Fts5Iter*`, `sqlite3Fts5StructureRef/Test/Release`, `sqlite3Fts5FlushToDisk`, `sqlite3Fts5TableFromCsrid`, poslist decoders.
- SQLite vtab API lifecycle: `xConnect/xCreate/xBestIndex/xOpen/xFilter/xNext/xColumn/xRowid/xEof/xClose`.
- Standard SQLite memory and stmt APIs: `sqlite3_malloc64/free`, `sqlite3_prepare_v2`, `sqlite3_next_stmt`, `sqlite3_stmt_status`, `sqlite3_sql`.

### Integration Role
- `fts5vocab` provides SQL-visible introspection of term/document statistics from FTS5 indexes, used for analysis/debugging/search diagnostics.
- `sqlite_stmt` provides runtime visibility into active prepared statements and execution counters, useful for profiling and observability.
- Both modules are optional features wired into the amalgamated library and activated by compile-time flags.

### Risks / Edge Cases
- FTS5 cursor logic is stateful and dense; incorrect iterator/structure lifetime handling would risk stale reads or corruption signaling (`FTS5_CORRUPT`).
- `fts5vocab` recursion guard (`bBusy`) prevents recursive self-reference; misuse around this path can surface “recursive definition” errors.
- `term <=` bound uses copied raw text bytes; binary/text collation assumptions are bytewise (`memcmp`) in this path.
- Varint routines are performance-optimized and branch-heavy; subtle bugs here would affect index encoding/decoding correctness broadly.
- `sqlite_stmt` snapshots current prepared statements into heap rows on filter; memory usage scales with statement count and SQL text length.

### Study Notes
- Good call-flow to trace: `fts5VocabFilterMethod()` -> `fts5VocabNextMethod()` -> `fts5VocabColumnMethod()`.
- For FTS5 behavior, compare handling across `FTS5_DETAIL_FULL`, `FTS5_DETAIL_COLUMNS`, `FTS5_DETAIL_NONE`.
- For performance understanding, inspect why 1/2/3-byte varint cases are manually unrolled and larger cases delegated.
- This is amalgamated vendor code; prefer upstream SQLite diffs for semantic changes rather than local edits.
