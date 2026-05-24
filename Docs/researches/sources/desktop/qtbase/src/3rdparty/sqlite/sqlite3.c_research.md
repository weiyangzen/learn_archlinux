# Research: sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c`
Chunk count: 37

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00001-of-00037_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00002-of-00037_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00003-of-00037_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00004-of-00037_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00005-of-00037_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00006-of-00037_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00007-of-00037_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00008-of-00037_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00009-of-00037_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00010-of-00037_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00011-of-00037_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00012-of-00037_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00013-of-00037_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00014-of-00037_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00015-of-00037_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00016-of-00037_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00017-of-00037_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00018-of-00037_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00019-of-00037_research.md` |
| 20 | 4980736-5242880 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00020-of-00037_research.md` |
| 21 | 5242880-5505024 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00021-of-00037_research.md` |
| 22 | 5505024-5767168 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00022-of-00037_research.md` |
| 23 | 5767168-6029312 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00023-of-00037_research.md` |
| 24 | 6029312-6291456 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00024-of-00037_research.md` |
| 25 | 6291456-6553600 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00025-of-00037_research.md` |
| 26 | 6553600-6815744 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00026-of-00037_research.md` |
| 27 | 6815744-7077888 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00027-of-00037_research.md` |
| 28 | 7077888-7340032 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00028-of-00037_research.md` |
| 29 | 7340032-7602176 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00029-of-00037_research.md` |
| 30 | 7602176-7864320 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00030-of-00037_research.md` |
| 31 | 7864320-8126464 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00031-of-00037_research.md` |
| 32 | 8126464-8388608 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00032-of-00037_research.md` |
| 33 | 8388608-8650752 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00033-of-00037_research.md` |
| 34 | 8650752-8912896 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00034-of-00037_research.md` |
| 35 | 8912896-9175040 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00035-of-00037_research.md` |
| 36 | 9175040-9437184 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00036-of-00037_research.md` |
| 37 | 9437184-9489774 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c/chunk-eb3477f85b53-00037-of-00037_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-eb3477f85b53-00001-of-00037`

## CHUNK `chunk-eb3477f85b53-00001-of-00037`  
**Source:** `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (bytes `0-262144`)

### Purpose
This opening chunk is mostly the **amalgamation prologue + internal/public headers** (`sqliteInt.h`, `msvc.h`, `vxworks.h`, embedded `sqlite3.h`).  
It defines build/platform behavior and a large portion of SQLite’s public C API contracts, constants, and ABI surface, not core algorithm implementations yet.

### Important symbols and configuration
- Build identity and release metadata:
  - `SQLITE_VERSION "3.53.1"`, `SQLITE_SOURCE_ID`, SCM branch/tag macros.
- Amalgamation/internal linkage:
  - `SQLITE_CORE`, `SQLITE_AMALGAMATION`, `SQLITE_PRIVATE`.
- Platform/compiler feature gates:
  - `GCC_VERSION`, `MSVC_VERSION`, `SQLITE_HAVE_C99_MATH_FUNCS`.
  - LFS macros (`_FILE_OFFSET_BITS 64`, `_LARGEFILE_SOURCE`) unless `SQLITE_DISABLE_LFS`.
  - OS/compiler branches for MSVC, VxWorks, MinGW quirks.
- Core API type and object declarations:
  - `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_file`, `sqlite3_io_methods`, `sqlite3_vfs`.
- Large constant families:
  - Primary/extended result codes (`SQLITE_OK`, `SQLITE_IOERR_*`, etc.).
  - Open flags (`SQLITE_OPEN_*`), sync flags, lock levels.
  - File-control opcodes (`SQLITE_FCNTL_*`).
  - Global config options (`SQLITE_CONFIG_*`) and per-connection config (`SQLITE_DBCONFIG_*`).
  - Prepare flags (`SQLITE_PREPARE_*`), runtime limits (`SQLITE_LIMIT_*`), authorizer actions.
- API declarations covered include initialization/configuration, open/close, exec/prepare, tracing/progress/busy handlers, memory API, URI filename helpers, error reporting, and binding contract docs (commentary reaches into bind semantics).

### Dependencies
- Standard/system headers: `stdarg.h`, plus conditional `vxWorks.h`, `pthread.h`, MinGW headers.
- Strong dependency on compile-time macro environment (`SQLITE_THREADSAFE`, `SQLITE_OMIT_*`, platform macros, VFS-related options).
- Public API here is designed to be consumed by external code; VFS and extension callbacks are major integration points.

### Integration role in repo
- This is vendored SQLite inside Qt (`qtbase/src/3rdparty/sqlite`), acting as a **self-contained DB engine translation unit**.
- Header content embedded here defines ABI expected by any Qt-side SQLite usage (driver/plugins/wrappers) and by extension/VFS integrations.
- Early macro decisions in this chunk materially shape behavior/perf/safety for all downstream SQLite code in later chunks.

### Risks and sharp edges
- Threading/config misuse:
  - `sqlite3_config()` timing rules are strict (many options pre-init only).
  - Confusion between compile-time `SQLITE_THREADSAFE` and runtime mode selection.
- VFS correctness hazards:
  - `xRead` short-read zero-fill requirement; violating this can corrupt DB.
  - Locking and file-control contracts are precise; custom VFS bugs can be catastrophic.
- Flag misuse:
  - `SQLITE_OPEN_EXCLUSIVE` is VFS-only/no-op for `sqlite3_open_v2()` (historically ignored; may error in future).
  - URI parameters can silently alter behavior (`immutable`, `nolock`, `mode`, `vfs`).
- Memory API contract pitfalls:
  - allocator replacement/mutex hooks must satisfy strict semantics; bad implementations break core invariants.

### Study notes
- This chunk is primarily **API/spec text**; treat it as authoritative contract documentation.
- For deeper behavior, next chunks should be mined for:
  - Actual implementations of open/prepare/step/error paths.
  - Compile-option tables and omitted-feature branches.
  - VFS backends and pager/WAL interactions tied to these constants.
- Useful research tactic: map each `SQLITE_CONFIG_*`, `SQLITE_DBCONFIG_*`, and `SQLITE_FCNTL_*` to implementation call sites to separate documented vs effective behavior in this vendored build.

### Chunk 2: `chunk-eb3477f85b53-00002-of-00037`

## File: `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (chunk `262144-524288`)

### Purpose
This chunk is a large **public API contract block** (docs + declarations + constants) inside SQLite’s amalgamation. It defines behavior, lifetimes, threading rules, and feature flags for core runtime interfaces rather than implementing algorithms.

### Important symbols / configuration
- **Prepared statement lifecycle & data access**
  - `sqlite3_bind_*`, `sqlite3_step`, `sqlite3_reset`, `sqlite3_finalize`
  - `sqlite3_column_*`, `sqlite3_data_count`, `sqlite3_bind_parameter_*`
- **Type/encoding constants**
  - `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`
  - `SQLITE_UTF8/UTF16*`, `SQLITE_UTF8_ZT`
  - Destructor sentinels: `SQLITE_STATIC`, `SQLITE_TRANSIENT`
- **User-defined SQL extensibility**
  - `sqlite3_create_function*`, `sqlite3_result_*`, `sqlite3_value_*`
  - Flags: `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`
- **Collation & extension loading**
  - `sqlite3_create_collation*`, `sqlite3_load_extension`, `sqlite3_enable_load_extension`, auto-extension APIs
- **Virtual table ABI**
  - `sqlite3_module`, `sqlite3_vtab`, `sqlite3_vtab_cursor`, `sqlite3_index_info`
  - Constraint/scan flags: `SQLITE_INDEX_CONSTRAINT_*`, `SQLITE_INDEX_SCAN_*`
  - Config APIs: `sqlite3_vtab_config`, `sqlite3_vtab_on_conflict`, `sqlite3_vtab_nochange`
- **I/O and system integration**
  - Incremental BLOB I/O (`sqlite3_blob_*`)
  - VFS registration (`sqlite3_vfs_*`)
  - Mutex API/types (`sqlite3_mutex_*`, `sqlite3_mutex_methods`)
  - Page cache plugin ABI (`sqlite3_pcache_methods2`)
  - Backup/WAL/status APIs (`sqlite3_backup_*`, `sqlite3_wal_*`, `sqlite3_status*`, `sqlite3_db_status*`, `sqlite3_stmt_status`)
- **Compile-time gated features mentioned**
  - Examples: `SQLITE_ENABLE_COLUMN_METADATA`, `SQLITE_ENABLE_CEROD`, `SQLITE_ENABLE_UNLOCK_NOTIFY`, `SQLITE_OMIT_DEPRECATED`, shared-cache and memory-management options.

### Dependencies
- Relies on core opaque types: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vfs`, etc.
- Behavior varies by **build flags** and **platform VFS/mutex implementations**.
- Many callbacks require caller-provided functions with strict signature/lifetime/threading contracts.

### Integration role
- Serves as the **stable ABI surface** used by Qt’s embedded SQLite third-party copy.
- Defines how higher-level Qt/consumer code should bind values, execute statements, extend SQL, manage BLOBs, hooks, WAL, and custom storage primitives.

### Risks / sharp edges
- Frequent **undefined behavior** zones: invalid statement state, wrong encoding flag, bad pointer lifetime, cross-thread misuse.
- Callback APIs are often **non-reentrant**; calling back into SQLite from certain hooks can deadlock/crash.
- Security-sensitive APIs: extension loading and application-defined functions without `DIRECTONLY/INNOCUOUS`.
- Global mutable dirs (`sqlite3_temp_directory`, `sqlite3_data_directory`) are thread-unsafe and legacy-prone.
- Virtual table `xBestIndex` contracts are version-sensitive (`estimatedRows`, `idxFlags` availability by SQLite version).

### Study notes
- Treat this chunk as a **reference spec** for API semantics and ownership rules.
- Focus first on:
  1. Statement lifecycle (`prepare -> bind -> step -> column -> reset/finalize`)
  2. Function/collation registration + destructor ownership
  3. Virtual table planner contract (`sqlite3_index_info`)
  4. WAL/backup concurrency constraints
- When reviewing call sites, verify: encoding correctness, destructor choice (`STATIC` vs `TRANSIENT`), thread affinity, and compile-time feature assumptions.

### Chunk 3: `chunk-eb3477f85b53-00003-of-00037`

## Chunk Notes: `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (bytes 524288–786432)

### Purpose
This chunk is mostly the **amalgamated interface layer**: public SQLite API declarations/docs (`sqlite3.h`, `sqlite3rtree.h`, `sqlite3session.h`, `fts5.h`) followed by a transition into internal core headers (`sqliteInt.h`, `sqliteLimit.h`, `os.h`, `pager.h`).  
It defines contracts, compile-time gates, constants, and subsystem boundaries more than executable logic.

### Important symbols and configuration
- Virtual table planning APIs:
  - `sqlite3_vtab_distinct()`, `sqlite3_vtab_in()`, `sqlite3_vtab_in_first()/next()`, `sqlite3_vtab_rhs_value()`.
  - Critical rule: setting `orderByConsumed` incorrectly can return wrong results.
- Scan status instrumentation:
  - `sqlite3_stmt_scanstatus[_v2]`, `sqlite3_stmt_scanstatus_reset()`.
  - Opcodes `SQLITE_SCANSTAT_*`, flag `SQLITE_SCANSTAT_COMPLEX`.
  - Gated by `SQLITE_ENABLE_STMT_SCANSTATUS`.
- Preupdate/snapshot/serialization:
  - Preupdate APIs under `SQLITE_ENABLE_PREUPDATE_HOOK`.
  - Snapshot APIs under `SQLITE_ENABLE_SNAPSHOT`.
  - `sqlite3_serialize()` / `sqlite3_deserialize()` and flags (`SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_*`).
- Session/change APIs (`sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`):
  - Extensive conflict semantics (`SQLITE_CHANGESET_*`), apply flags (`SQLITE_CHANGESETAPPLY_*`), streaming variants (`*_strm`).
  - Includes “experimental” notes on some v2/v3 APIs.
- FTS5 extension surface:
  - `Fts5ExtensionApi`, tokenizer interfaces (`fts5_tokenizer`, `fts5_tokenizer_v2`), tokenizer flags (`FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`), registration via `fts5_api`.
- Core limits/defaults (`sqliteLimit.h`):
  - `SQLITE_MAX_LENGTH`, `SQLITE_MAX_COLUMN`, `SQLITE_MAX_SQL_LENGTH`, parser/expr depth, page sizes, attached DB count, etc.
- Platform/build wiring:
  - OS selection macros (`SQLITE_OS_UNIX/WIN/OTHER/KV`), endian detection, atomic intrinsics, thread-safety defaults, mmap defaults, temp-file prefix, locking byte layout.
- Pager interface/constants:
  - Journal modes (`PAGER_JOURNALMODE_*`), sync flags, locking modes, `sqlite3Pager*` API declarations.

### Dependencies
- Heavy compile-time dependency graph via feature macros (`SQLITE_ENABLE_*`, `SQLITE_OMIT_*`, OS/compiler defines).
- Session module depends on preupdate-hook behavior.
- Snapshot APIs depend on WAL state and transaction state.
- OS/pager interfaces depend on VFS layer (`sqlite3_file`, `sqlite3_vfs`).
- FTS5 extension/tokenizer contracts depend on tokenizer callback correctness and query/runtime context.

### Integration role
- Serves as the **contract hub** between:
  - SQL planner/runtime and virtual table implementations.
  - Session/change replication APIs and clients.
  - FTS5 extension ecosystem and core FTS runtime.
  - Pager/OS abstraction and storage engine internals.
- Also centralizes global defaults and hard limits that shape behavior across the whole build.

### Risks and sharp edges
- Many APIs explicitly say “undefined and probably harmful” outside required call context (`xBestIndex`, `xFilter`, preupdate callbacks, etc.).
- Wrong `orderByConsumed` usage in virtual tables can silently corrupt query correctness.
- Snapshot handles can become invalid due to checkpoint/WAL lifecycle.
- `deserialize()` + WAL-mode caveat can lead to `SQLITE_CANTOPEN` if input format isn’t adjusted.
- Compile-time option combinations can be incompatible (`SQLITE_MMAP_READWRITE` vs `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`, etc.).
- Changing defaults/limits may impact compatibility, memory behavior, and parser/planner constraints.

### Study notes
- This chunk is largely API/spec text; verify runtime behavior in implementations (`vtab`, `session`, `pager`, `os_*`, `fts5` source sections).
- Track feature flags enabled in the consuming Qt build to know which APIs are actually live.
- Chunk ends mid-`pager.h` declarations, so pager coverage is partial here.

### Chunk 4: `chunk-eb3477f85b53-00004-of-00037`

## Chunk `chunk-eb3477f85b53-00004-of-00037` (`sqlite3.c`, partial)

### Purpose
This chunk is a large **interface/definition slab** from SQLite’s amalgamation, not executable logic. It stitches together major internal headers (`btree.h`, `vdbe.h`, `pcache.h`, `mutex.h`, and large parts of `sqliteInt.h`) that define cross-module contracts, feature flags, core structs, and opcode metadata.

### Important symbols and configuration
- **Pager/Btree boundary**
  - `sqlite3Pager*` and `sqlite3Btree*` APIs define DB file access, transactions, savepoints, checkpoints, metadata, cursor ops, and insert/delete flags (`BTREE_*`, `BTREE_HINT_*`).
  - Compile-time gates: `SQLITE_OMIT_WAL`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_MAX_MMAP_SIZE`.
- **VDBE interface**
  - Core VM structs: `Vdbe`, `VdbeOp`, `SubProgram`, `SubrtnSig`.
  - Opcode table (`OP_*`) and opcode property bits (`OPFLG_*`) plus `SQLITE_MX_JUMP_OPCODE`.
  - P4 payload type system (`P4_*`) is central to operand ownership/lifetime semantics.
- **Page cache subsystem**
  - `PgHdr`, `PCache`, and dirty/write/sync state flags (`PGHDR_*`).
  - Cache lifecycle and pressure/spill APIs (`sqlite3Pcache*`).
- **Threading/mutex model**
  - Mutex backend selection via macros (`SQLITE_MUTEX_OMIT/NOOP/PTHREADS/W32`) based on `SQLITE_THREADSAFE` and OS macros.
- **Core engine structs (from `sqliteInt.h`)**
  - Connection/global state: `sqlite3`, `Sqlite3Config`.
  - Schema/catalog: `Db`, `Schema`, `Table`, `Index`, `Column`, `CollSeq`, `FKey`.
  - Parser/planner/AST: `Parse`, `Expr`, `ExprList`, `SrcList`, `Select`, `NameContext`, `Walker`, `Upsert`, `Window`.
  - Function registry and behavior flags: `FuncDef`, `FuncDestructor`, `SQLITE_FUNC_*`.
  - Many invariant/compatibility comments tie flags across modules (e.g., `OPFLAG_*` ↔ `BTREE_*`, planner flags).

### Dependencies and integration role
- This chunk defines the **type/flag/prototype contract** linking:
  - SQL parser/codegen (`Parse`, `Expr`, `Select`)
  - VDBE bytecode generation/execution (`VdbeOp`, `OP_*`)
  - Storage engine (`Btree`, `Pager`, `PCache`)
  - Global/runtime config (`sqlite3`, mutex/malloc/pcache providers)
- Heavy use of compile-time feature switches means final behavior/shape depends on build options.

### Risks and maintenance concerns
- **Flag coupling risk**: many “must match” constraints across subsystems; changing one constant can silently break assumptions.
- **Conditional compilation complexity**: different builds expose different fields/APIs; easy to introduce dead or untested paths.
- **Ownership/lifetime pitfalls**: unions and pointer-bearing fields (`p4`, AST unions, schema links) are correctness-sensitive.
- **Large struct fragility**: `sqlite3`, `Parse`, `Expr` are dense and performance-tuned; field-order/size assumptions are explicit.
- **Duplication noise in amalgamation**: repeated declarations (e.g., `sqlite3BtreeCheckpoint`) can obscure true edit points.

### Study notes
1. Read in dependency order: `pcache/pager -> btree -> vdbe -> parse/sqliteInt`.
2. Track compile-time gates first (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_THREADSAFE`) before reasoning about codepaths.
3. Use the comments labeled “Value constraints (enforced via assert())” as a checklist when auditing changes.
4. Treat this chunk as **contracts + invariants**; implementation behavior lives in corresponding `.c` sections outside this slice.

### Chunk 5: `chunk-eb3477f85b53-00005-of-00037`

## Chunk Notes — `sqlite3.c` (bytes `1048576-1310720`)

### Purpose
This chunk is a major “infrastructure slice” of SQLite’s amalgamation: internal API declarations (`sqliteInt.h` tail) plus core runtime subsystems (global config, status accounting, VDBE internals, date/time SQL functions, OS/VFS wrappers, fault hooks, memory allocators, and mutex layers).

### Important Symbols / Configuration
- Internal interface surface (many `SQLITE_PRIVATE` prototypes) for parser, schema, collation, VTab, CTE/upsert/FK, journaling, and VDBE support.
- Compile-time feature gates dominate behavior:
  - `SQLITE_OMIT_*` (feature removal),
  - `SQLITE_ENABLE_*` (feature enablement),
  - `SQLITE_THREADSAFE`, `SQLITE_MEMDEBUG`, `SQLITE_SYSTEM_MALLOC`, `SQLITE_ZERO_MALLOC`, `SQLITE_ENABLE_MEMSYS3/5`.
- `ctime.c` exposes build flags via `sqlite3CompileOptions()` and large `sqlite3azCompileOpt[]`.
- `global.c` defines key globals/tables:
  - `sqlite3Config` default runtime settings,
  - `sqlite3UpperToLower`, `sqlite3CtypeMap`,
  - opcode comparison helpers `sqlite3aLTb/sqlite3aEQb/sqlite3aGTb`,
  - `sqlite3OpcodeProperty`, `sqlite3StrBINARY`, standard type tables.
- `vdbeInt.h` provides core VM structures/flags:
  - `Vdbe`, `VdbeCursor`, `VdbeFrame`, `sqlite3_value` (`Mem` semantics), `sqlite3_context`, many execution/memory helper prototypes.
- `status.c` implements `sqlite3_status64/sqlite3_status` and `sqlite3_db_status64/sqlite3_db_status`.
- `date.c` implements SQL date/time functions and modifier engine:
  - parsing (`parseDateOrTime`, `parseModifier`),
  - conversion (`computeJD`, `computeYMD`, `computeHMS`),
  - registered entrypoint `sqlite3RegisterDateTimeFunctions()`.
- `os.c` wraps VFS/file methods (`sqlite3Os*`) and VFS registry (`sqlite3_vfs_register/find/unregister`) with test fault-injection hooks.
- `fault.c` implements benign malloc hook notifications.
- `mem0/mem1/mem2/mem3/mem5` provide pluggable allocator backends.
- `mutex.c` + `mutex_noop.c` provide mutex abstraction, debug/noop variants, and global mutex bootstrap.

### Dependencies and Integration Role
- Acts as glue between parser/codegen, VDBE execution, pager/VFS I/O, and configurable runtime services (memory/mutex/time).
- Compile-time macro matrix selects which subsystems are active; registration functions (date funcs, VFS, mutex, allocators) wire selected implementations into `sqlite3Config`.
- Status APIs and debug allocators/mutexes integrate with testing and diagnostics paths.

### Risks / Hotspots
- Heavy conditional compilation means behavior can diverge significantly across builds.
- Date/time logic has nuanced edge behavior (timezone parsing, UTC/local conversions, Julian/unix range boundaries, “auto/unixepoch/julianday” modifier constraints).
- Thread-safety/mutex mode mismatches (`noop`/misuse-warning wrappers) can hide or expose concurrency bugs depending on build config.
- Multiple allocator backends increase fragmentation/oom/fault-injection path complexity.
- Global mutable state (`sqlite3Config`, stats, VFS list) requires strict mutex discipline.

### Study Notes
- For behavior triage, first inspect compile options (`sqlite3CompileOptions`) and mutex/memory mode.
- Trace lifecycle via these anchors:
  - `sqlite3MutexInit`, `sqlite3MemSetDefault` / `sqlite3MemGetMemsys*`,
  - `sqlite3OsInit`, `sqlite3_vfs_register`,
  - `sqlite3RegisterDateTimeFunctions`,
  - `sqlite3_status64` and `sqlite3_db_status64`.
- When debugging SQL runtime behavior, combine `vdbeInt.h` structures (`Mem`, cursor/frame state) with date modifier semantics and OS wrapper fault paths.

### Chunk 6: `chunk-eb3477f85b53-00006-of-00037`

## Chunk `chunk-eb3477f85b53-00006-of-00037` Notes  
`sqlite3.c` (amalgamation slice) covering parts of: Unix/Win mutexes, memory allocator, printf/StrAccum, debug treeview, PRNG, worker threads, UTF conversion, utility math/parsing, hash table, opcode-name table start.

### Purpose
This slice is core runtime infrastructure, not SQL grammar/execution logic itself. It provides platform mutex backends, memory management and OOM policy, internal string formatting, debug visualization helpers, random generation, thread abstraction, text encoding conversion, numeric/string utility primitives, and hash table internals used by higher layers.

### Important symbols/configuration
- Mutex backends:
  - `SQLITE_MUTEX_PTHREADS`, `SQLITE_MUTEX_W32`, `SQLITE_HOMEGROWN_RECURSIVE_MUTEX`
  - `sqlite3DefaultMutex()`, `sqlite3MemoryBarrier()`
  - `pthreadMutex*`, `winMutex*`, static mutex arrays for `SQLITE_MUTEX_STATIC_*`
- Memory subsystem:
  - global `mem0` (`alarmThreshold`, `hardLimit`, `nearlyFull`, `mutex`)
  - `sqlite3MallocInit/End`, `sqlite3Malloc/sqlite3Realloc/sqlite3_free`
  - lookaside paths: `sqlite3DbMallocRawNN`, `sqlite3DbFreeNN`, `isLookaside`
  - OOM/error funnel: `sqlite3OomFault`, `sqlite3OomClear`, `sqlite3ApiExit`
- Formatting/string accumulation:
  - `sqlite3_str_vappendf` + custom format classes (`%q/%Q/%w/%T/%S/%r/%z`)
  - `StrAccum` growth/error handling: `sqlite3StrAccumEnlarge`, `sqlite3StrAccumSetError`
- Debug tree printers (`SQLITE_DEBUG`):
  - `sqlite3TreeView*`, `sqlite3Show*` for AST/SELECT/WINDOW/trigger structures
- Random/threading:
  - ChaCha20 state `sqlite3Prng`, `sqlite3_randomness`
  - `sqlite3ThreadCreate/Join` (pthreads, Win32, single-thread fallback)
- Encoding/utilities:
  - UTF conversion macros/functions: `READ_UTF8`, `WRITE_UTF8/UTF16*`, `sqlite3VdbeMemTranslate`
  - numeric conversion: `sqlite3AtoF`, `sqlite3Atoi64`, `sqlite3Int64ToText`
  - overflow-safe arithmetic: `sqlite3AddInt64/SubInt64/MulInt64`
- Hashing:
  - `sqlite3HashInit/Clear/Find/Insert`, `rehash`, case-insensitive `strHash`
- VDBE metadata:
  - beginning of generated `sqlite3OpcodeName()` table.

### Dependencies
- Platform APIs: `pthread.h`, Win32 `CRITICAL_SECTION`, interlocked ops, `_beginthreadex`.
- Global SQLite state/config: `sqlite3GlobalConfig`, status counters, mutex allocator, VFS randomness, parser/AST structs, VDBE `Mem`.
- Compile-time feature flags heavily alter behavior (`SQLITE_DEBUG`, `SQLITE_OMIT_*`, `SQLITE_ENABLE_API_ARMOR`, `SQLITE_THREADSAFE`, `SQLITE_MAX_WORKER_THREADS`).

### Integration role
- These routines are foundational services consumed throughout parser, planner, VDBE, pager/VFS, and public API wrappers.
- Error propagation is centralized here: memory pressure/OOM and formatting limits feed parser/db error state.
- Platform abstraction here makes upper layers mostly OS-agnostic.

### Risks / review hotspots
- Recursive mutex behavior differs by platform/build; homegrown recursive path relies on atomic/coherency assumptions.
- Memory alarm/hard-limit logic is lock-sensitive; incorrect call context can corrupt stats or miss OOM signaling.
- `sqlite3_str_vappendf` is complex and security-sensitive (precision/width, temporary allocation, escaping modes).
- UTF conversion has multiple invalid-sequence paths and compile-time variants (`SQLITE_REPLACE_INVALID_UTF`).
- Thread abstraction can execute tasks synchronously under fault simulation/fallback, affecting timing assumptions in tests.

### Study notes
- Trace startup path: `sqlite3_initialize()` → mutex init → malloc init → subsystem users.
- For memory behavior, follow: `sqlite3Malloc` → `mallocWithAlarm` → `sqlite3MallocAlarm` → `sqlite3_release_memory`.
- For error handling, follow API tail path: `sqlite3ApiExit`/`apiHandleError`.
- For SQL text formatting safety, focus on `%q/%Q/%w` and allocation limits in `printfTempBuf`.
- Treat this chunk as infrastructure layer; opcode semantics and execution logic are only starting at the end of this slice.

### Chunk 7: `chunk-eb3477f85b53-00007-of-00037`

## Chunk `chunk-eb3477f85b53-00007-of-00037` (partial `sqlite3.c`)

### Purpose
- This chunk transitions from VDBE opcode-name metadata into two major OS/VFS layers:
- `os_kv.c`: an experimental key/value-backed SQLite VFS (`kvvfs`), mainly for WASM/local/session storage style environments.
- `os_unix.c` (partial): the core Unix VFS implementation, including locking models, syscall indirection, file I/O, sync/truncate/mmap/WAL shared-memory support, and `sqlite3_io_methods` wiring.

### Important symbols and configuration
- Opcode tail (`opcodes.c`): opcode name/help table entries `Delete` through `Abortable`; mainly for diagnostics/explainability.
- `KVVfsFile`: per-handle state for kvvfs (`zClass`, journal buffer, db size/page size, encoded page buffer).
- `sqlite3_kvvfs_methods sqlite3KvvfsMethods`: indirection table so WASM builds can replace record read/write/delete with JS implementations.
- kvvfs codec:
- `kvvfsEncode()` encodes binary pages/journal to text (hex + base-26 zero-run encoding).
- `kvvfsDecode()` reverses text back to binary.
- kvvfs I/O methods: `kvvfsReadDb/Jrnl`, `kvvfsWriteDb/Jrnl`, `kvvfsSyncJrnl`, file-size/lock/file-control methods.
- Unix core structs:
- `unixFile`: per-open FD state (lock level, inode link, mmap state, flags, shm pointer, error tracking).
- `unixInodeInfo`: process-local lock accounting per inode.
- `unixShmNode` / `unixShm`: WAL shared-memory bookkeeping and lock state.
- Compile-time feature gates heavily shape behavior:
- `SQLITE_OS_KV`, `SQLITE_OS_UNIX`, `SQLITE_OS_KV_OPTIONAL`
- `SQLITE_WASM`, `SQLITE_WASI`
- `SQLITE_ENABLE_LOCKING_STYLE`, `SQLITE_ENABLE_SETLK_TIMEOUT`
- `SQLITE_MAX_MMAP_SIZE`, `SQLITE_OMIT_WAL`
- `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`, platform macros (`__APPLE__`, `__linux__`, `OS_VXWORKS`)

### Dependencies
- POSIX/syscall layer: `open/close/read/write/pread/pwrite/fcntl/ftruncate/fsync/fdatasync/stat/mmap/munmap/ioctl`.
- SQLite internals: `sqlite3_vfs`, `sqlite3_io_methods`, mutexes, logging, randomness, URI params, memory allocators.
- Optional platform APIs: AFP/macOS `fsctl`, VxWorks semaphores, Linux F2FS ioctls.

### Integration role
- kvvfs provides an alternate storage backend where “files” are persisted as text key/value entries (`sz`, `jrnl`, page-number keys).
- unix VFS section is the main production path on Unix-likes, selecting locking strategies (`posix`, `nolock`, `dotlock`, `flock`, `afp`, `nfs`, `proxy`, `vxworks sem`) and attaching them via `IOMETHODS(...)`.
- Shared-memory (`-shm`) and WAL lock orchestration are integrated here and tied into SQLite pager/WAL behavior through `xShmMap/xShmLock/xShmUnmap`.

### Risks and edge cases visible in this chunk
- kvvfs durability/concurrency is intentionally limited: coarse/no-op locking behavior, minimal randomness, experimental status.
- kvvfs relies on fixed-size text buffers/keys (`KVRECORD_KEY_SZ`, `SQLITE_KVOS_SZ`), so malformed or oversized encoded data paths are sensitive.
- Locking code is highly branchy and platform-specific; correctness depends on strict lock-order/mutex invariants (documented in comments).
- POSIX lock semantics are explicitly called out as tricky; internal inode-level lock accounting is critical to avoid cross-thread/process anomalies.
- WAL shared-memory path has many failure modes (readonly shm, map/extend races, lock contention), with nuanced fallback/error mapping.

### Study notes
- Trace lock lifecycle first: `unixLock()`/`posixUnlock()` plus `unixFileLock()` and `sqliteErrorFromPosixError()`.
- For WAL behavior, follow: `unixOpenSharedMemory()` → `unixShmMap()` → `unixShmLock()` → `unixShmUnmap()`.
- For kvvfs understanding, focus on encoding boundary: page/journal text serialization (`kvvfsEncode/Decode`) and sync points (`kvvfsSyncJrnl`, `SQLITE_FCNTL_SYNC` in db file-control).

### Chunk 8: `chunk-eb3477f85b53-00008-of-00037`

## CHUNK: `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (`chunk-eb3477f85b53-00008-of-00037`)

### Purpose
This chunk spans the end of Unix VFS implementation and the beginning of Windows VFS (`os_win.c`) inside SQLite amalgamation. It defines how SQLite opens/deletes/accesses files, resolves paths, loads extensions, handles randomness/time/sleep, and performs locking (including macOS proxy locking and Windows WAL/shared-memory locking).

### Important symbols and configuration
- Unix open/access/path:
  - `unixOpen`, `unixDelete`, `unixAccess`, `unixFullPathname`
  - `DbPath`, `appendOnePathElement`, `appendAllPathElements` for canonical path building + symlink resolution.
- Unix dynamic loading/time/random:
  - `unixDlOpen/unixDlSym/unixDlClose/unixDlError`
  - `unixRandomness`, `unixSleep`, `unixCurrentTimeInt64`, `unixGetLastError`
- Proxy locking (macOS only):
  - `proxyLockingContext`
  - `proxyTakeConch`, `proxyConchLock`, `proxyBreakConchLock`, `proxyTransformUnixFile`, `proxyFileControl`
  - Controlled by `SQLITE_ENABLE_LOCKING_STYLE`, `SQLITE_PREFER_PROXY_LOCKING`, `SQLITE_FORCE_PROXY_LOCKING`, `LOCKPROXYDIR`.
- Unix VFS registration:
  - `sqlite3_os_init`, `sqlite3_os_end`
  - Registers variants like `unix`, `unix-none`, `unix-dotfile`, `unix-afp`, `unix-proxy` depending on macros/platform.
- Windows VFS starts:
  - Core structs: `winFile`, `winVfsAppData`, `winShm`, `winShmNode`
  - Syscall indirection table `aSyscall[]` with `winSetSystemCall/winGetSystemCall/winNextSystemCall`
  - File ops: `winOpen`, `winRead`, `winWrite`, `winTruncate`, `winSync`, `winFileControl`, `winDelete`, `winAccess`
  - Locking: `winLock`, `winUnlock`, `winCheckReservedLock`, `winGetReadLock`
  - WAL shared-memory: `winShmMap`, `winShmLock`, `winShmBarrier`, `winShmUnmap`
  - Optional allocator: `SQLITE_WIN32_MALLOC` (`winMem*` functions).

### Dependencies
- POSIX/Unix: `open`, `unlink`, `stat/lstat/readlink`, `gettimeofday`, `nanosleep`, `dlopen`, `fstatfs`.
- macOS-specific: `statfs`, `MNT_LOCAL`, `gethostuuid`, AFP/NFS locking styles.
- Windows API: `CreateFile*`, `LockFile(Ex)`, `MapViewOfFile`, `CreateFileMapping*`, `FlushFileBuffers`, `GetFileAttributes*`, etc.
- SQLite core hooks:
  - `sqlite3_vfs`, `sqlite3_io_methods`, `sqlite3_file_control`
  - memory/logging/mutex APIs (`sqlite3_malloc64`, `sqlite3_log`, `sqlite3_mutex_*`)
  - URI option parsing (`sqlite3_uri_boolean`, `sqlite3_uri_parameter`).

### Integration role
- This is platform I/O substrate under pager/WAL.  
- Correctness of locking, fsync, path handling, and error mapping here directly determines transaction safety, concurrency behavior, and portability.
- Proxy locking bridges unreliable network filesystem semantics by moving byte-range locks to local proxy files while coordinating with conch files.

### Risks and sharp edges
- Heavy compile-time branching; behavior differs significantly by macro/platform.
- Proxy-locking stale-lock break logic is complex and timing-sensitive (`sleep`/mtime/host-id checks).
- Path canonicalization and symlink traversal limits (`SQLITE_MAX_SYMLINK`) can affect unusual filesystem layouts.
- Windows retry loops for AV/indexer interference may mask latency spikes.
- Mixed lock handles in WAL shared-memory (`bUseSharedLockHandle`) increase state complexity.
- Error handling often maps OS errors to SQLite codes; incorrect mapping can mislead upper layers.

### Study notes
- Treat Unix and Windows halves as separate subsystems with similar VFS contracts.
- For lock debugging, follow call chains from `xLock/xUnlock` and `xShmLock` rather than top-level open.
- For file-open bugs, inspect flag normalization/asserts first (`READONLY/READWRITE/CREATE/EXCLUSIVE/DELETEONCLOSE` invariants).
- For platform-specific incidents, check relevant macros in build config before reasoning about runtime behavior.

### Chunk 9: `chunk-eb3477f85b53-00009-of-00037`

## Chunk `chunk-eb3477f85b53-00009-of-00037` Notes
Source: [sqlite3.c](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c)

### Scope and purpose in this chunk
This slice spans the end of Windows VFS (`os_win.c`), full `memdb.c`, full `bitvec.c`, full `pcache.c`, large parts of `pcache1.c`, and early `pager.c` plus embedded `wal.h`. It covers low-level OS/VFS glue, in-memory DB implementation, bitmap/page-cache internals, and pager/journal state machinery.

### Important symbols and configuration
- `winFullPathnameNoMutex`, `winFullPathname`, `winDl*`, `winRandomness`, `winCurrentTimeInt64`, `sqlite3_os_init`: Windows VFS services and registration (`win32`, `win32-longpath`, `win32-none`, `win32-longpath-none`), with compile-time branches like `SQLITE_WIN32_HAS_WIDE`, `SQLITE_OMIT_LOAD_EXTENSION`.
- `MemStore`, `MemFile`, `memdb_g`, `memdb_vfs`, `sqlite3_serialize`, `sqlite3_deserialize`: in-memory VFS and serialization API surface (`SQLITE_OMIT_DESERIALIZE` gated).
- `Bitvec` + `sqlite3Bitvec{Create,Test,Set,Clear,Destroy}`: adaptive bitset with 3 representations (bitmap/hash/recursive sub-bitvec).
- `PCache` + `sqlite3Pcache*`: dirty-list/refcount middleware over pluggable `pcache2`.
- `PCache1`, `PGroup`, `PgHdr1`, `pcache1_g`: default `pcache2` implementation with hash table + shared/unshared LRU groups.
- `Pager` state constants (`PAGER_OPEN`..`PAGER_ERROR`) and helpers (`pager_unlock`, `pager_end_transaction`, journal header I/O, checksums): rollback-journal control flow.
- Key compile flags steering behavior: `SQLITE_OMIT_WAL`, `SQLITE_ENABLE_MEMORY_MANAGEMENT`, `SQLITE_THREADSAFE`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_ATOMIC_WRITE`, `SQLITE_CHECK_PAGES`.

### Dependencies and integration role
- `memdb_vfs` delegates non-storage functions (`xDlOpen`, randomness, sleep, time, errors) to underlying VFS via `ORIGVFS(pVfs)`.
- `sqlite3_serialize`/`deserialize` bridge high-level API to pager/btree internals; memdb fast-path bypasses disk I/O.
- `bitvec` is used by pager/savepoint/journal tracking for page membership tests.
- `pcache.c` is policy/state layer; `pcache1.c` is default storage backend implementing `sqlite3_pcache_methods2`.
- `pager.c` sits above VFS and pcache, below btree/SQL execution, enforcing durability/locking invariants.
- `wal.h` declarations are embedded to let pager compile against WAL interfaces without separate include context in amalgamation.

### Risks and sharp edges
- Windows pathname conversion has many platform branches (Unicode/ANSI/Cygwin UNC); subtle bugs can appear in edge path formats.
- `memdb` shared-store lifecycle is mutex/refcount sensitive (`SQLITE_MUTEX_STATIC_VFS1` + per-store mutex); misuse can race or leak.
- `memdb` mmap/write-resize interaction is restricted (`nMmap==0` required for resize), easy to violate if altered.
- `sqlite3_serialize(...NOCOPY)` can expose internal memory ownership/lifetime hazards.
- `bitvec` transitions from hash to recursive representation at thresholds; correctness depends on careful rehash/set semantics.
- `pcache` dirty-list + `pSynced` optimization is delicate; wrong flag/list maintenance can break spill/sync correctness.
- `pager` lock-state fallback to `UNKNOWN_LOCK` is a correctness workaround for failed unlocks; changes here are high risk.
- Journal header/checksum logic is corruption-defense critical; format changes are compatibility-sensitive.

### Study notes
- Read this chunk as a layered stack: `VFS -> memdb/OS -> bitvec/pcache -> pager`.
- Focus on invariants in comments; they are effectively executable design contracts.
- The chunk ends mid-`pager_playback_one_page`; rollback-writeback behavior is incomplete here, so defer conclusions about final recovery steps until next chunk.

### Chunk 10: `chunk-eb3477f85b53-00010-of-00037`

## Chunk `chunk-eb3477f85b53-00010-of-00037` — `sqlite3.c` (pager tail + WAL prologue)

### Purpose
This chunk covers the core durability/control plane between SQLite page cache and storage:
- Rollback-journal replay, savepoint replay, and commit/rollback phases (`pager_playback`, `pagerPlaybackSavepoint`, `sqlite3PagerCommitPhaseOne/Two`, `sqlite3PagerRollback`).
- Page I/O/read-path selection (DB file vs WAL vs mmap) and cache lifecycle (`readDbPage`, `getPageNormal`, `getPageMMap`, `pagerStress`, `sqlite3PagerGet`).
- Locking/journal mode transitions and hot-journal recovery (`sqlite3PagerSharedLock`, `hasHotJournal`, `sqlite3PagerSetJournalMode`, `sqlite3PagerOpenWal/CloseWal`).
- Pager object construction/teardown (`sqlite3PagerOpen`, `sqlite3PagerClose`).
- Start of `wal.c`: WAL format, wal-index format, locking model, checksum routines, and early recovery/index helpers.

### Important symbols and configuration
- **Pager state/lock machinery**: `PAGER_OPEN/READER/WRITER_*`, `SHARED/RESERVED/EXCLUSIVE_LOCK`, `pager_wait_on_lock`.
- **Rollback journal path**:
  - Replay/truncate: `pager_playback`, `pager_truncate`.
  - Sync/write ordering: `syncJournal`, `pager_write_pagelist`.
  - Super-journal cleanup: `pager_delsuper`.
- **WAL path**:
  - Begin/read/write/undo: `pagerBeginReadTransaction`, `pagerWalFrames`, `pagerRollbackWal`, `pagerUndoCallback`.
  - WAL entry/opening on demand: `pagerOpenWalIfPresent`, `sqlite3PagerOpenWal`.
- **Page acquisition/writeability**:
  - `sqlite3PagerGet` dispatches to `getPageNormal` / `getPageMMap` / `getPageError`.
  - Write gate: `sqlite3PagerWrite`, `pager_write`, `pagerWriteLargeSector`.
- **Savepoints/subjournal**: `openSubJournal`, `subjournalPage`, `sqlite3PagerSavepoint`, `pagerOpenSavepoint`.
- **Compile-time feature switches** heavily alter behavior:
  - `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_ATOMIC_WRITE`, `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`,
  - `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_USE_SEH`, `SQLITE_TEST/DEBUG`.
- **WAL constants/structures introduced**:
  - `WAL_HDRSIZE`, `WAL_FRAME_HDRSIZE`, `WAL_MAGIC`, `WAL_MAX_VERSION`, `WALINDEX_MAX_VERSION`.
  - `Wal`, `WalIndexHdr`, `WalCkptInfo`, `WalIterator`.
  - Hash/index params: `HASHTABLE_NPAGE`, `HASHTABLE_NPAGE_ONE`, `HASHTABLE_NSLOT`.

### Dependencies
- **VFS layer** (`sqlite3Os*`): open/read/write/sync/truncate/file-control/shm locking/mapping.
- **Page cache layer** (`sqlite3Pcache*`): dirty list, eviction, refcounts, fetch/drop/move.
- **WAL module APIs** (`sqlite3Wal*`): frame lookup/read/write, checkpoint, savepoint undo, lock handling.
- **Bitvec and backup**: `sqlite3Bitvec*`, `sqlite3BackupUpdate/Restart`.
- **B-tree integration** is implicit: pager APIs enforce invariants B-tree relies on (page 1 handling, locking, journaling).

### Integration role
This code is the transactional boundary module:
- Upstream, B-tree asks for pages and writeability.
- Downstream, pager enforces journaling/WAL protocol, lock ordering, sync semantics, and crash-recovery invariants.
- It unifies multiple durability modes (rollback journal, WAL, atomic-write optimizations) behind the same page API.

### Risks and tricky areas
- **State-machine complexity**: many legal paths across `PAGER_*` + WAL/non-WAL branches; easy regression risk.
- **Crash-safety depends on ordering**: subtle sync/header/nRec/update sequencing in `syncJournal` and commit phase.
- **Known assumptions/TODOs in comments**:
  - `pager_delsuper` reads entire super-journal into one allocation (can exceed page size).
  - `pager_playback` assumes `pTmpSpace` is at least `mxPathname+1`.
- **Hot-journal race acknowledged** (`hasHotJournal`): false positives tolerated, corrected by playback under stronger lock.
- **Sector-size > page-size path** (`pagerWriteLargeSector`) is rare and easy to under-test but critical for correctness.
- **mmap + shared-memory reliability** and `SQLITE_USE_SEH` paths are platform-sensitive and nontrivial.

### Study notes
- Trace these flows first:
  1. `sqlite3PagerBegin` -> `sqlite3PagerWrite` -> `sqlite3PagerCommitPhaseOne` -> `sqlite3PagerCommitPhaseTwo`.
  2. Startup read lock path: `sqlite3PagerSharedLock` -> hot-journal detection/replay -> WAL-open-if-present.
  3. Savepoint rollback: `sqlite3PagerSavepoint` -> `pagerPlaybackSavepoint`.
- Build a table of invariants for page 1 (`dbFileVers`, change-counter writes at offsets 24/92/96).
- For WAL understanding in this chunk, focus on:
  - header/frame checksum rules (`walChecksumBytes`, `walEncodeFrame`, `walDecodeFrame`),
  - wal-index lock bytes/read-marks/backfill semantics (`WalCkptInfo`),
  - hash mapping helpers (`walHashGet`, `walIndexAppend`, `walCleanupHash`).
- Chunk ends mid-`walIndexRecover`, so recovery scan completion details are outside this excerpt.

### Chunk 11: `chunk-eb3477f85b53-00011-of-00037`

## Chunk `chunk-eb3477f85b53-00011-of-00037` (`sqlite3.c`, WAL + B-tree internals)

### Purpose
This chunk spans three tightly coupled internals in SQLite’s amalgamation:
- End of `wal.c`: WAL recovery, open/close, checkpointing, read/write transaction entry, frame lookup/read/write, snapshot support, and lock-mode transitions.
- `btmutex.c`: shared-cache B-tree mutex enter/leave logic and deadlock-avoidant lock ordering.
- Start of `btreeInt.h` + `btree.c`: on-disk B-tree format definitions, core structs (`MemPage`, `BtShared`, `BtCursor`), page/cell parsing, freelist/defrag/space allocation, and B-tree open/page-init plumbing.

### Important symbols and configuration
- WAL flow/control: `walIndexRecover`, `sqlite3WalOpen`, `sqlite3WalClose`, `walCheckpoint`, `sqlite3WalCheckpoint`, `walTryBeginRead`, `sqlite3WalBeginWriteTransaction`, `walFrames`.
- WAL read/write safety: `walIndexTryHdr`, `walIndexReadHdr`, `walFindFrame`, `sqlite3WalReadFrame`, `walRestartHdr`, `walRestartLog`.
- WAL concurrency helpers: `walBusyLock`, `WAL_RETRY`, `WAL_RETRY_PROTOCOL_LIMIT`, read-mark slots (`aReadMark[]`), backfill markers (`nBackfill`, `nBackfillAttempted`).
- Compile-time branches:
  - `SQLITE_ENABLE_SETLK_TIMEOUT` (blocking lock timeout path),
  - `SQLITE_USE_SEH` (Windows-style exception recovery path),
  - `SQLITE_ENABLE_SNAPSHOT` (snapshot get/open/check/recover),
  - `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_THREADSAFE`, `SQLITE_OMIT_AUTOVACUUM`.
- B-tree/page internals: `MemPage`, `BtShared`, `Btree`, `BtCursor`, `CellInfo`, page flags `PTF_*`, pointer-map types `PTRMAP_*`, transaction states `TRANS_*`.

### Dependencies
- VFS/OS layer heavily used: `sqlite3OsRead/Write/Sync/Truncate/FileSize/FileControl/ShmMap/ShmUnmap`.
- Pager layer integration: `sqlite3PagerGet/Write/Unref/Lookup/SetPagesize/ReadFileheader`, plus pager callbacks (`pageReinit`).
- Mutex/locking integration: DB mutex, BtShared mutex, shared-memory byte-range locks (`WAL_*_LOCK`).
- Memory helpers: `sqlite3_malloc64`, `sqlite3_free`, bitvec for page-content tracking.

### Integration role in SQLite
- This is core durability/concurrency machinery: WAL guarantees atomic commits and crash recovery while coordinating readers/writers/checkpointers.
- B-tree code consumes pager pages and enforces on-disk layout invariants; it is the structure layer above raw pages and below SQL execution.
- Shared-cache lock/mutex code ensures multiple connections can safely share `BtShared` without deadlocks.

### Risks and tricky areas
- Header races and dirty shared-memory reads are intentionally handled by double-header read + checksum + barriers; regressions here can cause subtle corruption or false recovery.
- `bShmUnreliable` fallback path is complex and correctness-critical for readonly/unwritable `-shm` cases.
- WAL checkpoint/read-mark protocol has high race complexity; small changes can break snapshot isolation or starvation behavior.
- B-tree free-space/defrag/cell-size logic is corruption-sensitive; many explicit `SQLITE_CORRUPT_*` guards indicate tight invariants.
- Behavior varies significantly by compile-time options, so testing only one build config can miss real bugs.

### Study notes
- Read in this order for comprehension: `walIndexReadHdr` -> `walTryBeginRead` -> `walCheckpoint` -> `walFrames`.
- For B-tree internals, track invariants around page header offsets, cell pointer array, freeblocks, and overflow payload split (`minLocal/maxLocal` math).
- When reviewing bugs, first classify them as lock protocol, WAL index consistency, or page-format invariant violations; the code is structured around those fault domains.

### Chunk 12: `chunk-eb3477f85b53-00012-of-00037`

## CHUNK: `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (bytes `2883584-3145728`)

### Purpose
This chunk is core SQLite B-tree engine logic: shared-handle lifecycle, transaction boundaries, page/header validation, cursor navigation, payload/overflow IO, freelist allocation/freeing, page balancing, and row insert/delete mechanics.

### Important symbols and configuration
- Handle/page lifecycle:
  - `sqlite3BtreeClose`, `lockBtree`, `unlockBtreeIfUnused`, `newDatabase`
  - `allocateTempSpace`/`freeTempSpace` (temp cell buffer with alignment/valgrind-safe zeroing)
- Transaction flow:
  - `btreeBeginTrans` / `sqlite3BtreeBeginTrans`
  - `sqlite3BtreeCommitPhaseOne/Two`, `sqlite3BtreeRollback`, `sqlite3BtreeSavepoint`, `sqlite3BtreeBeginStmt`
- Pager/Btree tuning APIs:
  - `sqlite3BtreeSetCacheSize`, `sqlite3BtreeSetSpillSize`, `sqlite3BtreeSetMmapLimit`, `sqlite3BtreeSetPagerFlags`, `sqlite3BtreeSetPageSize`
- Auto-vacuum/pointer map:
  - `setChildPtrmaps`, `modifyPagePointer`, `relocatePage`, `incrVacuumStep`, `autoVacuumCommit`, `finalDbSize`
- Cursor operations:
  - open/close: `btreeCursor`, `sqlite3BtreeCloseCursor`
  - movement/search: `moveToRoot/Child/Parent/Leftmost/Rightmost`, `sqlite3BtreeTableMoveto`, `sqlite3BtreeIndexMoveto`, `sqlite3BtreeNext/Previous`
  - payload: `accessPayload`, `getOverflowPage`, `sqlite3BtreePayload*`, `sqlite3BtreePayloadFetch`
- Mutation/balance:
  - cell/page ops: `fillInCell`, `dropCell`, `insertCell`, `insertCellFast`, `rebuildPage`, `editPage`
  - rebalance: `balance_quick`, `balance_nonroot`, `balance_deeper`, `balance`
  - DML: `sqlite3BtreeInsert`, `sqlite3BtreeDelete`, `sqlite3BtreeTransferRow`
- Compile-time gates/macros seen:
  - `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_DIRECT_OVERFLOW_READ`, `SQLITE_OMIT_INCRBLOB`
  - `BTS_*`, `PTRMAP_*`, `BTALLOC_*`, `BTREE_*`, `CURSOR_*`, `PAGER_*`

### Dependencies
- Strongly coupled to Pager layer: `sqlite3Pager*` APIs (locking, journaling, savepoints, page IO, truncation, mmap, WAL).
- Uses page primitives/helpers: `btreeGetPage`, `getAndInitPage`, `releasePage`, `put4byte/get4byte`, varint encode/decode, cell parsers.
- Shared-cache and DB-handle coordination: connection mutexes, table-lock checks, busy handler, schema/version fields on page 1.

### Integration role
This is the operational core between SQL execution (VDBE) and on-disk format:
- Validates/loads DB header and runtime geometry (`pageSize`, `usableSize`, reserved bytes).
- Enforces transactional correctness and lock-state transitions.
- Maintains structural invariants of B-tree pages during inserts/deletes via rebalance.
- Maintains autovacuum pointer-map correctness during page movement and overflow handling.

### Risks and fragile areas
- Heavy invariant dependence; many corruption exits (`SQLITE_CORRUPT_*`) signal how sensitive pointer, cell-size, and page-boundary checks are.
- Overflow-chain handling is complex; stale `aOverflow` caches must be invalidated on moves/vacuum/commits.
- Multiple compile-time paths alter behavior significantly (WAL, autovacuum, direct overflow read, timeout locking).
- Rebalance/edit logic is dense and stateful (`nOverflow`, sibling packing, pointer-map updates); subtle ordering errors can corrupt tree state.
- Shared-cache cursor interactions are delicate (save/restore/trip cursors on rollback and conflicting writes).

### Study notes
- Read this chunk in pipelines:
  1. transaction entry/exit (`btreeBeginTrans`, commit/rollback),
  2. cursor movement/search,
  3. payload/overflow read-write,
  4. page allocation/free,
  5. rebalance and insert/delete.
- Track key invariants while reading:
  - `pPage->isInit`, `nCell`, `nFree`, `nOverflow`,
  - cursor state machine (`CURSOR_VALID/INVALID/REQUIRESEEK/FAULT/SKIPNEXT`),
  - page-1 header fields (magic, page size, usable size, db size).
- For autovacuum understanding, focus on pointer-map updates around `relocatePage`, `incrVacuumStep`, and `balance_nonroot`.

### Chunk 13: `chunk-eb3477f85b53-00013-of-00037`

## Chunk `chunk-eb3477f85b53-00013-of-00037` Notes (`sqlite3.c` partial)

### Purpose in this chunk
This slice covers four tightly coupled SQLite subsystems inside the amalgamation:
- End of **btree.c**: table/page clearing, drop-table/autovacuum root-page relocation, metadata read/write, integrity checking, shared-cache/lock helpers, incremental blob write path.
- Large part of **backup.c**: implementation of `sqlite3_backup_*` API, page-copy loop, journaling/page-size constraints, restart/update hooks, and VACUUM-style file copy helper.
- Large part of **vdbemem.c**: `Mem` value lifecycle (ownership, encoding, numeric/text conversion, copy/move, limits, extraction from btree payload, literal-to-value conversion).
- Start of **vdbeaux.c**: VDBE program construction/patching/finalization helpers, opcode array growth, P4 memory management, explain/listing support, transaction halt/commit/rollback orchestration.

### Important symbols and configuration switches
- Storage/integrity core:
  - `sqlite3BtreeClearTable`, `btreeDropTable`, `sqlite3BtreeDropTable`
  - `sqlite3BtreeGetMeta`, `sqlite3BtreeUpdateMeta`, `sqlite3BtreeCount`
  - `sqlite3BtreeIntegrityCheck`, `checkTreePage`, `checkList`, `checkPtrmap`
- Backup core:
  - `struct sqlite3_backup`, `sqlite3_backup_init/step/finish`
  - `backupOnePage`, `attachBackupObject`, `sqlite3BackupUpdate`, `sqlite3BackupRestart`
- VDBE value core:
  - `sqlite3VdbeMemGrow`, `sqlite3VdbeMemMakeWriteable`, `sqlite3VdbeMemSetStr`, `sqlite3ValueText`
  - `sqlite3VdbeMemNumerify`, `sqlite3VdbeMemCast`, `sqlite3VdbeIntValue`, `sqlite3VdbeRealValue`
- VDBE assembly/lifecycle:
  - `sqlite3VdbeAddOp*`, `sqlite3VdbeChangeP*`, `resolveP2Values`, `sqlite3VdbeMakeReady`
  - `sqlite3VdbeHalt`, `sqlite3VdbeReset`, `vdbeCommit`, `sqlite3VdbeCloseStatement`
- Compile-time feature gates heavily affect behavior:
  - `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_INTEGRITY_CHECK`, `SQLITE_OMIT_WAL`
  - `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_OMIT_INCRBLOB`, `SQLITE_OMIT_UTF16`
  - `SQLITE_ENABLE_STAT4`, `SQLITE_ENABLE_EXPLAIN_COMMENTS`, `SQLITE_DEBUG`

### Dependencies and integration role
- Depends on pager/btree/OS/VFS primitives: page fetch/write/truncate/sync, journal/WAL mode, pointer-map, transaction phases.
- Bridges parser/planner/runtime:
  - `vdbemem.c` converts SQL literals/expr outputs into runtime `Mem` values.
  - `vdbeaux.c` builds opcode programs and manages execution-state transitions.
- Backup logic integrates pager callbacks with mutex discipline to keep destination consistent during source changes.
- Integrity checking integrates page-format invariants with autovacuum pointer-map validation.

### Risks and fragile areas
- Locking/mutex ordering in backup (`src db mutex` then btree, plus destination mutex) is correctness-critical.
- Autovacuum root-page relocation and pointer-map checks are corruption-sensitive if metadata updates fail mid-flow.
- `Mem` ownership flags (`MEM_Dyn`, `MEM_Ephem`, `MEM_Static`, `MEM_Zero`) are easy to misuse; wrong transitions can leak, double-free, or alias invalid memory.
- Numeric/string dual-representation logic can cause subtle comparison/index consistency bugs if invariants are broken.
- Halt/commit path (`sqlite3VdbeHalt`) mixes FK checks, statement savepoints, and multi-db commit; error-path regressions can affect atomicity.

### Study notes
- Trace one end-to-end path: `sqlite3_backup_step()` → `backupOnePage()` → commit/truncate branch.
- For corruption analysis, read `checkTreePage()` together with `btreeInitPage()`/`btreeComputeFreeSpace()` assumptions.
- For runtime type bugs, map every `Mem.flags` transition through `sqlite3VdbeMemSetStr`, `sqlite3VdbeMemNumerify`, `sqlite3ValueText`.
- For transaction semantics, follow `sqlite3VdbeHalt()` decision branches for `OE_Fail/OE_Abort`, special IO/NOMEM errors, and statement vs full rollback.

### Chunk 14: `chunk-eb3477f85b53-00014-of-00037`

## Chunk `chunk-eb3477f85b53-00014-of-00037` (`sqlite3.c`, partial)

### Purpose
This chunk is core VDBE/runtime infrastructure in SQLite’s amalgamation, spanning the end of `vdbeaux.c`, most of `vdbeapi.c`, all of `vdbetrace.c`, and the start of `vdbe.c` (opcode engine). It covers statement lifecycle, record serialization/comparison, public stmt/value/bind/result APIs, tracing, and the VM execution loop.

### Important symbols and configuration
- **Lifecycle/memory**
  - `sqlite3VdbeFinalize`, `sqlite3VdbeDelete`, `sqlite3VdbeClearObject`
  - `sqlite3VdbeDeleteAuxData`, `sqlite3_set_auxdata`, `sqlite3_get_auxdata`
- **Cursor/state recovery**
  - `sqlite3VdbeFinishMoveto`, `sqlite3VdbeHandleMovedCursor`, `sqlite3VdbeCursorRestore`
- **Record encoding/decoding**
  - `sqlite3SmallTypeSizes`, `sqlite3VdbeSerialTypeLen`, `sqlite3VdbeSerialGet`
  - `sqlite3VdbeAllocUnpackedRecord`, `sqlite3VdbeRecordUnpack`
- **Comparison path**
  - `sqlite3MemCompare`, `sqlite3BlobCompare`, `sqlite3IntFloatCompare`
  - `sqlite3VdbeRecordCompareWithSkip`, `vdbeRecordCompareInt`, `vdbeRecordCompareString`, `sqlite3VdbeFindCompare`
- **Index helpers**
  - `sqlite3VdbeIdxRowid`, `sqlite3VdbeIdxKeyCompare`, `sqlite3VdbeFindIndexKey`
- **Public stmt API flow**
  - `sqlite3_finalize`, `sqlite3_reset`, `sqlite3_step`, internal `sqlite3Step`
  - `sqlite3_bind_*`, `sqlite3_column_*`, `sqlite3_stmt_*`, `sqlite3_expanded_sql`
- **Tracing**
  - `sqlite3VdbeExpandSql` plus tokenizer-based host-parameter expansion
- **VM engine start**
  - `sqlite3VdbeExec` and many opcode handlers (`OP_Goto`, `OP_Halt`, `OP_Column` prelude, arithmetic/comparison/NULL/control-flow ops)
- **Notable compile-time flags**
  - `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_OMIT_TRACE`, `SQLITE_OMIT_UTF16`, `SQLITE_ENABLE_API_ARMOR`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_ENABLE_NORMALIZE`, `SQLITE_MIXED_ENDIAN_64BIT_FLOAT`, `SQLITE_OMIT_AUTORESET`

### Dependencies
- B-tree/pager/cursor layer: `sqlite3Btree*`, payload reads, cursor movement/restore.
- Core value/memory layer: `Mem`, `sqlite3VdbeMem*`, affinity/conversion helpers.
- Collation and text encoding: `CollSeq`, UTF conversions, `sqlite3ValueText`.
- Statement/compiler metadata: `KeyInfo`, `UnpackedRecord`, VDBE op arrays.
- Mutex/error plumbing: `sqlite3_mutex_*`, `sqlite3ApiExit`, `sqlite3Error`.

### Integration role
- Bridges **on-disk record format** and **runtime typed values**.
- Implements the **public C API behavior** for stepping/reset/finalize/bind/column access.
- Supplies the **optimized key-compare primitives** used by index operations.
- Provides **trace/profiling/scanstats hooks** for observability.
- Begins the **bytecode interpreter core**, where SQL execution semantics are enforced opcode-by-opcode.

### Risks and sharp edges
- Corruption-sensitive parsing (`varint`, header sizes, serial lengths) must preserve bounds checks.
- Optimized compare paths rely on strict assumptions (header-size limits, padding/overread allowances).
- NaN treatment as NULL affects comparison and type behavior.
- Auxdata and shallow-copy lifetimes are subtle; leaks/UAF risk if flags or destructors are mishandled.
- Reprepare/expired-statement paths in `sqlite3_step` are correctness-critical for schema changes.
- Opcode section has formatting/tooling constraints (autogenerated opcode tables/docs).

### Study notes
- Follow execution chain: `sqlite3_step` → `sqlite3Step` → `sqlite3VdbeExec`.
- Keep a mental model of `Mem.flags` transitions (`MEM_Int`, `MEM_Real`, `MEM_Str`, `MEM_Blob`, `MEM_Null`, `MEM_IntReal`).
- Compare generic vs optimized record comparison (`sqlite3VdbeRecordCompareWithSkip` vs `vdbeRecordCompareInt/String`).
- Track compile-time feature branches when reading behavior (hooks, tracing, UTF16, scanstatus).

### Chunk 15: `chunk-eb3477f85b53-00015-of-00037`

## CHUNK Notes — `sqlite3.c` (VDBE core + start of incrblob/sorter)
Source: [sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c)

### Purpose
This chunk is the heart of SQLite VM execution (`sqlite3VdbeExec`) across many opcodes: row decoding/encoding, cursor movement, transaction/savepoint control, schema and pager operations, virtual-table dispatch, sorter/ephemeral structures, rowset/filter ops, and aggregate/function execution. It also includes error-exit paths (`abort_due_to_error`) and begins `vdbeblob.c`/`vdbesort.c`.

### Important symbols and behavior
- `OP_Column`: decodes record headers and values with caching (`aType[]`, `aOffset[]`, `nHdrParsed`), supports pseudo-cursors, deferred moveto, overflow-page fetch, and short-cuts for `length()/typeof()` flags.
- `OP_TypeCheck` / `OP_Affinity` / `OP_MakeRecord`: strict typing and record serialization logic (serial types, varint header, null-trim behavior, `MEM_IntReal` handling).
- Seek/scan family: `OP_Seek*`, `OP_Found/NotFound/NoConflict/IfNoHope`, `OP_Idx*`, `OP_DeferredSeek/FinishSeek` manage index/table positioning and IN-early-out optimizations (`seekHit`).
- Data mutation: `OP_Insert`, `OP_Delete`, `OP_IdxInsert`, `OP_IdxDelete`, `OP_RowCell` connect VM registers to btree payload APIs and update/preupdate hooks.
- Cursor lifecycle: `OpenRead/OpenWrite/ReopenIdx/OpenEphemeral/OpenDup/OpenPseudo/SorterOpen/Close/NullRow/Rewind/Next/Prev`.
- Transaction and schema control: `OP_Savepoint`, `OP_AutoCommit`, `OP_Transaction`, `ReadCookie/SetCookie`, `ParseSchema`, `Drop*`, `Destroy/Clear`.
- Function/aggregate runtime: `OP_AggStep/AggFinal/AggValue`, `OP_Function/PureFunc`, subtype ops.
- Error handling funnel: `too_big`, `no_mem`, `abort_due_to_interrupt`, `abort_due_to_error` normalize rc and perform halt/reset side effects.

### Configuration and compile-time gates
Heavy feature gating via:
- `SQLITE_ENABLE_NULL_TRIM`, `SQLITE_ENABLE_COLUMN_USED_MASK`, `SQLITE_ENABLE_CURSOR_HINTS`
- `SQLITE_OMIT_*` families: `VIRTUALTABLE`, `TRIGGER`, `FOREIGN_KEY`, `WAL`, `PRAGMA`, `AUTOVACUUM`, `INCRBLOB`, `INTEGRITY_CHECK`, etc.
- Debug/test code paths: `SQLITE_DEBUG`, `SQLITE_TEST`, `VDBE_PROFILE`, `SQLITE_ENABLE_STMT_SCANSTATUS`.

### Dependencies
- Btree/pager/storage layer: `sqlite3Btree*`, `sqlite3Pager*`, WAL/checkpoint hooks.
- VM runtime structures: `Vdbe`, `VdbeCursor`, `Mem`, `UnpackedRecord`, `Table`, `Index`, `KeyInfo`.
- Extension surfaces: virtual table module callbacks (`xFilter/xNext/xColumn/xUpdate/...`), update hooks, preupdate hooks, trace/progress callbacks.

### Integration role
This is the execution junction where planner-emitted bytecode becomes storage operations and SQL semantics. It enforces runtime typing, transaction boundaries, schema coherency, cursor semantics, and extension callback contracts.

### Risks and edge cases
- Corrupt-record tolerance in `OP_Column` includes historical overread acceptance paths (`aOffset[0]==0`), intentionally permissive but subtle.
- Many invariants are `assert()`-only; release builds rely on generator/runtime discipline.
- Cursor state coupling (`deferredMoveto`, `seekResult`, `cacheStatus`) is fragile under incorrect opcode sequencing.
- Hook paths can alter behavior; incrblob write preupdate path has explicit TODO/commented semantic compromise.
- Schema-change/autocommit transitions can invalidate statements mid-execution (`SQLITE_SCHEMA`, expiry logic).

### Study notes
- Follow these flows first:
  1. `OP_Column` decode/cache/overflow path.
  2. `OP_MakeRecord` serial type and header-size computation.
  3. Seek opcodes + `Idx*` comparisons + `seekHit` optimization.
  4. Mutation ops (`Insert/Delete/IdxInsert/IdxDelete`) with hooks.
  5. Unified error-exit handling.
- `vdbeblob.c` start shows incremental BLOB implemented via a tiny internal VDBE program (`TableLock/OpenRead/NotExists/Column/ResultRow/Halt`) and row reseek (`blobSeekToRow`).
- `vdbesort.c` intro documents sorter architecture: PMA spill/merge, optional worker-thread pipeline, and core structs (`VdbeSorter`, `SortSubtask`, `MergeEngine`, `PmaReader`).

### Chunk 16: `chunk-eb3477f85b53-00016-of-00037`

## Chunk Research Notes (`sqlite3.c`, partial amalgamation slice)

### 1) `vdbesort.c` (tail): external sorter, PMA I/O, merge tree, threading
- **Purpose**: Implements VDBE sorter lifecycle for `ORDER BY`, `DISTINCT`, index creation paths, including in-memory sort, PMA spill files, multi-way merge, and optional worker-thread parallelism.
- **Important symbols/config**
  - Reader/writer path: `vdbePmaReadVarint`, `vdbePmaReaderSeek/Next/Init`, `vdbePmaWriterInit/WriteBlob/WriteVarint/Finish`.
  - Sort/compare path: `vdbeSorterCompare*` (`Text`, `Int`, generic), `vdbeSorterSort`, `vdbeSorterMerge`.
  - Threading: `vdbeSorterCreateThread`, `vdbeSorterJoinThread`, `vdbeSorterJoinAll`, `vdbeSorterFlushPMA`.
  - Merge engine/incremental merge: `vdbeMergeEngineNew/Init/Step`, `vdbeIncrMergerNew`, `vdbeIncrPopulate`, `vdbeIncrSwap`.
  - Public cursor API: `sqlite3VdbeSorterInit/Write/Rewind/Next/Rowkey/Compare/Reset/Close`.
  - Compile-time/runtime controls: `SQLITE_MAX_WORKER_THREADS`, `SQLITE_MAX_MMAP_SIZE`, `db->nMaxSorterMmap`, `SQLITE_LIMIT_WORKER_THREADS`, `sqlite3GlobalConfig.szPma`.
- **Dependencies**
  - VFS/file APIs (`sqlite3OsRead/Write/Fetch/Unfetch/OpenMalloc`), varint/record codecs (`sqlite3GetVarint`, `sqlite3VdbeRecordUnpack/Compare`), thread APIs (`sqlite3ThreadCreate/Join`), btree page size.
- **Integration role**
  - Bridges execution engine tuple production (`SorterWrite`) to sorted consumption (`SorterRewind/Next`) with fallback from memory-only to PMA-backed external merge.
- **Risks**
  - Complex ownership/state transitions between main thread and worker tasks; correctness depends on strict join/swap ordering.
  - PMA boundaries/varint lengths are fragile under corruption or partial I/O.
  - Optimized comparator fast paths assume strict key layout invariants.
- **Study notes**
  - Follow flow: `Init -> Write -> FlushPMA -> Rewind -> SetupMerge -> Next`.
  - Track `pSorter->bUsePMA`, `bUseThreads`, `nPMA`, `iEof`, `mxPmaSize` as core state.

---

### 2) `vdbevtab.c`: bytecode/tables_used virtual tables
- **Purpose**: Optional introspection virtual tables `bytecode()` and `tables_used()` over a prepared statement’s VDBE program.
- **Important symbols/config**
  - VT module methods: `bytecodevtabConnect/Open/Filter/Next/Column/BestIndex/...`.
  - Registration: `sqlite3VdbeBytecodeVtabInit`.
  - Gating macros: `SQLITE_ENABLE_BYTECODE_VTAB`, `!SQLITE_OMIT_VIRTUALTABLE`, optional `SQLITE_ENABLE_STMT_SCANSTATUS`.
- **Dependencies**
  - VDBE internals (`sqlite3VdbeNextOpcode`, `sqlite3OpcodeName`, `sqlite3VdbeDisplayP4`), schema hash tables for table/index lookup.
- **Integration role**
  - Diagnostic tooling surface for explainability/profiling, not query execution semantics.
- **Risks**
  - Uses statement pointer input path (`stmt-pointer`) and dynamically prepared SQL path; lifetime/finalization correctness is critical.
  - `tables_used` name resolution scans schema hash tables each row; potential overhead on large schemas.
- **Study notes**
  - `xBestIndex` enforces required hidden `stmt` constraint; `idxNum` toggles subprogram visibility.

---

### 3) `memjournal.c`: in-memory rollback journal with spill-to-disk
- **Purpose**: `sqlite3_file` implementation buffering journal writes in chunked memory, optionally spilling to real VFS file.
- **Important symbols/config**
  - Core structs: `MemJournal`, `FileChunk`, `FilePoint`.
  - I/O methods: `memjrnlRead/Write/Truncate/Close/FileSize/Sync`.
  - Spill transition: `memjrnlCreateFile`.
  - Public API: `sqlite3JournalOpen`, `sqlite3MemJournalOpen`, `sqlite3JournalCreate`, `sqlite3JournalIsInMemory`, `sqlite3JournalSize`.
  - Config behavior via `nSpill` (`0` always file, `<0` always memory, `>0` memory then spill).
- **Dependencies**
  - Underlying VFS operations (`sqlite3OsOpen/Write/Close`), SQLite allocators.
- **Integration role**
  - Transaction/journal subsystem optimization to reduce temp file churn for small journals.
- **Risks**
  - Cursor math (`readpoint`/`endpoint`, chunk offsets) is sensitive; bugs can cause short-read/corruption behavior.
  - Spill transition must preserve rollback safety on write failure (copy-restore path handles this).
- **Study notes**
  - Validate append-only assumptions and atomic-write exception paths around first 28 bytes.

---

### 4) `walker.c`: generic AST traversal utilities
- **Purpose**: Central tree-walk engine for `Expr`, `ExprList`, `Select`, window clauses, and FROM-subqueries.
- **Important symbols/config**
  - Core walkers: `sqlite3WalkExprNN`, `sqlite3WalkExprList`, `sqlite3WalkSelectExpr`, `sqlite3WalkSelectFrom`, `sqlite3WalkSelect`.
  - Callback protocol uses `WRC_Continue/Prune/Abort`.
  - Window support under `!SQLITE_OMIT_WINDOWFUNC`.
- **Dependencies**
  - Parser tree structures (`Expr`, `Select`, `SrcList`, `Window`), callback function pointers in `Walker`.
- **Integration role**
  - Shared traversal substrate used heavily by resolver, semantic checks, rewrites.
- **Risks**
  - Callback misuse can silently skip required branches; pruning semantics must be respected.
- **Study notes**
  - Understand traversal order (preorder on expr nodes) and compound-select iteration via `pPrior`.

---

### 5) `resolve.c`: name resolution + semantic validity checks
- **Purpose**: Resolves identifiers/functions/aliases across scopes; enforces context rules (aggregates, windows, generated columns, partial indexes, etc.).
- **Important symbols/config**
  - Core resolver: `lookupName`, `resolveExprStep`, `resolveSelectStep`.
  - Entry points: `sqlite3ResolveExprNames`, `sqlite3ResolveExprListNames`, `sqlite3ResolveSelectNames`, `sqlite3ResolveSelfReference`.
  - Alias/order/group handling: `resolveAlias`, `resolveOrderGroupBy`, `resolveCompoundOrderBy`.
  - Behavior flags: `NameContext.ncFlags` (`NC_AllowAgg`, `NC_GenCol`, `NC_IdxExpr`, `NC_IsCheck`, `NC_UEList`, etc.).
  - Special cases: trigger `old/new`, UPSERT `excluded`, rowid logic, double-quoted string fallback.
- **Dependencies**
  - Walker framework, schema/catalog structures, function registry/auth hooks, expression comparison utilities.
- **Integration role**
  - Converts parsed syntax trees into semantically bound IR (`TK_COLUMN`, `TK_AGG_FUNCTION`, etc.) before planning/codegen.
- **Risks**
  - High-complexity ambiguity paths (`USING`, FULL/RIGHT JOIN coalesce synthesis).
  - Legacy DQS behavior can mask typos by converting unknown identifiers to string literals.
- **Study notes**
  - Track `nRef` propagation and correlation detection in nested contexts; many planner decisions depend on it.

---

### 6) `expr.c` (beginning): expression typing/collation/vector ops/duplication
- **Purpose**: Expression utility and codegen support: affinity/type inference, collation resolution, vector comparison codegen, expression creation/deletion/duplication.
- **Important symbols/config**
  - Affinity/collation/type: `sqlite3ExprAffinity`, `sqlite3ExprDataType`, `sqlite3ExprCollSeq`, `sqlite3BinaryCompareCollSeq`.
  - Comparison codegen: `codeCompare`, `codeVectorCompare`, `sqlite3IndexAffinityOk`.
  - Constructors/lifecycle: `sqlite3ExprAlloc`, `sqlite3ExprInt32`, `sqlite3PExpr`, `sqlite3ExprDelete`.
  - Copying/compression: `sqlite3ExprDup`, `sqlite3ExprListDup`, `sqlite3SelectDup`, reduced-expression sizing helpers.
  - Depth checks gated by `SQLITE_MAX_EXPR_DEPTH`.
- **Dependencies**
  - VDBE op emission, parser limits, tokenizer/token utilities, select/src/id duplication, window/select helpers.
- **Integration role**
  - Foundation layer used by parser, resolver, optimizer, and VDBE codegen for almost all expression handling.
- **Risks**
  - Ownership/aliasing in dup/delete paths (`TK_SELECT_COLUMN` shared pointers) is subtle.
  - Reduced-expression representation depends on strict flag invariants (`EP_Reduced`, `EP_TokenOnly`, `EP_Static`).
- **Study notes**
  - Good audit targets: expression duplication semantics, vector compare null behavior, collation precedence rules.

### Chunk 17: `chunk-eb3477f85b53-00017-of-00037`

## CHUNK Notes — `sqlite3.c` (expr.c tail + alter.c begin)

### Scope in this chunk
This chunk covers the end of SQLite’s expression subsystem (`expr.c`) and the start of ALTER TABLE logic (`alter.c`) inside the amalgamation file.

### Purpose
- **`expr.c` portion**: core expression analysis + VDBE code generation for SQL expressions (constants, booleans, `IN`, subqueries, function calls, aggregates, register allocation).
- **`alter.c` portion**: schema-rewrite machinery for `ALTER TABLE` (rename table/column, add column), including SQL text rewriting and token remapping.

### Important symbols / configuration
- Expression list and vector handling:
  - `sqlite3ExprListAppend*`, `sqlite3ExprListAppendVector`, `sqlite3ExprListSetName/Span/SortOrder`, `sqlite3ExprListDelete`.
- Constant-ness / safety walkers:
  - `exprNodeIsConstant`, `exprIsConst`, `sqlite3ExprIsConstant*`, `sqlite3ExprIsSingleTableConstraint`, `sqlite3ExprIsConstantOrGroupBy`.
- `IN` operator pipeline:
  - `sqlite3FindInIndex`, `sqlite3CodeRhsOfIN`, `sqlite3ExprCodeIN`, `exprINAffinity`, `sqlite3ExprCheckIN`.
  - Reuse support via `EP_Subrtn` + `findCompatibleInRhsSubrtn`.
- Main expression codegen:
  - `sqlite3ExprCodeTarget`, `sqlite3ExprCode`, `sqlite3ExprCodeTemp`, `sqlite3ExprIfTrue/False`, `exprCodeBetween`, `exprCodeInlineFunction`.
- Optimization/implication helpers:
  - `sqlite3ExprCompare`, `sqlite3ExprListCompare`, `sqlite3ExprImpliesExpr`, `sqlite3ExprImpliesNonNullRow`, `sqlite3ExprCoveredByIndex`.
- Aggregate analysis:
  - `analyzeAggregate`, `sqlite3ExprAnalyzeAggregates`, `findOrCreateAggInfoColumn`.
- Register management:
  - `sqlite3GetTempReg/Range`, `sqlite3ReleaseTempReg/Range`, `sqlite3ClearTempRegCache`.
- ALTER TABLE entry points:
  - `sqlite3AlterRenameTable`, `sqlite3AlterBeginAddColumn`, `sqlite3AlterFinishAddColumn`, `sqlite3AlterRenameColumn`.
- Rename/token infrastructure:
  - `RenameToken`, `sqlite3RenameTokenMap/Remap`, `renameParseSql`, `renameEditSql`, `renameColumnFunc`, `renameTableFunc`.

Compile-time/feature guards visible:
- `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_FLOATING_POINT`, `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_OMIT_ALTERTABLE`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_ENABLE_COLUMN_USED_MASK`, `SQLITE_ENABLE_SORTER_REFERENCES`.

### Dependencies and integration role
- Tight coupling with parser/planner/codegen internals: `Parse`, `Expr`, `ExprList`, `Select`, `Walker`, `AggInfo`, `SrcList`, `Table`, `Index`, `Vdbe`.
- Heavily emits VDBE opcodes (`OP_Found`, `OP_NotFound`, `OP_Once`, `OP_BeginSubrtn`, `OP_Return`, `OP_Column`, etc.).
- ALTER logic rewrites `sqlite_schema`/`sqlite_temp_schema` via nested SQL and then reloads schema (`renameReloadSchema`, `renameTestSchema`).

### Risks / correctness sensitivities
- Many optimizations explicitly allow **false negatives** but not **false positives** (constant checks, implication checks, nullability, single-table constraints). Wrong positive => wrong query result.
- `IN` optimization is complex (affinity/collation/vector mapping/null tri-valued logic, RHS materialization reuse, Bloom filter path).
- Subroutine reuse relies on signatures (`SubrtnSig`); mismatch bugs could cause stale/wrong RHS reuse.
- ALTER rewrite is token-based + reparse-based; quoting/collation/schema-edge cases are fragile.
- Heavy OOM/error-path branching (`mallocFailed`, `pParse->nErr`) requires careful propagation.

### Study notes
- Read this chunk alongside SQLite’s `in-operator.md` to map the numbered algorithm steps to `sqlite3ExprCodeIN`.
- Track Walker `eCode` modes (1..5) to understand constant classifications.
- Follow `sqlite3ExprCodeTarget` switch as the central dispatch for expression opcode generation.
- For ALTER flows, trace: parse original SQL → collect rename tokens → rewrite SQL text → schema reload + validation.

### Chunk 18: `chunk-eb3477f85b53-00018-of-00037`

## Chunk 18 Research Notes (`sqlite3.c`, bytes 4,456,448–4,718,592)

### Scope and Purpose
This chunk covers the tail of `alter.c`, most of `analyze.c`, and the beginning of `attach.c`, `auth.c`, and `build.c` inside the SQLite amalgamation.  
It implements:
- ALTER TABLE rewrite/validation helpers (rename, drop column/constraint, add/set constraints).
- ANALYZE statistics collection and loading (`sqlite_stat1`/`sqlite_stat4`) for query planning.
- ATTACH/DETACH execution plumbing.
- Authorization callback enforcement.
- Core schema/build infrastructure (table lookup, schema reset, CREATE TABLE flow, finish coding).

### Important Symbols and Configuration
- Compile-time gates:
- `SQLITE_ALTER_TABLE`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_AUTHORIZATION`
- `SQLITE_OMIT_ANALYZE`, `SQLITE_ENABLE_STAT4`, `SQLITE_ENABLE_PREUPDATE_HOOK`
- `SQLITE_OMIT_ATTACH`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_VIEW`
- `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_OMIT_GENERATED_COLUMNS`
- Key ALTER UDFs registered by `sqlite3AlterFunctions()`:
- `sqlite_rename_column`, `sqlite_rename_table`, `sqlite_rename_test`
- `sqlite_drop_column`, `sqlite_rename_quotefix`
- `sqlite_drop_constraint`, `sqlite_add_constraint`, `sqlite_find_constraint`, `sqlite_fail`
- ANALYZE internals:
- `openStatTable()`, `analyzeOneTable()`, `analyzeDatabase()`, `analyzeTable()`, `sqlite3Analyze()`
- `StatAccum` + `stat_init` / `stat_push` / `stat_get`
- `sqlite3AnalysisLoad()`, `analysisLoader()`, `loadStat4()`
- ATTACH/DETACH:
- `attachFunc()`, `detachFunc()`, `codeAttach()`, `sqlite3Attach()`, `sqlite3Detach()`
- Auth:
- `sqlite3_set_authorizer()`, `sqlite3AuthCheck()`, `sqlite3AuthRead()`, `sqlite3AuthReadCol()`
- Build/schema core:
- `sqlite3FinishCoding()`, `sqlite3NestedParse()`, `sqlite3FindTable()`, `sqlite3LocateTable()`, `sqlite3StartTable()`, `sqlite3EndTable()`

### Dependencies and Interactions
- Heavy use of parser and AST walkers (`Parse`, `Walker`, `Expr`, `Select`, `Trigger`).
- DDL rewrites happen by editing SQL text in `sqlite_schema` via nested SQL (`sqlite3NestedParse`) plus schema reload (`renameReloadSchema`).
- VDBE bytecode generation is central (`OP_OpenRead`, `OP_Count`, `OP_Insert`, `OP_LoadAnalysis`, etc.).
- ANALYZE depends on btree scans and optional STAT4 sampling; planner-facing structures updated in `Index`/`Table` fields (`aiRowLogEst`, `aSample`, flags like `bUnordered`).
- ATTACH/DETACH and auth integrate with connection-level state (`db->aDb[]`, schema hashes, `db->xAuth`, `pAuthArg`).

### Integration Role in SQLite
- This code is foundational to schema evolution safety:
- ALTER operations are translated into deterministic schema-text rewrites and then validated/reloaded.
- It feeds the optimizer:
- ANALYZE populates planner estimates and histograms; loader hydrates them at runtime.
- It enforces security and multi-db behavior:
- Authorizer callbacks gate read/write/DDL actions.
- ATTACH/DETACH mutate connection database slots and schema state safely.

### Risks and Edge Cases
- SQL-text surgery risk:
- Constraint/column drop logic tokenizes raw CREATE TABLE text; malformed or exotic DDL may produce `SQLITE_CORRUPT`/parse failures.
- `writable_schema` mode weakens strict error behavior (some paths return original SQL instead of hard failure).
- ALTER DROP COLUMN protections are explicit but narrow:
- Prevents dropping PK/UNIQUE columns and last remaining column; row rewrite path is complex and sensitive for WITHOUT ROWID/virtual columns.
- STAT4 memory complexity:
- Sample allocation/copy/free paths are intricate; OOM paths are carefully handled but high-risk for regressions.
- ATTACH/DETACH state changes:
- Must avoid active transaction/backup conflicts; schema reset/collapse logic is delicate.

### Study Notes
- Trace ALTER flow from public parser entry to internal UDF rewrite:
- `sqlite3AlterDropColumn()` -> `sqlite_drop_column()` SQL function -> schema reload/test.
- For ANALYZE, follow lifecycle:
- `stat_init` allocates `StatAccum`, repeated `stat_push` updates counts/samples, `stat_get` materializes stat rows.
- For planner impact, focus on:
- `decodeIntArray()` flags (`unordered`, `noskipscan`, optional `costmult`) and `sqlite3AnalysisLoad()`.
- For correctness/security review, inspect:
- auth bypass points (`db->xAuth` temporarily zeroed in some internal rewrite helpers),
- ATTACH error rollback paths,
- schema reset and table/index hash updates in `build.c`.

### Chunk 19: `chunk-eb3477f85b53-00019-of-00037`

## Chunk Notes: `sqlite3.c` (amalgamation slice spanning `build.c` tail, `callback.c`, `delete.c`, `func.c`, `fkey.c` start)

### `build.c` (tail section)
**Purpose**: Finalization and codegen for schema objects and parser structures, especially index creation/rebuild/drop, source-list management, transaction op emission, and CTE object lifecycle.

**Important symbols/config**
- Index path: `sqlite3RefillIndex`, `sqlite3CreateIndex`, `sqlite3DropIndex`, `sqlite3DefaultRowEst`, `sqlite3KeyInfoOfIndex`.
- Parse/list utilities: `sqlite3ArrayAllocate`, `sqlite3IdList*`, `sqlite3SrcList*`, `sqlite3SrcItemAttachSubquery`.
- Transaction/schema ops: `sqlite3BeginTransaction`, `sqlite3EndTransaction`, `sqlite3Savepoint`, `sqlite3BeginWriteOperation`, `sqlite3MayAbort`, `sqlite3HaltConstraint`.
- CTE lifecycle: `sqlite3CteNew`, `sqlite3WithAdd`, `sqlite3WithDelete`.
- Feature flags: `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_AUTHORIZATION`, `SQLITE_OMIT_REINDEX`, `SQLITE_OMIT_CTE`, `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`.

**Dependencies**
- Heavy VDBE op emission (`OP_*` opcodes), schema hash tables, collation lookup, auth callbacks, table/index metadata (`Table`, `Index`, `FKey`, `Parse`).

**Integration role**
- Core DDL and parser infrastructure that bridges SQL parse trees to executable bytecode and schema mutations.
- Critical handoff point to planner/runtime via `KeyInfo`, row estimates, and index metadata flags.

**Risks**
- Complex branching by compile-time flags and parse modes (`IN_RENAME_OBJECT`, `db->init.busy`) can cause subtle behavior drift.
- Index creation handles many edge-cases (WITHOUT ROWID, expressions, partial indexes, collation availability); regressions here can break both correctness and performance.
- `sqlite3MayAbort`/multiwrite semantics are safety-critical for statement rollback behavior.

**Study notes**
- Trace `sqlite3CreateIndex` end-to-end with modes: explicit index, implicit UNIQUE/PK, schema load path.
- Map where `sortOrder`, `uniqNotNull`, `isCovering`, and `bHasExpr` affect planner/runtime.
- Review `REINDEX` matching logic (`collation`, table/index name, `EXPRESSIONS`) for ambiguous-name union behavior.

---

### `callback.c`
**Purpose**: Internal lookup/registration plumbing for collations, SQL functions, and schema object table cleanup.

**Important symbols/config**
- Collations: `callCollNeeded`, `synthCollSeq`, `sqlite3FindCollSeq`, `sqlite3GetCollSeq`, `sqlite3LocateCollSeq`, `sqlite3CheckCollSeq`.
- Functions: `matchQuality`, `sqlite3FunctionSearch`, `sqlite3InsertBuiltinFuncs`, `sqlite3FindFunction`.
- Schema management: `sqlite3SchemaClear`, `sqlite3SchemaGet`.

**Dependencies**
- Connection-level hash tables (`db->aCollSeq`, `db->aFunc`), built-in function hash, callback hooks (`xCollNeeded`, `xCollNeeded16`), Btree schema storage.

**Integration role**
- Central resolver for collation/function dispatch used by parser, expression analyzer, and runtime.
- Enforces fallback behavior when encodings/collations are missing, including index deactivation (`bNoQuery`) when needed.

**Risks**
- Missing collation handling can mark indexes unusable until schema reload; operationally important.
- Function resolution scoring (`nArg`, encoding, built-in preference) can change which implementation executes.

**Study notes**
- Follow `sqlite3FindFunction` scoring with `DBFLAG_PreferBuiltin`.
- Verify collation resolution flow for UTF8/UTF16 and callback fallback paths.

---

### `delete.c`
**Purpose**: Generates VDBE code for `DELETE`, including trigger/FK handling, one-pass/two-pass strategies, row/index deletion, view materialization, and optional `ORDER BY/LIMIT` support.

**Important symbols/config**
- Entry points: `sqlite3DeleteFrom`, `sqlite3GenerateRowDelete`, `sqlite3GenerateRowIndexDelete`.
- Helpers: `sqlite3SrcListLookup`, `sqlite3IsReadOnly`, `sqlite3MaterializeView`, `sqlite3LimitWhere`, `sqlite3GenerateIndexKey`.
- Optimizations/guards: truncate optimization (`OP_Clear`), one-pass delete (`ONEPASS_*`), virtual table handling (`OP_VUpdate`).
- Feature flags: `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_VIEW`, `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_OMIT_TRUNCATE_OPTIMIZATION`.

**Dependencies**
- WHERE engine (`sqlite3WhereBegin/End`), trigger engine, FK engine (`sqlite3FkCheck`, `sqlite3FkActions`), table/index open helpers, auth checks.

**Integration role**
- High-impact DML codegen path where planner decisions, constraint machinery, hooks, and storage ops converge.

**Risks**
- Correctness depends on cursor-position invariants across triggers and one-pass modes.
- Different paths for rowid vs WITHOUT ROWID tables are easy regression points.
- Read-only/shadow/virtual-table safety checks are policy-critical.

**Study notes**
- Compare delete flow in these scenarios: no-WHERE truncate path, one-pass rowid, WITHOUT ROWID with ephemeral PK table, virtual table delete.
- Examine how `iIdxNoSeek` optimization is disabled after BEFORE triggers.

---

### `func.c`
**Purpose**: Implements a large set of built-in SQL scalar/aggregate/window functions and registers them.

**Important symbols/config**
- Scalar functions: `minmaxFunc`, `lengthFunc`, `absFunc`, `instrFunc`, `substrFunc`, `replaceFunc`, `trimFunc`, `likeFunc`, `quoteFunc`, `unistrFunc`, `hex/unhex`, etc.
- Aggregates/window: `sum/avg/total` (`SumCtx`, Kahan-Babuska-Neumaier), `count`, `group_concat`, percentile family (`SQLITE_ENABLE_PERCENTILE`).
- Registration: `sqlite3RegisterBuiltinFunctions`, `sqlite3RegisterLikeFunctions`, per-connection hooks.
- Feature flags: `SQLITE_OMIT_FLOATING_POINT`, `SQLITE_ENABLE_MATH_FUNCTIONS`, `SQLITE_ENABLE_PERCENTILE`, `SQLITE_OMIT_LOAD_EXTENSION`, `SQLITE_CASE_SENSITIVE_LIKE`, debug/test gates.

**Dependencies**
- `sqlite3_value`/`sqlite3_context` APIs, collation comparison, memory/limits (`SQLITE_LIMIT_*`), VDBE aggregate contexts.

**Integration role**
- Defines SQL surface behavior and many planner-visible function properties (`funcFlags`, `INLINE_FUNC`, LIKE optimization metadata).

**Risks**
- Pattern matching (`LIKE/GLOB`) has recursion and potential O(N²) behavior; guarded by pattern-length limit.
- Numeric edge-cases (overflow, infinities, UTF handling) must stay aligned with documented semantics.
- Registration ordering/flags influence optimizer rewrites and function dispatch.

**Study notes**
- Track semantic differences between SQL function families (`quote` vs `unistr_quote`, `sum` vs `total`).
- Review aggregate/window inverse logic for state correctness (`groupConcatInverse`, `sumInverse`, percentile inverse).

---

### `fkey.c` (beginning of file in this chunk)
**Purpose**: Start of foreign-key codegen implementation details, especially parent key index resolution and parent lookup enforcement logic.

**Important symbols/config**
- FK index resolution: `sqlite3FkLocateIndex`.
- FK parent lookup/codegen: `fkLookupParent`.
- Expr helpers for register/table access: `exprTableRegister`, `exprTableColumn`.
- Compile guards: `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_TRIGGER`.

**Dependencies**
- Table/index metadata, collation compatibility checks, VDBE constraint opcodes (`OP_FkCounter`, `OP_FkIfZero`, `OP_Found`, `OP_NotExists`), conflict handling.

**Integration role**
- Connects DML row changes to deferred/immediate FK counters and abort behavior.

**Risks**
- Parent-index matching requires exact uniqueness/collation semantics; mismatches surface as runtime/prepare-time FK errors.
- Immediate-vs-deferred constraint paths alter abort timing and transaction semantics.

**Study notes**
- Follow `sqlite3FkLocateIndex` criteria for composite keys and collation equality.
- Inspect `fkLookupParent` special-case behavior for single-row immediate inserts and self-referential FK checks.

### Chunk 20: `chunk-eb3477f85b53-00020-of-00037`

## `sqlite3.c` chunk `eb3477f85b53-00020` (bytes 4,980,736–5,242,880)

**Purpose**
- This chunk covers core DML/constraint machinery in SQLite amalgamation: end of `fkey.c`, large parts of `insert.c`, all of `legacy.c`, major parts of `loadext.c` (plus embedded `sqlite3ext.h` API table), and start of generated `pragma.h`.
- Main theme: compile-time generation of VDBE bytecode for `INSERT`/FK/constraint behavior, plus runtime extension loading and legacy `sqlite3_exec()` API.

**Important symbols and configuration**
- Foreign key paths: `fkScanChildren`, `sqlite3FkCheck`, `sqlite3FkActions`, `sqlite3FkRequired`, `fkActionTrigger`, `sqlite3FkDropTable`, `sqlite3FkDelete`.
- Insert/constraint pipeline: `sqlite3Insert`, `sqlite3GenerateConstraintChecks`, `sqlite3CompleteInsertion`, `sqlite3OpenTableAndIndices`, `xferOptimization`.
- Generated columns + affinity/type enforcement: `sqlite3ComputeGeneratedColumns`, `sqlite3TableAffinity`, `sqlite3TableAffinityStr`, `sqlite3IndexAffinityStr`.
- Autoincrement tracking: `autoIncBegin`, `sqlite3AutoincrementBegin`, `autoIncStep`, `sqlite3AutoincrementEnd`.
- Multi-row VALUES coroutine path: `sqlite3MultiValues`, `sqlite3MultiValuesEnd`.
- Legacy API: `sqlite3_exec`.
- Extension API surface and loader: `struct sqlite3_api_routines`, `sqlite3LoadExtension`, `sqlite3_load_extension`, `sqlite3_enable_load_extension`, auto-extension registry functions.
- Compile-time gates heavily shape behavior: `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_OMIT_AUTOINCREMENT`, `SQLITE_OMIT_LOAD_EXTENSION`, `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_NULL_TRIM`, `SQLITE_ENABLE_API_ARMOR`, `SQLITE_THREADSAFE`, `SQLITE_OS_*`.
- Generated PRAGMA metadata begins here (`PragTyp_*`, `PragFlg_*`, `aPragmaName[]`, `pragCName[]`), showing pragma dispatch is table-driven.

**Dependencies and interactions**
- Strong dependence on VDBE opcode layer (`OP_FkCounter`, `OP_FkIfZero`, `OP_MakeRecord`, `OP_IdxInsert`, `OP_Insert`, `OP_NoConflict`, etc.).
- Parser/planner structs (`Parse`, `Table`, `Index`, `FKey`, `Expr`, `Select`, `SrcList`, `Upsert`) are tightly coupled in codegen.
- FK enforcement integrates with trigger subsystem and conflict handlers; action triggers are synthesized/cached as `Trigger` objects.
- `xferOptimization` depends on deep schema equivalence checks (columns, defaults, affinity, collation, index compatibility, constraints).
- Extension loading depends on VFS dynamic loading hooks (`sqlite3OsDlOpen/Sym/Close/Error`) and DB connection flags for authorization.

**Integration role in SQLite flow**
- This chunk is on the hot path for `INSERT`/`UPDATE`/`DELETE` correctness, especially with FK constraints, generated columns, strict typing, UPSERT, and triggers.
- It bridges SQL semantics to low-level bytecode and determines when statement may abort, rollback, ignore row, replace conflicting row, or run cascades.
- It also exposes two key external integration points: legacy callback execution (`sqlite3_exec`) and loadable extension ABI (`sqlite3_api_routines` thunk table).

**Risks and tricky areas**
- Constraint ordering is intentionally nontrivial (ROWID, UNIQUE non-REPLACE, UNIQUE REPLACE; UPSERT ordering overrides); changes here are regression-prone.
- FK counter increments/decrements around deferred/immediate modes and trigger side effects are subtle; missing scans can desync counters.
- Generated column recomputation with NOT NULL `REPLACE` uses a second pass; easy area for silent semantic bugs.
- `xferOptimization` is performance-critical but guarded by many invariants; relaxing checks risks corruption/constraint bypass.
- Extension loading is security-sensitive; correctly gated by `SQLITE_LoadExtension` flags and entrypoint resolution logic.
- Amalgamation embeds generated tables (`pragma.h`, API routine list), so manual edits are brittle and likely overwritten upstream.

**Study notes**
- Follow call chains first: `sqlite3Insert` → `sqlite3GenerateConstraintChecks` → `sqlite3FkCheck` → `sqlite3CompleteInsertion`.
- For FK behavior, trace both directions: child-side checks (`fkLookupParent`) and parent-side scans/actions (`fkScanChildren`, `fkActionTrigger`).
- Build opcode intuition by mapping branches to emitted opcodes in each conflict mode (`ABORT/FAIL/IGNORE/REPLACE/UPDATE`).
- Treat `xferOptimization` as a separate subsystem; verify every compatibility predicate before reasoning about fast-path behavior.
- For extension ABI work, use `sqlite3_api_routines` append-only rule as a hard compatibility constraint.

### Chunk 21: `chunk-eb3477f85b53-00021-of-00037`

## Chunk Notes: `sqlite3.c` (embedded `pragma.c` -> `prepare.c` -> early `select.c`)

### 1) Purpose in this chunk
- Implements SQLite PRAGMA parsing/execution (`sqlite3Pragma`) with a large dispatch table and per-pragma handlers.
- Adds PRAGMA introspection as eponymous virtual tables (`pragma_*` module).
- Starts schema-load/prepare pipeline (`sqlite3InitOne`, `sqlite3Prepare`, `sqlite3LockAndPrepare`, `sqlite3_prepare*`, `sqlite3_prepare16*`).
- Starts SELECT codegen internals (join normalization, DISTINCT/sort handling, inner loop row emission).

### 2) Important symbols and configuration
- Core PRAGMA helpers:
  - `getSafetyLevel`, `sqlite3GetBoolean`, `getLockingMode`, `getAutoVacuum`, `getTempStore`
  - `setPragmaResultColumnNames`, `returnSingleInt`, `returnSingleText`, `setAllPagerFlags`
  - `pragmaLocate`, `sqlite3JournalModename`
- Major PRAGMA handlers shown:
  - Pager/file behavior: `PAGE_SIZE`, `JOURNAL_MODE`, `LOCKING_MODE`, `SYNCHRONOUS`, `MMAP_SIZE`, `CACHE_SIZE`, `CACHE_SPILL`, `TEMP_STORE`
  - Schema/meta: `HEADER_VALUE` (`schema_version`, `user_version`, etc.), `ENCODING`
  - Integrity/maintenance: `INTEGRITY_CHECK`, `FOREIGN_KEY_CHECK`, `OPTIMIZE`, `WAL_CHECKPOINT`, `WAL_AUTOCHECKPOINT`
- PRAGMA optimize tuning:
  - `SQLITE_DEFAULT_OPTIMIZE_LIMIT` (default 2000) controls bounded ANALYZE work for `PRAGMA optimize`.
- Compile-time feature gates heavily control code paths:
  - `SQLITE_OMIT_PRAGMA`, `SQLITE_OMIT_PAGER_PRAGMAS`, `SQLITE_OMIT_WAL`, `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_UTF16`, `SQLITE_ENABLE_SORTER_REFERENCES`, `SQLITE_DEBUG`, etc.

### 3) Dependencies and cross-module coupling
- PRAGMA execution depends on:
  - VDBE opcode emission (`sqlite3VdbeAddOp*`, `OP_*` family)
  - Btree/Pager (`sqlite3Btree*`, `sqlite3Pager*`)
  - VFS/file-control interface (`sqlite3_file_control`, `SQLITE_FCNTL_PRAGMA`, `SQLITE_FCNTL_MMAP_SIZE`)
  - Auth + schema state (`sqlite3AuthCheck`, `sqlite3ReadSchema`, schema cookies)
- Prepare/init path depends on:
  - Parser (`sqlite3RunParser`), schema loader (`sqlite3InitCallback`), btree metadata, transaction state.
  - Reprepare path (`sqlite3Reprepare`) swaps VDBE programs after schema changes.
- SELECT codegen slice depends on:
  - Expression resolver, collation/affinity machinery, VDBE sorter/distinct ops, join flags (`JT_*`, `EP_OuterON`).

### 4) Integration role
- This is central “plumbing” code:
  - PRAGMA is the SQL-facing control surface for runtime DB behavior and diagnostics.
  - Prepare/init is the compilation and schema synchronization backbone for all SQL execution.
  - SELECT internals here shape semantic correctness (JOIN/USING rewrite) and performance (sorter, distinct, limit/offset strategy).

### 5) Risks and edge cases visible in this chunk
- High-impact PRAGMAs can alter durability/corruption risk:
  - `journal_mode=OFF`, `synchronous`, `writable_schema`, manual `schema_version`.
  - Defensive mode checks block some dangerous settings, but not all runtime combinations.
- `integrity_check`/`foreign_key_check` generate large VDBE programs and can be expensive on big schemas.
- Global mutable state PRAGMAs (`temp_store_directory`, `data_store_directory`) use static mutex-protected globals and are compile-flag/platform sensitive.
- Schema init tolerates partial loads under `SQLITE_NoSchemaError`; useful for recovery but increases behavioral complexity.
- Join rewrite logic (NATURAL/USING/ON, RIGHT/FULL handling paths) is correctness-sensitive and easy to regress.

### 6) Study notes
- Follow call chain:
  - `sqlite3Pragma` -> per-case opcode generation -> runtime pager/btree effects.
  - `sqlite3LockAndPrepare` -> `sqlite3Prepare` -> parser/schema checks -> VDBE.
- For debugging pragmas, inspect emitted opcodes around `OP_JournalMode`, `OP_Checkpoint`, `OP_IntegrityCk`, `OP_SqlExec`.
- For SELECT behavior, focus on:
  - `sqlite3ProcessJoin` (ON/USING rewrite),
  - `codeDistinct`/`fixDistinctOpenEph`,
  - `pushOntoSorter`/`generateSortTail`,
  - limit/offset register setup (`computeLimitRegisters`).

### Chunk 22: `chunk-eb3477f85b53-00022-of-00037`

## Chunk Notes: `sqlite3.c` (bytes `5505024-5767168`)

### Purpose in this chunk
This slice covers core `SELECT` planning/codegen internals (`select.c` tail), then starts `table.c` (`sqlite3_get_table`) and `trigger.c` setup/management code. The dominant theme is query rewriting + VM bytecode generation for correctness/performance.

### Important symbols and logic
- `generateOutputSubroutine(...)`
  - Emits VDBE output paths for coroutine-fed rows (`SRT_*` targets).
  - Handles duplicate suppression (`regPrev` + `KeyInfo`), `OFFSET`, `LIMIT`, and destination-specific opcodes (`ResultRow`, `Insert`, `IdxInsert`, `Yield`, etc.).
- `multiSelectByMerge(...)`
  - Implements merge-based execution for compound selects with `ORDER BY`.
  - Builds two coroutines (left/right arms) and control subroutines (`outA/outB`, `EofA/EofB`, `AltB/AeqB/AgtB`).
  - Uses `OP_Compare` + permutation/keyinfo for merge decisions and duplicate elimination for non-`UNION ALL`.
- Subquery flattening and expression substitution:
  - `SubstContext`, `substExpr*`, `flattenSubquery(...)`.
  - Enforces many semantic restrictions (joins, LIMIT/OFFSET, DISTINCT, window funcs, recursive CTE, UNION ALL-only cases, affinity compatibility, RIGHT/FULL join safety).
  - Handles outer-join nullability via `TK_IF_NULL_ROW` wrapping.
- Cursor/column rewrites:
  - `recomputeColumnsUsed*`, `srclistRenumberCursors`, `renumberCursors*`.
  - Keeps cursor IDs and column-usage masks consistent after rewrites/flattening.
- Predicate/constant optimizations:
  - `WhereConst` + `propagateConstants(...)` for `COLUMN=CONSTANT` propagation with affinity/collation safeguards.
  - `pushDownWhereTerms(...)` duplicates eligible outer WHERE terms into subqueries under strict safety rules.
  - `disableUnusedSubqueryResultColumns(...)` NULLs dead subquery output columns.
- `SELECT` expansion/prep/codegen pipeline:
  - `selectExpander`, `sqlite3SelectExpand`, `sqlite3SelectPrep`, `sqlite3Select`.
  - Includes star expansion, CTE resolution, ORDER BY pruning, EXISTS→JOIN rewrite, join-strength reduction, DISTINCT/GROUP rewrites, aggregate/min-max/count fast paths, coroutine/materialization decisions.
- Aggregate machinery:
  - `analyzeAggFuncArgs`, `assignAggregateRegisters`, `resetAccumulator`, `updateAccumulator`, `finalizeAggFunctions`.
  - Supports DISTINCT aggregates and ORDER BY aggregates via ephemeral B-trees.
- Additional file starts:
  - `table.c`: `sqlite3_get_table`, `sqlite3_free_table`, callback collector `sqlite3_get_table_cb`.
  - `trigger.c`: trigger creation/deletion/listing and trigger-step builders (`sqlite3BeginTrigger`, `sqlite3FinishTrigger`, `sqlite3Trigger*Step`, `sqlite3DropTrigger*`, etc.).

### Key configuration / compile-time gates
Frequent behavior gating via:
- `SQLITE_OMIT_COMPOUND_SELECT`, `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_CTE`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_GET_TABLE`.
- Feature/optimizer toggles: `SQLITE_BalancedMerge`, `SQLITE_QueryFlattener`, `SQLITE_PushDown`, `SQLITE_PropagateConst`, `SQLITE_CountOfView`, `SQLITE_Coroutines`, `SQLITE_GroupByOrder`, `SQLITE_MinMaxOpt`, `SQLITE_OmitOrderBy`, etc.
- Optional behaviors: `SQLITE_ALLOW_ROWID_IN_VIEW`, debug/trace macros (`TREETRACE_ENABLED`, `SQLITE_DEBUG`).

### Dependencies and integration role
- Heavy dependency on VDBE opcode emission (`sqlite3VdbeAddOp*`, `OP_*`) and planner APIs (`sqlite3WhereBegin/End`).
- Deep AST walking/rewrite integration (`Walker`, `Expr`, `Select`, `SrcList`, `ExprList`).
- Tied to auth/schema/cleanup systems (`sqlite3AuthCheck`, parser cleanup hooks).
- This chunk is central to how SQL text becomes executable bytecode with semantic-preserving optimizations.

### Risks and sensitive areas
- High semantic risk around join rewrites (LEFT/RIGHT/FULL), ON-clause movement, and flattening restrictions.
- Affinity/collation-sensitive transforms (constant propagation, compound merge ordering).
- Recursive CTE and cursor renumbering correctness is subtle.
- Memory ownership is complex (dup/free/cleanup queues); OOM paths are pervasive and must remain balanced.
- `sqlite3_get_table` API uses large in-memory accumulation and strict shape consistency across callback rows.

### Study notes
- Follow `sqlite3Select()` tags (`tag-select-0100` ... `1000`) as the control map.
- For compound queries, trace `multiSelectByMerge()` + `generateOutputSubroutine()` together with emitted `OP_Yield/OP_Gosub/OP_Compare`.
- For flattening/pushdown, read restrictions first, then corresponding guard code blocks.
- Cross-check affinity/collation safety comments; they explain why some “obvious” rewrites are intentionally avoided.

### Chunk 23: `chunk-eb3477f85b53-00023-of-00037`

## Chunk Notes: `sqlite3.c` (amalgamated excerpt)

### 1) `trigger.c` tail (RETURNING + row-trigger program generation)
- **Purpose:** Builds VDBE subprograms for row triggers, including special handling for `RETURNING`.
- **Key symbols:** `codeReturningTrigger()`, `codeTriggerProgram()`, `codeRowTrigger()`, `getRowTrigger()`, `sqlite3CodeRowTrigger()`, `sqlite3TriggerColmask()`.
- **Important behavior:**
  - `RETURNING` trigger code materializes result rows into an internal cursor (`iRetCur`) using `OP_MakeRecord` + `OP_Insert`.
  - Trigger-step conflict policy inheritance: statement-level `OR ...` overrides trigger-step `orconf`.
  - Trigger subprograms are cached (`TriggerPrg`) per `(Trigger*, orconf)`.
  - Column-usage masks (`oldmask/newmask`) are computed for load-avoidance optimizations.
- **Dependencies:** `Parse`, `Vdbe`, `Trigger/TriggerStep`, name resolution, expression duplication/deletion, VDBE opcodes (`OP_Program`, `OP_Halt`, etc.).
- **Risks:** recursion/`SQLITE_RecTriggers` behavior, subtle mismatch handling for `RETURNING` triggers during UPSERT UPDATE path, and error transfer between sub-parses.

---

### 2) `update.c` (core UPDATE compilation, including `UPDATE ... FROM`)
- **Purpose:** Full codegen path for `UPDATE` on ordinary tables, views, and virtual tables.
- **Key symbols:** `sqlite3Update()`, `updateFromSelect()`, `updateVirtualTable()`, `sqlite3ColumnDefault()`, `indexColumnIsBeingUpdated()`, `indexWhereClauseMightChange()`.
- **Important behavior:**
  - Builds `aXRef` mapping of table columns to SET expressions; detects rowid/PK changes.
  - Handles generated columns, trigger masks (`sqlite3TriggerColmask()`), FK checks/actions, and constraint checks.
  - Chooses one-pass vs two-pass update strategy; may spool keys/rows into ephemeral tables.
  - `UPDATE ... FROM` path uses `updateFromSelect()` to precompute target row identity + new expressions.
  - Virtual table updates may use one-pass VUpdate or ephemeral staging table.
- **Dependencies:** where planner (`sqlite3WhereBegin/End`), trigger subsystem, FK subsystem, index metadata, VDBE opcodes for seek/delete/insert/update.
- **Risks:** high complexity around one-pass eligibility, BEFORE-trigger reload semantics, REPLACE side effects, and rowid/PK mutation correctness.

---

### 3) `upsert.c` (UPSERT object lifecycle + DO UPDATE execution)
- **Purpose:** Manages `Upsert` AST objects and resolves ON CONFLICT targets to concrete unique constraints.
- **Key symbols:** `sqlite3UpsertNew/Delete/Dup()`, `sqlite3UpsertAnalyzeTarget()`, `sqlite3UpsertOfIndex()`, `sqlite3UpsertDoUpdate()`.
- **Important behavior:**
  - Conflict-target analysis matches ON CONFLICT columns/expressions (+ partial-index WHERE) to unique indexes or rowid.
  - Supports chained/multi-clause ON CONFLICT with duplicate-clause detection (`isDup`).
  - DO UPDATE path seeks conflicting row then reuses `sqlite3Update()` with `OE_Abort`.
- **Dependencies:** expression comparison/resolution, index metadata (including expression indexes), UPDATE code path.
- **Risks:** target matching is strict and expression-sensitive; duplicate ON CONFLICT clauses may be silently marked redundant for compatibility.

---

### 4) `vacuum.c` (VACUUM/VACUUM INTO runtime)
- **Purpose:** Implements `VACUUM` command by building a temporary attached DB, copying schema/data, then replacing/copying back.
- **Key symbols:** `sqlite3Vacuum()`, `sqlite3RunVacuum()`, helpers `execSql()`/`execSqlF()`.
- **Important behavior:**
  - Guards against running inside transaction or with other active statements.
  - Temporarily changes DB flags (schema writable, checks/FK behavior, attach permissions).
  - Mirrors schema/data with controlled SQL execution (sub-SQL restricted to `CREATE`/`INSERT` prefixes).
  - Preserves selected meta values and increments schema cookie.
- **Dependencies:** pager/btree APIs, attach/detach flows, schema reset, transaction state.
- **Risks:** file/lock/journal mode edge cases (`WAL`, `VACUUM INTO` existing file), and correctness depends on careful flag/state restoration.

---

### 5) `vtab.c` (virtual table framework plumbing)
- **Purpose:** Module registration, virtual table connect/create/destroy lifecycle, transaction callbacks, and API glue.
- **Key symbols:** `sqlite3_create_module(_v2)`, `sqlite3_drop_modules()`, `sqlite3_declare_vtab()`, `sqlite3_vtab_config()`, `sqlite3VtabBegin/Commit/Rollback/Savepoint()`, `sqlite3VtabOverloadFunction()`, `sqlite3VtabMakeWritable()`.
- **Important behavior:**
  - Refcounted `Module` and `VTable` objects with deferred disconnect lists.
  - Constructor path (`vtabCallConstructor`) enforces declare-schema contract and processes `hidden` columns.
  - Supports eponymous virtual tables when `xCreate==xConnect` or connect-only.
  - Transaction hooks are coordinated through `db->aVTrans`.
- **Dependencies:** parser table-building paths, module callbacks (`xCreate/xConnect/xUpdate/...`), mutex/schema locks.
- **Risks:** lifecycle/refcount correctness, concurrency/lock discipline, and misuse handling for public APIs.

---

### 6) `whereInt.h` + `wherecode.c` excerpt (planner structures + loop codegen helpers)
- **Purpose:** Internal planner data model (`WhereInfo`, `WhereLoop`, `WhereTerm`, etc.) and WHERE-loop VDBE generation utilities.
- **Key symbols/macros:** `WhereLevel`, `WhereLoop`, `WhereTerm`, `WO_*`, `WHERE_*` flags, `sqlite3WhereCodeOneLoopStart()`, `codeEqualityTerm()`, `codeAllEqualityTerms()`, `codeINTerm()`, explain helpers.
- **Important behavior in excerpt:**
  - Builds EXPLAIN text for scans/searches and bloom filters.
  - Disables redundant WHERE terms safely (`disableTerm()`), with JOIN-sensitive protections.
  - Handles IN-loop machinery, range bounds, affinity application, skip-scan, deferred seek, partial-index implication marking, bloom-filter pull-down.
- **Dependencies:** planner output from `where.c`, expression analysis/resolution, VDBE opcode layer, optional features (`EXPLAIN`, scanstatus, cursor hints).
- **Risks:** correctness-sensitive interaction of term disabling, outer-join semantics, transitive constraints, and index-range boundary logic.

---

## Integration Role (overall chunk)
- This chunk is core **SQL-to-VDBE compilation and execution plumbing** for DML/maintenance/virtual-table/planner paths.
- It sits between parser/AST structures and low-level VM opcodes, with many compile-time feature gates affecting behavior and code shape.

## Study Notes
- Read next with: `where.c` (planner search), `vdbe.c`/opcode docs (runtime meaning of generated ops), `insert.c`/`delete.c` (symmetry with update/upsert/trigger flows), and FK/trigger docs for edge-case semantics.
- Track compile-time options in this area: `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_OMIT_VACUUM`, `SQLITE_RecTriggers`.

### Chunk 24: `chunk-eb3477f85b53-00024-of-00037`

## CHUNK `sqlite3.c` (bytes 6029312–6291456) — WHERE planner/codegen core

### Purpose
This chunk spans the tail of `wherecode.c`, all of `whereexpr.c` start/middle, and the start of `where.c`. It implements SQLite WHERE-clause planning + VDBE codegen for:
- multi-index `OR` execution,
- outer join (especially RIGHT JOIN) handling,
- term analysis/rewrite into indexable virtual terms,
- loop enumeration/costing (indexes, auto-index, bloom filter, skip-scan, STAT4).

### Important symbols and configuration
- OR-loop codegen: `sqlite3WhereBegin`, `sqlite3WhereEnd`, `OP_RowSetTest`, `OP_OpenEphemeral`, `OP_Gosub`, `OP_Return`, `WHERE_MULTI_OR`, `WHERE_DUPLICATES_OK`.
- RIGHT JOIN path: `sqlite3WhereRightJoinLoop`, `WhereRightJoin`, `OP_Filter`, `OP_Found`, `OP_NullRow`.
- Term analysis core: `exprAnalyze`, `exprAnalyzeOrTerm`, `whereClauseInsert`, `whereCombineDisjuncts`, `whereNthSubterm`.
- Pattern/operator analysis: `isLikeOrGlob`, `sqlite3ExprIsLikeOperator`, `isAuxiliaryVtabOperator`.
- Usage/dependency tracking: `sqlite3WhereExprUsage*`, `exprSelectUsage`, `sqlite3WhereGetMask`.
- Planner/cost core: `whereLoopInsert`, `whereLoopFindLesser`, `whereLoopAddBtree`, `whereLoopAddBtreeIndex`, `whereRangeScanEst`, `whereLoopOutputAdjust`.
- Virtual-table planner plumbing: `allocateIndexInfo`, `vtabBestIndex`, `HiddenIndexInfo`.
- Compile-time feature gates heavily used:
  - `SQLITE_OMIT_OR_OPTIMIZATION`
  - `SQLITE_OMIT_LIKE_OPTIMIZATION`
  - `SQLITE_OMIT_VIRTUALTABLE`
  - `SQLITE_OMIT_AUTOMATIC_INDEX`
  - `SQLITE_ENABLE_STAT4`
  - `SQLITE_ENABLE_STMT_SCANSTATUS`

### Dependencies
- Tight coupling to SQLite AST/planner structs: `Expr`, `WhereTerm`, `WhereClause`, `WhereLoop`, `WhereInfo`, `Index`, `SrcList`, `Table`.
- VDBE opcode layer for emitted bytecode (`sqlite3VdbeAddOp*`, `OP_*`).
- Collation/affinity and expression-compare helpers (`sqlite3ExprCompare*`, `sqlite3IndexAffinityOk`, collseq APIs).
- Virtual table module callbacks (`xBestIndex`, `xFindFunction`).

### Integration role
This is the optimizer “decision + lowering” center:
1. Analyze WHERE expressions into canonical/indexable terms (including virtual child terms).
2. Build alternative loop candidates with estimated costs.
3. Pick/maintain best loops.
4. Emit executable VDBE loops with correctness guards for OR de-duplication and outer-join semantics.
5. Provide metadata paths for scanstatus and vtab planning.

### Risks / subtle points
- Many correctness-sensitive rewrites are guarded by historical bug tags (vector slices, subquery pushdown in OR branches, join-origin flags).
- OR optimization has distinct rowid vs WITHOUT ROWID duplicate-elimination paths; mismatch risks duplicate or missed rows.
- RIGHT/LEFT join term timing is delicate (`EP_OuterON`/`EP_InnerON`, deferred WHERE checks).
- Heuristic costing (`nOut`, truth probabilities, LIKE pattern heuristics, skip-scan thresholds) can cause plan regressions if touched.
- Virtual-term insertion reallocates `WhereClause` storage; stale `WhereTerm*` pointers are unsafe after insert.

### Study notes
- Read flow in this order: `exprAnalyze` → `exprAnalyzeOrTerm` → `whereScanInit/Next` → `whereLoopAddBtree(Index)` → OR/RIGHT JOIN codegen paths.
- Track `wtFlags`, `eOperator`, `prereqAll/prereqRight`, and `wsFlags`; these fields drive both legality and cost.
- For debugging plans, focus on `WHERETRACE` callsites and `sqlite3WhereTermPrint/sqlite3WhereLoopPrint` outputs.

### Chunk 25: `chunk-eb3477f85b53-00025-of-00037`

## `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (chunk `eb3477f85b53-00025-of-00037`)

### Purpose
This chunk covers three major subsystems in SQLite’s amalgamation:
- The core `WHERE` planner/optimizer and loop codegen (`where.c` tail and main body).
- Window function rewrite and execution engine (`window.c` start and core runtime).
- Start of generated SQL parser (`parse.c` preamble + token definitions).

### Important symbols and configuration
- Virtual table planning:
  - `whereLoopAddVirtualOne()`, `whereLoopAddVirtual()`
  - `sqlite3_vtab_collation()`, `sqlite3_vtab_in()`, `sqlite3_vtab_rhs_value()`, `sqlite3_vtab_distinct()`
- Join/search path construction:
  - `whereLoopAddOr()`, `whereLoopAddAll()`, `wherePathSolver()`
  - `wherePathSatisfiesOrderBy()`, `wherePathMatchSubqueryOB()`
- Heuristics and tuning:
  - `whereSortingCost()`, `computeMxChoice()` (star-query heuristic), `whereInterstageHeuristic()`, `whereShortCut()`
  - `whereOmitNoopJoin()`, `whereCheckIfBloomFilterIsUseful()`, `whereReverseScanOrder()`
- Main planner/codegen entry points:
  - `sqlite3WhereBegin()`, `sqlite3WhereEnd()`
- Window subsystem:
  - Rewrite: `sqlite3WindowRewrite()`, `selectWindowRewriteEList()`
  - Runtime: `sqlite3WindowCodeInit()`, `sqlite3WindowCodeStep()`, `windowCodeOp()`, `windowAggStep()`, `windowAggFinal()`
  - Built-ins: `row_number`, `rank`, `dense_rank`, `percent_rank`, `cume_dist`, `ntile`, `first_value`, `last_value`, `nth_value`, `lead`, `lag`
- Compile-time/runtime feature flags in this chunk:
  - `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_ENABLE_STAT4`
  - `SQLITE_BloomFilter`, `SQLITE_StarQuery`, `SQLITE_OmitNoopJoin`, `SQLITE_DistinctOpt`, `SQLITE_OnePass`
  - `WHERETRACE_ENABLED` debug tracing paths

### Dependencies and integration role
- Strong coupling with parser/AST (`Expr`, `Select`, `Window`), schema/index metadata (`Table`, `Index`), and VDBE bytecode emission (`sqlite3VdbeAddOp*` family).
- `sqlite3WhereBegin()` orchestrates:
  - WHERE-term analysis
  - loop candidate generation
  - cost/path solving (often two-pass with ORDER BY awareness)
  - cursor/index open and opcode generation
- `sqlite3WhereEnd()` finalizes loop control flow and rewrites table-column opcodes to index-column opcodes when covering/index-only access is possible.
- Window rewrite transforms a SELECT into a subquery-driven form so window evaluation can run on correctly ordered partitions, then `sqlite3WindowCodeStep()` drives frame movement and function evaluation.

### Risks and tricky areas
- Virtual table contract correctness is strict. Bad `xBestIndex()` outputs (non-contiguous `argvIndex`, unusable constraints, malformed omit/use flags) trigger runtime planner errors.
- Heavy heuristic use (star-schema cost bump, interstage full-scan suppression, sort penalties) can cause plan regressions on edge workloads.
- ORDER BY satisfaction logic is subtle: collation/null-order/direction interactions, coroutine limitations, DISTINCT/GROUP BY variants.
- Window frame execution has many branchy frame-type paths (`ROWS/GROUPS/RANGE`, PRECEDING/FOLLOWING/UNBOUNDED, EXCLUDE modes), making off-by-one or boundary bugs easy.
- Some window functions force partition caching, increasing temp storage and memory pressure for large partitions.
- `parse.c` section is generated from `parse.y`; direct edits there are fragile.

### Study notes
- Read planner flow in this order: `whereLoopAddAll()` → `wherePathSolver()` (first pass) → `whereInterstageHeuristic()` → `wherePathSolver()` (ORDER BY-aware pass) → `sqlite3WhereBegin()/End()`.
- For virtual tables, trace constraint usability and `pbIn/pbRetryLimit` behavior around `LIMIT/OFFSET` and `IN`.
- For windows, pair rewrite (`sqlite3WindowRewrite`) with runtime (`sqlite3WindowCodeStep`) to understand why ephemeral cursors and multiple moving cursors (`start/current/end`) are required.
- Use `WHERETRACE` paths in this chunk as a map of intended planner decision points.

### Chunk 26: `chunk-eb3477f85b53-00026-of-00037`

### `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (chunk `eb3477f85b53-00026-of-00037`)

**Purpose**
- Implements the core of SQLite’s SQL front-end in this region: Lemon-generated parser metadata/tables, parser runtime (shift/reduce engine, stack management, error handling), and the start of tokenizer/keyword recognition code.

**Important symbols and configuration**
- Parser compile-time controls: `YYNSTATE=600`, `YYNRULE=412`, `YYNTOKEN=187`, `YYSTACKDEPTH=50`, `YYDYNSTACK=1`, `YYFALLBACK=1`, `YYWILDCARD=102`.
- Core parser types: `YYMINORTYPE` union (semantic values like `Expr*`, `Select*`, `SrcList*`, `Window*`, etc.), `yyStackEntry`, `yyParser`.
- Main parse tables: `yy_action[]`, `yy_lookahead[]`, `yy_shift_ofst[]`, `yy_reduce_ofst[]`, `yy_default[]`.
- Grammar metadata: `yyTokenName[]`, `yyRuleName[]`, `yyRuleInfoLhs[]`, `yyRuleInfoNRhs[]`.
- Fallback map: `yyFallback[]` (many keywords can fall back to `ID`).
- Parser runtime functions: `sqlite3ParserInit/Alloc/Free/Finalize`, `yy_find_shift_action`, `yy_find_reduce_action`, `yy_shift`, `yy_reduce`, `yy_destructor`, `yyStackOverflow`, `yy_syntax_error`, `sqlite3Parser`.
- Tokenizer setup starts: char classes (`CC_*`), `aiClass[]`, `charMap()`, generated keyword hash structures (`zKWText`, `aKWHash`, `aKWNext`, `aKWLen`, `aKWOffset`, `aKWCode`), `keywordCode()`.

**Dependencies**
- Heavy coupling to SQLite internal AST/runtime APIs: e.g. `sqlite3SelectNew/Delete`, `sqlite3Expr*`, `sqlite3SrcList*`, `sqlite3CreateIndex`, `sqlite3Insert/Update/DeleteFrom`, trigger/window/CTE builders, pragma/vacuum/attach/alter handlers.
- Uses parser context macros tied to `Parse *pParse` (`sqlite3ParserCTX_*`), allocator hooks (`parserStackRealloc`, `parserStackFree`, `parserStackSizeLimit`).
- Debug/coverage behaviors gated by `NDEBUG`, `YYCOVERAGE`, `YYTRACKMAXSTACKDEPTH`, `YYNOERRORRECOVERY`.

**Integration role**
- This is the central bridge from SQL text to executable internal representation:
  - Token stream enters `sqlite3Parser(...)`.
  - Shift/reduce tables drive grammar recognition.
  - Reduce actions call semantic builders/mutators on `Parse`.
  - Destructors guarantee AST/list/window cleanup on pop/failure.
- The tokenizer section directly feeds parser token codes and handles keyword-vs-identifier classification.

**Risks and maintenance concerns**
- Generated-table fragility: manual edits to parser tables/rule arrays are high-risk and non-maintainable; source grammar regeneration is expected workflow.
- Memory-safety depends on destructor coverage matching semantic allocations; missing cases can leak.
- Stack behavior depends on dynamic growth and size limit callback; deep/complex SQL can still hit recursion/stack limits (`"Recursion limit"` error path).
- Fallback keyword behavior (`YYFALLBACK`) can intentionally blur keyword/identifier boundaries; changes can alter parse ambiguity and compatibility.
- Tokenizer class table and keyword hash are performance-critical and tightly tuned; small mistakes can break lexical classification.

**Study notes**
- Read this chunk in three passes:
  1. Parser mechanics (`yy_find_*`, `yy_shift`, `yy_reduce`, error/accept/finalize paths).
  2. Semantic actions in `yy_reduce` (map grammar rules to SQLite API calls).
  3. Tokenizer prelude (`CC_*`, `aiClass[]`, `keywordCode()` data layout).
- If auditing behavior changes, diff grammar rules (`yyRuleName`) and reduce actions together; table changes alone are hard to reason about without rule mapping.

### Chunk 27: `chunk-eb3477f85b53-00027-of-00037`

## Chunk Research Notes — `sqlite3.c` (tokenizer/complete/main/notify + FTS3 headers)

### Purpose
- This chunk covers core SQL front-end and runtime plumbing: tokenization and parser driving (`tokenize.c`), statement-completeness detection (`complete.c`), major public APIs and connection lifecycle (`main.c`), unlock-notify coordination (`notify.c`), and the start of FTS3 internals (`fts3.c` + `fts3Int.h`/tokenizer/hash headers).
- It is central glue between SQL text input, parser/VDBE setup, database handle state, VFS/pager/btree layers, and extension modules.

### Important symbols and configuration
- Keyword/token APIs: `sqlite3KeywordCode()`, `sqlite3_keyword_count/name/check()`, `sqlite3GetToken()`, `sqlite3RunParser()`.
- Identifier rules: `IdChar` macro (ASCII/EBCDIC variants), `sqlite3IsIdChar()`.
- Window-function keyword disambiguation: `analyzeWindowKeyword()`, `analyzeOverKeyword()`, `analyzeFilterKeyword()`; guarded by `SQLITE_OMIT_WINDOWFUNC`.
- SQL normalization (optional): `sqlite3Normalize()` under `SQLITE_ENABLE_NORMALIZE`.
- Completeness API: `sqlite3_complete()` / `sqlite3_complete16()` using a small token/state machine, with trigger-aware `;END;` handling.
- Initialization/shutdown/global config: `sqlite3_initialize()`, `sqlite3_shutdown()`, `sqlite3_config()`, hard-limit table `aHardLimit[]`, `sqlite3_limit()`.
- Connection lifecycle: `openDatabase()`, `sqlite3_open/open_v2/open16`, `sqlite3Close()/sqlite3_close/_v2`, zombie finalizer `sqlite3LeaveMutexAndCloseZombie()`.
- URI handling and filename packing: `sqlite3ParseUri()`, `sqlite3_create_filename()`, `sqlite3_uri_parameter/key/boolean/int64()`, `sqlite3_filename_database/journal/wal()`.
- Runtime callbacks/hooks: busy/progress/interrupt, commit/update/rollback/preupdate/autovacuum/wal hooks, trace/profile APIs.
- Built-in extension registration list: `sqlite3BuiltinExtensions[]` (FTS3/FTS5/ICU/RTREE/etc by compile flags).
- Unlock-notify internals (`SQLITE_ENABLE_UNLOCK_NOTIFY`): `sqlite3_unlock_notify()`, blocked-list management, deadlock check.
- FTS3 interface/constants: `sqlite3_tokenizer_module` ABI, `Fts3Hash`, `FTS3_MERGE_COUNT`, `FTS3_MAX_PENDING_DATA`, `Fts3Table/Fts3Cursor/Fts3Phrase` struct foundations.

### Dependencies
- Parser/tokenizer depends on generated Lemon parser entry points (`sqlite3Parser...`) and token constants (`TK_*`).
- Main APIs depend heavily on mutex, memory, VFS, pager, btree, schema, virtual table, and extension subsystems.
- URI/open path integrates with VFS discovery (`sqlite3_vfs_find`) and btree open.
- Unlock-notify requires shared-cache lock interaction and STATIC_MAIN mutex discipline.
- FTS3 headers define a virtual-table extension contract and custom hash/tokenizer abstractions.

### Integration role
- This chunk is the API and control-flow backbone of SQLite: it converts SQL bytes to parse events, manages connection/global state, mediates file open policy, and exposes operational hooks used by applications and extensions.
- It also defines how optional features are compiled in/out, making it a key compatibility layer for downstream builds (like bundled Qt SQLite).

### Risks and sharp edges
- Tokenizer ambiguity handling (`WINDOW`/`OVER`/`FILTER`) is context-sensitive; changes can silently break valid SQL parse behavior.
- `sqlite3_complete()` is lexical/state-machine based, not full parse; edge SQL/comment/quote patterns are easy regression points.
- `sqlite3_config()` and many globals are only safe pre-initialization; misuse causes `SQLITE_MISUSE` or undefined behavior patterns.
- Close/zombie path has complex resource ordering; mistakes can leak objects or break pending statement/backup semantics.
- URI parser has nuanced `%00`, authority, and mode/cache flag handling; platform/security behavior depends on compile options.
- Callback and destructor ownership (functions/collations/clientdata/hooks) is lifetime-sensitive; active statements block some mutations (`SQLITE_BUSY`).
- Unlock-notify list management is deadlock-prone if invariants break; relies on strict mutex ordering and list properties.
- FTS3 structures/constants imply memory/merge trade-offs; wrong tuning impacts write amplification and query-time segment fan-in.

### Study notes
- Track feature guards first (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`): they radically change control paths.
- For parser behavior, read `sqlite3GetToken()` and `sqlite3RunParser()` together; token classing and post-token rewrites are both critical.
- For connection semantics, follow `openDatabase()` + `sqlite3Close()` + `sqlite3LeaveMutexAndCloseZombie()` as one lifecycle.
- For operational APIs, group by concern: error reporting, hooks, WAL checkpointing, URI/filename helpers, limits/config.
- FTS3 intro comments are a high-value design spec (varints/doclists/segment trees/merge model); useful before diving into implementation functions in later chunks.

### Chunk 28: `chunk-eb3477f85b53-00028-of-00037`

## CHUNK Notes — `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (FTS3/FTS4 core slice)

### Purpose
This chunk covers a large, central portion of SQLite FTS3/FTS4 internals inside the amalgamation:
- FTS query/tree types and cross-module interfaces (`fts3Int` declarations).
- Core virtual table implementation (`fts3.c`): table init, query planning, cursor lifecycle, filtering, row retrieval, transactional hooks, auxiliary SQL functions.
- Doclist/poslist encoding and merge algorithms (OR/phrase/NEAR).
- Segment b-tree navigation and term lookup.
- Deferred-token and incremental-doclist evaluation strategy.
- Start of `fts3_aux.c` (the `fts4aux` stats virtual table).
- Start of `fts3_expr.c` (MATCH expression parser).

### Important Symbols / Configuration
- Query node types and precedence: `FTSQUERY_NEAR/NOT/AND/OR/PHRASE`.
- Virtual table entrypoints: `fts3Module` with `xCreate/xConnect/xBestIndex/xFilter/xNext/...`.
- Planner strategy flags: `FTS3_FULLSCAN_SEARCH`, `FTS3_DOCID_SEARCH`, `FTS3_FULLTEXT_SEARCH + col`, plus langid/docid-range bits.
- Segment scan machinery: `Fts3MultiSegReader`, `Fts3SegFilter`, `sqlite3Fts3SegReader*()`.
- Varint/doclist primitives: `sqlite3Fts3PutVarint/GetVarint*`, `fts3PoslistMerge`, `fts3DoclistOrMerge`, `fts3DoclistPhraseMerge`.
- Deferred/incremental eval: `sqlite3Fts3DeferToken`, `fts3EvalSelectDeferred`, `fts3EvalIncrPhraseNext`.
- Compile-time switches:
  - `SQLITE_ENABLE_FTS3`, `SQLITE_CORE`
  - `SQLITE_DISABLE_FTS4_DEFERRED`
  - `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_ENABLE_ICU`
  - `SQLITE_ENABLE_FTS3_PARENTHESIS` and test toggle `sqlite3_fts3_enable_parentheses`
  - `SQLITE_DEBUG`, `SQLITE_TEST`

### Dependencies
- SQLite core APIs: vtab API, prepare/step/reset/finalize, `sqlite3_overload_function`, module registration, memory allocators.
- FTS tokenizer interface (`sqlite3_tokenizer_module`), built-in tokenizer registrations (`simple`, `porter`, `unicode61`, optional `icu`).
- Internal FTS modules referenced via prototypes (`fts3_write.c`, `fts3_snippet.c`, `fts3_tokenizer.c`, `fts3_expr.c`, `fts3_aux.c`, etc.).
- Shadow tables: `%_content`, `%_segments`, `%_segdir`, optional `%_docsize`, `%_stat`.

### Integration Role
- This is the operational heart of FTS3/FTS4 in the SQLite amalgamation shipped with Qt.
- It bridges SQL-level MATCH/snippet/offsets/matchinfo/optimize calls to low-level index structures and tokenizer behavior.
- It also exposes `fts4aux`, a diagnostic/stats virtual table over term/doc/occurrence counts.

### Risks / Fragility Areas
- High complexity in doclist/poslist delta encoding/merging: corruption or edge-case bugs can silently affect match correctness.
- Heavy manual memory/state management (many transient buffers/cursors/statements) increases leak/use-after-free regression risk.
- Planner correctness depends on subtle constraint handling (`MATCH` usability, `docid` bounds, `langid`).
- Deferred-token heuristics trade CPU/IO; misestimation can hurt performance or complicate correctness paths.
- `content=...` mode has special behavior (e.g., deferred optimization disabled), easy to mis-handle in downstream changes.
- Parser has dual syntax modes (legacy vs parenthesis-enabled), so behavior can diverge by build/test flags.

### Study Notes
- Good top-down read path:
  1. `fts3FilterMethod()` → strategy selection
  2. `fts3EvalStart()` / `fts3EvalNext()` → query execution
  3. `fts3EvalNextRow()` / deferred+NEAR checks
  4. `fts3TermSelect()` + seg-reader path for term/doclist retrieval
- For correctness work, focus on:
  - `fts3PoslistPhraseMerge`, `fts3PoslistNearMerge`, `fts3DoclistOrMerge`
  - reverse/forward doclist iteration (`sqlite3Fts3DoclistPrev/Next`)
  - corruption guards (`FTS_CORRUPT_VTAB` paths).
- For parser behavior, inspect `fts3_expr.c` around `getNextNode()` and precedence handling; syntax mode switch is central.

### Chunk 29: `chunk-eb3477f85b53-00029-of-00037`

## Chunk `chunk-eb3477f85b53-00029-of-00037` (sqlite3.c, FTS3 area)

### Scope in this chunk
This slice covers the tail of `fts3_expr.c` test hooks, then most/all of embedded FTS3 modules: `fts3_hash.c`, `fts3_porter.c`, `fts3_tokenizer.c`, `fts3_tokenizer1.c`, `fts3_tokenize_vtab.c`, and a large central portion of `fts3_write.c` (ending mid-`sqlite3Fts3UpdateMethod`).

### Purpose and integration role
- Implements core FTS3 infrastructure around:
  - tokenizer registration/lookup and test interfaces,
  - built-in tokenizers (`simple`, `porter`),
  - hash table utility used by FTS subsystems,
  - tokenization virtual table (`fts3tokenize`),
  - index write path: pending terms, segment readers/writers, merges, incremental merge, optimize/rebuild/integrity operations.
- This is the “index maintenance engine” that bridges SQL-level commands (`optimize`, `rebuild`, `merge=`, `automerge=` etc.) with low-level segment b-tree mutation.

### Important symbols/configuration
- Compile gates:
  - `#if !defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS3)`
  - `SQLITE_TEST` adds test-only SQL functions/tunables.
- Key constants/macros:
  - `FTS3_NODE_PADDING`, `FTS3_NODE_CHUNKSIZE`, `FTS3_NODE_CHUNK_THRESHOLD`
  - `FTS_MAX_APPENDABLE_HEIGHT`
  - `FTS_STAT_DOCTOTAL`, `FTS_STAT_INCRMERGEHINT`, `FTS_STAT_AUTOINCRMERGE`
  - large `SQL_*` enum for prepared-statement cache slots.
- Key structures:
  - `Fts3Hash`, `Fts3HashElem`
  - tokenizers/cursors (`porter_*`, `simple_*`)
  - `Fts3tokTable`, `Fts3tokCursor`
  - write-path types: `PendingList`, `Fts3SegReader`, `SegmentWriter`, `SegmentNode`,
    `Fts3MultiSegReader`, `IncrmergeWriter`, `NodeReader`, `Blob`.
- Critical entry points:
  - tokenizer: `sqlite3Fts3InitTokenizer`, `sqlite3Fts3InitHashTable`, `fts3TokenizerFunc`
  - tokenize vtab: `sqlite3Fts3InitTok`
  - write/merge: `sqlite3Fts3PendingTermsFlush`, `sqlite3Fts3Incrmerge`, `sqlite3Fts3IntegrityCheck`
  - special commands dispatcher: `fts3SpecialInsert`.

### Dependencies
- Heavy dependency on SQLite core APIs:
  - SQL prep/step/reset/bind (`sqlite3_prepare_v3`, `sqlite3_step`, etc.),
  - blob I/O (`sqlite3_blob_open/reopen/read/close`) for segment block reads,
  - memory (`sqlite3_malloc64/realloc64/free`),
  - tokenizer module ABI (`sqlite3_tokenizer_module` callbacks).
- Internal FTS helpers assumed from other parts of `sqlite3.c`:
  - varint/doclist utilities, seg-reader cursor setup, dequote/error helpers.

### Risks and edge cases visible here
- Complex corruption-sensitive parsing:
  - many `FTS_CORRUPT_VTAB` checks on varints, prefix/suffix lengths, doclist bounds.
- Incremental merge complexity:
  - appendable segment logic, hint persistence, level/index repacking; easy place for subtle corruption/ordering bugs.
- Memory pressure/OOM paths:
  - frequent realloc growth (`PendingList`, node buffers, segment buffers); many graceful returns but high surface area.
- Tokenizer behavior limits:
  - `porter` stems ASCII words only; fallback copy-stemmer for mixed/non-alpha tokens.
  - `simple` tokenizer TODO notes around delimiter stability and UTF-8 case-insensitivity.
- Security/control surface:
  - `fts3_tokenizer()` pointer exchange is gated by `SQLITE_DBCONFIG_ENABLE_FTS3_TOKENIZER` or bound-value checks.

### Study notes
- Best reading order for this chunk:
  1. `fts3_tokenizer.c` (registration/lookup path),
  2. `fts3_tokenizer1.c` + `fts3_porter.c` (token production semantics),
  3. `fts3_write.c` pending terms (`fts3PendingTermsAdd*`) -> seg reader/writer (`fts3SegReader*`, `fts3SegWriter*`) -> merge paths (`fts3SegmentMerge`, `sqlite3Fts3Incrmerge`) -> maintenance commands (`fts3SpecialInsert`).
- Keep a map of `%_segdir` fields (`level`, `idx`, `start_block`, `leaves_end_block`, `end_block`, `root`) while tracing merges; most logic pivots on these invariants.
- This chunk ends mid-update path, so final xUpdate transaction semantics and caller error propagation continue in later chunks.

### Chunk 30: `chunk-eb3477f85b53-00030-of-00037`

## Chunk Notes — `sqlite3.c` (FTS3 + Unicode Tokenizer + JSON/JSONB segment)

**Purpose**
- This chunk spans multiple amalgamated SQLite subsystems: end of FTS3 write/update, most of `fts3_snippet.c`, `fts3_unicode.c`, generated Unicode tables (`fts3_unicode2.c`), and the opening/major core of `json.c`.
- It implements ranking/snippet/matchinfo/offset introspection for FTS3/FTS4, Unicode tokenization behavior, and JSON/JSONB parsing, validation, editing, and SQL function plumbing.

**Important symbols / configuration**
- FTS3 matchinfo flags: `FTS3_MATCHINFO_*` (`p,c,n,a,l,s,x,y,b`) and default `"pcx"`.
- Snippet internals: `SnippetIter`, `SnippetPhrase`, `SnippetFragment`, plus scoring in `fts3BestSnippet()` and extraction in `fts3SnippetText()`.
- Matchinfo buffer cache: `MatchinfoBuffer`, `fts3MIBufferNew/Alloc/Free`, `sqlite3Fts3MIBufferFree`.
- FTS SQL function entry points: `sqlite3Fts3Snippet`, `sqlite3Fts3Offsets`, `sqlite3Fts3Matchinfo`, `sqlite3Fts3Optimize`.
- Unicode tokenizer types: `unicode_tokenizer`, `unicode_cursor`; lifecycle via `unicodeCreate/Open/Next/Close/Destroy`; registration via `sqlite3Fts3UnicodeTokenizer`.
- Compile-time gates: `SQLITE_ENABLE_FTS3`, `SQLITE_ENABLE_FTS4`, `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_AMALGAMATION`.
- JSONB type tags: `JSONB_*` (null/boolean/int/float/text variants/array/object) and JSON function behavior flags (`JSON_JSON`, `JSON_SQL`, `JSON_BLOB`, edit flags).
- JSON depth limit: `JSON_MAX_DEPTH` (default 1000, override via `SQLITE_JSON_MAX_DEPTH`).
- Compatibility/behavior toggles: `SQLITE_BUG_COMPATIBLE_20250510`, `SQLITE_LEGACY_JSON_VALID`.

**Dependencies**
- Heavy dependence on SQLite core APIs (`sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_exec`, `sqlite3_stmt`, auxdata cache, allocators).
- FTS code depends on tokenizer module callbacks (`xNext`, `xClose`) and expression/doclist evaluators (`sqlite3Fts3ExprIterate`, `sqlite3Fts3EvalPhrasePoslist`, stats loaders).
- JSON code depends on SQLite string/RCStr utilities, dynamic memory helpers, UTF-8 readers, and virtual table interfaces (`json_each` / `json_tree` cursor types appear in this chunk).

**Integration role**
- FTS path:
  - `update` flow handles insert/update/delete with conflict behavior, docsize/stat updates, and segment cleanup.
  - `snippet()/offsets()/matchinfo()` expose query introspection to SQL users and rely on phrase doclists and tokenizer offsets.
  - Unicode tokenizer plugs into FTS tokenizer framework and controls case-folding/diacritic rules.
- JSON path:
  - Accepts text JSON (including JSON5 extensions) and binary JSONB.
  - Converts text<->JSONB, validates, resolves paths, edits in-place (`set/insert/replace/remove/patch`), and returns text or blob depending on function mode.
  - Implements scalar (`json_extract`, `json_set`, `json_type`, `json_valid`, etc.), aggregate (`json_group_array/object`), and virtual-table traversal foundations.

**Key risks / edge cases visible in this chunk**
- Phrase/highlight masks use `u64`; phrase indexing uses `(i%64)`, so >64 phrases can alias mask bits in snippet coverage logic.
- Complex ownership/refcount patterns (`MatchinfoBuffer`, `JsonParse` cache/RCStr refs) are correctness-critical and easy to leak or double-free if altered.
- JSON path editing mutates binary blobs with size-header rewrites; subtle offset/delta bugs can corrupt payload layout.
- Error tolerance differs by mode: JSONB superficial validation vs strict validation can accept malformed deeper structures unless strict path is requested.
- Unicode tokenizer exception lists are dynamically maintained and binary-searched; malformed options or duplicate-heavy configs can affect behavior/perf.
- FTS snippet code relies on tokenizer-cursor behavior, including a noted undocumented convention (`DUMMY1` init semantics), creating integration fragility for custom tokenizers.
- Recursion/depth protections exist (`JSON_MAX_DEPTH`) but many recursive operations (merge-patch, lookup, rendering) remain high-value fuzz targets.

**Study notes**
- Good call-chain anchors:
  - FTS: `sqlite3Fts3Snippet` -> `fts3BestSnippet` -> `fts3SnippetFindPositions`/`fts3SnippetText`.
  - Matchinfo: `sqlite3Fts3Matchinfo` -> `fts3GetMatchinfo` -> `fts3MatchinfoValues`.
  - JSON parse/edit: `jsonParseFuncArg` -> `jsonConvertTextToBlob` / `jsonArgIsJsonb` -> `jsonLookupStep` / `jsonMergePatch` -> `jsonReturnParse`.
- This chunk ends mid-`jsonEachBestIndex`, so vtable planning/constraint strategy logic is incomplete in the provided view.

### Chunk 31: `chunk-eb3477f85b53-00031-of-00037`

## Chunk Notes — `sqlite3.c` (JSON tail, R-Tree/GeoPoly core, ICU/FTS3-ICU start, RBU header start)

### Purpose
This chunk transitions from the end of `json.c` into a large portion of `rtree.c`, then starts `icu.c`, `fts3_icu.c`, and `sqlite3rbu.h` text.  
It mainly defines:
- JSON function and virtual-table registration.
- Full R-Tree virtual table engine internals (storage, search, insert/delete/split, integrity checks).
- Optional GeoPoly extension layered on R-Tree.
- ICU-based SQL functions/collations and ICU tokenizer hooks.
- Beginning of RBU public API docs (no core implementation yet in this chunk).

### Important symbols and configuration
- JSON:
  - `jsonEachBestIndex()`, `jsonEachFilter()`, `jsonEachModule`
  - `sqlite3RegisterJsonFunctions()`, `sqlite3JsonVtabRegister()`
  - Compile gates: `!SQLITE_OMIT_JSON`, `!SQLITE_OMIT_VIRTUALTABLE`
- R-Tree core:
  - Types: `Rtree`, `RtreeCursor`, `RtreeNode`, `RtreeCell`, `RtreeConstraint`, `RtreeSearchPoint`
  - Module entry points: `rtreeModule` (`xBestIndex`, `xFilter`, `xUpdate`, txn hooks, integrity)
  - Core ops: `nodeAcquire/nodeRelease`, `rtreeStepToLeaf`, `ChooseLeaf`, `SplitNode`, `AdjustTree`, `rtreeInsertCell`, `rtreeDeleteRowid`
  - Shadow tables: `%_node`, `%_parent`, `%_rowid`
  - Limits/macros: `RTREE_MAX_DIMENSIONS=5`, `RTREE_MAX_DEPTH=40`, `RTREE_MAX_AUX_COLUMN=100`
- GeoPoly (`SQLITE_ENABLE_GEOPOLY`):
  - `geopolyModule`, functions like `geopoly_overlap`, `geopoly_within`, `geopoly_bbox`, `geopoly_area`
  - Uses R-Tree bbox indexing plus polygon post-processing
- ICU (`SQLITE_ENABLE_ICU` / `SQLITE_ENABLE_ICU_COLLATIONS`):
  - Functions: ICU `LIKE`, `REGEXP`, `upper/lower`, `icu_load_collation`
  - Registration: `sqlite3IcuInit()`
- FTS3 ICU tokenizer:
  - `icuTokenizerModule`, `sqlite3Fts3IcuTokenizerModule()`
- RBU:
  - Header/API contract text begins (`sqlite3rbu_open`, `sqlite3rbu_step`, etc.).

### Dependencies
- SQLite VTab/module APIs (`sqlite3_module`, `sqlite3_create_module_v2`, `sqlite3_vtab_*`).
- SQLite statement/blob APIs for shadow table access (`sqlite3_blob_*`, `sqlite3_prepare_v3`, bind/step/reset).
- Optional ICU libs (`uregex`, `ucol`, `ubrk`, UTF conversion APIs).
- Platform/compiler intrinsics for endian swap (`__builtin_bswap*`, MSVC intrinsics).
- Extensive compile-time feature flags controlling inclusion paths.

### Integration role in SQLite
- Registers table-valued JSON functions and scalar/aggregate JSON routines.
- Provides the spatial index virtual table implementation (`rtree`, `rtree_i32`) and optional `geopoly`.
- Exposes debug/integrity SQL functions (`rtreenode`, `rtreedepth`, `rtreecheck`).
- Bridges ICU into SQLite SQL and collation behavior.
- Supplies ICU tokenizer module for FTS3 when enabled.

### Risks and edge cases
- Refcount/lifecycle complexity in R-Tree node cache (`nRef`, parent chains, hash table) can cause leaks/corruption if invariants fail.
- Corruption handling is defensive (`SQLITE_CORRUPT_VTAB`, depth/cell-count checks), but many paths depend on shadow-table consistency.
- Split/reinsert/delete logic is algorithmically dense; subtle bugs can affect index correctness.
- Float/int coordinate mode differences (`RTREE_COORD_REAL32` vs `INT32`) and rounding helpers can affect boundary behavior.
- GeoPoly parsing/geometry operations are sensitive to malformed inputs and numeric robustness.
- ICU regex/case/collation paths depend on external library behavior and encoding conversions.

### Study notes
- Best entry flow for R-Tree reads: `rtreeBestIndex()` → `rtreeFilter()` → `rtreeStepToLeaf()` → `rtreeColumn()/rtreeRowid()`.
- Best entry flow for writes: `rtreeUpdate()` → delete/insert helpers (`rtreeDeleteRowid`, `ChooseLeaf`, `rtreeInsertCell`, `SplitNode`).
- For integrity behavior, read `rtreecheck()` + `rtreeCheckNode()` family.
- For GeoPoly, first map SQL surface (`geopoly_*` funcs), then inspect how it reuses R-Tree constraints via bbox.
- This is amalgamated code; file-boundary comments (`Begin file ...`) are key for orienting subsystem ownership.

### Chunk 32: `chunk-eb3477f85b53-00032-of-00037`

## CHUNK Notes — `sqlite3.c` (RBU + dbstat/dbpage/carray + session prelude)

### Purpose
This chunk is a dense integration zone in the SQLite amalgamation:
- Implements **RBU** (Resumable Bulk Update) engine + its custom **VFS shim**.
- Implements virtual tables: **`dbstat`** (storage analysis), **`sqlite_dbpage`** (raw page I/O), **`carray`** (C array table-valued source).
- Starts **session/changeset** machinery definitions and wire-format helpers.

### Important symbols / configuration

#### RBU core
- Stage/state constants: `RBU_STAGE_OAL`, `RBU_STAGE_MOVE`, `RBU_STAGE_CAPTURE`, `RBU_STAGE_CKPT`, `RBU_STAGE_DONE`, and `RBU_STATE_*`.
- Main structs: `sqlite3rbu`, `RbuObjIter`, `RbuState`, `RbuFrame`, `rbu_vfs`, `rbu_file`.
- Public APIs:
  - Lifecycle: `sqlite3rbu_open`, `sqlite3rbu_vacuum`, `sqlite3rbu_close`
  - Execution/progress: `sqlite3rbu_step`, `sqlite3rbu_progress`, `sqlite3rbu_bp_progress`, `sqlite3rbu_state`, `sqlite3rbu_savestate`
  - VFS stack: `sqlite3rbu_create_vfs`, `sqlite3rbu_destroy_vfs`
  - Rename hook: `sqlite3rbu_rename_handler`
  - Temp limits: `sqlite3rbu_temp_size_limit`, `sqlite3rbu_temp_size`
- Compile-time toggle: `RBU_ENABLE_DELTA_CKSUM` (controls fossil-delta checksum verification).
- URI option: `rbu_exclusive_checkpoint`.

#### RBU SQL/function plumbing
- UDFs: `rbu_fossil_delta`, `rbu_tmp_insert`, `rbu_target_name`, `rbu_index_cnt`.
- Core prep/cleanup helpers: `prepareAndCollectError`, `resetAndCollectError`, `rbuFinalize`, `rbuMPrintfExec`.

#### RBU VFS shim behavior
- File-control constants: `SQLITE_FCNTL_RBU`, `SQLITE_FCNTL_RBUCNT`, ZIPVFS pointer control.
- Intercepts `xOpen/xAccess/xRead/xWrite/xShm*` to:
  - route `*-wal` to `*-oal` during OAL stage,
  - capture checkpoint frame mapping in CAPTURE stage,
  - block unsafe EXCLUSIVE locking / auto-checkpoint paths.

#### `dbstat` virtual table
- Schema constant `zDbstatSchema` with page-level metrics columns.
- Key methods: `statBestIndex`, `statFilter`, `statNext`, `statDecodePage`, `statColumn`.
- Guard: enabled under `SQLITE_ENABLE_DBSTAT_VTAB` or tests.

#### `sqlite_dbpage` virtual table
- Exposes raw pages (`pgno`, `data`, hidden `schema`), supports updates/inserts/truncate-via-NULL.
- Key methods: `dbpageBestIndex`, `dbpageFilter`, `dbpageColumn`, `dbpageUpdate`, `dbpageSync`.
- Guard: `SQLITE_ENABLE_DBPAGE_VTAB` or tests.

#### `carray` virtual table/function
- Hidden args: pointer/count/ctype; supports `int32`, `int64`, `double`, `char*`, `struct iovec`.
- APIs: `sqlite3_carray_bind_v2`, `sqlite3_carray_bind`.
- Guard: `SQLITE_ENABLE_CARRAY`.

#### Session prelude
- Defines changeset/patchset record format comments and helpers:
  - varint helpers, endian encoding (`sessionPutI64`, `sessionGetI64`),
  - value serialization (`sessionSerializeValue`),
  - hash/key matching (`sessionPreupdateHash`, `sessionChangeHash`, `sessionChangeEqual`).
- Guard: `SQLITE_ENABLE_SESSION && SQLITE_ENABLE_PREUPDATE_HOOK`.

### Dependencies
- Heavy dependence on internal SQLite subsystems: pager, btree, VFS/file-control, schema tables, pragma introspection, virtual table module API, preupdate hooks.
- RBU explicitly coordinates with WAL semantics and optional ZIPVFS/multiplexor stacking.
- dbstat/dbpage rely on internal page decoding and pager APIs (not just public SQL layer).

### Integration role
- This chunk bridges **SQL-level operations** to **storage-level behavior**:
  - RBU performs resumable bulk mutation with custom WAL/OAL/checkpoint choreography.
  - dbstat/dbpage expose low-level file/page introspection and mutation tools.
  - carray injects host memory into SQL execution.
  - session machinery standardizes change capture/serialization formats used by session/changegroup/rebase flows.

### Risks / edge cases
- RBU VFS lifetime is manual for explicit VFS creation; destroying in-use VFS is undefined.
- RBU rejects/guards WAL-mode conflict paths; lock choreography is subtle (BUSY/NOTICE paths).
- Checkpoint resume validity depends on WAL-index checksum continuity.
- Imposter-table and trigger-based pathways are complex; malformed `rbu_control` masks become runtime errors.
- `dbpage` can directly overwrite raw pages; misuse can corrupt DB.
- `dbstat` page parsing tolerates some corruption but still traverses low-level structures.
- carray pointer typing/binding correctness is caller-critical (pointer lifetime/type safety).

### Study notes
- Best way to read RBU flow: `openRbuHandle()` → stage setup (`rbuSetupOal` / `rbuSetupCheckpoint`) → repeated `sqlite3rbu_step()` stage switch.
- For VFS behavior, trace `rbuVfsOpen`, `rbuVfsAccess`, `rbuVfsRead/Write`, `rbuVfsShmLock/Map`.
- For virtual tables, map each module’s `xBestIndex` + `xFilter` + `xNext` first; then inspect write paths (`dbpageUpdate`, carray bind APIs).

### Chunk 33: `chunk-eb3477f85b53-00033-of-00037`

## `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (chunk `...00033/00037`)
### Purpose
This chunk is the core of SQLite’s **session/changeset subsystem** plus the start of **FTS5 API definitions**.  
It covers:
- recording row changes via preupdate hooks,
- serializing/deserializing changesets/patchsets (including streaming),
- applying changes with conflict resolution and optional rebase output,
- changegroup concat/merge logic,
- rebaser configuration and rebase execution,
- then transitions into FTS5 public/internal interface declarations.

### Important symbols and configuration
- Change merge/record helpers: `sessionMergeRecord`, `sessionMergeValue`, `sessionMergeUpdate`.
- Schema/table metadata: `sessionTableInfo`, `sessionInitTable`, `sessionReinitTable`, `sessionUpdateChanges`.
- Session capture path: `xPreUpdate` → `sessionPreupdateOneChange`.
- Session object lifecycle/API:  
  `sqlite3session_create/delete/attach/enable/indirect/isempty/object_config`.
- Output generation: `sessionGenerateChangeset`, `sqlite3session_changeset/patchset` (+ `_strm` variants).
- Iterator/read path: `sessionChangesetStart`, `sessionChangesetNext`, `sessionReadRecord`, `sqlite3changeset_old/new/op/pk/...`.
- Transform/apply: `sessionChangesetInvert`, `sessionChangesetApply`, `sessionConflictHandler`, `sessionApplyOneWithRetry`.
- Changegroup/rebase:  
  `sqlite3changegroup_*`, `sessionChangeMerge`, `sqlite3rebaser_*`, `sessionRebase`.
- Global config knob: `sqlite3session_config(SQLITE_SESSION_CONFIG_STRMSIZE)` controls `sessions_strm_chunk_size`.
- Notable flags/options:
  - session object config: `SQLITE_SESSION_OBJCONFIG_SIZE`, `...ROWID`
  - apply flags: `SQLITE_CHANGESETAPPLY_*` (invert, ignore-noop, FK no-action, no-savepoint)
  - iterator start flag: `SQLITE_CHANGESETSTART_INVERT`.

### Dependencies and interactions
- Tight coupling to SQLite core APIs:
  - preupdate hooks (`sqlite3_preupdate_*`),
  - `sqlite3_value` serialization,
  - SQL prepare/step/reset/finalize,
  - savepoints and `PRAGMA defer_foreign_keys`.
- Uses internal session structs (`SessionTable`, `SessionChange`, `SessionBuffer`, `SessionInput`, `SessionApplyCtx`) and hash-based row-key indexing (`sessionChangeHash`, `sessionChangeEqual`).
- Special-case integration for `sqlite_stat1` to normalize `idx=NULL` handling via zero-length blob wrapper hooks (`sessionStat1*`).
- End of chunk begins FTS5 interfaces (`fts5_api`, `Fts5ExtensionApi`, tokenizer v1/v2 contracts, config constants), not implementation yet.

### Integration role
This code is the **engine room** for all public `sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, and `sqlite3rebaser_*` APIs. It bridges:
1. change capture from live DB operations,
2. on-wire binary format generation/parsing,
3. deterministic conflict-aware apply,
4. higher-level merge/rebase workflows.

### Risks and edge cases
- Memory/size pressure: many dynamic buffers and record growth paths; guarded by `SQLITE_NOMEM`, but stress paths are numerous.
- Corruption hardening: iterator and record readers include bounds checks (`sessionVarintGetSafe`, column-count caps) but malformed inputs remain high-risk surface.
- Schema drift handling is complex (`sessionReinitTable` + default backfill); mismatch cases can degrade to `SQLITE_SCHEMA`.
- Conflict semantics are subtle (DATA vs NOTFOUND vs CONFLICT vs CONSTRAINT, retry/replace loops, deferred constraints).
- `sqlite_stat1` has custom behavior that differs from normal PK tables; easy source of special-case regressions.
- One suspicious allocation expression in `sessionUpdateFind`:
  `int nByte = sizeof(SessionUpdate) * nU32*sizeof(u32);`
  appears larger-than-needed by multiplication precedence; likely safe over-allocation but worth verification against upstream intent.

### Study notes
- Read in this order for comprehension:
  1. capture path (`xPreUpdate` / `sessionPreupdateOneChange`),
  2. serialization format writers (`sessionAppend*`, `sessionAppendUpdate/Delete`),
  3. iterator/parser (`sessionChangesetNextOne`, `sessionReadRecord`),
  4. apply/conflict engine (`sessionApplyOneOp`, `sessionConflictHandler`, `sessionChangesetApply`),
  5. merge/rebase (`sessionChangeMerge`, `sessionRebase`).
- Track changeset vs patchset differences carefully (record shapes differ for UPDATE/DELETE).
- Chunk ends mid-FTS5 internal headers; treat FTS5 part here as API/contract surface, not behavior implementation yet.

### Chunk 34: `chunk-eb3477f85b53-00034-of-00037`

### `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (chunk `eb3477f85b53-00034-of-00037`)

**Purpose in this chunk**
- Bridges several FTS5 submodules inside the amalgamation: interfaces, generated MATCH parser, auxiliary ranking/snippet/highlight UDFs, config parsing, expression parse/eval engine, in-memory term hash, and start of low-level `%_data` index format docs/macros.
- This is core query+index plumbing for FTS5 behavior, not app-level Qt code.

**Important symbols and configuration**
- Parser/token layer: `FTS5_*` tokens, Lemon-generated `sqlite3Fts5Parser*`, `fts5yy_*` tables/macros, `fts5YYSTACKDEPTH=100`, `fts5YYNOERRORRECOVERY=1`.
- MATCH AST/eval: `Fts5Expr`, `Fts5ExprNode`, `Fts5ExprPhrase`, `Fts5ExprNearset`, `sqlite3Fts5ExprNew/First/Next/Eof/Rowid`, `sqlite3Fts5ExprPopulatePoslists`, `SQLITE_FTS5_MAX_EXPR_DEPTH`.
- Aux functions: `fts5HighlightFunction`, `fts5SnippetFunction`, `fts5Bm25Function`, `fts5GetLocaleFunction`, registered by `sqlite3Fts5AuxInit`.
- Scoring constants: BM25 `k1=1.2`, `b=0.75`; IDF floor at `1e-6`.
- Config defaults/options: `FTS5_DEFAULT_PAGE_SIZE`, `*_AUTOMERGE`, `*_USERMERGE`, `*_CRISISMERGE`, `FTS5_MAX_PAGE_SIZE`; directives like `prefix=`, `tokenize=`, `content=`, `detail=`, `columnsize=`, `locale=`, `tokendata=`, `contentless_delete`, `contentless_unindexed`.
- Pending-index hash: `Fts5Hash`, `Fts5HashEntry`, `sqlite3Fts5HashWrite/Query/Scan*`, plus poslist encode/decode helpers.

**Dependencies**
- Heavy SQLite core usage: `sqlite3_malloc64/realloc64/free`, `sqlite3_vmprintf/mprintf`, `sqlite3_prepare_v2`, `sqlite3_value_*`, `sqlite3_result_*`.
- FTS5 extension API callbacks: `xInst*`, `xTokenize_v2`, `xColumnText`, `xColumnLocale`, `xPhraseCount`, `xQueryPhrase`, `xSetAuxdata`.
- Internal FTS5 index/tokenizer/unicode helpers (`sqlite3Fts5Index*`, tokenizer v1/v2, unicode fold/category).

**Integration role**
- Converts SQL MATCH text into AST and executable iterators.
- Enforces table config semantics at create/load time.
- Provides user-visible FTS5 built-ins (`snippet`, `highlight`, `bm25`, locale getter).
- Buffers and merges token/doclist writes before flushing to `%_data`.
- Prepares data structure conventions used by subsequent low-level index read/write code.

**Risks and edge cases**
- Parser stack overflow possible on pathological expressions (explicit overflow error path).
- Many OOM-sensitive paths; correctness relies on consistent `rc` propagation.
- Behavior changes significantly by `detail` mode (`full/columns/none`), especially NEAR/phrase/column filtering support.
- Strict option validation; incompatible settings rejected (`contentless_delete` with non-contentless or `columnsize=0`).
- Poslist/doclist varint manipulation is corruption-sensitive; malformed data can trigger early EOF/corrupt handling.
- Snippet/highlight and phrase matching can be expensive on rows with many instances.

**Study notes**
- Read this chunk as merged sources from `fts5parse.y`, `fts5_aux.c`, `fts5_config.c`, `fts5_expr.c`, `fts5_hash.c`, and start of `fts5_index.c`.
- For behavior tracing, follow flow: tokenizer token -> Lemon parser reduce actions -> `Fts5ExprNode` tree -> `xNext` dispatch (`TERM/STRING/AND/OR/NOT`) -> poslist checks.
- For write path understanding, pair `sqlite3Fts5HashWrite()` format comments with `%_data` record format macros/comments near chunk end.

### Chunk 35: `chunk-eb3477f85b53-00035-of-00037`

## Chunk Notes: `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (FTS5 internals, bytes 8,912,896–9,175,040)

### Purpose
This chunk implements the core of SQLite FTS5 index storage/iteration/merge logic: segment metadata, leaf/doclist encoding, seek/scan iterators, multi-segment merge iteration, flush/merge/automerge pipelines, secure-delete/contentless-delete handling, tokendata query support, and integrity-check machinery.

### Important symbols and configuration
- Core structures: `Fts5Structure`, `Fts5StructureLevel`, `Fts5StructureSegment`, `Fts5SegIter`, `Fts5Iter`, `Fts5DlidxIter`, `Fts5SegWriter`, `Fts5TombstoneArray`, `Fts5TokenDataIter`.
- Iterator flags: `FTS5_SEGITER_ONETERM`, `FTS5_SEGITER_REVERSE`.
- Storage/encoding helpers: `fts5GetU16/U32/U64`, `fts5PutU16/U32/U64`, varint readers/writers.
- Data-path functions:
  - Read/write/delete low-level rows: `fts5DataRead`, `fts5DataWrite`, `fts5DataDelete`, `fts5DataRemoveSegment`.
  - Structure serialization: `fts5StructureDecode`, `fts5StructureRead`, `fts5StructureWrite`, COW via `fts5StructureMakeWritable`.
  - Segment iteration: `fts5SegIterInit`, `fts5SegIterSeekInit`, `fts5SegIterNext*`, reverse/doclist-index helpers.
  - Multi-way merge iterator: `fts5MultiIter*`.
  - Writer/flush: `fts5WriteAppendTerm/Rowid`, `fts5WriteFlushLeaf`, `fts5WriteFinish`, `fts5FlushOneHash`.
  - Merge policy: `fts5IndexMergeLevel`, `fts5IndexMerge`, `fts5IndexAutomerge`, `fts5IndexCrisismerge`.
- Config-sensitive branches rely heavily on:
  - `eDetail` (`NONE`, `COLUMNS`, `FULL`)
  - `bSecureDelete`, `bContentlessDelete`, `nDeleteMerge`
  - `nAutomerge`, `nCrisisMerge`, `nUsermerge`
  - `bTokendata`, `bPrefixIndex`, `bPrefixInsttoken`
  - page size/cookie/version (`pgsz`, `iCookie`, `iVersion`)

### Dependencies
- SQLite core APIs: `sqlite3_blob_*`, `sqlite3_prepare_v3`, `sqlite3_step/reset/finalize`, alloc/free.
- FTS5 internal helpers: `sqlite3Fts5Buffer*`, `sqlite3Fts5Hash*`, `sqlite3Fts5Poslist*`, varint utilities, config error/reporting.

### Integration role
This is the FTS5 index engine layer between virtual-table operations and physical `%_data` / `%_idx` tables. It owns:
- on-disk layout maintenance,
- query-time merge traversal across LSM-like segment levels,
- write-time segment construction and background/triggered merges,
- special policies for secure-delete and contentless-delete tombstones,
- validation via integrity checks.

### Risks and tricky areas
- Heavy pointer/offset arithmetic on compressed page formats; corruption handling is explicit but complexity is high.
- Reverse iteration and doclist-index navigation (`dlidx`) are stateful and easy to regress.
- Secure-delete path edits leaf/internal metadata in place; high risk for subtle index inconsistency.
- Tombstone hash rebuild/resizing logic (4-byte vs 8-byte keys) has collision/load-factor edge cases.
- Multiple performance-sensitive hot paths (`fts5SegIterNext`, merge tree compare/advance) with mode-dependent behavior.

### Study notes
- Study in flows: `IndexWrite -> FlushOneHash -> Merge/Automerge` and `IndexQuery -> SegIterSeek/HashInit -> MultiIterNext`.
- Track data layout invariants: leaf header fields, pgidx offsets, doclist size encoding, rowid delta rules.
- Compare behavior across `detail=none/col/full`.
- Focus tests on secure-delete edits, contentless-delete tombstones, reverse scans, and prefix/tokendata queries.
- Note existing TODO markers (`TODO1`, `TODO2`) as likely maintenance hotspots.

### Chunk 36: `chunk-eb3477f85b53-00036-of-00037`

## CHUNK Notes — `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (9175040–9437184)

**Purpose**
- This chunk covers major FTS5 internals inside the SQLite amalgamation: debug decoding helpers, virtual table query planning/execution, update/transaction handling, extension API plumbing, storage-layer SQL/consistency logic, tokenizer implementations (`ascii`, `unicode61`, `porter`, `trigram`), and generated Unicode fold/category tables.
- It is effectively a merged view of logic normally split across `fts5_main.c`, `fts5_storage.c`, `fts5_tokenize.c`, and Unicode helper code.

**Important symbols/configuration**
- Debug/test-only decode surface (`SQLITE_TEST` / `SQLITE_FTS5_DEBUG`): `fts5_decode`, `fts5_decode_none`, `fts5_rowid`, and table-valued `fts5_structure`.
- Vtab core: `fts5BestIndexMethod`, `fts5FilterMethod`, `fts5NextMethod`, `fts5ColumnMethod`, `fts5UpdateMethod`, plus savepoint/sync/rollback methods.
- Query-plan flags and cursor state: `FTS5_BI_*`, `FTS5_PLAN_*`, `FTS5CSR_*`, `CsrFlag*`.
- Global/runtime objects: `Fts5Global`, `Fts5FullTable`, `Fts5Cursor`, `Fts5Storage`, `Fts5TokenizerModule`, `Fts5Auxiliary`.
- Configuration-sensitive behavior appears throughout: `eDetail` (`FULL/COLUMNS/NONE`), content mode (`NORMAL/NONE/UNINDEXED/EXTERNAL`), `bColumnsize`, `bLocale`, `bContentlessDelete`, `bTokendata`, prefix settings, tokenizer pattern capability.
- Registered SQL functions include `fts5`, `fts5_source_id`, `fts5_locale`, `fts5_insttoken`.

**Dependencies**
- Heavy use of SQLite vtab/function APIs (`sqlite3_create_module_v2`, `sqlite3_create_function`, `sqlite3_index_info`, `sqlite3_stmt` lifecycle).
- Internal FTS subsystems are tightly coupled: expression engine (`sqlite3Fts5Expr*`), index layer (`sqlite3Fts5Index*`), storage layer (`sqlite3Fts5Storage*`), config parser/loader, tokenizer API v1/v2 shims.
- Generated Unicode data and fold/diacritic routines are required by `unicode61` and features layered on top (`porter`, trigram case/diacritic options).

**Integration role**
- This code is the bridge between SQL-facing FTS5 behavior and lower-level inverted-index/storage mechanics.
- Read path: planner (`xBestIndex`) encodes constraints into `idxStr`/`idxNum`, executor (`xFilter`/`xNext`) drives match/scan/sort plans, column access resolves rank/content/auxiliary APIs.
- Write path: `xUpdate` handles INSERT/UPDATE/DELETE plus “special INSERT directives” (`optimize`, `merge`, `rebuild`, `delete-all`, etc.), coordinating index/content/docsize/config consistency.
- Extension surface: registers auxiliary functions and tokenizers, supports per-cursor API callbacks, locale-tagged values, and rank customization.

**Risks / fragile areas**
- Very stateful cursor lifecycle (`REQUIRE_CONTENT`, `REQUIRE_DOCSIZE`, `REQUIRE_RESEEK`, `REQUIRE_POSLIST`) with many plan-dependent branches.
- Corruption handling is defensive but complex; many paths convert malformed states to `FTS5_CORRUPT`, so edge-case regressions are easy to introduce.
- `xBestIndex`/`xFilter` string-encoding contract (`idxStr`) is compact but brittle and hard to audit.
- Contentless/contentless-delete/external-content modes create many conditional write/read paths; update semantics are easy to break.
- Locale tagging (`fts5_locale`) depends on blob header contracts and careful locale reset/restore around tokenization.
- `ORDER BY rank` path creates a secondary query through sorter machinery and can be expensive.

**Study notes**
- Best learning order for this chunk: `fts5BestIndexMethod` → `fts5FilterMethod` → `fts5NextMethod`/`fts5ColumnMethod` for read flow, then `fts5UpdateMethod` + `sqlite3Fts5Storage*` for write flow.
- Track compile-time guards first (`SQLITE_TEST`, `SQLITE_DEBUG`, `SQLITE_CORE`) to separate production paths from diagnostics.
- Tokenizer stack is layered: base tokenizers (`ascii`/`unicode61`/`trigram`) then wrapper/adaptor (`porter`, v1/v2 bridge), then pattern capability detection (`sqlite3Fts5TokenizerPattern`).

### Chunk 37: `chunk-eb3477f85b53-00037-of-00037`

## Chunk `chunk-eb3477f85b53-00037-of-00037` (tail of `sqlite3.c`)

### Purpose
This tail chunk closes out two embedded components in the SQLite amalgamation:

1. **FTS5 internals**:
- Unicode token-category lookup helpers.
- Varint encode/decode helpers used by FTS5 storage/index paths.
- Full **`fts5vocab` virtual table module** (`col`, `row`, `instance`) for inspecting FTS5 term statistics/instances.

2. **`stmt.c` extension**:
- Eponymous virtual table **`sqlite_stmt`** exposing all currently prepared statements and runtime statement-status counters.

It then ends with `sqlite3_sourceid()` and the amalgamation footer.

### Important symbols / configuration
- **Compile guards**
  - `#if !defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS5)` gates FTS5 section.
  - `#if !defined(SQLITE_CORE) || defined(SQLITE_ENABLE_STMTVTAB)` gates stmt virtual table.
  - `#ifndef SQLITE_OMIT_VIRTUALTABLE` disables vtab parts when virtual tables are omitted.
- **FTS5 Unicode/token helpers**
  - `sqlite3Fts5UnicodeCategory()`, `sqlite3Fts5UnicodeAscii()`.
  - Uses compressed tables (`aFts5UnicodeBlock`, `aFts5UnicodeMap`, `aFts5UnicodeData`) and binary search.
- **FTS5 varint helpers**
  - `sqlite3Fts5GetVarint32`, `sqlite3Fts5GetVarint`, `sqlite3Fts5PutVarint`, `fts5PutVarint64`, `sqlite3Fts5GetVarintLen`.
  - Macros: `SLOT_2_0`, `SLOT_4_2_0` for optimized masks.
- **`fts5vocab` vtab core**
  - Types: `Fts5VocabTable`, `Fts5VocabCursor`.
  - Modes: `FTS5_VOCAB_COL`, `FTS5_VOCAB_ROW`, `FTS5_VOCAB_INSTANCE`.
  - Planner bits: `FTS5_VOCAB_TERM_EQ/GE/LE`, `FTS5_VOCAB_COLUSED_MASK`.
  - Module registration: `sqlite3Fts5VocabInit()` via `sqlite3_create_module_v2(...,"fts5vocab",...)`.
- **`sqlite_stmt` vtab**
  - Row carrier: `StmtRow`; vtab/cursor: `stmt_vtab`, `stmt_cursor`.
  - Columns include SQL text + counters (`FULLSCAN_STEP`, `SORT`, `AUTOINDEX`, `VM_STEP`, `REPREPARE`, `RUN`, `MEMUSED`).
  - Registration: `sqlite3StmtVtabInit()` via `sqlite3_create_module(...,"sqlite_stmt",...)`.

### Dependencies
- Heavy dependence on internal SQLite/FTS5 APIs (iterators, poslist parsing, index query, structure refs, module APIs, stmt-status APIs).
- `fts5vocab` depends on FTS5 table config (`nCol`, `eDetail`, column names) and index iterators.
- `sqlite_stmt` depends on prepared-statement enumeration (`sqlite3_next_stmt`) and status reporting (`sqlite3_stmt_status`).

### Integration role
- **`fts5vocab`** is diagnostic/analytics surface for FTS5 indexes (term frequencies, per-column frequencies, raw instances).
- **Varint/unicode helpers** support low-level FTS5 correctness/performance.
- **`sqlite_stmt`** provides runtime introspection of prepared statements, useful for profiling/debugging query behavior in-process.
- Both are compiled into amalgamation and conditionally exposed by build flags.

### Risks / caveats
- `fts5vocab` correctness relies on FTS5 index integrity; code explicitly surfaces `FTS5_CORRUPT` on invalid column/position data.
- Cursor logic is stateful and dense; incorrect reset/iteration ordering can cause subtle EOF/count bugs.
- `fts5vocab` opens with a protective `bBusy` recursion check; recursive/self-referential table definitions still remain an edge case.
- `stmt` vtab snapshots statement list during `xFilter`; large numbers of prepared statements can allocate many `StmtRow` nodes.
- `stmt` stats are point-in-time and not transactional; values can change as statements execute.

### Study notes
- If reviewing behavior, focus first on:
  1. `fts5VocabFilterMethod()` argument decoding and iterator setup.
  2. `fts5VocabNextMethod()` branch differences for `ROW/COL/INSTANCE`.
  3. `fts5VocabColumnMethod()` interpretation of `eDetail` (`FULL`, `COLUMNS`, `NONE`).
- For performance-sensitive reading, inspect varint fast paths (1–3 byte cases) and fallback behavior.
- For extension users, `sqlite_stmt` is read-only introspection with minimal planner logic (`estimatedCost/Rows` fixed).
