# Research: sources/gaming/wine/libs/sqlite3/sqlite3.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/sqlite3/sqlite3.c`
Chunk count: 37

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00001-of-00037_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00002-of-00037_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00003-of-00037_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00004-of-00037_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00005-of-00037_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00006-of-00037_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00007-of-00037_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00008-of-00037_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00009-of-00037_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00010-of-00037_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00011-of-00037_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00012-of-00037_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00013-of-00037_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00014-of-00037_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00015-of-00037_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00016-of-00037_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00017-of-00037_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00018-of-00037_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00019-of-00037_research.md` |
| 20 | 4980736-5242880 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00020-of-00037_research.md` |
| 21 | 5242880-5505024 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00021-of-00037_research.md` |
| 22 | 5505024-5767168 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00022-of-00037_research.md` |
| 23 | 5767168-6029312 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00023-of-00037_research.md` |
| 24 | 6029312-6291456 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00024-of-00037_research.md` |
| 25 | 6291456-6553600 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00025-of-00037_research.md` |
| 26 | 6553600-6815744 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00026-of-00037_research.md` |
| 27 | 6815744-7077888 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00027-of-00037_research.md` |
| 28 | 7077888-7340032 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00028-of-00037_research.md` |
| 29 | 7340032-7602176 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00029-of-00037_research.md` |
| 30 | 7602176-7864320 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00030-of-00037_research.md` |
| 31 | 7864320-8126464 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00031-of-00037_research.md` |
| 32 | 8126464-8388608 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00032-of-00037_research.md` |
| 33 | 8388608-8650752 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00033-of-00037_research.md` |
| 34 | 8650752-8912896 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00034-of-00037_research.md` |
| 35 | 8912896-9175040 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00035-of-00037_research.md` |
| 36 | 9175040-9437184 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00036-of-00037_research.md` |
| 37 | 9437184-9468134 | `Docs/researches/chunks/sources/gaming/wine/libs/sqlite3/sqlite3.c/chunk-0705c8edb70c-00037-of-00037_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0705c8edb70c-00001-of-00037`

### `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `00001/00037`, bytes `0-262144`)

**Purpose**
- Start of SQLite amalgamation (`3.51.1`) embedded into Wine (`winsqlite` fixup note).
- Combines internal setup (`sqliteInt.h` + platform headers) and large early portion of public API header (`sqlite3.h`).
- Defines core compile-time environment, ABI macros, result codes, VFS interfaces, config knobs, and major API contracts.

**Important symbols / configuration surfaced in this chunk**
- Build identity/version: `SQLITE_VERSION 3.51.1`, `SQLITE_SOURCE_ID ...281fc0e9...`, branch/tag metadata.
- Amalgamation/control macros: `SQLITE_CORE`, `SQLITE_AMALGAMATION`, `SQLITE_PRIVATE`.
- Platform/compiler controls:
- MSVC warnings disabled in `msvc.h`; 32-bit MSVC sets `SQLITE_4_BYTE_ALIGNED_MALLOC`.
- VxWorks block defines `OS_VXWORKS`, `SQLITE_OS_OTHER`, `SQLITE_OMIT_LOAD_EXTENSION`, etc.
- LFS enablement via `_FILE_OFFSET_BITS 64` unless `SQLITE_DISABLE_LFS`.
- `GCC_VERSION`, `MSVC_VERSION`, `SQLITE_HAVE_C99_MATH_FUNCS`, optional MinGW handling.
- Public ABI macros: `SQLITE_API`, `SQLITE_APICALL`, `SQLITE_CDECL`, `SQLITE_CALLBACK`, etc.
- Large API constant sets:
- Base/extended result codes (`SQLITE_BUSY`, `SQLITE_IOERR_*`, `SQLITE_CONSTRAINT_*`, ...).
- Open flags (`SQLITE_OPEN_*`), I/O capability flags (`SQLITE_IOCAP_*`), lock/sync constants.
- File-control opcodes (`SQLITE_FCNTL_*`), global config (`SQLITE_CONFIG_*`), db config (`SQLITE_DBCONFIG_*`), runtime limits (`SQLITE_LIMIT_*`), prepare flags (`SQLITE_PREPARE_*`), trace flags (`SQLITE_TRACE_*`), authorizer codes.
- Core type contracts: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vfs`, `sqlite3_file`, `sqlite3_io_methods`, `sqlite3_mem_methods`.

**Dependencies**
- Standard headers: `stdarg.h`; platform headers conditionally (`vxWorks.h`, `pthread.h`, optional `mingw.h/_mingw.h`).
- Relies heavily on compile-time preprocessor environment (compiler, OS, feature macros).
- VFS and allocator extension points require external implementers to honor strict contracts.

**Integration role**
- This chunk is mostly interface/contract surface, not query engine logic yet.
- It establishes how callers, VFS implementations, allocators, and extensions interact with SQLite in this Wine tree.
- Downstream code in later chunks will implement these declared APIs and depend on these constants/struct layouts exactly.

**Key risks / footguns visible here**
- ABI/calling-convention mismatch risk if `SQLITE_APICALL`/related macros are overridden inconsistently.
- Platform macro misconfiguration can silently change behavior (LFS, thread safety, URI handling, extension loading).
- VFS contract strictness: e.g., short reads must zero-fill, lock/sync semantics must be correct; violations can corrupt DB.
- Misuse-prone flags: `SQLITE_OPEN_EXCLUSIVE` is VFS-only/no-op for `sqlite3_open_v2()`.
- Unsafe URI params (`nolock`, `immutable`) can trade correctness for convenience and cause corruption/wrong reads if misused.
- Threading misunderstandings: compile-time `SQLITE_THREADSAFE` vs runtime mode changes via `sqlite3_config`.
- Busy/progress/authorizer callbacks are non-reentrant with strict behavioral constraints.
- Chunk ends mid `sqlite3_bind_*` documentation, so binding contract details are incomplete in this slice.

**Study notes**
- Treat this section as the canonical “contract map” before reading implementation sections.
- For debugging integration bugs, prioritize checking: compile flags, VFS methods (`xOpen/xRead/xLock/xFileControl`), and connection config (`sqlite3_config`, `sqlite3_db_config`).
- When reviewing Wine-specific behavior, note the custom amalgamation provenance and platform-condition branches first.

### Chunk 2: `chunk-0705c8edb70c-00002-of-00037`

## CHUNK Notes — `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes 262144–524288)

### Purpose
This chunk is a large public-API contract section of SQLite’s amalgamation: function prototypes, constants, structs, and behavioral guarantees for statement execution, value conversion, UDFs, virtual tables, BLOB I/O, VFS/mutex hooks, WAL/checkpointing, status counters, and backup APIs.

### Important Symbols / Configuration
- Prepared statement lifecycle and I/O:
  - `sqlite3_bind_*`, `sqlite3_step`, `sqlite3_reset`, `sqlite3_finalize`
  - `sqlite3_column_*`, `sqlite3_data_count`, `sqlite3_clear_bindings`
- Type/constants:
  - `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`
  - destructor semantics: `SQLITE_STATIC`, `SQLITE_TRANSIENT`
- UDF registration and behavior:
  - `sqlite3_create_function*`, `sqlite3_create_window_function`
  - flags: `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`
- Value/context APIs for UDF/VT:
  - `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_aggregate_context`, auxdata/clientdata APIs
- Virtual table core:
  - `struct sqlite3_module`, `sqlite3_index_info`, constraint op constants, scan flags
  - `sqlite3_create_module*`, `sqlite3_vtab_config`, `sqlite3_vtab_distinct`, `sqlite3_vtab_nochange`
- Storage/system hooks:
  - incremental blob: `sqlite3_blob_*`
  - WAL/checkpoint hooks: `sqlite3_wal_hook`, `sqlite3_wal_checkpoint_v2`
  - mutex/VFS/page-cache extension points (`sqlite3_mutex_*`, `sqlite3_vfs_*`, `sqlite3_pcache_methods2`)
- Compile-time gates present in docs:
  - e.g. `SQLITE_ENABLE_COLUMN_METADATA`, `SQLITE_ENABLE_UNLOCK_NOTIFY`, `SQLITE_OMIT_DEPRECATED`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_ENABLE_MEMORY_MANAGEMENT`

### Dependencies
- Heavy callback-based dependency on host app/runtime:
  - allocator, mutex, VFS, custom collation/UDF/vtab/page-cache implementations.
- Behavior depends on connection/thread mode and compile options.
- ABI consumers must follow exact lifetime/threading contracts from comments.

### Integration Role
- Acts as the canonical API surface for all SQLite consumers inside this repo (and transitively Wine components using SQLite).
- Encodes both binary interface and semantic contracts; misuse here propagates into crashes, corruption, or security exposure in callers.

### Risks
- Many APIs explicitly state **undefined behavior** on misuse (finalized stmt reuse, wrong thread, bad callback reentrancy, stale pointers after conversion/reset/step).
- Security-sensitive surfaces:
  - extension loading (`sqlite3_load_extension`, `sqlite3_enable_load_extension`)
  - schema-triggerable function execution unless `DIRECTONLY/INNOCUOUS` used correctly.
- Lifetime traps:
  - column/value text/blob pointers invalidated by later conversions/calls.
  - destructor invocation timing may be immediate in some failure/planning paths.
- Concurrency traps:
  - hooks and callbacks often non-reentrant; same-connection concurrent use can be undefined.

### Study Notes
- Treat comments here as normative API spec, not just documentation.
- For app-defined SQL functions/virtual tables, prioritize:
  - flag correctness (`DETERMINISTIC`, `DIRECTONLY`, subtype flags),
  - thread-affinity rules,
  - destructor ownership rules.
- For performance diagnostics, map `sqlite3_status`, `sqlite3_db_status`, `sqlite3_stmt_status` counters to runtime telemetry.
- For advanced integration, key subsystems to study next: `sqlite3_module/xBestIndex`, WAL checkpoint modes, and `sqlite3_pcache_methods2` contracts.

### Chunk 3: `chunk-0705c8edb70c-00003-of-00037`

## CHUNK Research Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes 524288–786432)

### Purpose
This chunk is mostly API surface and core configuration scaffolding in the SQLite amalgamation:
- Tail of `sqlite3.h` public APIs (virtual table helpers, scanstatus, hooks, snapshot, serialize/deserialize, sessions, FTS5, RTree).
- Transition into internal headers (`sqliteInt.h`, `sqliteLimit.h`, `os.h`, `pager.h`, `btree.h`, `parse.h`, `hash.h`) that define engine-wide limits, compile-time behavior, platform abstraction, and core type/macros.

### Important Symbols / Configuration
- Virtual table planning/execution helpers:
  - `sqlite3_vtab_distinct`, `sqlite3_vtab_in`, `sqlite3_vtab_in_first/next`, `sqlite3_vtab_rhs_value`.
  - Contract-heavy; many calls are valid only inside `xBestIndex()` or `xFilter()`.
- Statement introspection:
  - `sqlite3_stmt_scanstatus[_v2]`, `sqlite3_stmt_scanstatus_reset`, `SQLITE_SCANSTAT_*`.
- Change hooks / snapshot / state:
  - `sqlite3_preupdate_hook` (+ old/new/count/depth/blobwrite), guarded by `SQLITE_ENABLE_PREUPDATE_HOOK`.
  - `sqlite3_snapshot_*`, guarded by `SQLITE_ENABLE_SNAPSHOT`.
- Serialization:
  - `sqlite3_serialize`, `sqlite3_deserialize` and flags `SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_*`.
- Session/changeset subsystem (`SQLITE_ENABLE_SESSION`):
  - `sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`, streaming `*_strm`.
  - Conflict/result constants: `SQLITE_CHANGESET_*`.
- FTS5 extension ABI:
  - `Fts5ExtensionApi`, `fts5_tokenizer_v2`, `fts5_api`, tokenizer/aux-function registration paths.
- Internal compile-time defaults/limits:
  - `SQLITE_MAX_LENGTH`, `SQLITE_MAX_COLUMN`, `SQLITE_MAX_SQL_LENGTH`, `SQLITE_DEFAULT_CACHE_SIZE`, `SQLITE_MAX_ATTACHED`, etc.
  - Threading/memory/platform knobs: `SQLITE_THREADSAFE`, `SQLITE_POWERSAFE_OVERWRITE`, `SQLITE_DEFAULT_MEMSTATUS`, endian/ptr-size detection, atomics.
- Parser/token infrastructure:
  - `parse.h` token IDs (`TK_*`) and `hash.h` table API (`sqlite3Hash*`).

### Dependencies
- Heavy compile-time feature gating via macros:
  - `SQLITE_ENABLE_SESSION`, `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_OMIT_*`, OS selection macros.
- Internal layering starts here:
  - `os.h` abstracts VFS and locking.
  - `pager.h` handles page cache/journaling/WAL.
  - `btree.h` exposes table/index storage interfaces.
- Public APIs depend on callback contracts from virtual tables, FTS5 modules, and session conflict handlers.

### Integration Role
This chunk is a contract boundary:
- Exposes extensibility and replication/search APIs to embedders (virtual tables, FTS5, sessions, snapshot, carray).
- Defines the compile-time/runtime behavior knobs that shape the entire SQLite engine build used by this repository.
- Bridges from public header declarations into internal engine architecture definitions.

### Risks / Pitfalls
- Many APIs document “undefined and probably harmful” behavior outside specific callback contexts.
- Build-flag mismatch risk: features disappear or semantics change by compile options, affecting ABI/behavior.
- Experimental markers (e.g., some v2/v3 changeset APIs) imply compatibility caution.
- Snapshot APIs are WAL/autocommit-sensitive; misuse returns subtle runtime errors (`SQLITE_ERROR_SNAPSHOT`, etc.).
- Large default limits can hide resource risks unless explicitly constrained.
- Platform macro branches (endianness, atomics, OS locking) can produce cross-platform divergence.

### Study Notes
- Treat this chunk as reference/spec, not algorithmic implementation.
- For deeper behavior, follow implementations tied to these declarations:
  - Virtual table planner paths (`xBestIndex`/`xFilter` callsites).
  - Session/changeset apply/conflict handling logic.
  - Pager/BTree implementations for durability and locking semantics.
- When auditing runtime behavior, first confirm active compile options; they materially change available API and code paths.

### Chunk 4: `chunk-0705c8edb70c-00004-of-00037`

### CHUNK: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes `786432-1048576`)

**Purpose**
- This chunk is a dense internal interface block from SQLite amalgamation, spanning multiple embedded headers (`btree.h`, `vdbe.h`, `opcodes.h`, `pcache.h`, `mutex.h`) plus large parts of `sqliteInt.h`.
- It defines core engine contracts: B-Tree cursor APIs, VDBE instruction model/opcodes, page-cache and mutex abstractions, schema/catalog structs, parse tree AST types, planner/codegen flags, and broad internal function prototypes.

**Important symbols and configuration**
- B-Tree hint and cursor flags: `BTREE_BULKLOAD`, `BTREE_SEEK_EQ`, `BTREE_WRCSR`, `BTREE_FORDELETE`, plus insert/delete flags like `BTREE_SAVEPOSITION`, `BTREE_APPEND`.
- `BtreePayload` unifies insert payload for table/index btrees.
- VDBE core types: `VdbeOp`, `SubProgram`, `SubrtnSig`, `VdbeOpList`; `P4_*` typing tags control union interpretation and memory ownership.
- Generated opcode table (`OP_*`) and opcode property flags (`OPFLG_*`), including `SQLITE_MX_JUMP_OPCODE`.
- Page cache interface and page state: `PgHdr`, `PGHDR_*`, `sqlite3Pcache*` APIs.
- Mutex backend selection macros: `SQLITE_MUTEX_OMIT/NOOP/PTHREADS/W32` and no-op fallback macros.
- Global/internal structs with many flags: `sqlite3`, `Db`, `Schema`, `Lookaside`, `FuncDef`, `Table`, `Index`, `Expr`, `Select`, `Parse`, `Window`, `Trigger`, `Upsert`, `NameContext`, `Walker`, `Sqlite3Config`.
- Heavy compile-time feature gates: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_THREADSAFE`, `SQLITE_MAX_*`.

**Dependencies**
- Tight coupling across pager/btree/vdbe/parser/planner subsystems via shared structs and bit-level flag contracts.
- Many “value constraints” comments indicate required bit-equality between unrelated subsystems (e.g., `OPFLAG_*` vs `BTREE_*`, `SQLITE_FUNC_*` vs parser/select flags).
- Generated artifacts dependency: opcode constants must match `mkopcodeh.tcl` output and `vdbe.c` expectations.

**Integration role**
- Acts as the internal ABI spine of SQLite: parser builds `Expr/Select/Parse`, planner annotates flags, codegen emits `VdbeOp` using `OP_*`, execution drives btree/pager through cursor and pcache APIs.
- Centralizes compile-time configuration behavior, enabling the same source to target minimal/single-threaded to full-featured builds.

**Risks**
- Bitflag aliasing hazards: changing one constant can silently break optimizer/VDBE/btree assumptions.
- Union field misuse risks (`Expr`, `SrcItem`, `VdbeOp.p4`) if guard flags are wrong.
- Conditional compilation complexity can create feature-interaction bugs or dead code paths.
- Memory-lifetime sensitivity in parse tree and schema objects; many pointers are borrowed/shared/refcounted.
- Large struct layout sensitivity; reduced/truncated `Expr` forms (`EP_Reduced`, `EP_TokenOnly`) are easy to misuse.

**Study notes**
- Read this chunk as interfaces/contracts, not behavior; implementations are elsewhere (`vdbe.c`, `btree.c`, `where*.c`, parser files).
- Track the documented invariants (“Value constraints (enforced via assert())”); they are key to safe refactors.
- Start with flow: `Parse/Expr/Select` → VDBE emission (`sqlite3VdbeAddOp*`) → opcode execution (`OP_*`) → btree/pager/pcache calls.
- For feature work, first identify relevant `SQLITE_ENABLE_*`/`SQLITE_OMIT_*` guards to avoid cross-build regressions.

### Chunk 5: `chunk-0705c8edb70c-00005-of-00037`

## Chunk `chunk-0705c8edb70c-00005-of-00037` (sqlite3.c, bytes 1048576-1310720)

### Purpose
This chunk is a major internal “plumbing” segment of SQLite’s amalgamation. It bridges:
- internal API declarations (`sqliteInt.h` tail),
- global config/constants (`global.c`, `ctime.c`),
- execution/value internals (`vdbeInt.h`),
- status/telemetry (`status.c`),
- date/time SQL functions (`date.c`),
- OS/VFS wrappers (`os.c`),
- fault-injection hooks (`fault.c`),
- multiple allocator backends (`mem0.c`, `mem1.c`, `mem2.c`, `mem3.c`, `mem5.c`),
- mutex framework (`mutex.c`, start of `mutex_noop.c`).

### Important symbols and configuration
- Compile-option reporting: `sqlite3CompileOptions()` with generated `sqlite3azCompileOpt[]`.
- Global runtime config: `sqlite3Config` singleton (lookaside, mmap, mutex, pcache, URI handling, spill limits).
- Core tables/constants: `sqlite3UpperToLower`, `sqlite3CtypeMap`, `sqlite3OpcodeProperty`, `sqlite3StrBINARY`, standard type arrays.
- VM internals (`vdbeInt.h`): `Vdbe`, `VdbeCursor`, `sqlite3_value`/`Mem` flags (`MEM_*`), `VdbeFrame`, `sqlite3_context`.
- Status APIs: `sqlite3_status64/sqlite3_status`, `sqlite3_db_status64/sqlite3_db_status`.
- Date/time engine: `DateTime`, parsers (`parseYyyyMmDd`, `parseModifier`, `isDate`), SQL funcs (`date/time/datetime/julianday/unixepoch/strftime/timediff`), registration `sqlite3RegisterDateTimeFunctions`.
- OS abstraction: `sqlite3Os*` wrappers over `sqlite3_file`/`sqlite3_vfs`, with test OOM hooks (`DO_OS_MALLOC_TEST`).
- Allocators: default/system malloc (`mem1`), zero malloc stub (`mem0`), debug allocator (`mem2`), pool allocators (`mem3`, `mem5`).
- Mutex init/dispatch: `sqlite3MutexInit`, `sqlite3_mutex_*`, optional contention checker (`SQLITE_ENABLE_MULTITHREADED_CHECKS`).

### Dependencies
- Heavy reliance on compile-time feature gates: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_THREADSAFE`, `SQLITE_TEST`, `SQLITE_DEBUG`.
- Platform dependencies: C time APIs (`localtime_r/localtime_s/localtime`), Apple zone malloc/sysctl, VFS/pager/btree layers.
- Tight coupling to parser, VDBE opcode set, pager cache stats, and global mutex/memory subsystems.

### Integration role
This chunk is foundational infrastructure that higher-level SQL execution depends on:
- exposes build/runtime identity (`compile options`, globals),
- defines VM/value semantics and memory representation,
- implements observability APIs used by applications,
- provides portable file/time/randomness abstractions,
- chooses and wires allocator/mutex backends at initialization.

### Risks and edge cases
- Behavior varies drastically with compile flags; many code paths become no-ops/macros.
- Date/time logic has strict range/modifier semantics and UTC/local conversion edge handling (notably 1970–2038 mapping workarounds).
- Memory allocator variants have very different failure/fragmentation/debug characteristics.
- No-op or misconfigured mutex paths can mask threading bugs in non-debug builds.
- Status counters depend on correct mutex discipline and can mislead if used without reset/interpretation care.
- Chunk ends mid-`mutex_noop.c`; that section is incomplete in this view.

### Study notes
- Read this as subsystem interfaces + wiring, not one linear feature.
- Good anchor entry points: `sqlite3RegisterDateTimeFunctions`, `sqlite3_status64`, `sqlite3OsOpen`, `sqlite3MutexInit`, `sqlite3MemSetDefault`.
- Track feature-flag branches first; then follow one concrete build configuration to avoid confusion.

### Chunk 6: `chunk-0705c8edb70c-00006-of-00037`

## Chunk `chunk-0705c8edb70c-00006-of-00037` (`sqlite3.c`, bytes 1310720-1572864)

### Purpose
This chunk contains core SQLite runtime infrastructure: mutex backends (noop/pthread/win32), memory allocation and OOM handling, internal `printf`/string builder, debug tree printers, PRNG, worker-thread abstraction, UTF conversion, utility/math/parsing helpers, hash table implementation, opcode-name table, and start of an experimental KV VFS.

### Important symbols and configuration
- Mutex layers:
  - `sqlite3NoopMutex()`, `sqlite3DefaultMutex()` implementations for `SQLITE_MUTEX_NOOP`, `SQLITE_MUTEX_PTHREADS`, `SQLITE_MUTEX_W32`.
  - Debug ownership checks: `debugMutexHeld`, `pthreadMutexHeld`, `winMutexHeld`.
  - Compile-time branches: `SQLITE_DEBUG`, `SQLITE_ENABLE_API_ARMOR`, `SQLITE_HOMEGROWN_RECURSIVE_MUTEX`.
- Memory subsystem (`malloc.c`):
  - Global state `mem0` with `alarmThreshold`, `hardLimit`, `nearlyFull`, `mutex`.
  - APIs: `sqlite3_soft_heap_limit64`, `sqlite3_hard_heap_limit64`, `sqlite3Malloc/sqlite3Realloc/sqlite3_free`, DB-scoped lookaside alloc/free path.
  - OOM flow: `sqlite3OomFault`, `sqlite3OomClear`, `sqlite3ApiExit`.
- Formatting/string accumulation (`printf.c`):
  - `sqlite3_str_vappendf`, `StrAccum`, `sqlite3StrAccumEnlarge`.
  - Extended format types `%q/%Q/%w/%z/%T/%S/%r`.
  - Precision guard: `SQLITE_PRINTF_PRECISION_LIMIT` / `SQLITE_FP_PRECISION_LIMIT`.
- Debug AST printers (`treeview.c`, `SQLITE_DEBUG`):
  - `sqlite3TreeViewSelect/Expr/SrcList/...`, and `sqlite3Show*` helpers.
- Randomness:
  - `sqlite3_randomness` uses ChaCha20 block (`chacha_block`) with shared `sqlite3Prng`.
- Threads:
  - `sqlite3ThreadCreate/sqlite3ThreadJoin` with pthread, Win32, or single-thread fallback.
- UTF and conversion (`utf.c`):
  - `sqlite3Utf8Read`, `sqlite3VdbeMemTranslate`, BOM handling, UTF-8/UTF-16 conversion macros.
- Utilities (`util.c`):
  - `sqlite3AtoF`, `sqlite3Atoi64`, varint encode/decode, endian helpers, overflow-safe int ops, error propagation (`sqlite3Error*`).
- Hash table (`hash.c`):
  - `sqlite3HashInit/Clear/Find/Insert`, case-insensitive key hashing (`strHash` + `sqlite3StrICmp`).
- Opcode names:
  - `sqlite3OpcodeName(int)` static table for debug/explain builds.
- KV VFS start:
  - `KVVfsFile` and method declarations for text KV-backed DB/journal emulation.

### Dependencies
- OS libs: `pthread.h`, `windows.h`, Win32 sync/thread APIs.
- SQLite core internals: mutex API, global config allocator hooks (`sqlite3GlobalConfig.m.*`), VDBE `Mem`, parser structs (`Parse`, `Expr`, `Select`, `SrcItem`), status counters, VFS interface.
- Optional features gated by macros: lookaside, UTF16, window funcs, triggers, test hooks, logging, API armor.

### Integration role
This chunk is foundational glue code used by nearly every SQLite subsystem:
- Synchronization and memory semantics underpin pager, btree, VDBE, and VFS behavior.
- `StrAccum`/`printf` and conversion helpers drive SQL text rendering, diagnostics, and API return values.
- Treeview/debug paths are developer-only introspection for parser/planner structures.
- Hash/util/varint primitives are shared by schema management, parser symbol tables, and storage formats.

### Risks and edge cases
- Homegrown recursive mutex path explicitly assumes atomic `pthread_equal` and coherent cache; portability risk on weak platforms.
- Win32 mutex init uses spin-wait (`sleep(1)`) during concurrent initialization; can stall under pathological startup contention.
- Memory alarms release mutex and call reclaim paths; sensitive to re-entrancy/callback behavior.
- `%q/%Q/%w` and large width/precision formatting can allocate temporary buffers; guarded, but still a pressure point.
- UTF handling differs with `SQLITE_REPLACE_INVALID_UTF`; malformed surrogate treatment changes by build.
- `sqlite3_randomness(N<=0 || pBuf==0)` resets PRNG state (`s[0]=0`), which is intentional but easy to misuse in tests.
- Single-thread fallback executes “thread” tasks inline, changing timing/ordering assumptions.

### Study notes
- Trace call chains:
  - API allocation path: `sqlite3_malloc` -> `sqlite3Malloc` -> `mallocWithAlarm`.
  - OOM propagation: alloc failure -> `sqlite3OomFault` -> `sqlite3ApiExit`.
  - Formatting path: `sqlite3_mprintf/sqlite3_vmprintf` -> `sqlite3_str_vappendf` -> `StrAccum` growth.
- For concurrency analysis, compare three mutex backends side-by-side (`noop`, pthread, Win32) to see invariant expectations.
- For parser/planner introspection, `treeview.c` is the map of internal AST/SELECT structures and flags.

### Chunk 7: `chunk-0705c8edb70c-00007-of-00037`

## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `chunk-0705c8edb70c-00007-of-00037`)

**Purpose (this chunk)**
- Finishes `os_kv.c` (SQLite key/value VFS, `kvvfs`) and begins `os_unix.c` (main Unix VFS backend).
- `kvvfs` maps DB/journal content to text-encoded key/value records (designed for WASM/browser storage use-cases).
- `os_unix` defines platform feature macros, syscall indirection, file/inode/shm state, locking strategies, and core Unix I/O methods.

**Important symbols/configuration**
- K/V VFS objects:
  - `sqlite3OsKvvfsObject` method table with `kvvfsOpen/Delete/Access/...`.
  - `kvvfs_db_io_methods`, `kvvfs_jrnl_io_methods`.
  - `sqlite3_kvvfs_methods` + global `sqlite3KvvfsMethods` indirection (`xRead/xWrite/xDelete`, `nKeySize`) for WASM-side method swapping.
- K/V storage helpers:
  - `kvstorageMakeKey`, `kvstorageRead/Write/Delete`, `KVSTORAGE_KEY_SZ`.
  - `kvvfsEncode` / `kvvfsDecode` custom binary<->text format (hex for nonzero bytes, base-26 run-length for zero bytes).
  - `kvvfsReadDb/WriteDb`, `kvvfsReadJrnl/WriteJrnl`, `kvvfsSyncJrnl`, `kvvfsTruncate*`, `kvvfsFileControlDb`.
- Build switches around kvvfs:
  - `SQLITE_OS_KV`, `SQLITE_OS_UNIX`, `SQLITE_OS_KV_OPTIONAL`, `SQLITE_WASM`, `SQLITE_OS_KV_ALWAYS_LOCAL`.
- Unix VFS core types:
  - `unixFile`, `unixInodeInfo`, `unixShmNode`, `unixShm`, `UnixUnusedFd`, `unixFileId`.
- Unix locking + I/O strategy functions:
  - POSIX path: `unixLock/unixUnlock/posixUnlock`, `unixCheckReservedLock`.
  - Alternative lock styles: `nolock*`, `dotlock*`, `flock*`, `afp*`, `semX*`, `nfsUnlock`.
  - Syscall override interface: `aSyscall[]`, `unixSetSystemCall`, `unixGetSystemCall`, `unixNextSystemCall`.
- Unix VFS operational core:
  - `robust_open`, `robust_ftruncate`, `seekAndRead`, `seekAndWriteFd`, `unixRead`, `unixWrite`, `unixSync`, `unixTruncate`, `unixFileControl`, `unixOpen`, `fillInUnixFile`.

**Dependencies**
- Heavy POSIX dependencies: `open/close/read/write/pread/pwrite/fcntl/flock/mmap/munmap/mremap/stat/fstat/lseek/fsync/fdatasync/ioctl`.
- Platform-specific headers and branches (`__APPLE__`, `__linux__`, `OS_VXWORKS`, `SQLITE_WASI`, Android paths).
- Tight coupling to SQLite core constants and VFS contracts (`sqlite3_io_methods`, `sqlite3_vfs`, `SQLITE_FCNTL_*`, lock byte layout, WAL shared-memory protocol).

**Integration role**
- `kvvfs` provides a compact, text-storable backend for SQLite pages and rollback journal data; in WASM builds, JS can replace low-level storage calls.
- `os_unix` is the production Unix VFS backbone: open/close/read/write/sync/lock/shm/mmap behavior used by pager/WAL layers.
- Finder-based I/O method selection (`IOMETHODS(...)` + finder functions) connects runtime file type/filesystem characteristics to lock implementations.

**Risks / edge cases**
- `kvvfs` durability/concurrency is limited vs full filesystem VFS:
  - no shared-memory methods; locking is mostly stubbed (`kvvfsCheckReservedLock` always 0).
  - journal is fully buffered/encoded in memory; decode/encode correctness is critical.
- Custom encoding/decoding paths are nontrivial; malformed text or partial writes can surface as `SQLITE_IOERR`/short read behavior.
- Unix locking logic is complex and highly platform-conditional; subtle regressions can appear in:
  - multi-handle same-inode coordination,
  - close-deferred fd handling (`pUnused`),
  - NFS/AFP/dotlock fallback semantics,
  - setlk-timeout behavior.
- Fallback lock styles (`dotlock`, `flock`, named semaphores) trade correctness portability for reduced concurrency.

**Study notes**
- Follow two call chains first:
  - `unixOpen -> fillInUnixFile -> (finder) -> lock style methods`.
  - `unixRead/unixWrite/unixSync/unixLock` interactions with pager and WAL.
- For kvvfs understanding, track key schema:
  - DB size key `"sz"`, page keys as decimal page numbers, journal key `"jrnl"`.
- Treat this chunk as a boundary chunk: it contains both tail of `os_kv.c` and major initialization of `os_unix.c`; later chunks likely continue Unix VFS methods and VFS registration.

### Chunk 8: `chunk-0705c8edb70c-00008-of-00037`

## Chunk `chunk-0705c8edb70c-00008-of-00037` — `sources/gaming/wine/libs/sqlite3/sqlite3.c` (partial)

### Purpose
This chunk spans the tail of Unix VFS (`os_unix.c`) and a large beginning/mid-section of Windows VFS (`os_win.c`) inside amalgamated `sqlite3.c`. It implements platform-specific file I/O, locking, path handling, shared-memory/WAL primitives, syscall indirection, and OS initialization/registration.

### Important symbols and configuration
- Unix path/access/time:
  - `unixAccess`, `unixFullPathname`, `DbPath`, `appendOnePathElement`, `appendAllPathElements`
  - `unixDlOpen/unixDlSym/unixDlError/unixDlClose`
  - `unixRandomness`, `unixSleep`, `unixCurrentTimeInt64`, `unixGetLastError`
- Apple proxy locking (only when `__APPLE__ && SQLITE_ENABLE_LOCKING_STYLE`):
  - `proxyLockingContext`, `proxyTakeConch`, `proxyConchLock`, `proxyBreakConchLock`, `proxyLock/proxyUnlock/proxyClose`, `proxyFileControl`
  - Conch/proxy constants: `PROXY_HOSTIDLEN`, `PROXY_CONCHVERSION`, `PROXY_MAXCONCHLEN`
- Unix VFS registration:
  - `sqlite3_os_init`, `sqlite3_os_end`, `UNIXVFS(...)`, VFS names (`unix`, `unix-none`, `unix-dotfile`, `unix-proxy`, etc. by build flags)
- Windows platform setup:
  - OS/API feature macros: `SQLITE_WIN32_HAS_ANSI`, `SQLITE_WIN32_HAS_WIDE`, path-size constants, NTDDI gates
  - `winFile`, `winVfsAppData`, control bits `WINFILE_RDONLY/WINFILE_PERSIST_WAL/WINFILE_PSOW`
  - Overrideable syscall table `aSyscall[]` + `winSetSystemCall/winGetSystemCall/winNextSystemCall`
- Windows I/O and locking:
  - Core methods: `winOpen`, `winClose`, `winRead`, `winWrite`, `winTruncate`, `winSync`, `winFileSize`
  - Locking: `winLock`, `winUnlock`, `winCheckReservedLock`, `winGetReadLock`
  - No-lock variant: `winNolockLock/winNolockUnlock/...`
- WAL/shared memory on Windows:
  - `winShmNode`, `winShm`, `winShmMap`, `winShmLock`, `winShmUnmap`, `winLockSharedMemory`
- Windows path/encoding utilities:
  - `winConvertFromUtf8Filename`, `winUtf8ToUnicode`, `winUnicodeToUtf8`, `winMbcsToUtf8`, etc.
  - Temp and access helpers: `winGetTempname`, `winAccess`, `winDelete`, `winFullPathnameNoMutex`

### Dependencies
- Unix/POSIX: `stat/lstat/readlink/getcwd/access/gettimeofday/nanosleep/dlopen/dlsym`, file locks, errno.
- Apple-specific: `gethostuuid`, `statfs`, AFP/NFS/locking-style branches.
- Windows: large Win32 API surface (`CreateFile*`, `LockFileEx`, `MapViewOfFile`, `FormatMessage`, heap APIs, etc.), with runtime syscall indirection for testing/fault injection/sandboxing.
- SQLite core integration points: `sqlite3_vfs`, `sqlite3_io_methods`, `sqlite3_file_control`, WAL lock constants, global config (`sqlite3GlobalConfig`), mutex subsystem, test/fault macros.

### Integration role
- This code is the OS boundary for SQLite storage semantics.
- It maps SQLite’s abstract operations (`xOpen/xRead/xLock/xShmMap/...`) to platform primitives and chooses locking styles/VFS variants at init.
- It directly governs correctness of concurrency (journal/WAL locking), durability (`xSync`), and filename resolution.

### Risks and sharp edges
- Heavy compile-time branching (`SQLITE_*`, OS-specific macros) makes behavior highly configuration-dependent.
- Proxy locking logic is complex; stale-conch breaking and host-ID matching can be failure-prone in distributed/network FS scenarios.
- No-lock modes (`unix-none`, Win no-lock methods) can corrupt DB under concurrent writers.
- Windows retry loops for AV/share violations can mask latency and produce timing-sensitive behavior.
- Mmap + truncate/fetch interaction is subtle (explicit guards for outstanding fetch refs).
- Path conversion (UTF-8/UTF-16, Cygwin, long-path prefixes) is a frequent portability bug vector.
- Uses deprecated/version-gated APIs (`GetVersionEx` paths) with compatibility fallbacks.

### Study notes
- Trace one end-to-end call path per platform: `xOpen -> xLock -> xRead/xWrite -> xSync -> xClose`.
- For locking, compare state transitions in `winLock` and proxy-lock flows (`proxyTakeConch` + `proxyLock`).
- Review `aSyscall[]` + `winSetSystemCall` to understand testability and runtime override behavior.
- Validate WAL understanding through `winShmLock/winShmMap` and DMS lock protocol.
- Keep platform guards visible while reading; many functions exist only in specific build targets.

### Chunk 9: `chunk-0705c8edb70c-00009-of-00037`

## Chunk Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes `2097152-2359296`)

### `os_win.c` (tail)
- Purpose: Windows VFS path handling, DLL loading, randomness/time, last-error plumbing, and VFS registration.
- Important symbols: `winFullPathnameNoMutex`, `winFullPathname`, `winDlOpen/DlSym/DlClose`, `winRandomness`, `winCurrentTimeInt64`, `sqlite3_os_init`, `sqlite3_os_end`.
- Configuration gates: `SQLITE_OS_WINCE`, `SQLITE_OS_WINRT`, `SQLITE_WIN32_HAS_WIDE`, `SQLITE_OMIT_LOAD_EXTENSION`, `SQLITE_OMIT_WAL`, `__CYGWIN__`.
- Dependencies: Win32 API wrappers (`osGetFullPathNameW/A`, `osLoadLibraryW/A`, `osGetSystemTimeAsFileTime`, etc.), global `sqlite3_data_directory`, VFS registry.
- Integration role: registers multiple Windows VFS flavors (`win32`, `win32-longpath`, `win32-none`, `win32-longpath-none`) used by pager/file IO.
- Risks: platform-specific path canonicalization edge cases (UNC/Cygwin prefixes), mixed UTF-8/UTF-16 conversions, simulated IO-error code paths affecting correctness tests.

### `memdb.c`
- Purpose: in-memory VFS plus `sqlite3_serialize()` / `sqlite3_deserialize()` support.
- Important symbols: `MemStore`, `MemFile`, global `memdb_g`, `memdb_vfs`, `memdb_io_methods`, `sqlite3_serialize`, `sqlite3_deserialize`, `sqlite3MemdbInit`.
- Key behavior: shared stores keyed by absolute-like names (`/name`), per-store mutexing, resize rules (`SQLITE_DESERIALIZE_RESIZEABLE`), mmap fetch/unfetch reference counting (`nMmap`).
- Dependencies: lower/original VFS via `ORIGVFS(p)` for dlopen/randomness/sleep/time/error, pager/btree APIs for serialization of non-memdb DBs.
- Integration role: lets SQLite treat memory buffers as database files and enables zero-copy-ish serialization paths.
- Risks: subtle refcount/mutex/list ownership invariants (`nRef`, global store array), resize blocked while mapped pages exist, flag-driven ownership (`FREEONCLOSE`, `READONLY`) must match caller intent.

### `bitvec.c`
- Purpose: adaptive fixed-size bitset used for sparse-to-dense page tracking.
- Important symbols: `Bitvec`, `sqlite3BitvecCreate/Test/Set/Clear/Destroy`, constants `BITVEC_*`, hash/recursive subdivision logic.
- Representation strategy: small sizes use direct bitmap, medium sparse sets use open-address hash, denser sets rehash into recursive sub-bitvecs.
- Dependencies: SQLite allocators (`sqlite3MallocZero`, `sqlite3StackAllocRaw`), randomness/test harness under `SQLITE_UNTESTABLE`.
- Integration role: used by pager/savepoints/journal bookkeeping to track page membership efficiently.
- Risks: clear-path requires caller-provided temp buffer (`BITVEC_SZ`), recursive transitions are correctness-sensitive, OOM during rehash/set must propagate cleanly.

### `pcache.c`
- Purpose: page-cache middleware over pluggable `sqlite3_pcache_methods2`.
- Important symbols: `PCache`, dirty-list manager `pcacheManageDirtyList`, fetch pipeline `sqlite3PcacheFetch/FetchStress/FetchFinish`, dirty/clean transitions.
- Dependencies: global `sqlite3GlobalConfig.pcache2`, pager stress callback (`xStress`), `PgHdr` flags (`PGHDR_DIRTY`, `PGHDR_NEED_SYNC`, etc.).
- Integration role: central dirty-page ordering and eviction coordination between pager and low-level cache backend.
- Risks: dirty-list invariants (`pDirty`, `pDirtyTail`, `pSynced`) are delicate; spill decisions affect transaction latency and sync behavior.

### `pcache1.c`
- Purpose: default implementation of pluggable page cache backend.
- Important symbols: `PCache1`, `PgHdr1`, `PGroup`, global `pcache1`, alloc/free paths (`pcache1Alloc`, `pcache1AllocPage`), fetch (`pcache1Fetch*`), LRU and hash management.
- Configuration knobs: `SQLITE_CONFIG_PAGECACHE`, `SQLITE_ENABLE_MEMORY_MANAGEMENT`, `SQLITE_THREADSAFE`, `pcache1.separateCache`.
- Dependencies: sqlite memory/status/mutex subsystems, optional global pagecache buffer.
- Integration role: backing store used by `pcache.c` when app does not override cache methods.
- Risks: concurrency discipline around group mutex and LRU/hash mutation is critical; memory-pressure heuristics can change eviction behavior significantly.

### `rowset.c`
- Purpose: rowid set for VDBE execution with insert/test/sorted-next operations.
- Important symbols: `RowSet`, `RowSetEntry`, `sqlite3RowSetInsert/Test/Next/Clear/Delete`.
- Key behavior: chunked allocation, lazy sorting/forest merge by batch, no inserts allowed after `Next()`.
- Dependencies: DB allocator (`sqlite3DbMalloc*`), internal merge/tree conversion helpers.
- Integration role: execution-time set membership and ordered extraction for query operators.
- Risks: API misuse (mixing `Test`/`Next` flows improperly) can violate assumptions; complexity spikes during batch-boundary merges.

### `wal.h` + `pager.c` (early section)
- Purpose: WAL interface contracts and pager core state machine/journal mechanics.
- Important symbols: `sqlite3Wal*` API set, `Pager` struct, pager states (`PAGER_OPEN`..`PAGER_ERROR`), lock helpers (`pagerLockDb`, `pagerUnlockDb`), journal header read/write, `pager_end_transaction`, `pager_error`.
- Dependencies: VFS IO methods, `pcache`, `bitvec`, WAL module.
- Integration role: pager is SQLite’s ACID core coordinating cache, locking, rollback journal, and WAL.
- Risks: crash-consistency logic is highly sensitive; `UNKNOWN_LOCK` handling and hot-journal detection are subtle; checksum is lightweight corruption detection, not strong integrity proof.

## Study Notes
- Focus on cross-module contracts: `pager` ↔ `pcache` dirty flags, `pager` ↔ `bitvec` savepoint tracking, `memdb` ↔ core VFS expectations.
- Re-read the pager state/invariant comments; they are effectively the correctness spec for rollback mode.
- If auditing behavior, start from transaction end paths: `pager_end_transaction()`, journal finalization mode branches, and cache cleanup decisions.

### Chunk 10: `chunk-0705c8edb70c-00010-of-00037`

### Chunk `chunk-0705c8edb70c-00010-of-00037` (`sources/gaming/wine/libs/sqlite3/sqlite3.c`)
This chunk covers the tail of SQLite `pager.c` and the beginning of `wal.c` inside the amalgamation.

**Purpose**
- Implements core durability/recovery paths for rollback-journal and WAL modes.
- Manages pager state transitions for read/write transactions, savepoints, rollback, commit phase 1/2, file truncation/sync, page fetch, and locking.
- Starts WAL subsystem definitions: file format, wal-index/shared-memory layout, frame checksum/encoding, and lock protocol.

**Important symbols / configuration**
- Core pager flows: `pager_playback_one_page`, `pager_playback`, `pagerPlaybackSavepoint`, `sqlite3PagerRollback`, `sqlite3PagerCommitPhaseOne`, `sqlite3PagerCommitPhaseTwo`, `syncJournal`, `pager_write_pagelist`, `pager_write`, `sqlite3PagerWrite`.
- Lock/journal helpers: `hasHotJournal`, `pager_wait_on_lock`, `pagerSyncHotJournal`, `sqlite3PagerSharedLock`, `pager_open_journal`, `openSubJournal`, `subjournalPage`.
- Page I/O/cache paths: `readDbPage`, `getPageNormal`, `getPageMMap`, `sqlite3PagerGet`, `sqlite3PagerLookup`, `pagerStress`, `sqlite3PagerFlush`.
- WAL bridge points from pager: `pagerRollbackWal`, `pagerWalFrames`, `pagerBeginReadTransaction`, `sqlite3PagerOpenWal`, `sqlite3PagerCloseWal`, `sqlite3PagerCheckpoint`.
- WAL format/types begin: `Wal`, `WalIndexHdr`, `WalCkptInfo`, `WalIterator`, `walChecksumBytes`, `walEncodeFrame`, `walDecodeFrame`, lock macros (`WAL_WRITE_LOCK`, `WAL_READ_LOCK(i)`), constants (`WAL_HDRSIZE`, `WAL_FRAME_HDRSIZE`, `WAL_MAGIC`).
- Compile-time feature gates heavily shape behavior: `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_ATOMIC_WRITE`, `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`, `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_USE_SEH`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_TEST`, `SQLITE_DEBUG`.

**Dependencies**
- VFS/file APIs: `sqlite3OsOpen/Read/Write/Sync/Truncate/FileSize/Access/Delete/ShmLock/ShmMap/FileControl`.
- Page cache and journaling support: `sqlite3Pcache*`, `sqlite3Bitvec*`, `sqlite3Journal*`.
- WAL subsystem: `sqlite3Wal*` APIs for begin read/write, frame logging, undo, checkpoint, snapshot, close.
- Backup integration: `sqlite3BackupUpdate`, `sqlite3BackupRestart`.

**Integration role**
- Pager is the transaction/recovery coordinator between B-Tree users and storage primitives.
- This chunk is the handoff boundary between rollback-journal logic and WAL internals.
- Commit/rollback paths here enforce ordering guarantees: journal durability before DB writes, then DB sync before journal finalization.

**Risks / edge cases noted in code**
- Hot-journal detection has acknowledged race windows; false positives are tolerated and resolved during playback.
- Savepoint rollback has obscure cases where pages may be absent from cache; code recreates dirty cache entries to preserve correctness.
- Assumptions around temp buffer size vs `mxPathname` are explicitly called out as TODO-risk.
- Sector-size/page-size mismatch path (`pagerWriteLargeSector`) is correctness-critical and easy to regress.
- mmap and external file mutation/rename handling are subtle (`databaseIsUnmoved`, explicit unfetch/reset).
- WAL correctness relies on shared-memory lock discipline and checksum/salt validation.

**Study notes**
- Track pager state machine (`PAGER_OPEN/READER/WRITER_* /ERROR`) while reading each function; most invariants are state-driven.
- Follow durability order in `CommitPhaseOne`: change-counter update -> journal sync/header update -> DB page writes -> truncate/grow -> DB sync.
- Compare rollback-journal playback vs WAL undo paths to understand why pager behavior differs by mode.
- Use WAL header/frame comments as canonical format reference; they are unusually complete and define recovery semantics directly.

### Chunk 11: `chunk-0705c8edb70c-00011-of-00037`

## CHUNK Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes `2621440-2883584`)

### Purpose in this chunk
This segment covers the core of SQLite WAL lifecycle and concurrency, then transitions into B-Tree internals (`btmutex.c`, `btreeInt.h`, early `btree.c`) inside the amalgamation.  
It implements:
- WAL recovery/index rebuild, read/write transaction lock protocol, checkpoint/backfill, frame lookup/write/undo/savepoint logic.
- Shared-cache B-Tree mutex orchestration and lock bookkeeping.
- On-disk B-Tree page format structures/macros and low-level page parsing/allocation/defragmentation primitives.

### Important symbols and configuration
- WAL control path:
  - `walIndexRecover`, `walIndexReadHdr`, `walTryBeginRead`, `walCheckpoint`, `walFrames`, `sqlite3WalCheckpoint`, `sqlite3WalBeginReadTransaction`, `sqlite3WalBeginWriteTransaction`, `sqlite3WalUndo`.
- WAL locking primitives/state:
  - `WAL_WRITE_LOCK`, `WAL_CKPT_LOCK`, `WAL_RECOVER_LOCK`, `WAL_READ_LOCK(i)`, `pWal->readLock/writeLock/ckptLock`, `aReadMark[]`, `nBackfill`, `nBackfillAttempted`.
- WAL iterator/sorting internals:
  - `walIteratorInit/Next`, `walMergesort`, `walMerge`.
- Resilience/OS-specific switches:
  - `SQLITE_ENABLE_SETLK_TIMEOUT` (blocking lock timeout path).
  - `SQLITE_USE_SEH` (structured exception recovery around invalid shm mappings).
  - `SQLITE_ENABLE_SNAPSHOT` (snapshot open/check/recover path).
  - `SQLITE_SAFER_WALINDEX_RECOVERY` (word-wise copy instead of `memcpy` during wal-index recovery).
- B-Tree core structures introduced:
  - `MemPage`, `Btree`, `BtShared`, `BtCursor`, `BtLock`, `CellInfo`.
  - Page flags: `PTF_INTKEY`, `PTF_ZERODATA`, `PTF_LEAFDATA`, `PTF_LEAF`.
  - Pointer-map macros/types for autovacuum: `PTRMAP_*`, `ptrmapPageno`, `ptrmapPut/Get`.

### Dependencies and coupling
- Strong dependencies on Pager/VFS/OS abstraction:
  - `sqlite3OsRead/Write/Sync/Truncate/FileSize/Open/ShmMap/ShmUnmap/FileControl`.
- Uses SQLite atomics and memory barriers for shm safety:
  - `AtomicLoad/AtomicStore`, `walShmBarrier`.
- Uses busy-handler and sleep backoff:
  - `sqlite3InvokeBusyHandler`, `sqlite3OsSleep`.
- Integrates with higher pager/cache and schema layers:
  - Read-transaction cache invalidation signals (`*pChanged`), cursor save/restore states, shared-cache table locks.

### Integration role
This code is the concurrency and durability backbone between pager I/O and SQL execution:
- WAL section guarantees crash recovery, consistent snapshots, and writer/checkpointer/readers coordination.
- B-Tree section defines page/cell layout semantics and locking rules used by table/index cursors.
- Shared-cache mutex code prevents deadlocks by ordered lock acquisition across multiple `Btree` handles.

### Key risks and fragility points
- Race-heavy paths (`walIndexTryHdr`, `walTryBeginRead`, checkpoint read-mark updates) depend on strict lock/barrier ordering.
- Retry protocol (`WAL_RETRY`, `WAL_RETRY_PROTOCOL_LIMIT`) can escalate to `SQLITE_PROTOCOL` under persistent contention/protocol violations.
- Corruption defenses are pervasive; many paths intentionally return `SQLITE_CORRUPT_*` on malformed headers/free-lists/cell geometry.
- Overwrite-in-place WAL frame rewrites (`walRewriteChecksums`) are correctness-sensitive; checksum chain integrity is critical.
- SEH paths imply platform-specific exceptional control flow; lock cleanup correctness is essential to avoid stuck locks.

### Study notes
- Read flow in this order for comprehension:
  1. `walIndexReadHdr` + `walTryBeginRead` (reader snapshot acquisition),
  2. `walCheckpoint`/`sqlite3WalCheckpoint` (backfill lifecycle),
  3. `walFrames` (write/commit path, sync/padding/checksum rewrite),
  4. `btreeInt.h` structs (`MemPage`, `BtCursor`, `BtShared`),
  5. `btmutex.c` (`sqlite3BtreeEnter/Leave`) and early `btree.c` page primitives.
- Pay special attention to invariants enforced by asserts; they document the intended lock/state machine more precisely than comments alone.

### Chunk 12: `chunk-0705c8edb70c-00012-of-00037`

## Chunk Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes 2883584–3145728)

### Purpose
This chunk covers core SQLite **B-tree engine internals** for:
- opening/closing shared B-tree handles and pager setup,
- transaction begin/commit/rollback state transitions,
- page-size/autovacuum/secure-delete configuration,
- cursor lifecycle and navigation (`first/last/next/prev/moveto`),
- payload/overflow page access,
- free-list allocation/recycling,
- cell insert/delete/update mechanics,
- page balancing (`balance_quick`, `balance_nonroot`, `balance_deeper`).

It is the critical storage-layer logic between SQL execution and pager/file I/O.

### Important symbols and configuration knobs
- Core structs: `Btree`, `BtShared`, `BtCursor`, `MemPage`, `CellInfo`, `CellArray`.
- Open/init/lock path: `sqlite3BtreeOpen` flow (in this chunk tail), `lockBtree`, `newDatabase`.
- Shared-cache management: `removeFromSharingList`, `pBt->nRef`, global `sqlite3SharedCacheList`.
- Temp workspace: `allocateTempSpace` / `freeTempSpace`, `pBt->pTmpSpace`.
- Transaction control:  
  `btreeBeginTrans`, `sqlite3BtreeBeginTrans`, `sqlite3BtreeCommitPhaseOne/Two`, `sqlite3BtreeRollback`, `sqlite3BtreeSavepoint`.
- Cursor APIs:  
  `sqlite3BtreeCursor`, `sqlite3BtreeCloseCursor`, `sqlite3BtreeTableMoveto`, `sqlite3BtreeIndexMoveto`, `sqlite3BtreeNext/Previous`, payload getters.
- Payload/overflow: `accessPayload`, `getOverflowPage`, overflow cache `BTCF_ValidOvfl`.
- Free-list/page movement: `allocateBtreePage`, `freePage2`, `relocatePage`.
- Balancing pipeline: `balance()`, `balance_nonroot()`, `balance_deeper()`, optional `balance_quick()` (`#ifndef SQLITE_OMIT_QUICKBALANCE`).
- Compile-time flags heavily alter behavior:
  - `SQLITE_OMIT_SHARED_CACHE`
  - `SQLITE_OMIT_AUTOVACUUM`
  - `SQLITE_OMIT_WAL`
  - `SQLITE_SECURE_DELETE` / `SQLITE_FAST_SECURE_DELETE`
  - `SQLITE_DEFAULT_AUTOVACUUM`
  - `SQLITE_ENABLE_SETLK_TIMEOUT`
  - `SQLITE_DIRECT_OVERFLOW_READ`
  - `SQLITE_MAX_MMAP_SIZE`

### Dependencies
- Strong coupling to pager/OS/VFS layer:
  - `sqlite3Pager*` (locks, page fetch/write, savepoints, commit/rollback, mmap, wal).
  - `sqlite3Os*` (direct file read, file-control hints).
- Uses schema/DB-handle state (`sqlite3`, `Db`, mutexes, busy handler).
- Autovacuum pointer-map helpers (`ptrmapPut/Get`, `PTRMAP_*`).
- Record compare path via VDBE (`sqlite3VdbeFindCompare`, `sqlite3VdbeRecordCompare`).

### Integration role
- Implements most of SQLite’s **physical table/index mutation and navigation** semantics.
- Enforces on-disk format invariants (header bytes, page size power-of-two bounds, payload fraction constants).
- Mediates concurrency and correctness across shared-cache users.
- Serves as foundation for higher SQL operations (`INSERT/DELETE/UPDATE`, scans, savepoints, blobs).

### Risks and tricky areas
- Very stateful cursor invariants (`eState`, `curFlags`, `iPage/ix`, overflow cache validity).
- Numerous corruption guards; malformed pages can route to `SQLITE_CORRUPT_*`.
- Pointer-map/autovacuum relocation paths are subtle; wrong updates can orphan pages.
- Balance/edit/rebuild logic is complex; off-by-one/index mixups can corrupt trees.
- Secure-delete and WAL/locking modes change write patterns and failure surfaces.
- In-place overwrite optimizations depend on exact size/layout checks.
- This chunk ends mid-`sqlite3BtreeDelete` logic, so delete+rebalance completion is outside visible range.

### Study notes
- Read as pipelines:
  1. Open/init (`pager` + header parse)  
  2. Transaction state machine  
  3. Cursor move/search (`moveto`, then `next/prev`)  
  4. Mutation path (`fillInCell` → `insertCell`/`dropCell` → `balance`)  
  5. Free-list/autovacuum interactions.
- Track key flags during tracing: `BTS_*`, `BTCF_*`, `TRANS_*`.
- For debugging, focus first on:
  - `allocateBtreePage`/`freePage2`,
  - `accessPayload` overflow walking,
  - `balance_nonroot` cell redistribution math (`cntOld/cntNew/szNew`).

### Chunk 13: `chunk-0705c8edb70c-00013-of-00037`

## Chunk Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes 3145728–3407872)

This chunk spans parts of amalgamated `btree.c`, `backup.c`, `vdbemem.c`, and `vdbeaux.c` (ends mid-`sqlite3VdbeHalt`).

### 1) B-Tree core (`btree.c` tail)
- **Purpose**
  - Table lifecycle and structural maintenance: create/drop/clear b-tree tables, meta-page reads/writes, row counting, integrity checking, shared-cache/table locks, incrblob writes, WAL version fields.
- **Important symbols/config**
  - Table ops: `btreeCreateTable`, `clearDatabasePage`, `sqlite3BtreeClearTable`, `btreeDropTable`.
  - Metadata: `sqlite3BtreeGetMeta`, `sqlite3BtreeUpdateMeta`.
  - Integrity: `checkRef`, `checkList`, `checkTreePage`, `sqlite3BtreeIntegrityCheck`.
  - Compile-time branches: `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_INTEGRITY_CHECK`, `SQLITE_OMIT_WAL`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_OMIT_INCRBLOB`.
- **Dependencies**
  - Pager/page APIs (`sqlite3PagerWrite/Get/Unref/...`), ptrmap/autovacuum helpers, cursor state machinery, shared-cache lock APIs.
- **Integration role**
  - This is the low-level storage contract under schema/vdbe layers: physical page ownership, root-page allocation rules, and corruption detection.
- **Risks**
  - Autovacuum root-page relocation is complex and lock-sensitive.
  - Recursive page clearing/drop paths can amplify corruption fallout.
  - Integrity checks are expensive and path-sensitive; partial checks intentionally skip global coverage checks.
- **Study notes**
  - Track invariants around `pCur->eState`, `saveAllCursors()`, and ptrmap consistency.
  - The free-space/coverage heap logic in `checkTreePage()` is central to page-corruption diagnosis.

### 2) Online backup engine (`backup.c` begin)
- **Purpose**
  - Implements `sqlite3_backup_*` API for incremental, restartable page-copy backup between connections.
- **Important symbols/config**
  - State object: `struct sqlite3_backup`.
  - Entry points: `sqlite3_backup_init`, `sqlite3_backup_step`, `sqlite3_backup_finish`, `sqlite3_backup_remaining`, `sqlite3_backup_pagecount`.
  - Helpers: `backupOnePage`, `attachBackupObject`, `backupUpdate`, `sqlite3BackupRestart`, `sqlite3BtreeCopyFile`.
- **Dependencies**
  - Btree txn/page-size APIs + pager journaling/sync/commit phases + VFS truncate/write.
- **Integration role**
  - Bridges pager-level page movement with SQL API semantics (busy/locked behavior, schema bumping, WAL constraints).
- **Risks**
  - Page-size mismatch logic is delicate (especially WAL/memdb restrictions and pending-byte handling).
  - Mid-backup source mutations require callback-driven page recopy/restart correctness.
  - Destination handle concurrency is user-sensitive; misuse can deadlock/malfunction.
- **Study notes**
  - Read `sqlite3_backup_step()` as a state machine: lock/open txns → copy loop → finalize/truncate/sync/commit → attach for incremental updates.

### 3) VDBE value memory subsystem (`vdbemem.c` begin/mid)
- **Purpose**
  - `Mem` value representation, ownership, encoding conversion, numeric/text casting, blob handling, and extraction from btree payloads/expressions.
- **Important symbols/config**
  - Memory primitives: `sqlite3VdbeMemGrow`, `sqlite3VdbeMemMakeWriteable`, `sqlite3VdbeMemRelease`, `sqlite3VdbeMemSetStr`.
  - Conversions: `sqlite3VdbeChangeEncoding`, `sqlite3VdbeMemStringify/Numerify/Cast`, `sqlite3VdbeIntValue/RealValue`.
  - Expr→value: `valueFromExpr`, `sqlite3ValueFromExpr`, STAT4-specific paths.
  - Flags/invariants: `MEM_*` bitmask discipline.
  - Compile flags: `SQLITE_OMIT_UTF16`, `SQLITE_ENABLE_STAT4`, `SQLITE_OMIT_INCRBLOB`, `SQLITE_DEBUG`.
- **Dependencies**
  - Allocator wrappers, tokenizer/expression tree types, numeric parsers, btree payload fetch APIs.
- **Integration role**
  - Core value ABI for opcode execution and SQL type semantics (including affinity and text encoding).
- **Risks**
  - Ownership bugs are easy: `MEM_Dyn/MEM_Ephem/MEM_Static`, `xDel`, `zMalloc` must stay consistent.
  - Encoding/termination edge cases affect correctness and indexing behavior.
- **Study notes**
  - Prioritize understanding flag transitions after `SetStr`, `MakeWriteable`, and cast/numerify paths.

### 4) VDBE assembly/execution plumbing (`vdbeaux.c` begin/mid)
- **Purpose**
  - VM construction, opcode array growth, label resolution, P4 lifecycle, explain formatting, runtime preparation, cursor/frame cleanup, transaction commit/rollback at halt.
- **Important symbols/config**
  - Builder APIs: `sqlite3VdbeAddOp*`, `sqlite3VdbeChangeP*`, `sqlite3VdbeMakeLabel/ResolveLabel`.
  - Finalization: `resolveP2Values`, `sqlite3VdbeMakeReady`, `sqlite3VdbeRewind`.
  - Resource cleanup: `vdbeFreeOpArray`, `closeAllCursors`, `sqlite3VdbeFrameDelete`.
  - Halt/txn logic: `sqlite3VdbeHalt` (chunk cuts off mid-function).
  - Compile flags: `SQLITE_ENABLE_EXPLAIN_COMMENTS`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_DEBUG`, `SQLITE_OMIT_SHARED_CACHE`.
- **Dependencies**
  - Parser state, opcode metadata tables, btree/pager transaction hooks, vtab hooks, FK enforcement.
- **Integration role**
  - This is the glue between compiled SQL plan and storage engine execution, including correctness-critical transaction outcomes.
- **Risks**
  - Label/P2 resolution and P4 ownership are classic sources of subtle VM corruption/leaks.
  - Halt path mixes statement, savepoint, autocommit, FK, and error-class policy; regression-prone.
- **Study notes**
  - Follow `sqlite3VdbeMakeReady()` memory packing and `sqlite3VdbeHalt()` decision tree together—they define runtime safety envelope.

### Chunk 14: `chunk-0705c8edb70c-00014-of-00037`

## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `chunk-0705c8edb70c-00014-of-00037`)

### Purpose in this chunk
This segment is the core bridge between:
1. VDBE internals (`vdbeaux.c`): VM reset/finalize, record serialization/comparison, cursor/rowid helpers.
2. Public statement/value/bind APIs (`vdbeapi.c`): `sqlite3_step/reset/finalize`, `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_bind_*`, metadata accessors.
3. SQL tracing (`vdbetrace.c`): expanded SQL text with bound parameter rendering.
4. Start of VM execution engine (`vdbe.c`): opcode dispatch loop and early opcode handlers.

### Important symbols and configuration
- VM lifecycle/error flow:
  - `sqlite3VdbeReset`, `sqlite3VdbeFinalize`, `sqlite3VdbeTransferError`, `sqlite3VdbeDeleteAuxData`.
  - `sqlite3_finalize`, `sqlite3_reset`, internal `sqlite3Step` + outer `sqlite3_step` reprepare loop.
- Record encoding/decoding and compare:
  - `sqlite3SmallTypeSizes`, `sqlite3VdbeSerialTypeLen`, `sqlite3VdbeSerialGet`.
  - `sqlite3VdbeRecordUnpack`, `sqlite3VdbeRecordCompareWithSkip`, optimized `vdbeRecordCompareInt/String`, selector `sqlite3VdbeFindCompare`.
- Value/type comparison semantics:
  - `sqlite3MemCompare`, `sqlite3BlobCompare`, `sqlite3IntFloatCompare`.
  - NaN handling maps to NULL-like behavior in several paths.
- API surface in this chunk:
  - Value accessors: `sqlite3_value_*`.
  - Result setters: `sqlite3_result_*`.
  - Binding: `vdbeUnbind`, `bindText`, `sqlite3_bind_*`.
  - Column access/name metadata: `sqlite3_column_*`, `columnName`.
- Trace:
  - `sqlite3VdbeExpandSql` tokenizes SQL and substitutes bound values.
- Compile-time gates (heavily shape behavior):
  - `SQLITE_ENABLE_API_ARMOR`, `SQLITE_OMIT_TRACE`, `SQLITE_OMIT_UTF16`,
    `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_STMT_SCANSTATUS`,
    `SQLITE_OMIT_AUTORESET`, `SQLITE_ENABLE_NORMALIZE`, debug/profile/test flags.

### Dependencies
- B-tree/pager layer: `sqlite3Btree*`, payload reads, cursor restore/move checks.
- Memory/value subsystem: `Mem`, `sqlite3VdbeMem*`, `sqlite3Value*`, `sqlite3DbMalloc*`.
- Collation/comparison: `CollSeq`, `xCmp`, sort flags in `KeyInfo`.
- Connection/global state: mutex, error mask/code, WAL callbacks, trace/profile hooks.
- Opcode/program metadata: `VdbeOp`, `opcodes`, `KeyInfo`, `UnpackedRecord`.

### Integration role
This chunk is where SQLite’s bytecode VM behavior is exposed as stable C APIs. Internal execution state, register/memory representation, and on-disk record formats are translated into:
- app-visible step/finalize/reset behavior,
- bind/value/result interfaces,
- deterministic sorting/comparison outcomes,
- traceability (`expanded_sql`, profile/trace hooks).

### Risks and edge cases
- Memory ownership is subtle (`MEM_Ephem`, `MEM_Static`, destructors, auxdata cleanup); misuse can leak or dangle.
- Corruption handling is defensive but complex (header/serial bounds, rowid extraction checks).
- Numeric corner cases: int/real coercion, overflow fallback to float math, NaN semantics.
- Behavior changes via compile flags (`OMIT_AUTORESET`, API armor, UTF16/trace omission) can affect compatibility and diagnostics.
- Optimized compare fast paths rely on strict preconditions (`nAllField`, header-size assumptions).

### Study notes
- Read in this order for clarity: lifecycle (`Reset/Finalize/Step`) -> record codec/compare -> bind/value/result APIs -> trace expansion -> opcode loop entry.
- Track `Mem.flags` transitions carefully; most correctness/perf tradeoffs live there.
- For debugging behavior mismatches, compare fast-path record compare (`vdbeRecordCompareInt/String`) against generic `sqlite3VdbeRecordCompareWithSkip` logic.

### Chunk 15: `chunk-0705c8edb70c-00015-of-00037`

## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `0705c8edb70c-00015-of-00037`)

### Purpose (this chunk)
Core of SQLite VDBE execution loop for data access/manipulation opcodes, then transitions into incremental BLOB I/O (`vdbeblob.c`) and sorter internals (`vdbesort.c`).

### Important symbols and configuration
- **Row decode/encode path**
  - `OP_Column`: decodes record headers/payload, handles overflow pages, default values, null-row/pseudo-cursor behavior, corruption checks.
  - `OP_MakeRecord`: builds SQLite record format (serial types, varint header, payload, `MEM_Zero`/`IntReal` handling).
- **Type enforcement**
  - `OP_TypeCheck` (STRICT tables), `OP_Affinity`.
- **Transaction/control**
  - `OP_Savepoint`, `OP_AutoCommit`, `OP_Transaction`, `OP_ReadCookie`/`OP_SetCookie`.
- **Cursor lifecycle and navigation**
  - `OP_OpenRead/OpenWrite/ReopenIdx/OpenEphemeral/SorterOpen/OpenPseudo/Close`.
  - Seek family: `OP_Seek*`, `OP_Found/NotFound/NoConflict/IfNoHope`, `OP_Idx*`, `OP_Next/Prev/Rewind/Last`.
- **Write path**
  - `OP_Insert`, `OP_Delete`, `OP_IdxInsert`, `OP_IdxDelete`, `OP_NewRowid`.
- **Schema/meta/maintenance**
  - `OP_ParseSchema`, `OP_Drop*`, `OP_IntegrityCk`, `OP_Checkpoint`, `OP_JournalMode`, `OP_Vacuum`, `OP_IncrVacuum`, `OP_Expire`.
- **Extensibility**
  - Trigger opcodes (`OP_Program`, `OP_Param`), virtual table opcodes (`OP_V*`), function opcodes (`OP_Function`, `OP_PureFunc`, aggregate opcodes).
- **Feature flags in this slice**
  - Heavy conditional code under `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_OMIT_WAL`, `SQLITE_ENABLE_COLUMN_USED_MASK`, etc.

### Dependencies
- B-tree/pager APIs (`sqlite3Btree*`, `sqlite3Pager*`), VDBE memory/register APIs (`sqlite3VdbeMem*`), schema/parser/execution (`sqlite3_exec`, `sqlite3Init*`), vtab module callbacks (`xOpen/xFilter/xColumn/xUpdate/...`), hooks (`update`, `preupdate`), WAL/checkpoint, mutex and thread primitives.

### Integration role
- This is the **execution heart** between SQL plans and storage engine operations.
- `vdbeblob.c` bridges SQL VM and direct incremental blob reads/writes by running a tiny VDBE program and borrowing a cursor.
- `vdbesort.c` starts the external sort subsystem interface/structures used by ORDER BY and CREATE INDEX when in-memory sort is insufficient.

### Risks and sharp edges
- **State-heavy cursor invariants**: deferred moveto, cache invalidation, null-row semantics; fragile if opcode sequencing assumptions break.
- **Corruption tolerance quirks**: historical acceptance paths (e.g., header-length edge cases) include bounded overreads.
- **Concurrency/transaction complexity**: savepoint/autocommit/WAL mode transitions plus active VM constraints can return `BUSY/LOCKED`.
- **Hook side-effects**: update/preupdate/vtab callbacks alter behavior and error paths.
- **Incremental blob invalidation**: statement finalization invalidates handles; subsequent blob ops return `SQLITE_ABORT`.
- **Sorter complexity**: PMA spill/merge and optional threading increase correctness/perf debugging burden.

### Study notes
- Read opcodes by workflow:  
  1. **open/seek** (`Open*`, `Seek*`)  
  2. **read/write rows** (`Column`, `RowData`, `Insert/Delete`)  
  3. **loop control** (`Next/Prev/Rewind/Last`)  
  4. **tx/schema/meta**  
- Track key structs across this chunk: `VdbeCursor`, `Mem`, `UnpackedRecord`, `Incrblob`, `VdbeSorter`/`SortSubtask`/`PmaReader`.
- For debugging, focus on shared labels and exits: `abort_due_to_error`, `too_big`, `no_mem`, `vdbe_return`.

### Chunk 16: `chunk-0705c8edb70c-00016-of-00037`

## Chunk Notes: `sqlite3.c` (amalgamated slice, sorter → expr)

This chunk spans the tail/head of several embedded SQLite source modules inside the amalgamation. It is not one single subsystem; it transitions across sorter execution, virtual-table introspection, journaling, AST walking, name resolution, and expression utilities.

### 1) `vdbesort.c` (external sorter, PMA, merge tree, threading)
- **Purpose**: Implements VDBE sorter pipeline: in-memory record accumulation, spill to PMA temp files, k-way merge (including incremental merge trees), row iteration APIs.
- **Key symbols**:
  - Readers/writers: `PmaReader`, `PmaWriter`, `vdbePmaReader*`, `vdbePmaWrite*`
  - Sort core: `sqlite3VdbeSorterInit/Write/Rewind/Next/Rowkey/Compare/Reset/Close`
  - Merge: `MergeEngine`, `IncrMerger`, `vdbeMergeEngine*`, `vdbeIncr*`
  - Threading hooks (guarded): `vdbeSorterCreateThread`, `vdbeSorterJoinThread`, `vdbeSorterFlushThread`
- **Config/flags**:
  - `SQLITE_MAX_WORKER_THREADS`, `SORTER_MAX_MERGE_COUNT`
  - `SQLITE_MAX_MMAP_SIZE`, `db->nMaxSorterMmap`
  - `KEYINFO_ORDER_BIGNULL`, sort flags/collation assumptions
- **Dependencies**:
  - VFS I/O (`sqlite3OsRead/Write/Fetch/Unfetch/OpenMalloc`)
  - VDBE record codecs (`sqlite3VdbeRecordUnpack/Compare`)
  - Btree page size and db cache limits.
- **Integration role**: Backend for `OP_Sorter*` opcodes and index-build sort paths; supports stable-sort optimization for some single-threaded CREATE INDEX cases (`nField` override).
- **Risks / tricky parts**:
  - Thread coordination and ownership of per-task buffers/files.
  - EOF/offset correctness in incremental refill/swap.
  - Optimized compare fast paths (`TEXT`/`INTEGER`) rely on record encoding invariants.
  - Memory mode switching (`list.aMemory` vs per-node alloc) is subtle.

### 2) `vdbevtab.c` (`bytecode()` / `tables_used()` virtual tables)
- **Purpose**: Optional introspection virtual tables exposing prepared-statement opcodes and referenced tables/indexes.
- **Key symbols**:
  - Vtab/cursor: `bytecodevtab`, `bytecodevtab_cursor`
  - Methods: `bytecodevtabConnect/Open/Filter/Next/Column/BestIndex`
  - Init: `sqlite3VdbeBytecodeVtabInit`
- **Config**:
  - Enabled by `SQLITE_ENABLE_BYTECODE_VTAB` and not `SQLITE_OMIT_VIRTUALTABLE`
  - Optional scan stats columns depend on `SQLITE_ENABLE_STMT_SCANSTATUS`.
- **Dependencies**:
  - VDBE internals (`sqlite3VdbeNextOpcode`, opcode metadata, p4 rendering).
  - Schema hash tables for `tables_used()` mapping root-page to table/index.
- **Integration role**: Diagnostics/debug tooling surface over existing compiled statements.
- **Risk**: API is tightly coupled to internal VDBE structures and compile-time options.

### 3) `memjournal.c` (in-memory rollback journal with spill-to-disk)
- **Purpose**: `sqlite3_file` implementation that stores journal data in linked memory chunks; optionally spills to real VFS file.
- **Key symbols**:
  - Data structs: `MemJournal`, `FileChunk`, `FilePoint`
  - I/O methods: `memjrnlRead/Write/Truncate/FileSize/Close`
  - Spill switch: `memjrnlCreateFile`
  - Public entry points: `sqlite3JournalOpen`, `sqlite3MemJournalOpen`, `sqlite3JournalCreate`, `sqlite3JournalIsInMemory`
- **Config**:
  - `nSpill`: 0 => always disk, <0 => always memory, >0 => memory then spill threshold.
  - Atomic-write related paths guarded by `SQLITE_ENABLE_ATOMIC_WRITE` / `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`.
- **Dependencies**: VFS `sqlite3OsOpen/Write/Close` when spilling.
- **Integration role**: Transaction/statement journal backend, especially for `:memory:` DBs and small temp journals.
- **Risks**:
  - Append/truncate assumptions with special first-28-byte overwrite exception.
  - Correctness during spill failure recovery (restoring in-memory state).

### 4) `walker.c` (AST traversal framework)
- **Purpose**: Generic parse-tree traversal for expressions/selects/window clauses with callback control (`WRC_Continue/Prune/Abort`).
- **Key symbols**:
  - Walkers: `sqlite3WalkExprNN`, `sqlite3WalkExprList`, `sqlite3WalkSelect`, `sqlite3WalkSelectExpr/From`
  - Utilities: depth tracking callbacks, no-op callbacks.
- **Config**: Window traversal guarded by `SQLITE_OMIT_WINDOWFUNC`.
- **Integration role**: Shared infrastructure used by resolver, rewrite, analysis, and validation passes.
- **Risk**: Callback contracts must be respected; wrong prune/abort behavior can silently skip semantic checks.

### 5) `resolve.c` (name resolution + semantic checks)
- **Purpose**: Resolves identifiers to columns/tables/registers; validates function usage, aggregates/windows, ORDER/GROUP BY binding, trigger/upsert pseudo-tables.
- **Key symbols**:
  - Core resolver: `lookupName`, `resolveExprStep`, `resolveSelectStep`
  - Public APIs: `sqlite3ResolveExprNames`, `sqlite3ResolveExprListNames`, `sqlite3ResolveSelectNames`, `sqlite3ResolveSelfReference`
  - ORDER/GROUP helpers: `resolveOrderGroupBy`, `resolveCompoundOrderBy`
- **Important behaviors**:
  - Handles aliases (`resolveAlias`), rowid logic, FULL JOIN USING coalesce synthesis.
  - Supports legacy double-quoted-string fallback when enabled.
  - Enforces context restrictions (`NC_*` flags) for CHECK/index expr/generated columns.
- **Dependencies**:
  - Walker framework, schema/src metadata, function registry/auth hooks.
- **Risks**:
  - Many edge-case branches (nested FROM, RIGHT/FULL join ambiguity, trigger/RETURNING/upsert contexts).
  - Backward-compatibility behavior (double-quoted strings) can hide typos.

### 6) `expr.c` (expression typing/collation/duplication/codegen helpers, partial)
- **Purpose (seen portion)**: Expression affinity/type inference, collation derivation, vector expression handling, compare codegen helpers, expression tree allocation/dup/free infrastructure.
- **Key symbols**:
  - Typing/collation: `sqlite3ExprAffinity`, `sqlite3ExprDataType`, `sqlite3ExprCollSeq*`, `sqlite3CompareAffinity`
  - Vector compare helpers: `sqlite3ExprVectorSize`, `sqlite3VectorFieldSubexpr`, `codeVectorCompare`
  - Memory/dup: `sqlite3ExprAlloc`, `sqlite3PExpr`, `sqlite3ExprDup`, `sqlite3ExprDeleteNN`
- **Config**:
  - Expression depth checks under `SQLITE_MAX_EXPR_DEPTH`.
  - Optional window/CTE/subquery sections behind corresponding `SQLITE_OMIT_*` flags.
- **Integration role**: Central expression layer consumed by parser, resolver, planner, and VDBE codegen.
- **Risks**:
  - Complex ownership/lifetime rules (reduced/full expr formats, shared/select-column nodes).
  - Subtle flag invariants (`EP_*`) and special-case node semantics.

## Study Notes
1. Track control flow from `sqlite3VdbeSorterWrite()` → `...Rewind()` → `...Next()` to understand runtime sorting behavior.
2. For semantic analysis, read `resolveExprStep()` with `NC_*` flags table side-by-side.
3. For memory safety comprehension, follow `sqlite3ExprDup()` + `sqlite3ExprDeleteNN()` invariants and `TK_SELECT_COLUMN` exceptions.

### Chunk 17: `chunk-0705c8edb70c-00017-of-00037`

## Chunk Notes (`sqlite3.c`, bytes 4194304-4456448)

### Scope and purpose
This chunk is the core of SQLite expression handling and code generation (`expr.c` tail), then transitions into ALTER TABLE rename/add-column machinery (`alter.c` start).

It covers:
- Expression list construction/destruction.
- Constant-ness analysis via `Walker`.
- `IN`/subquery planning and VDBE opcode generation.
- General expression-to-VDBE compilation (`sqlite3ExprCodeTarget`, `sqlite3ExprIfTrue/False`).
- Register allocation helpers.
- Expression comparison/implication utilities for optimizer safety.
- Aggregate expression analysis (`AggInfo` population).
- Beginning of ALTER TABLE rename/add-column implementation, including schema SQL rewrite/token remap infrastructure.

### Important symbols and configuration gates
- Expression list APIs: `sqlite3ExprListAppend*`, `sqlite3ExprListAppendVector`, `sqlite3ExprListSetSortOrder`, `sqlite3ExprListDelete`.
- Constant analysis: `exprNodeIsConstant`, `exprIsConst`, `sqlite3ExprIsConstant*`, `exprNodeIsConstantFunction`.
- IN/subquery pipeline: `sqlite3FindInIndex`, `sqlite3CodeRhsOfIN`, `sqlite3ExprCodeIN`, `sqlite3CodeSubselect`, `sqlite3ExprCheckIN`.
- Boolean/codegen path: `sqlite3ExprCodeTarget`, `exprCodeTargetAndOr`, `exprCodeBetween`, `sqlite3ExprIfTrue`, `sqlite3ExprIfFalse`.
- Optimization helpers: `sqlite3ExprCompare`, `sqlite3ExprImpliesExpr`, `sqlite3ExprImpliesNonNullRow`, `sqlite3ExprCoveredByIndex`.
- Aggregate wiring: `analyzeAggregate`, `findOrCreateAggInfoColumn`, `sqlite3ExprAnalyzeAggregates`.
- Register lifecycle: `sqlite3GetTempReg/Range`, `sqlite3ReleaseTempReg/Range`, `sqlite3ClearTempRegCache`.
- ALTER TABLE path: `sqlite3AlterRenameTable`, `sqlite3AlterBeginAddColumn`, `sqlite3AlterFinishAddColumn`, `sqlite3AlterRenameColumn`, plus rename-token utilities.

Compile-time feature gates seen heavily:
- `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_FLOATING_POINT`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_ENABLE_OFFSET_SQL_FUNC`, `SQLITE_OMIT_GENERATED_COLUMNS`.
- `SQLITE_OMIT_ALTERTABLE`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_AUTHORIZATION`, `SQLITE_OMIT_TRIGGER`.

### Dependencies and interactions
- Tight coupling with parser and semantic structs: `Parse`, `Expr`, `ExprList`, `Select`, `SrcList`, `Table`, `Index`, `AggInfo`, `Walker`.
- Heavy VDBE integration: emits opcodes like `OP_Column`, `OP_Found`, `OP_NotFound`, `OP_Once`, `OP_BeginSubrtn`, `OP_Return`, `OP_Affinity`, `OP_IsNull`, `OP_SeekRowid`.
- Optimizer-facing decisions depend on conservative logic; many comments explicitly distinguish “false positive dangerous / false negative acceptable”.
- ALTER TABLE rename flow relies on internal SQL functions (`sqlite_rename_*`) and re-parsing of schema SQL (`renameParseSql`), then token mapping/remapping (`RenameToken`) to rewrite identifiers safely.

### Integration role in the engine
- This chunk is on the critical path from AST to executable bytecode.
- It implements correctness-sensitive SQL 3-valued logic (TRUE/FALSE/NULL), especially for `IN`, comparison operators, short-circuit `AND/OR`, and subqueries.
- It enables performance features:
  - Constant factoring (`sqlite3ExprCodeRunJustOnce`).
  - Reuse of RHS `IN` materialization via subroutine signatures.
  - Index-only expression reads (`sqlite3IndexedExprLookup`, partial-index substitutions).
  - Join simplification predicates (`sqlite3ExprImpliesNonNullRow`).
- ALTER TABLE section integrates DDL changes by rewriting `sqlite_schema` SQL text and reloading/revalidating schema.

### Key risks and tricky areas
- Null-semantics correctness in `IN` and comparisons is delicate; `destIfFalse` vs `destIfNull` branching must stay exact.
- Optimization proofs (`ExprCompare`, implies/non-null checks) are intentionally conservative; accidental false positives can yield wrong query results.
- Subroutine reuse for `IN` RHS (`findCompatibleInRhsSubrtn`) depends on signature fidelity (`selId`, affinity string).
- Generated column handling includes loop prevention (`COLFLAG_BUSY`); recursion bugs here can surface as “generated column loop”.
- Rename-token system uses parse-tree pointer identity; lifecycle/remap correctness is critical during AST transforms.
- ALTER TABLE operations mutate schema SQL text and then reparse/validate; errors can appear late and are surfaced via nested parse helpers.

### Study notes
- For `IN` behavior, follow the explicit “Step 1..7” comments in `sqlite3ExprCodeIN`; they mirror SQLite’s in-operator design notes.
- To understand constant folding/factoring, trace `sqlite3ExprCodeTemp` → `sqlite3ExprIsConstantNotJoin` → `sqlite3ExprCodeRunJustOnce`.
- For aggregate resolution, track how `analyzeAggregate` rewrites `TK_COLUMN`/`TK_AGG_FUNCTION` into `AggInfo` references.
- ALTER rename/add-column flow is easiest to read as: parse target object → rewrite `sqlite_schema` SQL with helper functions → reload schema → verify constraints/schema parseability.

### Chunk 18: `chunk-0705c8edb70c-00018-of-00037`

## Chunk `chunk-0705c8edb70c-00018-of-00037` (`sqlite3.c`)

**Purpose in this chunk**
- Implements core schema-mutation and metadata plumbing across SQLite internals: `ALTER TABLE` helpers, `ANALYZE` statistics collection/loading, `ATTACH/DETACH`, authorizer hooks, and large parts of table/index build/drop logic.
- This is infrastructure code used by parser/codegen and VDBE execution, not user-facing SQL layer code.

**Major symbol groups and what they do**
- `rename*` / alter helpers:
  - `renameQuotefixFunc`, `renameTableTest`, `dropColumnFunc`, `sqlite3AlterDropColumn`, `sqlite3AlterFunctions`.
  - Parse DDL, walk AST, edit SQL text via token maps, validate post-rename parseability, and rewrite table rows for `DROP COLUMN`.
- `ANALYZE` pipeline:
  - `openStatTable`, `statInit/statPush/statGet`, `analyzeOneTable`, `analyzeDatabase`, `analyzeTable`, `sqlite3Analyze`.
  - Builds VDBE programs to scan indexes/tables, produce `sqlite_stat1` and optional `sqlite_stat4` samples.
  - `sqlite3AnalysisLoad`, `analysisLoader`, `decodeIntArray`, `loadStat4/loadStatTbl` load planner stats back into schema/index structures.
- `ATTACH/DETACH`:
  - `resolveAttachExpr`, `attachFunc`, `detachFunc`, `codeAttach`, `sqlite3Attach`, `sqlite3Detach`.
  - Manages `db->aDb[]`, opens/closes btrees, schema init, and error rollback paths.
- Authorization:
  - `sqlite3_set_authorizer`, `sqlite3AuthCheck`, `sqlite3AuthRead`, `sqlite3AuthReadCol`, auth context push/pop.
  - Central compile-time access control checks and expression rewriting on `SQLITE_IGNORE`.
- Build/schema core:
  - Table locks (`sqlite3TableLock`, `codeTableLocks`), finish codegen (`sqlite3FinishCoding`), nested parse (`sqlite3NestedParse`), object lookup (`sqlite3FindTable/Index`, `sqlite3LocateTable`), schema reset/collapse, create/drop table/index/FK helpers, WITHOUT ROWID conversion, generated column handling.

**Important configuration/compile-time gates**
- `SQLITE_OMIT_*` gates around major features:
  - `SQLITE_OMIT_ALTERTABLE`, `SQLITE_OMIT_ANALYZE`, `SQLITE_OMIT_ATTACH`, `SQLITE_OMIT_AUTHORIZATION`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_CHECK`.
- Statistics feature flags:
  - `SQLITE_ENABLE_STAT4` (and legacy comments for STAT2/STAT3 behavior).
- Behavior flags at runtime:
  - `SQLITE_LegacyAlter`, `SQLITE_WriteSchema`/`SQLITE_Defensive`, `SQLITE_DqsDML/DDL`, `SQLITE_AttachWrite`, `SQLITE_AttachCreate`.

**Dependencies and integration role**
- Tight coupling to parser structures (`Parse`, `Table`, `Index`, `Expr`, `Select`, `Trigger`) and schema containers (`Schema`, hash tables).
- Heavy VDBE opcode emission (`OP_OpenRead`, `OP_Count`, `OP_Insert`, `OP_LoadAnalysis`, `OP_Destroy`, `OP_TableLock`, etc.).
- Btree/pager integration for locking, open/close, schema cookies, and root-page updates.
- Query planner integration via `sqlite_stat1/sqlite_stat4` decode and population of `aiRowLogEst`, `aSample`, `aAvgEq`.
- Security integration via authorizer callbacks and defensive modes.

**Key risks / fragility points**
- SQL text rewriting for ALTER features is token-position based; malformed/corrupt schema SQL and edge quoting are high-risk paths.
- `DROP COLUMN` rewrites records row-by-row with affinity tweaks and PK/WITHOUT ROWID special cases; subtle regression risk.
- Stats sampling logic (`STAT4`) is complex and stateful (`StatAccum`); mistakes can silently skew planner quality.
- ATTACH/DETACH mutates `db->aDb[]` and schema state with many error branches; rollback correctness is critical.
- Authorizer bypass in internal routines (`db->xAuth = 0`) is intentional but security-sensitive if mis-scoped.
- Many OOM/corruption fallbacks (`SQLITE_CORRUPT_BKPT`, `sqlite3WritableSchema`) alter error behavior paths.

**Study notes**
- For ALTER flow, trace: `sqlite3AlterDropColumn` -> internal UDF `sqlite_drop_column` -> schema reload/test.
- For ANALYZE, follow: `sqlite3Analyze` -> `analyzeOneTable` -> `stat_*` UDF state machine -> `sqlite3AnalysisLoad`.
- For attachment lifecycle, study `attachFunc` success/failure cleanup and `sqlite3CollapseDatabaseArray`.
- For schema build/drop behavior, anchor on `sqlite3StartTable`, `sqlite3EndTable`, `sqlite3CreateIndex`, `sqlite3DropTable`, and WITHOUT ROWID conversion logic.

### Chunk 19: `chunk-0705c8edb70c-00019-of-00037`

## CHUNK Notes — `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes 4,718,592–4,980,736)

### Purpose
This chunk covers core compiler/runtime plumbing across multiple amalgamated SQLite units:
- Tail of index creation and index dropping logic.
- Generic parser container utilities (`IdList`, `SrcList`, subquery attach/detach).
- Transaction/savepoint/schema-verification codegen helpers.
- Collation and SQL-function lookup/registration internals.
- `DELETE` statement code generation (including one-pass paths, triggers, FK hooks, truncate optimization).
- Large portion of built-in scalar/aggregate/window SQL function implementations and registration.
- Beginning of foreign-key enforcement engine (`fkey.c`), including FK index resolution and parent/child scan logic.

### Important symbols and configuration gates
- Index/DDL: `sqlite3DefaultRowEst`, `sqlite3DropIndex`, `sqlite3KeyInfoOfIndex`, `sqlite3Reindex`.
- Parser structures: `sqlite3SrcList*`, `sqlite3IdList*`, `sqlite3SrcItemAttachSubquery`.
- Txn/schema: `sqlite3BeginTransaction`, `sqlite3EndTransaction`, `sqlite3Savepoint`, `sqlite3BeginWriteOperation`, `sqlite3CodeVerifySchema`.
- Collation/function resolution: `sqlite3FindCollSeq`, `sqlite3GetCollSeq`, `sqlite3LocateCollSeq`, `sqlite3FindFunction`, `matchQuality`.
- DELETE codegen: `sqlite3DeleteFrom`, `sqlite3GenerateRowDelete`, `sqlite3GenerateRowIndexDelete`, `sqlite3GenerateIndexKey`.
- Built-ins (`func.c`): text/blob/math/pattern funcs, aggregates (`sum/avg/count/min/max/group_concat`), optional percentile family.
- FK engine start: `sqlite3FkLocateIndex`, `fkLookupParent`, `fkScanChildren`, `sqlite3FkCheck`.

Compile-time/runtime gates seen:
- `SQLITE_OMIT_*` (`REINDEX`, `CTE`, `VIEW`, `TRIGGER`, `FOREIGN_KEY`, `WINDOWFUNC`, `FLOATING_POINT`, `LOAD_EXTENSION`, `COMPILEOPTION_DIAGS`).
- Feature toggles: `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_ENABLE_MATH_FUNCTIONS`, `SQLITE_ENABLE_PERCENTILE`, `SQLITE_CASE_SENSITIVE_LIKE`, `SQLITE_ENABLE_UNKNOWN_SQL_FUNCTION`, `SQLITE_DEBUG`.

### Dependencies and integration role
- Heavy dependence on parser/codegen structs (`Parse`, `Expr`, `ExprList`, `SrcList`, `Table`, `Index`, `FKey`) and VDBE opcode emission APIs.
- Integrates schema hash tables (`tblHash`, `idxHash`, `fkeyHash`) with runtime planning/execution objects (`KeyInfo`, collations, function defs).
- Forms a central bridge:
  - SQL text -> AST mutation helpers -> VDBE bytecode.
  - Schema metadata -> planner/runtime collation+function resolution.
  - DML generation -> trigger/FK/authorization/transaction subsystems.

### Risks and tricky areas
- Memory ownership is subtle (many transfer points with `goto` exits, conditional frees, `P4_DYNAMIC` lifetimes).
- Missing collation handling can mark indexes `bNoQuery` (intentional but easy to misread as transient failure).
- DELETE one-pass vs two-pass logic is correctness-sensitive with triggers/FKs/virtual tables.
- `patternCompare()` has recursive/worst-case behavior; guarded by LIKE pattern length limits.
- Aggregate numeric behavior mixes integer fast-path with compensated floating summation; overflow/precision edges are deliberate.
- FK deferred-counter design is explicitly noted as limited (poor diagnostics; pre-existing violations caveat).
- Chunk ends mid-function (`sqlite3FkCheck`), so final error-handling branches are incomplete in this view.

### Study notes
- Read with an “AST-to-VDBE pipeline” lens: helper constructors -> resolver -> `sqlite3VdbeAddOp*`.
- Track key invariants: index column/collation mapping, cursor assignment, FK parent-index matching rules.
- For behavior changes, verify compile-time flags first; many code paths are feature-conditional.
- For bug-hunting, prioritize boundary points: OOM exits, schema reload/rename paths, trigger+FK interactions in delete/update flows.

### Chunk 20: `chunk-0705c8edb70c-00020-of-00037`

## Chunk Notes — `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes 4,980,736–5,242,880)

### Scope and purpose
This chunk spans multiple amalgamated SQLite units:
- Tail of FK engine logic (`fkey.c`)
- Large core of INSERT compilation/execution (`insert.c`)
- Legacy API wrapper (`legacy.c`, `sqlite3_exec`)
- Extension loading API/runtime thunk table (`loadext.c` + embedded `sqlite3ext.h`)
- Start of PRAGMA registry/dispatch tables (`pragma.c` + generated `pragma.h`)

It is mostly about **SQL statement compilation to VDBE bytecode**, plus **extension ABI surface** and **pragma metadata**.

### Important symbols and configuration points
- FK processing:
  - `sqlite3FkOldmask`, `sqlite3FkRequired`, `fkActionTrigger`, `sqlite3FkActions`, `sqlite3FkDelete`
  - Uses deferred/immediate behavior flags: `SQLITE_ForeignKeys`, `SQLITE_DeferFKs`, `SQLITE_FkNoAction`
- INSERT pipeline:
  - `sqlite3Insert`, `sqlite3GenerateConstraintChecks`, `sqlite3CompleteInsertion`, `sqlite3OpenTableAndIndices`
  - Helpers: `sqlite3TableAffinity`, `sqlite3ComputeGeneratedColumns`, `autoIncBegin/Step/End`, `sqlite3MultiValues`, `xferOptimization`
  - Heavy use of conflict modes: `OE_Abort`, `OE_Ignore`, `OE_Replace`, `OE_Update`
- Runtime API compatibility:
  - `sqlite3_exec` (prepare/step/finalize loop with callback)
- Extension system:
  - `sqlite3_api_routines` function-pointer table (ABI contract for loadable extensions)
  - `sqlite3_load_extension`, `sqlite3_enable_load_extension`, auto-extension list (`sqlite3_auto_extension`, `sqlite3AutoLoadExtensions`)
- PRAGMA bootstrap:
  - Generated pragma table (`aPragmaName[]`) and types/flags (`PragTyp_*`, `PragFlg_*`)
  - Parsers: `getSafetyLevel`, `sqlite3GetBoolean`, `getLockingMode`, `getAutoVacuum`, `getTempStore`

### Dependencies and integration role
- Depends deeply on:
  - VDBE opcode generator (`sqlite3VdbeAddOp*`, `OP_*` opcodes)
  - Schema objects (`Table`, `Index`, `FKey`, `Trigger`, `Expr`)
  - Parse context (`Parse`) and planner/trigger subsystems
- Integration role:
  - Central bridge from parsed SQL AST to executable bytecode for insert/update/FK enforcement.
  - Enforces SQL semantics (constraints, triggers, UPSERT, generated columns, strict typing).
  - Exposes stable extension ABI and dynamic loading controls.
  - Registers pragma metadata used by pragma lookup/dispatch logic.

### Risks and tricky behavior
- FK + trigger interactions are subtle:
  - Constraint counters are still scanned even for CASCADE/SET NULL paths to keep counters correct when nested triggers fire.
- Constraint resolution ordering is critical:
  - UPSERT and `REPLACE` logic deliberately reorders checks; wrong order can change semantics or break PostgreSQL-compat behavior noted in comments.
- Generated columns:
  - Two-pass dependency resolution with `COLFLAG_NOTAVAIL`; loop detection emits error.
- `REPLACE` with triggers/FKs:
  - May require uniqueness recheck after delete-side effects; this path is easy to regress.
- Extension loading:
  - Disabled by default; security-sensitive (`SQLITE_LoadExtension` gate, entrypoint probing rules).
  - ABI compatibility relies on strict append-only `sqlite3_api_routines` layout.
- Transfer optimization (`INSERT INTO t1 SELECT * FROM t2`):
  - Aggressive but gated by many schema-equivalence checks; relaxing checks risks corruption/constraint bypass.

### Study notes
- Best primary reading path for INSERT behavior:
  1. `sqlite3Insert`
  2. `sqlite3GenerateConstraintChecks`
  3. `sqlite3CompleteInsertion`
  4. `xferOptimization`
- For FK behavior, follow:
  - `sqlite3FkRequired` → `sqlite3FkCheck` call sites in insert/update paths → `fkActionTrigger` generation.
- For extension ABI work:
  - Treat `sqlite3_api_routines` ordering as immutable except append-only additions.
- For pragma changes:
  - `pragma.h` is generated; edits belong in generator script (`mkpragmatab.tcl`), not table by hand.

### Chunk 21: `chunk-0705c8edb70c-00021-of-00037`

## Chunk `chunk-0705c8edb70c-00021-of-00037`  
**Source:** `sources/gaming/wine/libs/sqlite3/sqlite3.c` (partial view)

### Purpose
This chunk covers three major SQLite subsystems embedded in the amalgamation:
- End of **`pragma.c`**: PRAGMA dispatch and execution codegen (including `integrity_check`, schema/header pragmas, WAL/checkpoint pragmas, memory/thread limits, optimize).
- Most of **`prepare.c`** start: schema loading, corruption handling, SQL prepare/lock/reprepare flow (`sqlite3_prepare*` families).
- Start of **`select.c`**: SELECT planning/codegen helpers (joins, DISTINCT, sorter pipeline, result metadata, compound SELECT handling).

### Important symbols and configuration
- PRAGMA core entry point: `sqlite3Pragma(Parse*, Token*, Token*, Token*, int)`.
- Integrity helpers: `integrityCheckResultRow`, `tableSkipIntegrityCheck`, large `PragTyp_INTEGRITY_CHECK` case.
- PRAGMA virtual table bridge: `pragmaVtab*` methods + `sqlite3PragmaVtabRegister` (`pragma_<name>` eponymous VT).
- Prepare path:
  - `sqlite3Prepare` (parser + VDBE compile),
  - `sqlite3LockAndPrepare` (mutex + btree lock + retry loop),
  - `sqlite3Reprepare` (schema-change recompile),
  - `sqlite3_prepare/_v2/_v3` and UTF-16 variants.
- Schema init path: `sqlite3InitCallback`, `sqlite3InitOne`, `sqlite3Init`, `sqlite3ReadSchema`, `schemaIsValid`.
- SELECT internals: `sqlite3ProcessJoin`, `selectInnerLoop`, `pushOntoSorter`, `codeDistinct`, `generateSortTail`, `multiSelect*`.
- Compile-time feature gates heavily branch behavior:
  - `SQLITE_OMIT_*` families (`PAGER_PRAGMAS`, `AUTOVACUUM`, `FOREIGN_KEY`, `INTEGRITY_CHECK`, `UTF16`, `VIRTUALTABLE`, etc.).
  - Debug/test-only paths: `SQLITE_DEBUG`, `SQLITE_TEST`.
  - Optional features: `SQLITE_ENABLE_SORTER_REFERENCES`, `SQLITE_ENABLE_COLUMN_METADATA`, `SQLITE_OMIT_CTE`.

### Dependencies and cross-module coupling
- Strong coupling to **VDBE opcodes** (`OP_ResultRow`, `OP_IntegrityCk`, `OP_SorterInsert`, `OP_SqlExec`, etc.).
- Uses pager/btree/schema/file-control layers (`sqlite3Btree*`, `sqlite3Pager*`, `sqlite3_file_control`).
- Depends on parse/AST structures (`Parse`, `Select`, `Expr`, `SrcList`, `Table`, `Index`) and planner metadata.
- PRAGMA path bridges SQL layer to VFS through `SQLITE_FCNTL_PRAGMA` and to modules via pragma virtual-table wrapper.
- Prepare flow coordinates parser, schema cache, shared-cache locking, and statement lifecycle.

### Integration role
- This is core “control plane” logic:
  - PRAGMA handling configures runtime/database behavior and emits VM programs.
  - Prepare/init code ensures schema correctness, locks, and deterministic statement compilation/recompilation.
  - SELECT codegen transforms AST into executable VM loops for ordering, distinctness, joins, recursion, and compound queries.
- It connects user SQL text to low-level execution semantics and safety checks.

### Risks and edge cases visible in this chunk
- PRAGMA side-effects are broad (global flags, per-db pager settings, schema cookies, temp/data dirs); misuse can affect all attached DBs.
- Defensive-mode checks prevent dangerous changes (e.g., disallowing `journal_mode=OFF`, blocking schema cookie writes).
- `integrity_check` code is complex and register-heavy; high risk for subtle regression in error accounting, index/table cross-checking, STRICT typing checks.
- Schema init tolerates partially corrupt schema under `SQLITE_NoSchemaError`; useful but can mask deeper corruption states.
- Prepare retry and schema-reset loops (`SQLITE_ERROR_RETRY`, `SQLITE_SCHEMA`) are correctness-critical for concurrency.
- SELECT sorter/distinct/compound logic has many destination modes (`SRT_*`); small opcode/label mistakes can break result correctness.

### Study notes
- Follow execution paths in this order:
  1. `sqlite3Pragma` switch cases for behavior toggles.
  2. `sqlite3Prepare` + `sqlite3LockAndPrepare` for compile/retry/lock semantics.
  3. `sqlite3InitOne` + `sqlite3InitCallback` for schema bootstrap.
  4. `selectInnerLoop` + `pushOntoSorter` + `generateSortTail` for row production/sorting.
  5. `multiSelect` / recursive CTE handling for compound query control flow.
- When reading, track register ownership (`pParse->nMem`) and cursor ids (`pParse->nTab`)—they are central to correctness in this code.

### Chunk 22: `chunk-0705c8edb70c-00022-of-00037`

### Chunk `chunk-0705c8edb70c-00022-of-00037` (`sqlite3.c`, partial)

This chunk spans the end of `select.c`, all of `table.c`, and the beginning of `trigger.c` inside the amalgamation.

### 1) `select.c` region: SELECT rewrite + codegen core

- **Purpose**
  - Implements major SELECT planning/codegen paths: compound SELECT merge (`multiSelectOrderBy`), subquery flattening (`flattenSubquery`), predicate push-down (`pushDownWhereTerms`), constant propagation (`propagateConstants`), wildcard expansion (`selectExpander`), aggregate codegen, and main `sqlite3Select()` orchestration.
  - Converts SQL tree forms into VDBE opcodes (`OP_InitCoroutine`, `OP_Yield`, `OP_Compare`, `OP_AggStep`, `OP_AggFinal`, etc.).

- **Important symbols**
  - Rewrite/substitution: `SubstContext`, `substExpr`, `substExprList`, `substSelect`.
  - Cursor/table rewrites: `renumberCursors`, `srclistRenumberCursors`, `recomputeColumnsUsed`.
  - Flatten/pushdown: `flattenSubquery`, `pushDownWhereTerms`, `pushDownWindowCheck`.
  - Constant propagation: `WhereConst`, `findConstInWhere`, `propagateConstantExprRewrite`.
  - Compound/order handling: `multiSelectOrderBy`, `convertCompoundSelectToSubquery`.
  - Main flow: `sqlite3SelectExpand`, `sqlite3SelectPrep`, `sqlite3Select`.
  - Aggregate helpers: `minMaxQuery`, `isSimpleCount`, `updateAccumulator`, `finalizeAggFunctions`.

- **Compile-time / optimizer controls visible**
  - Feature guards: `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_OMIT_COMPOUND_SELECT`, `SQLITE_OMIT_CTE`.
  - Optimizer switches checked in code: `SQLITE_QueryFlattener`, `SQLITE_PushDown`, `SQLITE_PropagateConst`, `SQLITE_OmitOrderBy`, `SQLITE_Coroutines`, `SQLITE_CountOfView`, `SQLITE_GroupByOrder`, `SQLITE_MinMaxOpt`, `SQLITE_BalancedMerge`.

- **Dependencies / integration role**
  - Heavy coupling to parser AST types (`Select`, `Expr`, `SrcList`, `ExprList`), walkers, collation/key metadata (`KeyInfo`, `CollSeq`), and WHERE planner (`sqlite3WhereBegin/End`, distinct/order feedback).
  - This is a central bridge from resolved AST to executable VM program and cost-sensitive plan shape.

- **Risks / fragile areas**
  - Semantic correctness around JOIN-side rules (LEFT/RIGHT/FULL), ON-clause movement, and flattening restrictions.
  - Affinity/collation-sensitive rewrites (constant propagation and compound comparisons).
  - Many memory-lifecycle edges (`sqlite3ExprDup/Delete`, cleanup hooks) with OOM branching.
  - Coroutine/materialization path selection can affect both correctness and performance.

- **Study notes**
  - Follow `sqlite3Select()` tagged milestones (`tag-select-0100` ... `1000`) as the backbone.
  - Track a single query shape through: expand → resolve → rewrite (flatten/pushdown/const-prop) → FROM subquery strategy (coroutine/materialize/reuse) → WHERE loop(s) → output path.
  - Pay close attention to comments listing explicit restrictions; they explain why transformations are gated.

---

### 2) `table.c` region: legacy `sqlite3_get_table()` wrapper API

- **Purpose**
  - Implements convenience API that buffers full query results in memory (`sqlite3_get_table`) and corresponding free routine (`sqlite3_free_table`).

- **Important symbols**
  - `TabResult` accumulator.
  - `sqlite3_get_table_cb` callback used by `sqlite3_exec`.
  - `sqlite3_get_table`, `sqlite3_free_table`.

- **Dependencies / integration role**
  - Built entirely on top of `sqlite3_exec` callback flow.
  - Stores column names as first row, then row data; uses an internal size sentinel at `azResult[0]`.

- **Risks**
  - Potentially large memory usage for large result sets.
  - Strict column-count consistency across callback invocations; mismatch is treated as error.

- **Study notes**
  - The allocation growth and sentinel layout explain why caller must use `sqlite3_free_table()` instead of generic `free()`.

---

### 3) `trigger.c` region (partial): trigger creation, storage, execution plumbing

- **Purpose**
  - Handles trigger object lifecycle and SQL-to-trigger-step construction: create (`sqlite3BeginTrigger`/`sqlite3FinishTrigger`), list, drop, and compile body steps into VDBE.

- **Important symbols**
  - Lifecycle: `sqlite3DeleteTriggerStep`, `sqlite3DeleteTrigger`, `sqlite3TriggerList`, `sqlite3DropTrigger`, `sqlite3DropTriggerPtr`.
  - Build steps: `sqlite3TriggerSelectStep`, `sqlite3TriggerInsertStep`, `sqlite3TriggerUpdateStep`, `sqlite3TriggerDeleteStep`, `triggerStepAllocate`.
  - Execution: `codeTriggerProgram`.
  - RETURNING-specific helpers in this chunk: `sqlite3ExpandReturning`, `sqlite3ProcessReturningSubqueries`, `codeReturningTrigger`.
  - Trigger applicability checks: `sqlite3TriggersExist`, `triggersReallyExist`, `checkColumnOverlap`.

- **Dependencies / integration role**
  - Integrates with schema hash tables, authorization checks, parser cleanup hooks, and DML codegen paths (`sqlite3Insert/Update/DeleteFrom/Select`).

- **Risks**
  - Cross-schema/TEMP trigger edge cases (including orphan trigger handling).
  - RETURNING correlation detection and expression rewrite correctness.
  - Trigger body duplication/copy semantics under rename/reparse/OOM paths.

- **Study notes**
  - Focus on separation of parse-time object build vs runtime VDBE emission.
  - The TEMP trigger prepend behavior in `sqlite3TriggerList` is key for visibility/precedence behavior.

### Chunk 23: `chunk-0705c8edb70c-00023-of-00037`

## Chunk `chunk-0705c8edb70c-00023-of-00037` research notes (`sqlite3.c`, partial)

This chunk spans the end of trigger codegen plus major portions of `update.c`, `upsert.c`, `vacuum.c`, `vtab.c`, and the start of `wherecode.c`/embedded `whereInt.h`.

### 1) Trigger subprogram generation (`trigger.c` tail)
- **Purpose**: Build/caches per-trigger VDBE subprograms (`TriggerPrg`) and emit `OP_Program` calls for row triggers.
- **Important symbols/config**:
  - `codeRowTrigger()`, `getRowTrigger()`, `sqlite3CodeRowTriggerDirect()`, `sqlite3CodeRowTrigger()`, `sqlite3TriggerColmask()`
  - `transferParseError()` propagates sub-parse failures.
  - Gated by `!SQLITE_OMIT_TRIGGER`.
- **Dependencies**: `Parse`, `Vdbe`, `SubProgram`, name resolution (`sqlite3ResolveExprNames`), trigger step codegen, column-mask tracking (`oldmask/newmask`).
- **Integration role**: Core bridge from parsed trigger metadata to executable VM subprograms, reused across DML and FK-trigger-like paths.
- **Risks**:
  - Recursive-trigger behavior depends on `SQLITE_RecTriggers` and `P5` of `OP_Program`.
  - Trigger `WHEN`/column-mask correctness directly affects both semantics and UPDATE/DELETE load optimization.
- **Study notes**: Track `pTop->pTriggerPrg` cache lifecycle and how `aColmask` feeds later column-loading decisions.

### 2) UPDATE execution (`update.c`)
- **Purpose**: End-to-end UPDATE compilation for rowid/without-rowid tables, views, triggers, FK, generated columns, UPDATE-FROM, UPSERT-path updates, and virtual tables.
- **Important symbols/config**:
  - Main: `sqlite3Update()`
  - Helpers: `sqlite3ColumnDefault()`, `indexColumnIsBeingUpdated()`, `indexWhereClauseMightChange()`, `updateFromSelect()`, `updateVirtualTable()`
  - Macros: `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_ENABLE_PREUPDATE_HOOK`.
- **Dependencies**: WHERE planner (`sqlite3WhereBegin/End`, one-pass modes), trigger engine, FK engine, index/keyinfo APIs, VDBE opcodes (`OpenEphemeral`, `NotFound`, `Delete`, `FinishSeek`, etc.).
- **Integration role**: Central DML orchestrator; coordinates constraints, index maintenance, hook behavior, trigger firing order, FK checks/actions.
- **Risks**:
  - False-negative in “index affected?” logic can corrupt index (explicitly noted in comments).
  - BEFORE-trigger reload semantics are subtle; row may be deleted/changed mid-update.
  - One-pass vs two-pass correctness depends on constraints (subqueries, replace paths, key changes).
- **Study notes**: Follow register layout (`regOldRowid/regNewRowid/regOld/regNew`) and branching on `HasRowid`, `nChangeFrom`, `pUpsert`, `eOnePass`.

### 3) UPSERT handling (`upsert.c`)
- **Purpose**: Own `Upsert` object lifecycle, conflict-target analysis, and DO UPDATE lowering to `sqlite3Update()`.
- **Important symbols/config**:
  - `sqlite3UpsertNew/Dup/Delete`, `sqlite3UpsertAnalyzeTarget()`, `sqlite3UpsertOfIndex()`, `sqlite3UpsertDoUpdate()`, `sqlite3UpsertNextIsIPK()`
  - Gated by `!SQLITE_OMIT_UPSERT`.
- **Dependencies**: Index metadata (unique/partial/expression indexes), expression compare/resolution, INSERT runtime cursor state (`iDataCur/iIdxCur`), VDBE seek ops.
- **Integration role**: Resolves ON CONFLICT target -> specific unique/IPK constraint and dispatches the matching DO UPDATE plan.
- **Risks**:
  - Duplicate ON CONFLICT clauses are silently marked `isDup` (back-compat behavior), potentially surprising.
  - Correctness hinges on conflict-target/index-expression equivalence and collation matching.
- **Study notes**: Inspect how IPK conflict path differs from secondary-index conflict and how `excluded.*` real-affinity is normalized before UPDATE.

### 4) VACUUM implementation (`vacuum.c`)
- **Purpose**: Implements parser opcode emission (`sqlite3Vacuum`) and runtime `OP_Vacuum` (`sqlite3RunVacuum`) including `VACUUM INTO`.
- **Important symbols/config**:
  - `execSql()/execSqlF()` recursive SQL executor with CREATE/INSERT guard.
  - `sqlite3RunVacuum()` does attach-copy-schema-copy-data-copy-meta-commit-detach flow.
  - Gated by `!SQLITE_OMIT_VACUUM && !SQLITE_OMIT_ATTACH`.
- **Dependencies**: Btree/pager APIs, schema SQL replay, transaction state, flags/modes (`WAL`, safety/journal/pager flags), attached DB management.
- **Integration role**: Database compaction/rewrite pathway with strict state transitions and metadata preservation.
- **Risks**:
  - Heavy disk/temp usage and multi-phase writes.
  - Security-sensitive schema SQL replay; guarded by CREATE/INSERT prefix checks.
  - State restoration is delicate (`db->flags`, `mDbFlags`, `autoCommit`, schema reset).
- **Study notes**: Follow saved/restored DB state fields and `aCopy[]` metadata semantics (schema cookie bump, encoding/version preservation).

### 5) Virtual table core support (`vtab.c`)
- **Purpose**: Module registration, vtab constructor/destructor wiring, transaction/savepoint hooks, parser support for `CREATE VIRTUAL TABLE`, and runtime helper APIs.
- **Important symbols/config**:
  - Module lifecycle: `sqlite3_create_module[_v2]`, `sqlite3_drop_modules`, `sqlite3VtabCreateModule`, `sqlite3VtabModuleUnref`
  - Object lifecycle: `sqlite3VtabLock/Unlock`, `sqlite3VtabDisconnect/Clear/UnlockList`, `vtabCallConstructor()`
  - Parser APIs: `sqlite3VtabBeginParse/FinishParse`, `sqlite3_declare_vtab`, argument accumulators
  - Txn/savepoint: `sqlite3VtabBegin/Sync/Commit/Rollback/Savepoint`
  - Misc: overload (`sqlite3VtabOverloadFunction`), eponymous init/clear, `sqlite3_vtab_config`, `sqlite3_vtab_on_conflict`
  - Gated by `!SQLITE_OMIT_VIRTUALTABLE`.
- **Dependencies**: Hash table of modules, schema/table objects, parser sub-parse for declare, VDBE ops (`OP_VCreate`, etc.), mutex and shared-cache invariants.
- **Integration role**: Entire extension boundary between SQLite core planner/executor and external vtab module implementations.
- **Risks**:
  - Refcount/disconnect ordering bugs can leak or use-after-free.
  - Constructor recursion/misuse guarded but still high-complexity.
  - Security posture affected by `SQLITE_VTAB_INNOCUOUS`/`DIRECTONLY` risk flags and defensive-mode interactions.
- **Study notes**: Map `VtabCtx` scope rules (`declare_vtab/config` only during xCreate/xConnect) and transaction array `db->aVTrans` behavior.

### 6) WHERE planner internals + codegen entry (`whereInt.h` + `wherecode.c` start)
- **Purpose**: Defines planner/core structs and flags (`WhereInfo`, `WhereLoop`, `WhereTerm`, etc.) and begins loop codegen/explain helpers.
- **Important symbols/config**:
  - Data model: `WhereLevel`, `WhereLoop`, `WherePath`, `WhereClause`, `WhereTerm`, `WhereMaskSet`
  - Operator/plan flags: `WO_*`, `WHERE_*`
  - Explain helpers: `sqlite3WhereExplainOneScan()`, `sqlite3WhereAddExplainText()`, bloom explain
  - Codegen helpers: `disableTerm()`, `codeEqualityTerm()`, `codeAllEqualityTerms()`, `codeDeferredSeek()`, `filterPullDown()`, `sqlite3WhereCodeOneLoopStart()` (partial in chunk).
  - Macros: `SQLITE_OMIT_EXPLAIN`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_LIKE_DOESNT_MATCH_BLOBS`.
- **Dependencies**: VDBE opcode layer, expression walker/normalizer, index metadata, join semantics (LEFT/RIGHT), virtual table planning interfaces.
- **Integration role**: This is the planner-to-bytecode boundary for WHERE loops; determines scan/search strategy realization and many runtime optimizations.
- **Risks**:
  - Term-disabling and outer-join provenance (`EP_OuterON`) are correctness-critical.
  - IN/skip-scan/range-affinity/bloom/filter interactions are dense and easy to regress.
  - Cursor-hint rewriting must not alter semantics (especially LEFT JOIN and non-deterministic/subquery terms).
- **Study notes**: Trace one path through `sqlite3WhereCodeOneLoopStart()` for each major case (virtual table, rowid equality/range, indexed range, multi-OR) and compare generated opcodes.

### Chunk 24: `chunk-0705c8edb70c-00024-of-00037`

## Chunk `chunk-0705c8edb70c-00024-of-00037` — `sources/gaming/wine/libs/sqlite3/sqlite3.c`

### Purpose
This chunk covers core SQLite WHERE-planner internals across amalgamated `wherecode.c`, `whereexpr.c`, and early `where.c`: it transforms WHERE expressions into planner terms, derives virtual constraints, chooses/indexes loop strategies, and emits VDBE bytecode for execution (including OR plans, outer joins, virtual tables, auto-index, and cost estimation).

### Important symbols and configuration
- OR-loop codegen and dedup:
  - `sqlite3WhereBegin()` recursion for `MULTI-INDEX OR`
  - Row dedup via `OP_RowSetTest` / `OP_Found` + temp PK records
  - Covering-index candidate tracking (`pCov`) across OR branches
- Outer/right join handling:
  - `sqlite3WhereRightJoinLoop()`
  - deferred WHERE checks for outer joins (`tag-20220513a`)
  - right-join match tracking using `iMatch` + Bloom-like filter registers
- Term analysis pipeline:
  - `whereClauseInsert()`, `exprAnalyze()`, `exprAnalyzeOrTerm()`
  - `allowedOp()`, `operatorMask()`, `exprCommute()`
  - virtual term generation: BETWEEN expansion, OR→IN rewrite, vector-slice terms, LIKE range terms, vtab AUX terms
- LIKE/GLOB optimization:
  - `isLikeOrGlob()` with wildcard/prefix checks, affinity/collation safety checks
- Virtual table constraint plumbing:
  - `isAuxiliaryVtabOperator()`
  - `allocateIndexInfo()`, `vtabBestIndex()`, `freeIndexInfo()`
- Planner/cost internals:
  - `whereScanInit()/whereScanNext()` term scanning with transitive equivalence
  - `whereLoopInsert()`, subset cost adjustment, skip-scan logic
  - `whereRangeScanEst()`, STAT4 helpers (`whereKeyStats`, `whereEqualScanEst`, `whereInScanEst`)
- Build flags and feature gates heavily shape behavior:
  - `SQLITE_OMIT_OR_OPTIMIZATION`, `SQLITE_OMIT_LIKE_OPTIMIZATION`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_AUTOMATIC_INDEX`
  - `SQLITE_ENABLE_STAT4`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `WHERETRACE_ENABLED`

### Dependencies
- Core structs/modules: `Parse`, `Expr`, `WhereClause`, `WhereTerm`, `WhereLoop`, `WhereInfo`, `SrcList`, `Index`, `Table`, `Vdbe`
- VDBE opcode layer for execution plans (`OP_Gosub`, `OP_Return`, `OP_FilterAdd`, `OP_IdxInsert`, etc.)
- Virtual table API (`sqlite3_index_info`, `xBestIndex`)
- Stats/collation/affinity helpers (`sqlite_stat1/stat4`, collseq resolution, affinity compatibility checks)

### Integration role
This is the planner’s bridge between SQL semantics and executable loops:
- `whereexpr` phase annotates and expands predicates into indexable/searchable terms.
- `where` phase enumerates loop candidates and costs (btree, vtab, auto-index, skip-scan).
- `wherecode` phase emits actual bytecode loops, join-control flow, dedup, and deferred checks.

### Risks and correctness sensitivities
- Outer join predicate placement is fragile; mis-tagging `EP_OuterON/EP_InnerON` can change query semantics.
- OR pushdown has explicit safety exclusions (vector slices, subqueries) to avoid wrong-code paths.
- Vector comparison decomposition (`TERM_SLICE`, `WO_ROWVAL`) requires careful child/parent term bookkeeping.
- Virtual table `xBestIndex` contract validation is strict; malformed `argvIndex/omit` responses trigger planner errors.
- Cost heuristics (auto-index, skip-scan, range selectivity) are approximate; plan quality can vary with stats quality.

### Study notes
- Read flow in this order: `exprAnalyze*` → `whereScan*`/`sqlite3WhereFindTerm` → `whereLoopAddBtree*` → OR/right-join codegen.
- Track term flags closely (`TERM_VIRTUAL`, `TERM_CODED`, `TERM_SLICE`, `TERM_COPIED`, `TERM_VARSELECT`)—many branches depend on them.
- Watch historical bug tags/comments in-place; they explain why certain “obvious” rewrites are intentionally disabled.

### Chunk 25: `chunk-0705c8edb70c-00025-of-00037`

## CHUNK `chunk-0705c8edb70c-00025-of-00037` (`sources/gaming/wine/libs/sqlite3/sqlite3.c`)

### Purpose
This chunk is the core of SQLite’s query planning/execution pipeline (`where.c` tail), then transitions into window-function machinery (`window.c`), and begins generated parser code (`parse.c`).  
It covers:
- Building candidate access loops and join paths.
- Choosing plans with ORDER BY/DISTINCT/RIGHT JOIN constraints.
- Emitting VDBE bytecode for scans, joins, one-pass ops, and loop teardown.
- Rewriting/executing window-function SELECTs.
- Parser infrastructure/constants bootstrap.

### Important symbols and configuration
- Virtual table planning APIs:
  - `sqlite3_vtab_collation`, `sqlite3_vtab_in`, `sqlite3_vtab_rhs_value`, `sqlite3_vtab_distinct`
  - `whereLoopAddVirtual`, `whereLoopAddVirtualOne`
- OR/join loop building:
  - `whereLoopAddOr`, `whereLoopAddAll`
- ORDER BY satisfaction/costing:
  - `wherePathMatchSubqueryOB`, `wherePathSatisfiesOrderBy`, `whereSortingCost`
- Path search and heuristics:
  - `wherePathSolver`, `computeMxChoice` (star-query heuristic), `whereInterstageHeuristic`, `whereLoopIsNoBetter`
- Planning fast path:
  - `whereShortCut` (single-table, unique/rowid equality shortcut)
- Join/runtime optimizations:
  - `whereOmitNoopJoin`, `whereCheckIfBloomFilterIsUseful`, `whereReverseScanOrder`
- Planner entry/exit:
  - `sqlite3WhereBegin`, `sqlite3WhereEnd`
- Window framework:
  - registration: `sqlite3WindowFunctions`
  - rewrite: `sqlite3WindowRewrite`
  - execution: `sqlite3WindowCodeInit`, `sqlite3WindowCodeStep`, helpers (`windowAggStep`, `windowCodeOp`, `windowFullScan`)
- Compile-time flags heavily shape behavior:
  - `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_STAT4`, `SQLITE_BloomFilter`, `SQLITE_StarQuery`, `SQLITE_OmitNoopJoin`, `SQLITE_OrderBySubq`, `SQLITE_WindowFunc`, `WHERETRACE_ENABLED`, `SQLITE_AMALGAMATION`
- Hard limits/bitmask assumptions:
  - ORDER/GROUP optimization capped by `BMS` (notably 63-term handling).

### Dependencies and coupling
- Deep coupling with internal planner/expression/VDBE internals:
  - `WhereInfo`, `WhereLoop`, `WhereTerm`, `Expr`, `ExprList`, `SrcItem`, `Index`, `Table`, `Parse`, `Vdbe`.
- Relies on virtual table contracts (`xBestIndex`) and hidden planner metadata (`HiddenIndexInfo`).
- Window code depends on SELECT rewrite and coroutine/subquery execution model from `select.c`.
- Parser section is Lemon-generated and depends on tokenizer/parser runtime macros.

### Integration role
- This is the central “bridge” from SQL semantics to executable bytecode:
  - planner constructs candidate loops and selects best path;
  - `sqlite3WhereBegin/End` emit and then patch bytecode for chosen access methods;
  - window layer rewrites SELECT shape, then computes frame/function results row-by-row with ephemeral cursors;
  - parser scaffolding at end prepares grammar engine structures.

### Risks and sensitive areas
- Heuristic regressions:
  - star-query cost inflation (`computeMxChoice`) and interstage pruning can improve or hurt atypical workloads.
- High flag-interaction complexity:
  - RIGHT/LEFT/CROSS join ordering constraints, DISTINCT/ORDER BY elimination, one-pass DELETE/UPDATE, OR optimization.
- Correctness sensitivity in ORDER BY matching:
  - collation/null-order/direction checks are strict and easy to break with subtle changes.
- Memory/error-path fragility:
  - many allocation branches and late cleanup; OOM handling must stay consistent.
- Window execution complexity:
  - frame-type variants (`ROWS/GROUPS/RANGE`, PRECEDING/FOLLOWING, EXCLUDE) have many divergent VM paths.

### Study notes
- Follow this call chain first: `sqlite3WhereBegin` → `whereLoopAddAll` → `wherePathSolver` → `sqlite3WhereCodeOneLoopStart` → `sqlite3WhereEnd`.
- For ORDER BY behavior, focus on:
  - `wherePathSatisfiesOrderBy` and `wherePathMatchSubqueryOB`.
- For window functions, trace:
  - `sqlite3WindowRewrite` (query shape changes) then `sqlite3WindowCodeStep` (runtime frame processing).
- Treat this chunk as performance-critical and invariant-heavy; many “TUNING” comments encode planner intent.

### Chunk 26: `chunk-0705c8edb70c-00026-of-00037`

### `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `0705c8edb70c-00026-of-00037`)

**Purpose**
- Contains the generated SQLite SQL front-end core:
  - Lemon parser tables and parser engine (`yy_action`, `yy_lookahead`, shift/reduce/default tables).
  - Grammar metadata (`yyTokenName`, `yyRuleName`, `yyRuleInfoLhs/NRhs`).
  - Reduce-action code mapping SQL syntax to SQLite AST/codegen calls.
  - Start of tokenizer (`tokenize.c`) and keyword recognizer (`keywordhash.h`).

**Important symbols/config**
- Parser tables: `yy_action`, `yy_lookahead`, `yy_shift_ofst`, `yy_reduce_ofst`, `yy_default`.
- Fallback behavior: `yyFallback[]` under `#ifdef YYFALLBACK` (many keywords can fall back to `ID`).
- Parser runtime structs:
  - `yyStackEntry` (state + major/minor token).
  - `yyParser` (stack pointers, error counter, optional max-depth tracking).
- Core parser funcs:
  - Allocation/lifecycle: `sqlite3ParserInit`, `sqlite3ParserAlloc`, `sqlite3ParserFinalize`, `sqlite3ParserFree`.
  - Engine: `yy_find_shift_action`, `yy_find_reduce_action`, `yy_shift`, `yy_reduce`, `sqlite3Parser`.
  - Error/trace: `yy_syntax_error`, `yy_parse_failed`, `sqlite3ParserTrace`, stack overflow handler.
- Compile-time switches heavily alter behavior:
  - `NDEBUG`, `YYCOVERAGE`, `YYGROWABLESTACK`, `YYNOERRORRECOVERY`, `YYERRORSYMBOL`, `YYTRACKMAXSTACKDEPTH`.
  - Tokenizer/charset: `SQLITE_ASCII` vs `SQLITE_EBCDIC`.
  - Feature flags: `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_OMIT_FLOATING_POINT`, `SQLITE_OMIT_BLOB_LITERAL`.

**Dependencies**
- Calls many SQLite internal builders/destructors from reduce actions:
  - e.g. `sqlite3SelectNew/Delete`, `sqlite3Expr*`, `sqlite3SrcList*`, `sqlite3CreateIndex`, `sqlite3Insert`, `sqlite3Update`, `sqlite3DeleteFrom`, trigger/window/CTE helpers.
- Depends on token constants (`TK_*`) and parser context (`pParse`) from broader SQLite internals.

**Integration role**
- This is the central SQL parse pipeline:
  1. `sqlite3GetToken()` classifies bytes into tokens.
  2. Keyword hash maps identifiers to `TK_*` keyword tokens.
  3. `sqlite3Parser()` shift/reduce loop builds AST / emits semantic actions.
  4. Parser reduce actions call SQLite planner/codegen entry points.

**Risks / edge cases**
- Generated-table integrity is critical; manual edits are brittle.
- Fallback-to-`ID` can change parse outcomes in subtle grammar contexts.
- Window keyword disambiguation (`WINDOW/OVER/FILTER`) is context-sensitive and fragile.
- Stack growth/OOM path (`yyGrowStack`, `yyStackOverflow`) directly affects parser robustness.
- Tokenizer corner cases: quoted identifiers/strings, blob literals, numeric formats (`TK_QNUMBER`), comments, illegal trailing identifier chars.

**Study notes**
- For parser behavior, follow `sqlite3Parser()` loop + `yy_find_shift_action()` + `yy_reduce()`.
- Use `yyRuleName[]` and reduce cases to map SQL grammar to internal actions.
- For lexical behavior, focus on `aiClass[]` and `sqlite3GetToken()` switch.
- `keywordhash.h` is generated (`mkkeywordhash.c`); don’t hand-maintain keyword mappings.

### Chunk 27: `chunk-0705c8edb70c-00027-of-00037`

## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk-0705c8edb70c-00027-of-00037)

### Purpose
This chunk covers a major control-plane slice of SQLite:
- SQL tokenization/parsing execution (`sqlite3RunParser`) and SQL normalization (`sqlite3Normalize`).
- Statement completeness checks (`sqlite3_complete`, `sqlite3_complete16`).
- Core library/runtime lifecycle and connection APIs in `main.c` (`sqlite3_initialize`, `sqlite3_shutdown`, `sqlite3_config`, `openDatabase`, close paths, hooks, error/reporting, URI/filename helpers).
- Unlock-notify coordination (`notify.c`) behind `SQLITE_ENABLE_UNLOCK_NOTIFY`.
- Start of FTS3 internals (`fts3.c` + `fts3Int.h` + tokenizer/hash headers): on-disk format docs, core structs, and interfaces.

### Important symbols and configuration
- Parsing/tokenization: `sqlite3RunParser`, `sqlite3GetToken`, Lemon parser engine (`sqlite3Parser*`), window-token reinterpretation (`analyzeWindowKeyword`, `analyzeOverKeyword`, `analyzeFilterKeyword`), `SQLITE_LIMIT_SQL_LENGTH`.
- Normalization: `sqlite3Normalize` under `SQLITE_ENABLE_NORMALIZE`; parameterization of literals to `?`, `IN (...)` collapsing to `?,?,?`, identifier normalization/casing rules.
- Completeness state machine: `sqlite3_complete` transition table; trigger-aware `;END;` handling; `SQLITE_OMIT_TRIGGER` alters machine complexity.
- Init/config: `sqlite3_initialize`, `sqlite3_shutdown`, `sqlite3_config`, `sqlite3_db_config`, global `sqlite3GlobalConfig`, threading modes (`SINGLETHREAD/MULTITHREAD/SERIALIZED`).
- Connection open/close: `openDatabase`, `sqlite3_open[_v2|16]`, `sqlite3Close`, `sqlite3LeaveMutexAndCloseZombie`, `connectionIsBusy`.
- URI handling: `sqlite3ParseUri`, `sqlite3_uri_parameter`, `sqlite3_create_filename` and filename layout helpers.
- Hook/callback APIs: busy/progress/commit/update/rollback/wal/autovacuum/preupdate/trace/profile.
- FTS3 controls and limits: `FTS3_MERGE_COUNT`, `FTS3_MAX_PENDING_DATA`, `SQLITE_FTS3_MAX_EXPR_DEPTH`, `FTS3_VARINT_MAX`, position sentinels `POS_COLUMN`/`POS_END`.

### Dependencies and interactions
- Heavy coupling to core subsystems: mutex layer, allocator, VFS/OS init, pager, btree, schema cache, prepared statement invalidation.
- Parser path depends on generated Lemon parser and tokenizer semantics.
- URI/open path feeds VFS selection and open flags into btree/pager.
- WAL/checkpoint and busy handling bridge connection-level APIs to pager/btree behavior.
- Unlock-notify uses global blocked-connection list under `SQLITE_MUTEX_STATIC_MAIN`.
- FTS3 interfaces tie into virtual table framework, tokenizer modules, and segment storage tables (`%_segments`, `%_segdir`).

### Integration role
- This chunk is where public SQLite C API behavior is concretely enforced for startup, connection management, error propagation, hooks, and file-opening semantics.
- It also introduces FTS3’s storage/query model and core data structures used by later FTS3 implementation files.
- In Wine’s sqlite amalgamation, this is foundational runtime behavior that higher-level SQL execution, extension loading, and full-text search depend on.

### Risks and edge cases
- Parser interruption/length limits: long SQL or interrupt flag can terminate parse mid-stream; callers must handle partial parse state and `zTail`.
- Compile-time feature matrix risk: behavior changes significantly with `SQLITE_OMIT_*` / `SQLITE_ENABLE_*` flags.
- Concurrency sensitivity: initialization, close/zombie cleanup, unlock-notify list, and callbacks rely on strict mutex discipline.
- API misuse hazards: many functions return `SQLITE_MISUSE_BKPT` under armor checks; some no-ops differ by legacy compatibility expectations.
- URI parsing pitfalls: authority validation, `%00` handling behavior differs with `SQLITE_ENABLE_URI_00_ERROR`, mode/cache option permission checks.
- Function/collation replacement is blocked while VDBEs are active (`SQLITE_BUSY`), requiring statement lifecycle awareness.
- FTS3 recursion and memory pressure risks: expression depth, pending-term buffering, and segment merge strategy affect stability/perf.

### Study notes
- Follow call chains in this order for comprehension: `sqlite3_open_v2 -> openDatabase -> sqlite3ParseUri -> sqlite3BtreeOpen`.
- For shutdown correctness, trace: `sqlite3_close[_v2] -> sqlite3Close -> sqlite3LeaveMutexAndCloseZombie`.
- For parser behavior, compare `sqlite3RunParser` token loop with `sqlite3_complete`’s simpler lexical state machine.
- For FTS3, treat this chunk as architecture/spec plus type contracts; implementation mechanics continue in later chunks/files.

### Chunk 28: `chunk-0705c8edb70c-00028-of-00037`

## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `7077888-7340032`) — FTS3/FTS4 core + aux + expr parser slice

### Purpose
This chunk is the operational core of SQLite FTS3/FTS4 in the amalgamation: virtual table lifecycle, query planning/execution, doclist/poslist encoding and merge logic, MATCH expression parsing/evaluation, module registration, and the `fts4aux` analytics vtab.

### Important symbols / configuration
- Core structs: `Fts3Table`, `Fts3Cursor`, `Fts3Expr`, `Fts3Phrase`, `Fts3MultiSegReader`, `TermSelect`.
- Virtual table entry points in `fts3Module`: `xCreate/xConnect/xBestIndex/xFilter/xNext/xColumn/...` plus savepoint/integrity hooks.
- Key init path: `sqlite3Fts3Init()` registers tokenizers (`simple`, `porter`, optional `unicode61`, `icu`), overloads `snippet/offsets/matchinfo/optimize`, registers `fts3` and `fts4`.
- FTS4 options parsed in `fts3InitVtab()`: `matchinfo`, `prefix`, `compress`, `uncompress`, `order`, `content`, `languageid`, `notindexed`.
- Compile/version guards: `SQLITE_ENABLE_FTS3`, `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_ENABLE_ICU`, `SQLITE_ENABLE_FTS3_PARENTHESIS`, `SQLITE_TEST`, plus runtime gates for `estimatedRows`/`idxFlags`.

### Dependencies and integration role
- Deeply tied to SQLite vtab and SQL APIs (`sqlite3_declare_vtab`, `sqlite3_prepare_v3`, `sqlite3_exec`, `sqlite3_overload_function`, etc.).
- Uses tokenizer module API (`sqlite3_tokenizer_module`) and FTS segment readers/writers from other FTS units.
- `fts4aux` module (`fts3aux_*`) exposes term/doc/occurrence stats by scanning segment doclists.
- Expression parser (`fts3_expr`) feeds execution engine (`fts3Eval*`) used by `xFilter/xNext` for MATCH queries.

### Risks / fragile areas
- Heavy manual varint/doclist parsing and reverse-walking; corruption handling is explicit (`FTS_CORRUPT_VTAB`) but easy to regress.
- Complex memory ownership across many temporary/merged doclists; multiple free/reset paths.
- Deferred-token and incremental-doclist optimizations have subtle correctness/perf tradeoffs, especially with NEAR/OR and `content=...`.
- Planner behavior in `xBestIndex` is nuanced (MATCH usability, docid range/langid constraints, sort consumption) and affects correctness and performance.
- Reentrancy/lock-sensitive paths (`p->bLock`, savepoint flushing, pending terms) are delicate.

### Study notes
- Trace query flow in order: `fts3BestIndexMethod()` → `fts3FilterMethod()` → `fts3EvalStart()/fts3EvalNext()` → `fts3ColumnMethod()`.
- For correctness, focus on doclist primitives (`fts3Poslist*`, `fts3Doclist*`, `fts3EvalNearTest`, deferred token checks).
- For schema/DDL behavior, study `fts3InitVtab()`, `fts3CreateTables()`, `fts3DestroyMethod()`, `fts3RenameMethod()`.
- Chunk ends at start of `fts3_hash.c` (generic hash impl used by tokenizer registry).

### Chunk 29: `chunk-0705c8edb70c-00029-of-00037`

## Chunk Notes: `sqlite3.c` (bytes `7340032-7602176`)

This chunk spans the tail of `fts3_hash.c`, full tokenizer-related FTS3 modules, most of `fts3_write.c`, and the start of `fts3_snippet.c` inside the SQLite amalgamation.

### 1) `fts3_hash.c` (tail)
- **Purpose**: Internal hash table for FTS3 structures (tokenizer registry, pending terms, etc.).
- **Key symbols**: `fts3Rehash`, `fts3FindElementByHash`, `fts3RemoveElementByHash`, `sqlite3Fts3HashFind`, `sqlite3Fts3HashInsert`.
- **Behavior notes**:
  - Table size is power-of-two; indexing uses bitmask.
  - `sqlite3Fts3HashInsert(..., data==0)` deletes entries.
  - On allocation failure during insert/rehash, API returns input `data` as failure signal.
- **Risks**:
  - Caller must understand nonstandard OOM signaling via returned pointer.
  - Rehash/insert correctness depends on consistent `keyClass` hash/compare function pair.

### 2) `fts3_porter.c`
- **Purpose**: Porter stemming tokenizer implementation for FTS3.
- **Key symbols**:
  - Tokenizer API: `porterCreate/Open/Next/Close/Destroy`, module getter `sqlite3Fts3PorterTokenizerModule`.
  - Stem pipeline helpers: `isVowel/isConsonant`, `m_gt_0/m_eq_1/m_gt_1`, `stem`, `porter_stemmer`, fallback `copy_stemmer`.
- **Configuration/logic**:
  - Compiled only when `!SQLITE_CORE || SQLITE_ENABLE_FTS3`.
  - ASCII-centric stemming; non `[a-zA-Z]` falls back to copy stemmer.
  - Long token truncation heuristic differs for digit-containing vs non-digit tokens.
- **Dependencies**: `sqlite3_malloc/free/realloc64`, `sqlite3_tokenizer` interface.
- **Risks**:
  - Limited Unicode stemming semantics (ASCII fold/stem only).
  - Token boundary logic treats bytes `>=0x80` as token chars.

### 3) `fts3_tokenizer.c`
- **Purpose**: Generic tokenizer registry/access plumbing and tokenizer argument parsing.
- **Key symbols**:
  - SQL function backend: `fts3TokenizerFunc`.
  - Parser helpers: `sqlite3Fts3IsIdChar`, `sqlite3Fts3NextToken`, `sqlite3Fts3InitTokenizer`.
  - Registration: `sqlite3Fts3InitHashTable`.
  - Test-only utilities under `SQLITE_TEST`.
- **Security/enablement**:
  - Pointer-setting form of `fts3_tokenizer(name, ptr)` gated by `SQLITE_DBCONFIG_ENABLE_FTS3_TOKENIZER` or bound parameter checks.
- **Integration role**:
  - Central bridge from SQL-level tokenizer names/args to tokenizer module instances.

### 4) `fts3_tokenizer1.c` (simple tokenizer)
- **Purpose**: Basic tokenizer with configurable ASCII delimiters and lowercase folding.
- **Key symbols**: `simpleCreate/Open/Next/Close/Destroy`, `sqlite3Fts3SimpleTokenizerModule`.
- **Behavior**:
  - Default delimiters are non-ASCII-alnum bytes in `[1,0x7f)`.
  - Optional delimiter string (`argv[1]`) must be ASCII only.
- **Risks**:
  - Explicit TODO: limited UTF-8 case-insensitive handling.
  - Reindex stability concern if delimiter config changes.

### 5) `fts3_tokenize_vtab.c`
- **Purpose**: `fts3tokenize` virtual table exposing tokenizer output as rows.
- **Schema**: `CREATE TABLE x(input, token, start, end, position)`.
- **Key symbols**:
  - Vtab lifecycle: `fts3tokConnectMethod`, `fts3tokDisconnectMethod`, `fts3tokOpen/Close`.
  - Planning/filtering: `fts3tokBestIndexMethod`, `fts3tokFilterMethod`.
  - Row production: `fts3tokNextMethod`, `fts3tokColumnMethod`, `fts3tokRowidMethod`.
- **Integration**:
  - Pulls tokenizer module from shared FTS hash (`fts3tokQueryTokenizer`).
  - Requires `input = ?` constraint for cheap execution path (`idxNum=1`).
- **Risks**:
  - Query without usable `input` equality constraint degrades to high-cost path.

### 6) `fts3_write.c` (major chunk)
- **Purpose**: Core FTS3/FTS4 mutation and segment maintenance engine (insert/update/delete, merge, optimize, rebuild, integrity-check).
- **Important configuration/macros**:
  - `FTS_MAX_APPENDABLE_HEIGHT`, `FTS3_NODE_PADDING`.
  - Incremental read tuning: `FTS3_NODE_CHUNKSIZE`, `FTS3_NODE_CHUNK_THRESHOLD` (runtime-overridable in `SQLITE_TEST`).
  - `FTS_STAT_*` ids, many `SQL_*` statement IDs for shadow tables.
- **Major subsystems/symbols**:
  - Pending term/doclist assembly: `PendingList`, `fts3PendingListAppend*`, `fts3PendingTermsAdd`, `sqlite3Fts3PendingTermsFlush`.
  - Segment readers/writers:
    - Read path: `Fts3SegReader`, `fts3SegReaderNext/FirstDocid/NextDocid`, `sqlite3Fts3ReadBlock`.
    - Write path: `SegmentWriter`, `SegmentNode`, `fts3SegWriterAdd/Flush`, `fts3NodeAddTerm/Write`.
  - Merge operations:
    - Full/level merges: `fts3SegmentMerge`, `fts3PromoteSegments`.
    - Incremental merge: `sqlite3Fts3Incrmerge`, hint persistence (`fts3IncrmergeHintLoad/Store/Push/Pop`), appendable segments.
  - DML path:
    - `sqlite3Fts3UpdateMethod`, `fts3InsertData`, `fts3DeleteByRowid`, `fts3Writelock`.
  - Maintenance commands:
    - `optimize`, `rebuild`, `integrity-check`, `merge=`, `automerge=`, `flush` via `fts3SpecialInsert`.
- **Dependencies**:
  - SQLite VDBE APIs (`sqlite3_prepare_v3`, binds, blob I/O), tokenizer module callbacks, FTS expression/query helpers from other FTS3 files.
- **Key risks/complexities**:
  - Heavy corruption-defense logic (`FTS_CORRUPT_VTAB`) around varints, prefix/suffix lengths, doclist boundaries.
  - Appendable segment bookkeeping is intricate; wrong `start/end/idx` updates can orphan or corrupt segment data.
  - Deferred token/doclist path (`SQLITE_DISABLE_FTS4_DEFERRED` guard) adds memory lifecycle complexity.
  - Many statement-cache paths; reset/bind discipline is critical to avoid stale bindings or lock issues.

### 7) `fts3_snippet.c` (start only)
- **Observed in chunk**: constants for `matchinfo()` format chars and snippet iterator struct declarations begin.
- **Role**: snippet/matchinfo support layer for FTS3 result formatting/scoring metadata.
- **Study note**: full snippet ranking/fragment selection logic is outside this chunk; continue in next chunk for complete behavior.

### Chunk 30: `chunk-0705c8edb70c-00030-of-00037`

## Chunk `chunk-0705c8edb70c-00030-of-00037` (`sqlite3.c`, partial)

### Purpose
This chunk implements three major SQLite subsystems embedded in the amalgamation:

- FTS3 result helpers: `snippet()`, `offsets()`, `matchinfo()`
- FTS3 Unicode tokenizer (`unicode`) and generated Unicode tables/folding logic
- Core JSON/JSONB engine (parse, validate, edit, extract, pretty-print, aggregate, and `json_each/json_tree` virtual table plumbing)

### Important symbols and configuration

- FTS3 snippet/matchinfo:
  - Core structs: `SnippetPhrase`, `SnippetFragment`, `MatchInfo`, `MatchinfoBuffer`, `StrBuffer`, `TermOffset`, `TermOffsetCtx`
  - Key flows: `fts3BestSnippet()`, `fts3SnippetText()`, `sqlite3Fts3Snippet()`, `sqlite3Fts3Offsets()`, `fts3GetMatchinfo()`, `fts3MatchinfoValues()`
  - Matchinfo directives handled include `NPHRASE`, `NCOL`, `NDOC`, `AVGLENGTH`, `LENGTH`, `LCS`, `HITS`, `LHITS`, `LHITS_BM`

- FTS3 unicode tokenizer:
  - Tokenizer API hooks: `unicodeCreate/Open/Next/Close/Destroy`, exported by `sqlite3Fts3UnicodeTokenizer()`
  - Behavior controls: `remove_diacritics=0|1|2`, `tokenchars=...`, `separators=...`
  - Unicode helpers: `sqlite3FtsUnicodeIsalnum()`, `sqlite3FtsUnicodeIsdiacritic()`, `sqlite3FtsUnicodeFold()`
  - Compile gates: `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_ENABLE_FTS3`, `SQLITE_ENABLE_FTS4`

- JSON/JSONB core:
  - JSONB type tags: `JSONB_NULL..JSONB_OBJECT`
  - Main state objects: `JsonParse`, `JsonString`, `JsonCache`, `JsonEachCursor`
  - Core transforms: text->JSONB (`jsonTranslateTextToBlob()`), JSONB->text (`jsonTranslateBlobToText()`), validation (`jsonbValidityCheck()`), path lookup/edit (`jsonLookupStep()`, `jsonBlobEdit()`)
  - SQL functions in this span: `json_extract`, `json_set/insert/replace/remove`, `json_patch`, `json_type`, `json_valid`, `json_error_position`, `json_pretty`, aggregate builders, plus jsonb variants
  - Compile gates/options: `SQLITE_OMIT_JSON`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_JSON_MAX_DEPTH`, `SQLITE_BUG_COMPATIBLE_20250510`, `SQLITE_LEGACY_JSON_VALID`

### Dependencies and integration role

- Tight coupling to SQLite internals:
  - memory APIs (`sqlite3_malloc64`, `sqlite3DbMalloc*`, RCStr helpers),
  - SQL function APIs (`sqlite3_result_*`, `sqlite3_value_*`, auxdata cache),
  - VTab APIs (for `json_each/json_tree`),
  - FTS3 expression/doclist/tokenizer APIs.
- Integration points:
  - FTS3 helpers are row-level presentation/statistics layers on top of phrase/doclist evaluation.
  - Unicode tokenizer plugs into FTS3 tokenizer module registration.
  - JSON subsystem is a full SQL surface plus JSONB storage/translation engine used by many JSON functions/operators.

### Risks and edge cases observed

- FTS3:
  - Bitmask-heavy snippet logic assumes bounded token windows (notably 64-bit masks); phrase coverage/highlight math is sensitive to offsets.
  - Corrupt doclists/position lists trigger `FTS_CORRUPT_VTAB`; many branches depend on varint correctness.
  - Matchinfo buffer reuse/reference-count logic is subtle and easy to misuse if modified.

- Unicode tokenizer:
  - Exception-list insertion is O(n) per insert (sorted array shifts), potentially expensive for large custom `tokenchars`/`separators`.
  - Behavior depends on generated Unicode tables; correctness is data-driven and hard to reason about manually.

- JSON/JSONB:
  - Parser/editor code is mutation-heavy with many offset/payload-size adjustments; high bug risk around `delta`, in-place edits, and header resizing.
  - JSON path handling has many compatibility branches (`$`, abbreviated paths for `->`/`->>`).
  - Superficial vs strict JSONB validation paths differ; malformed blobs may be accepted longer before erroring.
  - Recursion depth limit (`JSON_MAX_DEPTH`) prevents stack overflow but can reject deep inputs.

### Study notes

- Read order for comprehension:
  1. `JsonParse`/`JsonString`/`JsonCache` lifecycles
  2. `jsonbPayloadSize()` + node encoding rules
  3. `jsonTranslateTextToBlob()` and `jsonTranslateBlobToText()`
  4. `jsonLookupStep()` + edit helpers (`jsonBlobEdit`, `jsonAfterEditSizeAdjust`)
  5. SQL entrypoints (`jsonExtractFunc`, `jsonSetFunc`, `jsonValidFunc`)
- For FTS3, trace `sqlite3Fts3Snippet()` and `sqlite3Fts3Offsets()` end-to-end with a single phrase query to understand poslist iteration and tokenizer interaction.

### Chunk 31: `chunk-0705c8edb70c-00031-of-00037`

## CHUNK Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes `7864320-8126464`)

### Scope in this chunk
This span crosses multiple amalgamated source sections:
- Tail of JSON registration (`json_each/json_tree` vtab registrar)
- Core of `rtree.c` (R-Tree and R*-Tree virtual table implementation)
- Embedded `geopoly.c` (polygon-based virtual table + scalar/aggregate funcs)
- Start of `icu.c` (ICU-backed regexp/case/like/collation)
- Full `fts3_icu.c` tokenizer implementation
- Beginning of `sqlite3rbu.h` + start of `sqlite3rbu.c` commentary/constants

### Purpose
- Provide spatial indexing via SQLite virtual tables (`rtree`, `rtree_i32`) with full read/write, query planning, integrity checking, and MATCH callback support.
- Extend R-Tree with polygon semantics (`geopoly`) and related geometry SQL functions.
- Add ICU-based Unicode features (case mapping, regexp, LIKE folding, collations).
- Add ICU tokenizer for FTS3.
- Introduce RBU (resumable bulk update) public API and state model (implementation starts here).

### Important symbols/configuration
- Compile gates: `SQLITE_ENABLE_RTREE`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_JSON`, `SQLITE_ENABLE_GEOPOLY`, `SQLITE_ENABLE_ICU`, `SQLITE_ENABLE_FTS3`, `SQLITE_ENABLE_RBU`.
- R-Tree core types: `Rtree`, `RtreeNode`, `RtreeCursor`, `RtreeCell`, `RtreeConstraint`, `RtreeSearchPoint`.
- Shadow schema invariants:
  - `%_node(nodeno, data)`, `%_parent(nodeno,parentnode)`, `%_rowid(rowid,nodeno,...)`
  - root node id is always `1`.
- Key R-Tree operations:
  - Node lifecycle: `nodeAcquire/nodeRelease/nodeWrite/nodeHash*`
  - Query: `rtreeFilter`, `rtreeStepToLeaf`, `rtreeBestIndex`, constraints (`RTREE_EQ/LE/LT/GE/GT/MATCH/QUERY`)
  - Mutation: `rtreeUpdate`, `ChooseLeaf`, `SplitNode`, `AdjustTree`, `rtreeDeleteRowid`
  - Validation/debug: `rtreeIntegrity`, `rtreecheck`, `rtreenode`, `rtreedepth`
- Geopoly:
  - Polygon parse/format: `geopoly_blob/json/svg/xform/area/ccw/bbox/regular`
  - Spatial predicates: `geopoly_overlap`, `geopoly_within`, `geopoly_contains_point`
  - VT hooks: `geopolyBestIndex`, `geopolyFilter`, `geopolyUpdate`, `geopolyFindFunction`
- ICU:
  - `icuLikeFunc`, `icuRegexpFunc`, `icuCaseFunc16`, `icuLoadCollation`, `sqlite3IcuInit`
- FTS3 ICU tokenizer:
  - `icuCreate/open/next/close`, `sqlite3Fts3IcuTokenizerModule`
- RBU header highlights:
  - staged state machine constants (`RBU_STAGE_*`, `RBU_STATE_*`)
  - APIs: open/step/close/progress/savepoint-like resumability controls

### Dependencies
- Heavy use of SQLite internals/APIs: virtual table module ABI, prepared statements, blob I/O, function/collation registration, auxdata/pointers.
- ICU C APIs: `uregex_*`, `u_strToUpper/Lower`, `ucol_*`, `ubrk_*`, UTF helpers.
- Platform/compiler intrinsics for endian conversion (`__builtin_bswap*`, `_byteswap_*`).

### Integration role
- `sqlite3RtreeInit()` registers:
  - scalar funcs (`rtreenode`, `rtreedepth`, `rtreecheck`)
  - virtual table modules (`rtree`, `rtree_i32`)
  - geopoly module (if enabled)
- `sqlite3IcuInit()` registers ICU SQL functions/collation loader.
- FTS3 ICU tokenizer is exposed to FTS3 module wiring.
- RBU section defines the resumable-update contract and state persistence schema used by later implementation.

### Risks / hotspots
- Corruption/consistency paths are numerous; failures map to `SQLITE_CORRUPT_VTAB` in many branches.
- Parent/child pointer maintenance and refcounting in node cache is subtle; loop-prevention checks exist but are critical.
- Split/reinsert logic (`SplitNode`, underfull node handling) is algorithmically complex and error-prone.
- Floating-point coordinate rounding (`rtreeValueDown/Up`) may affect boundary behavior.
- Geopoly parser/overlap engine is non-trivial and could be sensitive to malformed input and numerical edge cases.
- ICU LIKE implementation is recursive for `%` backtracking; guarded by pattern length limit.
- RBU comments already flag durability/rename portability caveats (atomicity and directory sync concerns).

### Study notes
- For follow-up, track how `idxStr` encoding from `rtreeBestIndex()` is consumed in `rtreeFilter()`.
- Verify shadow-table invariants against `rtreeIntegrity` checks when debugging data issues.
- If reviewing security posture, focus on function flags (`SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`) and pointer-passing (`RtreeMatchArg`) boundaries.
- Next chunk likely continues concrete RBU engine internals (state transitions, VFS hooks, WAL/OAL handling).

### Chunk 32: `chunk-0705c8edb70c-00032-of-00037`

## Chunk Notes — `sources/gaming/wine/libs/sqlite3/sqlite3.c` (RBU + vtab modules)

### Purpose
This chunk is the core of SQLite’s **RBU (Resumable Bulk Update/Vacuum)** engine plus adjacent virtual-table modules (`dbstat`, `sqlite_dbpage`, `carray`) and the opening of `sqlite3session`.  
It implements resumable bulk apply/checkpoint logic, custom VFS interception, low-level page inspection/editing vtabs, and session/change-tracking serialization foundations.

### Important symbols / configuration
- RBU state and iterators:
  - `struct sqlite3rbu`, `RbuObjIter`, `RbuFrame`, `rbu_vfs`, `rbu_file`
  - Stage/operation enums: `RBU_STAGE_OAL/MOVE/CKPT/DONE`, `RBU_INSERT/DELETE/REPLACE/...`
  - PK type enums: `RBU_PK_NONE/IPK/EXTERNAL/WITHOUT_ROWID/VTAB`
- RBU key paths:
  - `sqlite3rbu_step()`, `rbuObjIterPrepareAll()`, `rbuStep()`, `rbuMoveOalFile()`, `rbuSetupCheckpoint()`
  - state persistence/restart: `rbuSaveState()`, `rbuLoadState()`, `rbuSetupOal()`
  - imposter-table creation: `rbuCreateImposterTable*()`
- RBU VFS shim methods:
  - `rbuVfsOpen/Read/Write/Lock/Shm*` + `sqlite3rbu_create_vfs()` / `sqlite3rbu_destroy_vfs()`
- Fossil delta support in RBU:
  - `rbuDeltaApply()`, `rbuFossilDeltaFunc()` (`rbu_fossil_delta` SQL function)
- Feature flags in this chunk:
  - `SQLITE_ENABLE_RBU`, `RBU_ENABLE_DELTA_CKSUM`
  - `SQLITE_ENABLE_DBSTAT_VTAB`, `SQLITE_ENABLE_DBPAGE_VTAB`, `SQLITE_ENABLE_CARRAY`
  - `SQLITE_ENABLE_SESSION` + `SQLITE_ENABLE_PREUPDATE_HOOK`

### Dependencies
- Heavy dependence on SQLite internals/APIs:
  - SQL prepare/step/reset/finalize and dynamic SQL (`sqlite3_mprintf`, `sqlite3_exec`)
  - VFS/file-control/pager/btree/shm locks (`xRead/xWrite/xShmMap/xShmLock/xSync`)
  - virtual-table module interfaces (`xBestIndex`, `xFilter`, `xColumn`, etc.)
- `dbstat`/`dbpage` use pager/btree internals and page-format parsing.
- `carray` depends on pointer binding (`sqlite3_bind_pointer`, `sqlite3_value_pointer`).

### Integration role
- RBU module provides resumable bulk updates/vacuum with crash-safe phase transitions and checkpoint capture/replay.
- RBU VFS interposes WAL/OAL and SHM behavior so bulk-update semantics work without standard WAL flow.
- `dbstat` and `sqlite_dbpage` expose storage internals for diagnostics and raw page manipulation.
- `carray` exposes C arrays as TVF input to SQL.
- `sqlite3session` section starts change-record format and hashing/serialization logic used by sessions/changesets.

### Risks / sharp edges
- Dynamic SQL construction and schema introspection paths are numerous; quoting/edge-case correctness is critical.
- RBU restart correctness is state-heavy (`rbu_state`, cookies, WAL checksum, stage transitions); mismatch leads to `BUSY/CORRUPT` paths.
- VFS lock/shm interception is concurrency-sensitive; incorrect stage/lock handling can corrupt checkpoint flow.
- Index SQL span parsing (`rbuObjIterGetIndexWhere`) is hand-rolled and potentially fragile with unusual SQL text.
- `dbpage` allows raw page writes/truncation; misuse is dangerous by design.
- `carray` pointer lifetime/type correctness depends on caller discipline.

### Study notes
- Best reading order:
  1. `sqlite3rbu_step()` state machine,
  2. `rbuObjIterPrepareAll()` SQL generation/imposter flow,
  3. VFS shim (`rbuVfs*`) stage-specific behavior,
  4. checkpoint capture/apply (`rbuSetupCheckpoint`, `rbuCapture*`, `rbuCheckpointFrame`).
- Verify invariants while studying:
  - `eStage` transitions, `nPhaseOneStep` adjustments, and `rbu_control` decoding.
  - PK mode branching (`RBU_PK_*`) for WHERE/INSERT/UPDATE statement generation.
- For adjacent modules, focus on:
  - `dbstat`: page decode/payload accounting/corruption handling.
  - `dbpage`: update/truncate semantics and transaction scope.
  - `carray`: `idxNum` planning and pointer-bind modes (single-arg bind vs pointer/count/ctype).

### Chunk 33: `chunk-0705c8edb70c-00033-of-00037`

## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `00033/00037`)

### Purpose (this chunk)
Implements most of SQLite’s **session/changeset subsystem** runtime pipeline, from capturing row changes (`preupdate_hook`) through serialization (`changeset`/`patchset`), parsing, inversion, application with conflict resolution, changegroup merge/concat, and rebasing.  
The chunk then transitions into the start of **FTS5** amalgamated interfaces (`fts5.h` / `fts5Int.h`).

### Important symbols and configuration
- Session schema/introspection:
  - `sessionTableInfo`, `sessionInitTable`, `sessionReinitTable`
  - Uses `PRAGMA table_xinfo`, tracks hidden columns, PK layout, defaults, implicit rowid PK behavior.
- Change capture:
  - `xPreUpdate`, `sessionPreupdateOneChange`, `sessionFindTable`
  - Hook adapters: `sessionPreupdateHooks`, `sessionDiffHooks`
  - `SessionStat1Ctx` + `sessionStat1Old/New` special-cases `sqlite_stat1.idx` NULL.
- Buffer/serialization helpers:
  - `sessionBufferGrow`, `sessionAppend*` family, `sessionAppendUpdate`, `sessionAppendDelete`, `sessionAppendTableHdr`.
- Changeset generation/export:
  - `sessionGenerateChangeset`, `sqlite3session_changeset[_strm]`, `sqlite3session_patchset[_strm]`.
- Changeset parsing/iteration:
  - `sessionChangesetStart`, `sessionChangesetNext`, `sessionReadRecord`, `sessionChangesetReadTblhdr`.
- Apply/conflict engine:
  - `sessionChangesetApply`, `sessionApplyOneOp`, `sessionApplyOneWithRetry`, `sessionConflictHandler`, `sessionRetryConstraints`.
  - Context structs: `SessionApplyCtx`, `SessionUpdate`.
- Diff/invert/rebase/changegroup:
  - `sqlite3session_diff`, `sessionChangesetInvert`, `sqlite3changegroup_*`, `sqlite3rebaser_*`, `sessionChangeMerge`.
- Runtime knobs:
  - `sqlite3session_object_config` (`SIZE`, `ROWID`)
  - `sqlite3session_config(SQLITE_SESSION_CONFIG_STRMSIZE)` via `sessions_strm_chunk_size`.
- FTS5 interface start:
  - `Fts5ExtensionApi` (versioned extension API), tokenizer APIs (`fts5_tokenizer_v2`, `fts5_api`), token flags/constants, and large internal declarations in `fts5Int.h`.

### Dependencies and integration role
- Tight integration with core SQLite internals/APIs:
  - `sqlite3_preupdate_hook`, `sqlite3_preupdate_old/new/count/depth`
  - statement lifecycle (`prepare/step/reset/finalize`), `sqlite3_value` ops, varint/value encoders.
  - database mutex discipline (`sqlite3_mutex_enter/leave`).
  - transaction boundaries via savepoints (`changeset`, `changeset_apply`, `replace_op`).
  - deferred FK behavior via `PRAGMA defer_foreign_keys`.
- Acts as the bridge between:
  - live DB mutations and on-disk/streamed change blobs,
  - change blobs and deterministic replay/conflict handling,
  - multiple change feeds merged/rebased over shared PK semantics.

### Risks and tricky areas
- High complexity state machine around apply/conflict retry paths (`DATA` vs `CONFLICT`, `REPLACE`, deferred constraints); easy place for behavioral regressions.
- Schema drift handling is nuanced (`sessionReinitTable` + default-value backfill): column adds/PK shape changes can force `SQLITE_SCHEMA`.
- `sqlite_stat1` compatibility path is special and non-obvious (zero-length blob sentinel for NULL `idx`).
- Streaming parser/buffer code is corruption-sensitive; many bounds/varint checks exist, but this is a high-risk area for malformed input handling.
- Patchset vs changeset format differences are pervasive (especially UPDATE/DELETE encoding and PK-only records).

### Study notes
- Recommended reading order:
  1. `sessionTableInfo` / `sessionInitTable`
  2. `xPreUpdate` + `sessionPreupdateOneChange`
  3. `sessionGenerateChangeset` + `sessionAppend*`
  4. `sessionChangesetNext*` / `sessionReadRecord`
  5. `sessionChangesetApply*` conflict paths
  6. `changegroup` and `rebaser` layers
- Keep a quick map of format variants: `changeset` vs `patchset`, and UPDATE old/new record semantics.
- The FTS5 section here is mostly API/type surface setup; implementation logic appears in later chunks/files.

### Chunk 34: `chunk-0705c8edb70c-00034-of-00037`

## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `0705c8edb70c-00034-of-00037`)

### Purpose
This chunk spans core FTS5 internals:  
- Lemon-generated query parser tables/driver for FTS5 `MATCH` syntax.  
- Built-in FTS5 auxiliary SQL functions (`highlight`, `snippet`, `bm25`, `fts5_get_locale`).  
- Generic FTS5 buffer/poslist/string utilities.  
- FTS5 table/config parser (`CREATE VIRTUAL TABLE ... USING fts5(...)` options and runtime config loading).  
- Expression compile + execution engine (token/phrase/NEAR/AND/OR/NOT trees, iterator logic).  
- In-memory term→doclist hash accumulator used before flushing to `%_data`.  
- Start of low-level `%_data` index storage/read-write layer (segment/page/structure format).

### Important symbols and configuration
- Parser core: `fts5yy_*` tables and engine (`fts5yy_find_shift_action`, `fts5yy_reduce`, `sqlite3Fts5Parser`), grammar rules for `expr`, `nearset`, `phrase`, `colset`, `star_opt`.
- Parse actions call semantic builders:  
  `sqlite3Fts5ParseNode`, `sqlite3Fts5ParseTerm`, `sqlite3Fts5ParseNearset`, `sqlite3Fts5ParseSetColset`, `sqlite3Fts5ParseSetDistance`, `sqlite3Fts5ParseSetCaret`.
- Aux UDFs:
  - `fts5HighlightFunction` + tokenizer callback `fts5HighlightCb`.
  - `fts5SnippetFunction` + sentence detection/scoring (`fts5SentenceFinderCb`, `fts5SnippetScore`).
  - `fts5Bm25Function` + cached query stats (`fts5Bm25GetData` / `xGetAuxdata`).
  - `fts5GetLocaleFunction`.
- Config and options:
  - Defaults: `FTS5_DEFAULT_PAGE_SIZE`, `FTS5_DEFAULT_AUTOMERGE`, `FTS5_DEFAULT_USERMERGE`, `FTS5_DEFAULT_CRISISMERGE`, `FTS5_DEFAULT_HASHSIZE`, `FTS5_DEFAULT_DELETE_AUTOMERGE`.
  - Special directives parsed: `prefix`, `tokenize`, `content`, `contentless_delete`, `contentless_unindexed`, `content_rowid`, `columnsize`, `locale`, `detail`, `tokendata`.
  - Runtime `%_config` keys: `pgsz`, `hashsize`, `automerge`, `usermerge`, `crisismerge`, `deletemerge`, `rank`, `secure-delete`, `insttoken`.
- Expression engine types:
  - `Fts5Expr`, `Fts5ExprNode`, `Fts5ExprPhrase`, `Fts5ExprTerm`, `Fts5ExprNearset`.
  - Node execution methods: `fts5ExprNodeNext_TERM/STRING/AND/OR/NOT`.
  - Position-list infrastructure: `Fts5PoslistReader`, `Fts5LookaheadReader`, `Fts5PoslistWriter`.
- Hash/index layer:
  - `Fts5Hash` / `Fts5HashEntry` for pending postings.
  - Index-format constants and rowid encodings: `FTS5_SEGMENT_ROWID`, `FTS5_DLIDX_ROWID`, `FTS5_TOMBSTONE_ROWID`, `FTS5_STRUCTURE_V2`.
  - Core index structs begin here: `Fts5Index`, `Fts5SegIter`, `Fts5Iter`, `Fts5Structure*`.

### Dependencies
- SQLite core APIs: memory (`sqlite3_malloc64`, `sqlite3_realloc64`, `sqlite3_free`), SQL UDF/result APIs, blob I/O, prepared statements.
- FTS5 extension API (`Fts5ExtensionApi`): `xInst*`, `xPhraseCount`, `xQueryPhrase`, `xColumnText/Size/Locale`, `xTokenize_v2`, `xCreateFunction`, `xGetAuxdata/xSetAuxdata`.
- Internal FTS5 index/tokenizer hooks: `sqlite3Fts5IndexQuery`, iterator APIs, tokenizer loader/config.
- `math.h` (`log`) for BM25 IDF.

### Integration role
- This is the glue between SQL-facing FTS5 features and storage internals:
  - Parses user `MATCH` expressions into executable trees.
  - Executes expression iterators against index segments and position lists.
  - Provides end-user ranking/snippet/highlighting/locale functions.
  - Parses table options and runtime config, enforcing feature constraints.
  - Buffers writes in-memory (hash) before segment flush to `%_data`.
  - Defines/starts the on-disk structure and rowid mapping used by merge/read paths.

### Risks and edge cases
- Parser/error paths are macro-heavy and compile-option sensitive (`fts5YYNOERRORRECOVERY`, growable stack, fallback/wildcard symbols).
- Subtle memory ownership across parse reductions/destructors (`ParseNodeFree`, `PhraseFree`, colset transfer/clone).
- Mode-dependent behavior (`detail=full/columns/none`, `tokendata`, `contentless_delete`) can silently change semantics and supported query forms.
- Scoring/snippet heuristics are non-trivial; sentence splitting is simplistic (`.`/`:` + whitespace), locale/tokenizer differences may surprise users.
- Hash/doclist encoding is tightly packed varint logic; corruption detection must remain strict to avoid malformed reads.
- Structure format compatibility (legacy vs `FTS5_STRUCTURE_V2`) is critical for opening existing tables.

### Study notes
- Read in this order for comprehension:
  1. Grammar/rules (`fts5yyRuleName`) and reduce actions.
  2. `sqlite3Fts5ExprNew` → node constructors → `xNext` methods.
  3. Aux functions (`highlight`, `snippet`, `bm25`) and how they consume expression/instance APIs.
  4. Config parse/load (`sqlite3Fts5ConfigParse`, `sqlite3Fts5ConfigLoad`).
  5. `Fts5HashWrite` and doclist encoding comments before low-level index code.
- Keep `detail` mode in mind while reading expression logic; many branches are explicitly optimized/restricted by it.

### Chunk 35: `chunk-0705c8edb70c-00035-of-00037`

### CHUNK: `chunk-0705c8edb70c-00035-of-00037` ([sqlite3.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/sqlite3/sqlite3.c))

**Purpose**
This chunk is the core of FTS5 index maintenance/query execution logic: structure serialization, segment iteration, merge/write pipelines, secure-delete and tombstone handling, tokendata query support, and integrity/debug tooling.

**Important symbols and configuration**
- `fts5Structure*` family (`Decode/Write/Read/MakeWritable/AddLevel/ExtendLevel/Promote`): manages on-disk `%_data` structure record with copy-on-write refcounting (`nRef`) and V2 metadata (`origin`, tombstone stats).
- `fts5SegIter*`, `fts5DlidxIter*`, `fts5MultiIter*`: segment/doclist iterators and a tournament-tree merge iterator (`aFirst[]`) with dedup/same-term rowid ordering.
- Query entry points: `sqlite3Fts5IndexQuery`, `sqlite3Fts5IterNext`, `sqlite3Fts5IterNextFrom`, `sqlite3Fts5IterTerm`, token extraction helpers.
- Write/flush pipeline: `fts5WriteInit`, `fts5WriteAppendTerm/Rowid/PoslistData`, `fts5WriteFlushLeaf/Btree`, `fts5FlushOneHash`, `fts5IndexFlush`.
- Merge pipeline: `fts5IndexMergeLevel`, `fts5IndexMerge`, `fts5IndexAutomerge`, `fts5IndexCrisismerge`, `sqlite3Fts5IndexOptimize`, `sqlite3Fts5IndexMerge`.
- Contentless delete/tombstones: `fts5IndexTombstoneAdd/Rebuild/Rehash`, `sqlite3Fts5IndexContentlessDelete`, and secure-delete path `fts5FlushSecureDelete` / `fts5DoSecureDelete`.
- Config-sensitive branches: `eDetail` (`NONE/COLUMNS/FULL`), `bTokendata`, `bContentlessDelete`, `nAutomerge`, `nCrisisMerge`, `nDeleteMerge`, secure-delete version flags.
- Debug/test-only code under `SQLITE_TEST` / `SQLITE_FTS5_DEBUG` and `SQLITE_DEBUG`: decode helpers, integrity cross-checks, extra vtab/scalar functions.

**Dependencies**
- SQLite VM/SQL APIs: prepared statements, `sqlite3_step/reset/bind`, blob I/O.
- FTS5 internal utilities/macros from elsewhere: varint codecs, leaf/page helpers, rowid encoders (`FTS5_SEGMENT_ROWID`, `FTS5_DLIDX_ROWID`, `FTS5_TOMBSTONE_ROWID`), buffer alloc/append helpers, hash APIs.
- Strong coupling to `%_data`, `%_idx`, and `%_config` tables and FTS5 page format invariants.

**Integration role**
This chunk is the operational heart between high-level FTS5 API calls and low-level persistent index layout. It handles:
- ingesting pending hash entries into segment pages,
- compaction/merge scheduling,
- query-time traversal (forward/reverse, prefix, tokendata),
- deletion semantics (logical deletes, secure physical removal, tombstones),
- self-check/debug decode surfaces.

**Risks**
- High corruption sensitivity: many offset/varint/page-boundary manipulations; subtle bugs can silently corrupt index pages.
- Complex mode matrix (`detail`, secure-delete, tokendata, prefix scan, reverse iterators) increases regression risk.
- Performance hotspots: iterator advance paths and merge/write loops are heavily optimized and fragile.
- Tombstone rehash/rebuild logic has load-factor/key-size transitions that are easy to break in edge cases (large rowids, sparse tables).

**Study notes**
- Read in this order: structure encode/decode → seg/dlidx iterators → multi-iterator merge logic → writer/flush pipeline → merge scheduler → delete/tombstone paths → query entry points → integrity/debug.
- Track invariants explicitly: term ordering, rowid monotonicity per mode, page header/footer consistency, `nMerge/nSeg/nSegment` consistency, and tombstone page distribution.
- For changes, prioritize tests around cross-page poslists, reverse iteration, secure-delete rewrites, and prefix/tokendata query behavior.

### Chunk 36: `chunk-0705c8edb70c-00036-of-00037`

## CHUNK `chunk-0705c8edb70c-00036-of-00037` (from `sources/gaming/wine/libs/sqlite3/sqlite3.c`)

### Purpose
This chunk is the core of SQLite FTS5 runtime plumbing:
- FTS5 virtual table lifecycle and query execution (`xCreate/xConnect/xBestIndex/xFilter/xNext/xColumn/xUpdate/...`).
- Cursor management, rank/special query handling, and extension API wiring.
- FTS5 storage layer internals for content/docsize/config shadow tables and index synchronization.
- Built-in tokenizer stack (`unicode61`, `ascii`, `trigram`, `porter`) plus Unicode folding/category/diacritic helpers.
- Start of `fts5vocab` virtual table module.

### Important symbols and configuration
- Core structs: `Fts5Global`, `Fts5FullTable`, `Fts5Cursor`, `Fts5Storage`, `Fts5TokenizerModule`, `Fts5Auxiliary`.
- Cursor/query plan constants: `FTS5_PLAN_MATCH`, `FTS5_PLAN_SORTED_MATCH`, `FTS5_PLAN_SCAN`, `FTS5_PLAN_ROWID`, `FTS5_PLAN_SPECIAL`.
- Planner flags passed via `idxNum`/`idxStr`: `FTS5_BI_*` plus encoded constraint chars (`M`, `L`, `G`, `=`, `<`, `>`, `r`).
- Cursor state flags: `FTS5CSR_REQUIRE_CONTENT`, `..._DOCSIZE`, `..._INST`, `..._RESEEK`, `..._POSLIST`, `FTS5CSR_EOF`.
- Table modes/behavior gates used throughout:
  - `eContent`: `FTS5_CONTENT_NORMAL`, `NONE`, `UNINDEXED`.
  - `bColumnsize`, `bLocale`, `bContentlessDelete`, `bTokendata`, `bPrefixInsttoken`.
  - detail modes: `FTS5_DETAIL_FULL`, `COLUMNS`, `NONE`.
- SQL helpers/functions registered: `fts5()`, `fts5_source_id()`, `fts5_locale()`, `fts5_insttoken()`.

### Dependencies
- Heavy dependency on internal FTS5 subsystems:
  - Index API (`sqlite3Fts5Index*`)
  - Expression engine (`sqlite3Fts5Expr*`)
  - Storage API (`sqlite3Fts5Storage*`)
  - Config/tokenization helpers (`sqlite3Fts5Config*`, `sqlite3Fts5Tokenize`, Unicode utilities)
- Uses SQLite VTab/SQL APIs (`sqlite3_module`, `sqlite3_index_info`, `sqlite3_prepare_v3`, `sqlite3_vtab_config`, conflict handling, subtype APIs).

### Integration role
- Acts as the bridge between SQLite’s vtable engine and FTS5 internals.
- Converts SQL constraints/order-by into FTS execution plans in `fts5BestIndexMethod` and executes them in `fts5FilterMethod`.
- Keeps consistency between shadow tables (`_content`, `_docsize`, `_config`) and inverted index during insert/update/delete/rebuild/merge/optimize.
- Exposes extension hooks:
  - Auxiliary functions via `xFindFunction`/`fts5ApiCallback`.
  - Tokenizers via `xCreateTokenizer(_v2)` and `xFindTokenizer(_v2)` with v1/v2 wrappers.
- Implements transaction/savepoint behavior expected by SQLite (`xSync` does real flush, `xCommit` mostly bookkeeping, rollback paths discard pending state).

### Risks and edge cases
- Very stateful cursor lifecycle; errors in flag transitions (`REQUIRE_*`, `EOF`, reseek) can cause stale reads or incorrect iteration.
- Contentless/contentless_delete behavior is nuanced; update/delete legality depends on unindexed-column and rowid rules.
- Locale handling uses blob-wrapped values (`fts5_locale()`); incorrect decode/reset sequencing can leak wrong tokenizer locale into subsequent tokenization.
- Integrity/corruption handling is explicit but complex; many paths return `FTS5_CORRUPT` based on cross-checks between index/content/docsize/totals.
- Statement reuse and saved-row behavior (`pSavedRow`) is subtle, especially for `sqlite3_value_nochange()` in UPDATE paths.
- Notable code smell to verify: in `fts5BestIndexMethod` pattern branch, `idxStr += strlen(&idxStr[iIdxStr]);` appears suspicious vs expected index increment logic.

### Study notes
- Read in this order for comprehension:
  1. `fts5BestIndexMethod` + `fts5FilterMethod` + `fts5NextMethod` (query planning/execution).
  2. `fts5UpdateMethod` + `sqlite3Fts5Storage*` insert/delete/rebuild/sync (write path).
  3. `sFts5Api` and `fts5Api*` helpers (extension API contract).
  4. Tokenizer registration and implementations (`unicode61`/`ascii`/`trigram`/`porter`).
- Key conceptual split:
  - `Fts5Cursor` = per-query state.
  - `Fts5Storage` = shadow table I/O and totals.
  - `Fts5Index` = inverted index engine.
- This chunk also includes generated Unicode/Porter tables and varint routines; treat those as data/utility infrastructure supporting tokenizer and index encoding paths.

### Chunk 37: `chunk-0705c8edb70c-00037-of-00037`

## Chunk Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (end segment)

### Purpose in this chunk
- Finalizes two virtual-table features inside the SQLite amalgamation:
  - `fts5vocab` module internals (FTS5 token/term introspection).
  - `sqlite_stmt` eponymous virtual table (`stmt.c`) exposing prepared-statement runtime stats.
- Ends with library identity export: `sqlite3_sourceid()`.

### Important symbols and configuration
- FTS5 vocab init/registration:
  - `fts5VocabInitVtab()`, `fts5VocabConnectMethod()`, `fts5VocabCreateMethod()`
  - `fts5VocabBestIndexMethod()`, `fts5VocabOpenMethod()`, `fts5VocabFilterMethod()`, `fts5VocabNextMethod()`, `fts5VocabColumnMethod()`
  - `sqlite3Fts5VocabInit()` registers module name `"fts5vocab"` via `sqlite3_create_module_v2`.
- FTS5 vocab query behavior:
  - Recognizes `term` constraints: `=`, `<=/<`, `>=/>`.
  - Encodes plan flags in `idxNum` (`FTS5_VOCAB_TERM_EQ/GE/LE`, plus `colUsed` mask).
  - Consumes `ORDER BY term ASC` (`orderByConsumed=1`).
- FTS5 vocab modes:
  - Schema variants selected by table type (`col`, `row`, `instance`) via `fts5VocabTableType()`.
  - Behavior depends on FTS5 detail level: `FTS5_DETAIL_FULL`, `COLUMNS`, `NONE`.
- Statement vtab (`stmt.c`):
  - Core structs: `StmtRow`, `stmt_vtab`, `stmt_cursor`.
  - Column constants `STMT_COLUMN_*` map to SQL + metrics (`nscan`, `nsort`, `naidx`, `nstep`, `reprep`, `run`, `mem`).
  - Module name: `"sqlite_stmt"` via `sqlite3_create_module`.
- Compile-time guards:
  - FTS5 section under `!SQLITE_CORE || SQLITE_ENABLE_FTS5`.
  - stmt section under `!SQLITE_CORE || SQLITE_ENABLE_STMTVTAB` and not `SQLITE_OMIT_VIRTUALTABLE`.

### Dependencies
- Heavy internal FTS5 APIs: index iteration, structure refs, position-list decoding, flush-to-disk, cursor-id lookup (`sqlite3Fts5*` family).
- SQLite virtual table API: `sqlite3_module` callbacks, `sqlite3_declare_vtab`, planner contract (`sqlite3_index_info`).
- Statement stats APIs: `sqlite3_next_stmt`, `sqlite3_sql`, `sqlite3_stmt_status`, `sqlite3_stmt_busy`, `sqlite3_stmt_readonly`.

### Integration role
- `fts5vocab` provides introspection over an existing FTS5 table, not standalone storage.
- `sqlite_stmt` exposes currently prepared statements for diagnostics/profiling (`SELECT * FROM sqlite_stmt` style usage).
- Both are plugged into the extension/module registration path and compiled into amalgamated `sqlite3.c`.

### Risks / edge cases visible here
- FTS5 recursion guard (`pTab->bBusy`) avoids recursive self-definition during `xOpen`.
- FTS5 corruption checks present (`FTS5_CORRUPT`) when decoded column ids are out of range.
- In `fts5VocabColumnMethod()`, integer outputs are emitted only when `iVal>0`; zero counts may be returned as SQL NULL (intentional or subtle semantic choice to verify).
- `stmtFilter()` builds a full linked-list snapshot of statements each scan; potential memory pressure if many active statements.
- `stmt` metrics stored as `int`; large `sqlite3_stmt_status()` values could truncate in extreme long-running workloads.

### Study notes
- For FTS5 vocab understanding, trace control flow: `xFilter` → `sqlite3Fts5IndexQuery` → `xNext` aggregation logic by `eType`.
- Pay attention to detail-mode branches (`FULL/COLUMNS/NONE`) because returned columns/meaning differ significantly.
- For `sqlite_stmt`, key learning is how an eponymous read-only vtab snapshots runtime engine state with minimal planner logic (`estimatedCost/Rows` fixed).
