# Research: sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c`
Chunk count: 36

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00001-of-00036_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00002-of-00036_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00003-of-00036_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00004-of-00036_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00005-of-00036_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00006-of-00036_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00007-of-00036_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00008-of-00036_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00009-of-00036_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00010-of-00036_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00011-of-00036_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00012-of-00036_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00013-of-00036_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00014-of-00036_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00015-of-00036_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00016-of-00036_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00017-of-00036_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00018-of-00036_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00019-of-00036_research.md` |
| 20 | 4980736-5242880 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00020-of-00036_research.md` |
| 21 | 5242880-5505024 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00021-of-00036_research.md` |
| 22 | 5505024-5767168 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00022-of-00036_research.md` |
| 23 | 5767168-6029312 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00023-of-00036_research.md` |
| 24 | 6029312-6291456 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00024-of-00036_research.md` |
| 25 | 6291456-6553600 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00025-of-00036_research.md` |
| 26 | 6553600-6815744 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00026-of-00036_research.md` |
| 27 | 6815744-7077888 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00027-of-00036_research.md` |
| 28 | 7077888-7340032 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00028-of-00036_research.md` |
| 29 | 7340032-7602176 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00029-of-00036_research.md` |
| 30 | 7602176-7864320 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00030-of-00036_research.md` |
| 31 | 7864320-8126464 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00031-of-00036_research.md` |
| 32 | 8126464-8388608 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00032-of-00036_research.md` |
| 33 | 8388608-8650752 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00033-of-00036_research.md` |
| 34 | 8650752-8912896 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00034-of-00036_research.md` |
| 35 | 8912896-9175040 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00035-of-00036_research.md` |
| 36 | 9175040-9390617 | `Docs/researches/chunks/sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fac3f7ceeb0b-00036-of-00036_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fac3f7ceeb0b-00001-of-00036`

## Chunk `chunk-fac3f7ceeb0b-00001-of-00036` — `sqlite3-binding.c` (partial)

### Purpose
This chunk is the beginning of SQLite’s amalgamated source (`3.51.3`) embedded in `mattn/go-sqlite3`, including:
- amalgamation/bootstrap compile guards,
- platform/compiler setup,
- the start of embedded `sqlite3.h` public API and constants.

It is mostly interface surface + configuration contracts, not algorithmic implementation yet.

### Important symbols / configuration
- Build selection:
  - `#ifndef USE_LIBSQLITE3` -> compile bundled SQLite instead of system SQLite.
  - `SQLITE_CORE`, `SQLITE_AMALGAMATION`, `SQLITE_PRIVATE`.
- Version identity:
  - `SQLITE_VERSION "3.51.3"`, `SQLITE_VERSION_NUMBER 3051003`, `SQLITE_SOURCE_ID ...`.
- Platform/compiler knobs:
  - MSVC warning and compatibility handling (`msvc.h`), VxWorks setup (`OS_VXWORKS`, `SQLITE_OS_OTHER`, `SQLITE_OMIT_LOAD_EXTENSION`).
  - LFS macros (`_FILE_OFFSET_BITS 64`, `_LARGEFILE_SOURCE`) unless `SQLITE_DISABLE_LFS`.
  - Intrinsic detection (`GCC_VERSION`, `MSVC_VERSION`, `SQLITE_DISABLE_INTRINSIC`).
- Core API surface introduced here:
  - Connection lifecycle (`sqlite3_open*`, `sqlite3_close*`), exec/prepare APIs.
  - Result/extended error codes (`SQLITE_BUSY`, `SQLITE_IOERR_*`, etc.).
  - VFS and I/O contracts: `sqlite3_file`, `sqlite3_io_methods`, `sqlite3_vfs`.
  - Global/db config constants (`SQLITE_CONFIG_*`, `SQLITE_DBCONFIG_*`).
  - Memory subsystem contracts (`sqlite3_mem_methods`, `sqlite3_malloc/realloc/free`).
  - Authorizer/trace/progress hooks, limits (`SQLITE_LIMIT_*`), prepare flags (`SQLITE_PREPARE_*`).

### Dependencies
- Standard headers/macros (`stdarg.h`, compiler predefined macros).
- Optional platform headers (`vxWorks.h`, `pthread.h`, MinGW headers).
- Build-time preprocessor flags control behavior heavily (threading, URI, mmap, extension loading, etc.).

### Integration role
For this repository path (`vendor/.../go-sqlite3`), this chunk defines the ABI/API contract and compile-time behavior that CGO bindings depend on. Later chunks will provide implementations behind these declarations; this part sets the rules the Go driver must match.

### Risks
- Vendor drift: embedded SQLite version may diverge from upstream/system expectations.
- Compile-flag sensitivity: changing `SQLITE_THREADSAFE`, URI, VFS, mmap, or extension flags can alter runtime semantics.
- Header/library mismatch risk if mixed with external SQLite.
- Security posture depends on config choices (`TRUSTED_SCHEMA`, extension loading, URI params like `immutable`/`nolock`).

### Study notes
- This chunk is mostly declarative/documentation-heavy; implementation behavior should be validated in later chunks.
- For behavior tracing, focus next on:
  - actual `sqlite3_open/prepare/step` implementations,
  - mutex/threading paths,
  - VFS default implementation and file-locking code,
  - config option handling paths (`sqlite3_config`, `sqlite3_db_config`).

### Chunk 2: `chunk-fac3f7ceeb0b-00002-of-00036`

## CHUNK `chunk-fac3f7ceeb0b-00002-of-00036` — `sqlite3-binding.c` (bytes 262144–524288)

### Purpose
This chunk is a large API declaration/documentation block from the SQLite amalgamation vendored by `go-sqlite3`. It defines core public C interfaces and constants for statement execution, value access, UDFs, virtual tables, blob I/O, VFS/mutex integration, status/telemetry, WAL/checkpointing, and backup operations.

### Important symbols and configuration
- Prepared statement/binding/result APIs: `sqlite3_bind_*`, `sqlite3_step`, `sqlite3_column_*`, `sqlite3_reset`, `sqlite3_finalize`.
- Type and encoding constants: `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`, `SQLITE_UTF8/UTF16*`.
- UDF registration and behavior flags:
  - `sqlite3_create_function*`, `sqlite3_create_window_function`
  - flags: `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`.
- Value/context/result APIs for function implementations:
  - `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_aggregate_context`, aux/client data APIs.
- Virtual table framework:
  - structs `sqlite3_module`, `sqlite3_vtab`, `sqlite3_vtab_cursor`, `sqlite3_index_info`
  - APIs `sqlite3_create_module*`, `sqlite3_vtab_config`, `sqlite3_vtab_in*`, `sqlite3_vtab_distinct`.
- Incremental blob I/O: `sqlite3_blob_open/read/write/reopen/close`.
- System integration surfaces:
  - VFS registration (`sqlite3_vfs_*`), mutex interfaces (`sqlite3_mutex_*`, `sqlite3_mutex_methods`), file control/testing (`sqlite3_file_control`, `sqlite3_test_control`).
- Observability/status:
  - `sqlite3_status*`, `sqlite3_db_status*`, `sqlite3_stmt_status` plus many `SQLITE_STATUS_*`, `SQLITE_DBSTATUS_*`, `SQLITE_STMTSTATUS_*` constants.
- Checkpoint/WAL/backup:
  - `sqlite3_wal_hook`, `sqlite3_wal_checkpoint_v2`, `sqlite3_backup_*`.
- Compile-time gates noted in docs:
  - e.g. `SQLITE_ENABLE_COLUMN_METADATA`, `SQLITE_ENABLE_UNLOCK_NOTIFY`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_OMIT_DEPRECATED`, `SQLITE_ENABLE_CEROD`.

### Dependencies
- Relies on core SQLite opaque types and runtime (`sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vfs`, `sqlite3_blob`, etc.).
- Many APIs depend on connection/threading mode semantics and optional compile-time features.
- Wrapper behavior in Go (`mattn/go-sqlite3`) will map to these C APIs via cgo.

### Integration role in repository
- This vendored file is the ABI/API contract surface for SQLite used by the container tooling’s vendored Go SQLite driver.
- Even if not all APIs are called by the project, this block defines symbols and semantics that govern correctness for bindings, UDF extensions, virtual tables, and runtime tuning hooks.

### Risks and sharp edges
- Lifetime/thread-safety hazards are explicit:
  - column/value pointers can be invalidated by conversion/reset/step/finalize;
  - many callbacks are non-reentrant and must not call mutating SQLite APIs.
- Security-sensitive surfaces:
  - extension loading (`sqlite3_load_extension`, `sqlite3_enable_load_extension`);
  - function registration flags (`DIRECTONLY`/`INNOCUOUS`) matter for schema-triggered execution.
- Deprecated/legacy APIs still present; accidental use can lock in fragile behavior.
- Global mutable variables (`sqlite3_temp_directory`, `sqlite3_data_directory`) are thread-risky and platform-specific.
- Virtual table `xBestIndex` contracts are strict; wrong `orderByConsumed`/constraint signaling can return incorrect query results.

### Study notes
- Treat this chunk as normative API semantics documentation rather than algorithmic implementation.
- For debugging driver issues, focus first on:
  - statement lifecycle (`prepare` → `bind` → `step` → `reset/finalize`);
  - conversion/pointer invalidation rules;
  - callback restrictions (commit/update hooks, UDF, virtual table methods).
- For secure embedding, review function flags and extension-loading controls before enabling advanced features.

### Chunk 3: `chunk-fac3f7ceeb0b-00003-of-00036`

## Chunk Notes: `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (524288–786432)

### Purpose in this chunk
This segment is mostly SQLite amalgamation header surface and internal wiring, not algorithmic implementation. It exposes:
- Public C APIs for advanced features (virtual tables, scanstatus, preupdate hooks, snapshots, serialize/deserialize, sessions, FTS5, RTree).
- Internal compile-time/platform configuration from `sqliteInt.h` and `sqliteLimit.h`.
- Core subsystem interfaces (`os.h`, `pager.h`, `btree.h`) that define storage/locking/page-cache contracts.

### Important symbols and configuration
- Virtual table constraint APIs: `sqlite3_vtab_in_first`, `sqlite3_vtab_in_next`, `sqlite3_vtab_rhs_value`.
- Planner/runtime introspection: `SQLITE_SCANSTAT_*`, `sqlite3_stmt_scanstatus[_v2]`, `SQLITE_SCANSTAT_COMPLEX`.
- Change hooks and history APIs: `sqlite3_preupdate_hook`, `sqlite3_preupdate_old/new/count/depth/blobwrite`.
- Snapshot and memory DB transport: `sqlite3_snapshot_*`, `sqlite3_serialize`, `sqlite3_deserialize`, `SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_*`.
- C-array binding: `sqlite3_carray_bind`, `SQLITE_CARRAY_*`.
- Session/changeset framework: `sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`, and apply flags/conflict enums.
- FTS5 extension ABI: `Fts5ExtensionApi`, `fts5_tokenizer_v2`, `fts5_api`, `FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`.
- Compile-time limits/macros: `SQLITE_MAX_LENGTH`, `SQLITE_MAX_COLUMN`, `SQLITE_MAX_PAGE_SIZE`, `SQLITE_THREADSAFE`, `SQLITE_DIRECT_OVERFLOW_READ`, endianness/pointer-size macros.
- Cross-layer invariants: `PAGER_*` constants must match `BTREE_*` values (explicitly documented).

### Dependencies and integration role
- This vendored file is the Go driver’s embedded SQLite C core (`mattn/go-sqlite3`), so these declarations define what the Go binding can expose and how SQLite is built.
- Feature availability is strongly gated by compile-time defines such as `SQLITE_ENABLE_SESSION`, `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_OMIT_DESERIALIZE`, `SQLITE_ENABLE_STMT_SCANSTATUS`.
- Internal modules are tightly coupled through declared interfaces: VFS (`os.h`) ⇄ pager (`pager.h`) ⇄ btree (`btree.h`), with locking and journal mode semantics flowing across all three.

### Risks and sharp edges
- Many APIs have strict call-context requirements; misuse is documented as undefined behavior (notably `xBestIndex`, preupdate callbacks, changeset iterator states).
- Lifetime/ownership is subtle: many returned `sqlite3_value*` are temporary/protected and invalid after callback scope.
- Experimental/session APIs note changeability; version drift between SQLite docs and vendored amalgamation can break assumptions.
- Compile-time option mismatches can silently remove functionality and alter runtime behavior.
- Platform/locking macros are compatibility-critical; altering low-level constants can create file-format or locking incompatibilities.

### Study notes
- Treat this chunk as “API contract + build contract” documentation embedded in code.
- For downstream integration, first map enabled `SQLITE_ENABLE_*` flags in build scripts, then verify which APIs are actually callable from Go.
- Pay attention to constants explicitly required to match across subsystems (`PAGER_*` vs `BTREE_*`) before changing vendored code.

### Chunk 4: `chunk-fac3f7ceeb0b-00004-of-00036`

## CHUNK: `sqlite3-binding.c` (bytes `786432-1048576`)

### Purpose
This chunk is a large **internal interface layer** of SQLite’s amalgamation: it stitches together declarations from `btree.h`, `vdbe.h`, `opcodes.h`, `pcache.h`, `mutex.h`, and major portions of `sqliteInt.h`. It defines core VM instruction formats, parser/planner/execution structs, flags, and internal function prototypes.

### Important symbols / configuration
- **Btree/shared-cache mutex gates**
  - `sqlite3BtreeEnter/Leave*`, `sqlite3BtreeSharable()`, with no-op macros when `SQLITE_OMIT_SHARED_CACHE` or non-threadsafe builds apply.
- **VDBE core**
  - `VdbeOp`, `SubProgram`, `VdbeOpList`, `P4_*` type tags, `OP_*` opcode enum (`OP_Savepoint` ... `OP_Abortable`), opcode property flags (`OPFLG_*`), `SQLITE_MX_JUMP_OPCODE`.
  - VDBE compile helpers/prototypes like `sqlite3VdbeAddOp*`, patching/changing ops, explain/coverage/scanstatus hooks.
- **Page cache API**
  - `PgHdr`, `PCache`, dirty/write/sync flags (`PGHDR_*`), cache lifecycle and fetch/release/memory pressure interfaces.
- **Mutex backend selection**
  - Compile-time switch between `SQLITE_MUTEX_OMIT`, `SQLITE_MUTEX_PTHREADS`, `SQLITE_MUTEX_W32`, `SQLITE_MUTEX_NOOP`.
- **Core engine state structs**
  - `sqlite3`, `Db`, `Schema`, `Lookaside`, `FuncDef`, `Table`, `Column`, `Index`, `Expr`, `ExprList`, `SrcList`, `Select`, `Parse`, `Window`, `Trigger`, `FKey`, `KeyInfo`, `UnpackedRecord`, `Upsert`, `With/Cte`, etc.
- **Large flag surfaces**
  - Connection flags (`SQLITE_*` bitmasks), schema/table/column flags (`DB_*`, `TF_*`, `COLFLAG_*`), expression flags (`EP_*`), planner toggles (`SQLITE_QueryFlattener`, `SQLITE_SeekScan`, etc.), opcode `P5` flags (`OPFLAG_*`).

### Dependencies
- Tight coupling across SQLite subsystems: parser, name resolver, query planner, VDBE codegen, btree/pager/pcache, virtual tables, trigger/FK engine, window functions, memory allocators, mutex backends.
- Heavy compile-time feature gating via macros (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_THREADSAFE`), which changes available fields/APIs and replaces many routines with no-op macros.

### Integration role (in this repo/vendor tree)
- In `buildah/vendor/github.com/mattn/go-sqlite3`, this chunk provides the internal contract that the rest of amalgamated SQLite C code relies on.
- It is not app-level API surface; it governs how SQL text becomes parse trees, plans, VDBE bytecode, and pager/btree operations inside the embedded SQLite engine used by Go bindings.

### Risks
- **Macro-configuration fragility**: behavior and even struct layouts/fields vary by compile flags; wrong flag combinations can silently alter semantics.
- **Bit-flag invariants**: many comments specify required bit equivalences across modules; accidental changes can break planner/VDBE assumptions.
- **Memory-layout optimizations**: reduced `Expr` forms (`EP_Reduced`, `EP_TokenOnly`) and union field gating are performance-critical but error-prone if misused.
- **Threading mode mismatches**: mutex no-op modes can hide race issues if used outside intended single-threaded/shared-cache assumptions.
- **Opcode contract sensitivity**: `OP_*` numbers/properties must match generated/consumed logic; drift causes hard-to-debug VM issues.

### Study notes
- Read this as a **map of internal contracts**, not executable logic.
- Track by subsystem:
  1. VDBE instruction model (`VdbeOp`, `P4_*`, `OP_*`).
  2. Parse/planner IR (`Expr`, `Select`, `SrcList`, `NameContext`, `Parse`).
  3. Storage/runtime layer (`Btree`, `PCache`, pager flags).
- Pay attention to comments labeled “Value constraints (enforced via assert())”; they document cross-file invariants critical to correctness.

### Chunk 5: `chunk-fac3f7ceeb0b-00005-of-00036`

## Chunk Notes — `sqlite3-binding.c` (bytes `1048576–1310720`)

### Purpose (this chunk’s role)
This chunk is a mid-core slice of SQLite’s amalgamation, covering:
- internal config/diagnostics plumbing (`sqliteInt.h` tail, `ctime.c`, `global.c`)
- status/reporting APIs (`status.c`)
- VDBE private runtime structures (`vdbeInt.h`)
- date/time SQL function engine (`date.c`)
- OS/VFS wrapper layer (`os.c`)
- fault-injection hooks and multiple allocator backends (`fault.c`, `mem0/1/2/3/5.c`)
- mutex abstraction and platform implementations (`mutex*.c`)

It defines foundational behavior used by nearly every SQL execution path.

### Important symbols/configuration
- Debug/trace toggles: `SQLITE_ENABLE_IOTRACE`, `SQLITE_MEMDEBUG`, `SQLITE_TEST`, `SQLITE_PERFORMANCE_TRACE`.
- Global config singleton: `sqlite3Config` (defaults for URI handling, lookaside, mmap, page cache, sorter, etc.).
- Compile-option reporting: `sqlite3CompileOptions()` over generated `sqlite3azCompileOpt[]`.
- Character/type tables: `sqlite3UpperToLower`, `sqlite3CtypeMap`, opcode comparison lookup tails (`sqlite3aLTb/EQb/GTb`).
- Status APIs: `sqlite3_status64/sqlite3_status`, `sqlite3_db_status64/sqlite3_db_status`, internal `sqlite3StatusUp/Down/Highwater`.
- VDBE internals: `Vdbe`, `VdbeCursor`, `sqlite3_value (Mem)`, flags like `MEM_*`, cursor/frame/auxdata layouts.
- Date/time engine: `DateTime` struct, parsers (`parseDateOrTime`, `parseModifier`), functions `julianday`, `unixepoch`, `date`, `time`, `datetime`, `strftime`, `timediff`.
- OS wrappers: `sqlite3Os*` shims around `sqlite3_file`/`sqlite3_vfs` methods, with test OOM injection.
- Memory backends:
  - `mem1` system malloc (`SQLITE_SYSTEM_MALLOC`)
  - `mem2` debug allocator with guards/backtraces (`SQLITE_MEMDEBUG`)
  - `mem3` and `mem5` pool allocators (`SQLITE_ENABLE_MEMSYS3/5`)
  - `mem0` zero allocator placeholder (`SQLITE_ZERO_MALLOC`)
- Mutex subsystem: runtime-selected methods (`sqlite3DefaultMutex`, `sqlite3NoopMutex`, pthread/win32 backends), plus optional contention warnings.

### Dependencies
- C runtime: `malloc/free/realloc`, `time/localtime/gmtime/strftime`.
- Platform APIs:
  - POSIX pthread (`mutex_unix.c`)
  - Win32 critical sections (`mutex_w32.c`)
  - VFS contract (`sqlite3_file`, `sqlite3_vfs`) from OS-specific layers.
- Internal SQLite modules: pager, btree, vdbe execution, schema objects, lookaside subsystem, global config/mutex infra.

### Integration role
- Serves as the bridge between high-level SQL behavior and low-level runtime policy:
  - parsing/execution state (`vdbeInt.h`)
  - memory/threading primitives
  - filesystem/time abstractions
  - observability and diagnostics
- Many APIs here are transitively depended on by statement preparation/execution and by public status/introspection interfaces.

### Risks / edge cases
- Behavior is macro-sensitive; build flags radically change runtime semantics.
- `SQLITE_ALLOW_COVERING_INDEX_SCAN=0` now hard-errors in this snapshot (explicit deprecation guard).
- Date/time complexity:
  - mixed input forms and modifiers (`auto`, `unixepoch`, `utc`, `localtime`)
  - range limits and Julian conversions
  - localtime mapping workaround outside typical 1970–2037 range
  - fractional-second truncation/rounding subtleties.
- Status counters rely on correct mutex discipline (`statMutex` routing); misuse can corrupt metrics.
- No-op/debug mutex modes can hide or expose thread bugs depending on build.
- Custom allocators (`mem3/mem5`) have fragmentation/size-class behavior that can diverge from system allocator expectations.

### Study notes
- Read in this order for comprehension:
  1. `global.c` + `sqlite3Config` defaults
  2. `mutex.c` + one backend (`mutex_unix.c` or `mutex_w32.c`)
  3. `os.c` wrappers and VFS call flow
  4. `status.c` API contracts and mutex mapping
  5. `vdbeInt.h` structs/flags (core execution model)
  6. `date.c` parser/modifier state machine
  7. allocator variants (`mem1` then `mem2/3/5`) for debug/perf behavior differences.

### Chunk 6: `chunk-fac3f7ceeb0b-00006-of-00036`

## Chunk Notes: `sqlite3-binding.c` (bytes `1310720-1572864`)

This chunk is a mid-section of the SQLite amalgamation, covering core runtime subsystems (mutexes, memory, formatting, debug tree views, PRNG, thread abstraction, UTF conversion, utilities, hash table, opcode-name table, and an experimental KV VFS).

### 1) `mutex_w32.c` (tail)
- **Purpose:** Windows mutex backend used by SQLite’s `sqlite3_mutex_methods`.
- **Important symbols/config:**
  - `winMutexAlloc/free/enter/try/leave`
  - static vs dynamic mutex IDs (`SQLITE_MUTEX_STATIC_*`, `FAST`, `RECURSIVE`)
  - `SQLITE_ENABLE_API_ARMOR`, `SQLITE_DEBUG`, `SQLITE_OS_WINRT`
- **Dependencies:** Win32 `CRITICAL_SECTION`, thread ID APIs, SQLite mutex interface.
- **Integration role:** Supplies default mutex vtable via `sqlite3DefaultMutex()`.
- **Risks:** Wrong mutex type use triggers misuse paths; static mutexes must not be freed.

### 2) `malloc.c`
- **Purpose:** Central allocator layer with stats, soft/hard heap limits, lookaside handling, OOM propagation.
- **Important symbols/config:**
  - Global state `mem0` (`alarmThreshold`, `hardLimit`, `nearlyFull`, mutex)
  - APIs: `sqlite3_malloc/free/realloc`, `sqlite3_soft_heap_limit64`, `sqlite3_hard_heap_limit64`
  - DB-aware allocation: `sqlite3DbMallocRawNN`, `sqlite3DbFreeNN`, lookaside fast-paths
  - OOM control: `sqlite3OomFault`, `sqlite3OomClear`, `sqlite3ApiExit`
- **Dependencies:** `sqlite3GlobalConfig.m` allocator hooks, status counters, connection mutex, lookaside structures.
- **Integration role:** Memory behavior for almost all SQLite subsystems; enforces connection-level malloc-failure semantics.
- **Risks:** Misusing lookaside/heap ownership can corrupt freelists; OOM sticky behavior is intentional and easy to misunderstand.

### 3) `printf.c`
- **Purpose:** SQLite’s custom formatter (`sqlite3_str_*`, `sqlite3_mprintf`, SQL-safe `%q/%Q/%w`, internal `%T/%S`).
- **Important symbols/config:**
  - Format dispatch table `fmtinfo[]`, conversion classes (`et*`)
  - `sqlite3_str_vappendf`, `sqlite3StrAccumEnlarge`, `sqlite3StrAccumSetError`
  - Precision guard `SQLITE_PRINTF_PRECISION_LIMIT`
- **Dependencies:** `StrAccum`, DB allocator, UTF-8 helpers, parser/error-offset recording.
- **Integration role:** Used by SQL functions, diagnostics, error messages, logging, debug output.
- **Risks:** Large width/precision can stress allocations (mitigated by limits); internal-only formatters guarded by `SQLITE_PRINTF_INTERNAL`.

### 4) `treeview.c` (`SQLITE_DEBUG`)
- **Purpose:** Debug-only AST/tree printers for SELECT/Expr/SrcList/Window/Trigger structures.
- **Important symbols/config:** `sqlite3TreeView*` family and `sqlite3Show*` helpers.
- **Dependencies:** Parser/VDBE structures, `sqlite3_str_*`, stdout.
- **Integration role:** Developer diagnostics and interactive debugging; not production path.
- **Risks:** Debug-only codepaths can lag behavior changes if not exercised.

### 5) `random.c`
- **Purpose:** Global PRNG for SQLite randomness APIs using ChaCha20 block function.
- **Important symbols/config:**
  - `sqlite3PrngType`, `chacha_block`, `sqlite3_randomness`
  - `SQLITE_MUTEX_STATIC_PRNG`, optional save/restore for tests
- **Dependencies:** VFS randomness seed (`sqlite3OsRandomness`), mutex layer, autoinit.
- **Integration role:** Random rowids/temp names/nonces via unified PRNG.
- **Risks:** Global state requires correct locking; reset path (`N<=0 || pBuf==0`) intentionally reinitializes.

### 6) `threads.c`
- **Purpose:** Internal cross-platform worker-thread abstraction.
- **Important symbols/config:**
  - `sqlite3ThreadCreate`, `sqlite3ThreadJoin`
  - Implementations: pthreads, Win32, and single-thread fallback
  - gated by `SQLITE_MAX_WORKER_THREADS`, platform/threadsafe macros
- **Dependencies:** allocator, fault simulation (`sqlite3FaultSim(200)`), OS thread APIs.
- **Integration role:** Enables optional parallel worker operations while preserving deterministic test mode.
- **Risks:** Fallback synchronous execution can change timing assumptions; join semantics must always consume thread object.

### 7) `utf.c`
- **Purpose:** UTF-8/UTF-16 encode/decode/translation utilities and VDBE memory encoding conversion.
- **Important symbols/config:**
  - Macros `READ_UTF8`, `WRITE_UTF8`, `WRITE_UTF16LE/BE`
  - `sqlite3Utf8Read`, `sqlite3Utf8ReadLimited`, `sqlite3VdbeMemTranslate`, BOM handling
  - `SQLITE_REPLACE_INVALID_UTF` changes surrogate handling behavior
- **Dependencies:** `Mem`/VDBE memory model, DB allocator, encoding flags.
- **Integration role:** Core text normalization and encoding conversion across SQL execution.
- **Risks:** Invalid UTF handling differs by compile flag; surrogate and overlong sequences are subtle.

### 8) `util.c` (partial)
- **Purpose:** General utilities: fault simulation, number parsing/formatting, varints, error plumbing, misc helpers.
- **Important symbols/config:**
  - Error flow: `sqlite3Error`, `sqlite3ErrorWithMsg`, `sqlite3ErrorMsg`, `sqlite3SystemError`
  - Numeric parsers: `sqlite3Atoi64`, `sqlite3AtoF`, `sqlite3GetInt32`, `sqlite3DecOrHexToI64`
  - Varints: `sqlite3PutVarint`, `sqlite3GetVarint`, `sqlite3GetVarint32`
  - Overflow-safe math: `sqlite3AddInt64/SubInt64/MulInt64`
- **Dependencies:** global config callbacks, VFS last-error hooks, parser state, platform/compiler builtins.
- **Integration role:** Foundational primitives used broadly in parser, pager, btree, VDBE.
- **Risks:** Numeric edge cases (e.g., `9223372036854775808`, UTF16 numeric scanning) are intentionally nuanced.

### 9) `hash.c`
- **Purpose:** Generic case-insensitive hash table used internally.
- **Important symbols/config:** `sqlite3HashInit/Clear/Find/Insert`, `rehash`, `strHash`.
- **Dependencies:** allocator, `sqlite3StrICmp`.
- **Integration role:** Symbol tables and schema/object lookup infrastructure.
- **Risks:** OOM during rehash is non-fatal (performance degradation); key memory ownership must be respected.

### 10) `opcodes.c` (generated table)
- **Purpose:** Opcode name/help lookup for VDBE explain/debug/profile paths.
- **Important symbols/config:** `sqlite3OpcodeName()`, `OpHelp` macro, compile-time explain/debug guards.
- **Dependencies:** generated from `tool/mkopcodec.tcl`.
- **Integration role:** Human-readable VM diagnostics.
- **Risks:** Table must stay in sync with opcode enum generation.

### 11) `os_kv.c` (experimental KV VFS)
- **Purpose:** VFS mapping SQLite DB/journal pages onto text-only key/value storage (`local`/`session` namespaces).
- **Important symbols/config:**
  - `KVVfsFile`, VFS object `sqlite3OsKvvfsObject`
  - Text encoding/decoding: `kvvfsEncode`, `kvvfsDecode`, journal codec
  - Pluggable backend methods `sqlite3KvvfsMethods` (notably for WASM)
  - compile gates: `SQLITE_OS_KV`, `SQLITE_OS_KV_OPTIONAL`
- **Dependencies:** sqlite3_vfs/sqlite3_io_methods, storage backend I/O, libc file/time APIs in this native implementation.
- **Integration role:** Optional storage backend, mainly aimed at constrained/text-only environments and wasm indirection.
- **Risks:** Experimental status; encoding/decoding or size metadata corruption can break page/journal reconstruction.

### Study Notes
- This chunk is mostly **infrastructure**, not SQL grammar/planner logic.
- High-value reading order for behavior understanding: `malloc.c` → `printf.c` → `utf.c` → `util.c` → `random.c`/`threads.c`.
- For runtime bugs, focus on compile-time switches in this chunk (`SQLITE_DEBUG`, `SQLITE_OMIT_*`, `SQLITE_ENABLE_API_ARMOR`, thread/VFS gates).

### Chunk 7: `chunk-fac3f7ceeb0b-00007-of-00036`

## `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `fac3f7ceeb0b` 00007/00036)

- **Purpose (this chunk):** Implements most of SQLite’s Unix VFS runtime for locking, file I/O, mmap/WAL shared-memory, and open/close lifecycle logic across multiple Unix locking styles (POSIX, dot-file, flock, AFP, VxWorks semaphore), then starts proxy-locking support.
- **Important symbols/configuration:**
  - Core structs: `unixFile`, `unixInodeInfo`, `unixShmNode`, `unixShm`, `UnixUnusedFd`, `unixFileId`, `vxworksFileId`, `proxyLockingContext`.
  - Lock/state flags: `UNIXFILE_*`, `SQLITE_FSFLAGS_IS_MSDOS`, `PENDING_BYTE`/`RESERVED_BYTE`/`SHARED_*` usage, `IS_LOCK_ERROR`.
  - Syscall indirection table: `aSyscall[]` with `unixSetSystemCall()/unixGetSystemCall()/unixNextSystemCall()` for override/fault-injection/sandbox.
  - Compile-time gates heavily shape behavior: `SQLITE_ENABLE_LOCKING_STYLE`, `SQLITE_WASI`, `OS_VXWORKS`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_OMIT_WAL`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`, `SQLITE_THREADSAFE`, `SQLITE_PREFER_PROXY_LOCKING`.
  - I/O method registration macro: `IOMETHODS(...)` wires method tables (`posixIoMethods`, `nolockIoMethods`, `dotlockIoMethods`, `flockIoMethods`, `afpIoMethods`, etc.).
- **Dependencies:**
  - POSIX/Linux APIs: `open/close/fcntl/pread/pwrite/ftruncate/fsync/fdatasync/mmap/munmap/mremap/stat/fstat/lstat/readlink/flock/ioctl`.
  - SQLite internals: mutex APIs, logging, URI parameter parsing, randomness/time APIs, VFS/io-method interfaces, WAL SHM lock constants.
  - Platform-specific APIs: Apple `fsctl/statfs/gethostuuid`, VxWorks semaphores, Linux F2FS ioctls.
- **Integration role in SQLite:**
  - Provides concrete `sqlite3_file` methods (`xRead/xWrite/xSync/xTruncate/xFileSize/xLock/xUnlock/xShm*` etc.) and `sqlite3_vfs` methods (`xOpen/xDelete/xAccess/xFullPathname/xRandomness/xSleep/xCurrentTime*`).
  - Handles tricky process/thread lock semantics via inode-level shared state + mutexes (`inodeList`, `unixBigLock`, per-inode `pLockMutex`).
  - Implements WAL shared-memory mapping/locking and mmap fetch/unfetch path for pager performance.
  - `fillInUnixFile()` selects locking strategy per VFS/app-data finder; `unixOpen()` sets flags/mode/ownership and ties everything together.
- **Risks and sharp edges:**
  - Very high concurrency complexity; correctness depends on strict lock ordering (`unixBigLock` before `pLockMutex`) and in-memory lock accounting matching kernel locks.
  - Behavior diverges by compile flags/platform; wrong build options can silently disable guarantees (`nolock`, WASI stubs, lock-style fallbacks).
  - Network/legacy FS quirks are explicitly worked around (NFS unlock behavior, AFP semantics, moved/unlinked DB detection), but still fragile.
  - Error-path subtlety: deferred fd close (`pUnused`) and mixed `SQLITE_BUSY` vs `SQLITE_IOERR_*` mapping can be regression-prone.
  - Proxy-locking section is incomplete in this chunk (ends mid-`proxyBreakConchLock`), so full conch/proxy protocol is not yet visible here.
- **Study notes:**
  - Follow next chunk first to complete proxy-locking flow (`proxyBreakConchLock` onward).
  - Cross-check with pager/WAL code to see how `xShmLock` modes and `SQLITE_FCNTL_*` ops are consumed.
  - If auditing for bugs, prioritize lock transition paths (`unixLock/posixUnlock/unixShmLock`), fd reuse (`findReusableFd`), and mmap remap/unmap boundaries.

### Chunk 8: `chunk-fac3f7ceeb0b-00008-of-00036`

## Chunk `chunk-fac3f7ceeb0b-00008-of-00036` Notes  
Source: `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (partial view)

### Purpose in this chunk
This segment spans three major subsystems in SQLite’s platform layer:
1. Tail of macOS/AFP proxy-locking (“conch”) logic for Unix VFS.
2. Full Unix/Windows VFS initialization and large parts of Windows VFS implementation (`os_win.c`).
3. Start of in-memory VFS (`memdb.c`) structures and early methods.

It is core portability infrastructure: file I/O, locking, WAL shared memory, mmap, path handling, temp files, dynamic loading, and OS error translation.

### Important symbols and configuration gates
- Proxy locking (Apple/AFP):
  - `proxyConchLock`, `proxyTakeConch`, `proxyReleaseConch`, `proxyTransformUnixFile`, `proxyFileControl`.
  - Conch metadata constants like `PROXY_CONCHVERSION`, `PROXY_HOSTIDLEN`, `PROXY_PATHINDEX`.
  - Compile gates: `SQLITE_ENABLE_LOCKING_STYLE`, `__APPLE__`.
- Unix VFS registration:
  - `sqlite3_os_init` registers variants: `unix`, `unix-none`, `unix-dotfile`, `unix-excl`, optional `unix-posix`, `unix-flock`, `unix-afp`, `unix-nfs`, `unix-proxy`.
- Windows platform layer:
  - Core structs: `winFile`, `winVfsAppData`, `winShmNode`, `winShm`.
  - Syscall indirection table `aSyscall[]` + `winSetSystemCall/winGetSystemCall/winNextSystemCall`.
  - I/O methods: `winRead`, `winWrite`, `winLock`, `winUnlock`, `winFileControl`, `winShmMap/Lock/Unmap`, `winFetch/Unfetch`.
  - Config gates: `SQLITE_OS_WIN`, `SQLITE_OS_WINRT`, `SQLITE_OS_WINCE`, `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_WIN32_MALLOC`, `SQLITE_ENABLE_SETLK_TIMEOUT`.
- MemDB start:
  - `MemStore`, `MemFile`, global `memdb_g`, `memdb_vfs`, `memdb_io_methods`.
  - Shared vs separate memdb lifetime/locking model.

### Dependencies and integration role
- Integrates directly with SQLite VFS contract (`sqlite3_vfs`, `sqlite3_io_methods`), so pager/WAL layers depend on correctness here.
- Uses OS APIs abstracted through replaceable syscall pointers (fault injection/testing/sandboxing support).
- Locking/state transitions mirror SQLite lock protocol (`SHARED`, `RESERVED`, `PENDING`, `EXCLUSIVE`) across Unix proxy locks and Windows byte-range locks.
- WAL shared memory on Windows uses per-process node registry + handle/mmap orchestration.

### Key risks and edge cases
- Proxy lock “break stale lock” logic is aggressive; correctness relies on host-id and conch mtime checks.
- Heavy conditional compilation creates many behavior variants; testing matrix risk is high.
- Windows retry-on-IO-error loops can mask contention/AV interference but add latency variability.
- `win32-none` / nolock mode is explicitly unsafe for concurrent writers.
- mmap/truncate interaction intentionally no-ops when fetch refs exist; can leave file larger than expected.
- Path conversion branches (UTF-8/UTF-16/ANSI/Cygwin/long-path prefixes) are fragile and platform-specific.
- Chunk ends mid-`memdbWrite`, so memdb write/resize flow is incomplete in this excerpt.

### Study notes
- Trace these call chains first:
  - Proxy path: `proxyLock/proxyUnlock` → `proxyTakeConch` → lock proxy file methods.
  - Windows path: `winOpen` → `winIoMethod` ops → `winFileControl`/`winShm*`.
- Build a lock-transition table for Windows (`winLock`/`winUnlock`) and compare against comments.
- Track compile-time gates when reading behavior; many functions only exist in specific builds.
- Use `OSTRACE` and `winLogError` points as runtime observability anchors.

### Chunk 9: `chunk-fac3f7ceeb0b-00009-of-00036`

## Chunk Notes: `sqlite3-binding.c` (bytes 2,097,152–2,359,296)

This chunk is an SQLite amalgamation slice spanning several embedded modules (`memdb.c`, `bitvec.c`, `pcache.c`, `pcache1.c`, `rowset.c`, start of `pager.c` + `wal.h` interface declarations).

### 1) `memdb` VFS + `sqlite3_serialize`/`sqlite3_deserialize`
- **Purpose:** Implements in-memory VFS file behavior (locking, sizing, mmap-like fetch/unfetch, file-control hooks) and DB serialization/deserialization APIs.
- **Important symbols/config:** `memdbOpen`, `memdbLock`, `memdbUnlock`, `memdbFileControl(SQLITE_FCNTL_VFSNAME/SIZE_LIMIT)`, `memdbFetch`, `memdbFromDbSchema`, `sqlite3_serialize`, `sqlite3_deserialize`, `SQLITE_DESERIALIZE_*` flags.
- **Dependencies:** SQLite VFS API (`sqlite3_vfs`, `sqlite3_file`), global config (`mxMemdbSize`), pager/btree interfaces for non-memdb serialization path.
- **Integration role:** Bridges SQL-level schema handles to memory-backed storage; used by higher layers for snapshot export/import without disk I/O.
- **Risks:** Lock-state accounting (`nRdLock`/`nWrLock`) and shared named memdb lifecycle (`nRef`) are correctness-sensitive; deserialize ownership flags (`FREEONCLOSE`, `READONLY`, `RESIZEABLE`) can cause memory misuse if mismatched.
- **Study notes:** Trace call chain from `sqlite3_deserialize()` through schema attach/reopen path and verify when `zFName==0` gating in `memdbFromDbSchema()` matters.

### 2) `bitvec` (sparse/dense bitset)
- **Purpose:** Tracks page membership efficiently across sparse and dense workloads.
- **Important symbols/config:** `BITVEC_SZ`, `BITVEC_NBIT`, `BITVEC_MXHASH`, adaptive representations (`aBitmap`, `aHash`, recursive `apSub`), `sqlite3BitvecSet/Test/Clear/Destroy`.
- **Dependencies:** SQLite allocators (`sqlite3MallocZero`, `sqlite3StackAllocRaw`), used by pager/savepoint/journal tracking.
- **Integration role:** Core primitive for “page seen/journaled” tests in transaction machinery.
- **Risks:** Rehash/subdivision path is complex; off-by-one conventions (bits numbered from 1) are easy to misuse.
- **Study notes:** Focus on transition threshold from hash to recursive sub-bitvec and memory-failure behavior (`SQLITE_NOMEM_BKPT`).

### 3) `pcache` (middleware around pluggable cache)
- **Purpose:** Manages `PgHdr` lifecycle, dirty lists, spill decisions, and cache policy above `sqlite3_pcache`.
- **Important symbols/config:** `PCache`, dirty-list ops (`pcacheManageDirtyList`), `sqlite3PcacheFetch/FetchStress/FetchFinish`, `sqlite3PcacheMakeDirty/Clean`, `sqlite3PcacheMove/Truncate`.
- **Dependencies:** Global `pcache2` methods from `sqlite3GlobalConfig`, pager stress callback.
- **Integration role:** Main page-cache control plane consumed by pager.
- **Risks:** Dirty-list invariants (`pDirty/pDirtyTail/pSynced`) are fragile; incorrect flag transitions (`PGHDR_NEED_SYNC`, `PGHDR_WRITEABLE`) can break durability ordering.
- **Study notes:** Map how `eCreate` optimization toggles based on purgeable+dirty state and how spill path selects victim pages.

### 4) `pcache1` (default `sqlite3_pcache` implementation)
- **Purpose:** Default hash+LRU cache backend with optional global pagecache buffer and per-cache bulk allocation.
- **Important symbols/config:** `PCache1`, `PGroup`, `PgHdr1`, `pcache1Alloc/Free`, `pcache1Fetch`, `pcache1Unpin`, `pcache1Rekey`, `pcache1Truncate`, `sqlite3PCacheSetDefault`.
- **Dependencies:** `SQLITE_CONFIG_PAGECACHE`, mutex mode (`separateCache` vs global group), memory-pressure checks.
- **Integration role:** Concrete cache engine plugged under `pcache.c`.
- **Risks:** Cross-cache recycling under shared `PGroup` requires strict mutex discipline; pressure heuristics affect eviction behavior and performance cliffs.
- **Study notes:** Compare mode-1 vs mode-2 group behavior and when `pcache1UnderMemoryPressure()` pushes recycling over allocation.

### 5) `rowset`
- **Purpose:** Stores rowids for VM operations with insert/test and sorted extraction modes.
- **Important symbols/config:** `RowSet`, `ROWSET_SORTED`, `ROWSET_NEXT`, `sqlite3RowSetInsert/Test/Next`, chunk allocator (`ROWSET_ALLOCATION_SIZE`).
- **Dependencies:** DB allocator (`sqlite3DbMallocRawNN`), internal sort/merge/tree transforms.
- **Integration role:** Used by execution engine for set-membership and deferred rowid processing.
- **Risks:** API mode constraints are strict (`Test` vs `Next` not mixed after transition); batch semantics in `sqlite3RowSetTest` are subtle.
- **Study notes:** Understand batch boundary behavior (`iBatch`) and why forest-of-trees exists for amortized lookup.

### 6) `pager` + `wal.h` interface (early section)
- **Purpose:** Defines pager state machine, rollback journal invariants, lock semantics, checksum/journal header IO, playback/rollback paths.
- **Important symbols/config:** pager states (`PAGER_OPEN`..`PAGER_ERROR`), `UNKNOWN_LOCK`, `Pager` struct fields (`dbSize/dbOrigSize/dbFileSize`, `doNotSpill`, `errCode`), `read/writeJournalHdr`, `pager_playback_one_page`, `pager_end_transaction`, `pager_error`, WAL APIs (`sqlite3Wal*`).
- **Dependencies:** VFS I/O, pcache/bitvec/backup/wal layers; compile-time options (`SQLITE_OMIT_WAL`, `SQLITE_ENABLE_ATOMIC_WRITE`, mmap settings).
- **Integration role:** Transaction durability and recovery core; coordinates cache, locks, journaling, and WAL.
- **Risks:** Highest criticality area: lock downgrade/upgrade edge cases, hot-journal detection, sync/truncate ordering, and ERROR-state recovery correctness.
- **Study notes:** Follow rollback path `pager_playback()` + `pager_end_transaction()` and confirm invariants around `changeCountDone`, `eLock`, and `pInJournal` lifetimes.

### Chunk 10: `chunk-fac3f7ceeb0b-00010-of-00036`

## Chunk `chunk-fac3f7ceeb0b-00010-of-00036` (`sqlite3-binding.c`, partial)

### Purpose
This chunk is the tail of **pager.c** plus the start of **wal.c** inside SQLite’s amalgamated source.  
It covers core durability/concurrency mechanics:

- Pager transaction lifecycle: open/read/write/commit/rollback/savepoints/close.
- Rollback-journal and WAL mode switching and coordination.
- WAL format, wal-index format, locking model, checksum/validation, and recovery bootstrapping.

### Important symbols and configuration
- Pager write paths:
  - `pagerWalFrames`, `pager_write_pagelist`, `syncJournal`, `pagerStress`, `sqlite3PagerWrite`.
  - `sqlite3PagerCommitPhaseOne/Two`, `sqlite3PagerRollback`, `pagerPlaybackSavepoint`.
- Locking/journal control:
  - `sqlite3PagerSharedLock`, `pager_wait_on_lock`, `hasHotJournal`, `pagerSyncHotJournal`.
  - `sqlite3PagerSetFlags`, `sqlite3PagerSetJournalMode`, `sqlite3PagerOpenWal/CloseWal`.
- File/memory mapping:
  - `sqlite3PagerOpen`, `sqlite3PagerClose`, `pagerFixMaplimit`, `getPageNormal/getPageMMap`.
- WAL structures/constants:
  - `Wal`, `WalIndexHdr`, `WalCkptInfo`, `WalIterator`.
  - `WAL_HDRSIZE`, `WAL_FRAME_HDRSIZE`, `WAL_MAGIC`, hash-table constants (`HASHTABLE_*`).
- Compile-time feature gates seen heavily:
  - `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_ATOMIC_WRITE`,
    `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`, `SQLITE_ENABLE_SETLK_TIMEOUT`,
    `SQLITE_USE_SEH`, `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_TEST`.

### Dependencies
- VFS/OS abstraction layer (`sqlite3Os*`: open/read/write/sync/lock/shm/file-control).
- Page cache (`sqlite3Pcache*`) and page headers (`PgHdr`).
- WAL module APIs (`sqlite3Wal*`) and backup integration (`sqlite3Backup*`).
- Bitvec/savepoint tracking (`sqlite3Bitvec*`), fault/test hooks (`sqlite3FaultSim`, debug asserts).

### Integration role
- This code is the durability backbone under B-Tree/SQL execution.
- Pager orchestrates:
  - lock state machine,
  - journaling strategy (rollback vs WAL),
  - cache coherency and spill behavior,
  - commit ordering guarantees (journal sync -> DB writes -> DB sync -> journal finalization).
- WAL section defines on-disk/in-shm invariants and recovery/checkpoint primitives used by pager’s WAL path.

### Risks and sharp edges
- Correctness relies on strict lock/sync order; regressions can cause silent corruption.
- Hot-journal detection intentionally tolerates false positives due to races; logic is subtle.
- `PGHDR_NEED_SYNC`, savepoint bitvecs, and large-sector journaling are easy to break during refactors.
- Mixed mmap/cached page paths require careful lifetime handling (`xFetch/xUnfetch`).
- WAL checksum endianness and salt handling are format-critical; any mismatch breaks recovery.
- Many branches are compile-option dependent, so behavior differs significantly per build.

### Study notes
- Read flow in this order:
  1. `sqlite3PagerBegin` -> `sqlite3PagerWrite` -> `CommitPhaseOne/Two` -> `Rollback`.
  2. WAL equivalents (`pagerWalFrames`, `sqlite3Wal*` interactions).
  3. Recovery paths (`hasHotJournal`, `pager_playback`, `walIndexRecover`).
- Track state transitions (`PAGER_OPEN/READER/WRITER_* /ERROR`) while reading.
- Validate mental model with compile-flag matrix: rollback-journal only, WAL-only, mmap on/off, atomic-write on/off.

### Chunk 11: `chunk-fac3f7ceeb0b-00011-of-00036`

## Chunk Notes: `sqlite3-binding.c` (WAL + B-Tree internals transition)

**Scope in this chunk**
- Continues deep WAL logic (`wal.c`) and then transitions into `btmutex.c`, `btreeInt.h`, and early `btree.c` (SQLite amalgamation boundaries shown inline).

**Purpose**
- Implements WAL checkpoint/read/write transaction mechanics, including recovery and snapshot handling.
- Defines core B-Tree in-memory/on-disk structures and locking model for shared-cache/thread-safe operation.
- Starts core B-Tree page management routines (page format decode, free-space accounting, defragmentation, page fetch/init, DB open/lock).

**Important symbols/configuration**
- WAL control flow:
  - `sqlite3WalCheckpoint()`, `walCheckpoint()`, `walIndexReadHdr()`, `walTryBeginRead()`, `walBeginReadTransaction()`
  - `sqlite3WalBeginWriteTransaction()`, `sqlite3WalEndWriteTransaction()`, `walFrames()`, `sqlite3WalFrames()`
  - `walFindFrame()`, `sqlite3WalReadFrame()`, `sqlite3WalDbsize()`
- WAL retry/locking constants:
  - `WAL_RETRY`, `WAL_RETRY_PROTOCOL_LIMIT`, `WAL_RETRY_BLOCKED_MASK`
  - Read/write/checkpoint lock slots (`WAL_READ_LOCK`, `WAL_WRITE_LOCK`, `WAL_CKPT_LOCK`, `WAL_RECOVER_LOCK`)
- Compile-time feature gates:
  - `SQLITE_USE_SEH` (structured exception handling paths)
  - `SQLITE_ENABLE_SETLK_TIMEOUT` (blocking lock timeout behavior)
  - `SQLITE_ENABLE_SNAPSHOT` (snapshot get/open/check/recover path)
  - `SQLITE_OMIT_WAL`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_THREADSAFE`, `SQLITE_OMIT_AUTOVACUUM`
- B-Tree core structs/macros introduced:
  - `MemPage`, `Btree`, `BtShared`, `BtCursor`, `CellInfo`, `BtLock`
  - Page flags: `PTF_INTKEY`, `PTF_ZERODATA`, `PTF_LEAFDATA`, `PTF_LEAF`
  - State/lock flags: `TRANS_*`, `READ_LOCK`/`WRITE_LOCK`, `BTS_*`, `BTCF_*`, `CURSOR_*`
  - Page/cell helpers: `MX_CELL_SIZE`, `MX_CELL`, `BT_MAX_LOCAL`, `BTCURSOR_MAX_DEPTH`

**Dependencies**
- OS/VFS and file primitives: `sqlite3OsRead/Write/Sync/Truncate/FileSize/FileControl/Lock/ShmMap/Delete`.
- Pager subsystem: `sqlite3PagerGet/Write/Unref/Begin/SharedLock/OpenWal/SetPagesize/...`.
- Concurrency primitives: atomics, mutex APIs, shared-memory barriers.
- Busy-handler and interruption path via `sqlite3` handle (`db->u1.isInterrupted`).

**Integration role**
- WAL code here is the concurrency/consistency backbone between pager and disk:
  - Chooses snapshot frame boundaries for readers.
  - Serializes writer access and checkpoint backfill.
  - Maintains wal-index/header coherence across processes.
- B-Tree code here is the structural layer above pager:
  - Interprets on-disk page layout, manages page free space/cells, and coordinates shared-cache locks.
  - Bridges SQL-layer cursor operations to low-level page access rules.

**Risks and edge cases surfaced**
- High contention paths can escalate retries to `SQLITE_PROTOCOL` after repeated `WAL_RETRY`.
- WAL/index divergence handling is delicate (`walIndexTryHdr`, recovery fallback, unreliable SHM mode).
- Multiple corruption guards rely on strict bounds/order checks in freeblock/cell parsing.
- Snapshot validity depends on WAL salt and backfill-attempt markers; stale snapshots return `SQLITE_ERROR_SNAPSHOT`.
- Feature-flag complexity creates many behavior branches (SEH, snapshot, shared-cache, timeout locking).

**Study notes**
- Best learning path from this chunk:
  1. Read WAL read-transaction acquisition path: `walTryBeginRead()` -> read-mark selection -> consistency recheck.
  2. Read WAL write/commit path: `sqlite3WalBeginWriteTransaction()` -> `walFrames()` -> wal-index/header updates.
  3. Map checkpoint modes (`PASSIVE/FULL/RESTART/TRUNCATE`) to lock behavior and WAL truncation/reset semantics.
  4. Then follow B-Tree page lifecycle: `btreeGetPage/getAndInitPage` -> `btreeInitPage` -> cell/space helpers (`allocateSpace`, `freeSpace`, `defragmentPage`).

### Chunk 12: `chunk-fac3f7ceeb0b-00012-of-00036`

## `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `...00012-of-00036`)

### Purpose (this chunk)
Core of SQLite B-Tree runtime behavior: transaction boundaries, auto-vacuum page relocation, cursor navigation/payload access, page allocation/free-list management, balancing/rebalancing, insert/delete paths, table create/drop/clear, and integrity-check internals.

### Important symbols/configuration
- Transaction and commit/rollback:
  - `sqlite3BtreeBeginTrans`, `sqlite3BtreeCommitPhaseOne/Two`, `sqlite3BtreeRollback`, `sqlite3BtreeSavepoint`, `sqlite3BtreeBeginStmt`
- Auto-vacuum and pointer-map:
  - `setChildPtrmaps`, `modifyPagePointer`, `relocatePage`, `incrVacuumStep`, `finalDbSize`, `autoVacuumCommit`
- Cursor and payload:
  - `btreeCursor`, `moveToRoot/Child/Parent`, `sqlite3BtreeTableMoveto`, `sqlite3BtreeIndexMoveto`
  - `accessPayload`, `getOverflowPage`, overflow cache via `BtCursor.aOverflow` + `BTCF_ValidOvfl`
- Page lifecycle:
  - `allocateBtreePage`, `freePage2`, `clearCellOverflow`, `fillInCell`, `dropCell`, `insertCell/insertCellFast`
- Rebalancing:
  - `balance_quick`, `balance_nonroot`, `balance_deeper`, `balance`
- Data mutation:
  - `sqlite3BtreeInsert`, `sqlite3BtreeDelete`, `btreeOverwriteCell`, `sqlite3BtreeTransferRow`
- Compile-time branches:
  - `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_INCRBLOB`, `SQLITE_DIRECT_OVERFLOW_READ`, `SQLITE_DEBUG`, `SQLITE_OMIT_INTEGRITY_CHECK`

### Dependencies and integration role
- Heavy dependence on pager APIs (`sqlite3PagerWrite/Get/Unref/Commit/Rollback/Savepoint/TruncateImage/Rekey`), page cache state, and file I/O (`sqlite3OsRead` fast path).
- Uses shared-cache locking/mutex discipline (`sqlite3BtreeEnter/Leave`, `sqlite3_mutex_held`, table lock checks).
- Integrates with pointer-map and freelist metadata on page 1 (`aData` offsets like 28/32/36/40).
- This is the storage-engine core used underneath SQL/VDBE operations; correctness here governs durability, MVCC behavior, and corruption detection.

### Key risks/fragility seen in this chunk
- Many corruption-sensitive pointer/offset manipulations (`get4byte/put4byte`, cell offsets, overflow chains); off-by-one or stale pointers are high-impact.
- Overflow cache invalidation is subtle (vacuum/commit/table creation/other cursor writes); stale `aOverflow` risks misreads/writes.
- Balancing logic is complex (`balance_nonroot`) with many invariants and state transitions; hard to modify safely.
- Auto-vacuum relocation requires coordinated updates of both real pointers and ptrmap entries; mismatch leads to latent corruption.
- Extensive `#ifdef` behavior means code paths differ materially by build options.

### Study notes
- For understanding write-path correctness, trace: `sqlite3BtreeInsert` → `fillInCell`/`insertCellFast` → `balance*`.
- For vacuum/page-move correctness, trace: `incrVacuumStep` → `relocatePage` + ptrmap updates.
- For read-path overflows, trace: `sqlite3BtreePayload` → `accessPayload` → `getOverflowPage`.
- Chunk ends inside integrity-check section; full integrity-check conclusions require the next chunk.

### Chunk 13: `chunk-fac3f7ceeb0b-00013-of-00036`

## Chunk Notes: `sqlite3-binding.c` (partial; spans `btree.c`, `backup.c`, `vdbemem.c`, `vdbeaux.c` regions)

### Purpose (in this chunk)
- Implements core SQLite internals across four layers:
1. B-tree integrity/state helpers (`sqlite3BtreeIntegrityCheck`, WAL checkpoint, schema/shared-cache helpers).
2. Online backup engine (`sqlite3_backup_*`, page-copy/update/restart logic).
3. VDBE `Mem` value model (type conversion, encoding, allocation, destructor/lifecycle).
4. VDBE program construction/runtime prep (`sqlite3VdbeAddOp*`, P4 management, finalize/reset/halt paths, commit/rollback glue).

### Important Symbols / Configuration
- **B-tree/integrity**
  - `sqlite3BtreeIntegrityCheck()`: page reference tracking, freelist/tree checks, auto-vacuum pointer-map checks.
  - `sqlite3BtreeSetVersion()`: header bytes 18/19 toggle rollback journal vs WAL mode.
  - Flags/macros: `SQLITE_OMIT_INTEGRITY_CHECK`, `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_CellSizeCk`.
- **Backup**
  - `struct sqlite3_backup` state (`iNext`, `nRemaining`, `isAttached`, `rc`, src/dest handles).
  - APIs: `sqlite3_backup_init/step/finish`, `sqlite3BackupUpdate`, `sqlite3BackupRestart`.
  - Constraints: source/destination must differ; destination must not be in-use; WAL + page-size mismatch rejected.
- **VDBE Mem**
  - Key routines: `sqlite3VdbeMemGrow`, `sqlite3VdbeMemMakeWriteable`, `sqlite3VdbeMemStringify`, `sqlite3VdbeMemCast`, `sqlite3VdbeMemSetStr`, `sqlite3ValueText`.
  - Numeric conversion helpers: `sqlite3VdbeIntValue`, `sqlite3VdbeRealValue`, `sqlite3IntFloatCompare`, `sqlite3RealToI64`.
  - Debug invariants: `sqlite3VdbeCheckMemInvariants`, shallow-copy tracking (`pScopyFrom`, `bScopy`).
- **VDBE aux/opcode pipeline**
  - Opcode emit/resize: `sqlite3VdbeAddOp3`, `growOpArray`, `resolveP2Values`.
  - Program metadata: explain support, scanstatus, label resolution, P4 ownership (`freeP4`, `sqlite3VdbeChangeP4`).
  - Runtime lifecycle: `sqlite3VdbeMakeReady`, `sqlite3VdbeHalt`, `sqlite3VdbeReset`, `sqlite3VdbeFinalize`.

### Dependencies
- Heavy coupling with:
  - **Pager/Btree** (`sqlite3Pager*`, `sqlite3Btree*`) for page IO, locks, transactions, file format metadata.
  - **VFS/OS layer** (`sqlite3Os*`) for file sizing/truncate/sync/delete (backup + multi-db commit super-journal path).
  - **Parser/Expr/VDBE** types (`Parse`, `Expr`, `Vdbe`, `Op`, `Mem`, `KeyInfo`).
  - **Virtual table hooks** (`sqlite3Vtab*`) during commit/savepoint handling.
  - **Compile-time feature flags** alter behavior significantly.

### Integration Role
- This chunk is a central “glue zone”:
1. Storage validation + transaction state handling (B-tree).
2. Cross-connection database copy correctness (backup subsystem).
3. Canonical SQL value representation and conversion semantics (VDBE `Mem`).
4. SQL bytecode assembly, ownership/lifetime, execution teardown, and transactional commit orchestration.

### Risks / Fragile Areas
- **Locking/order sensitivity**: multiple mutex domains (db mutex, BtShared mutex, pager locks); misuse can deadlock or return `SQLITE_BUSY/LOCKED`.
- **Error-state propagation**: many paths convert/normalize errors (`SQLITE_IOERR_NOMEM` -> `SQLITE_NOMEM_BKPT`, commit rollback escalation).
- **Memory ownership complexity**: `MEM_Dyn/Ephem/Static`, `xDel`, shallow copies, `P4_*` ownership rules; easy leak/UAF surface if modified incorrectly.
- **Encoding/cast edge cases**: UTF-16 handling, zero-termination, numeric/string dual-representation invariants.
- **Feature-flag divergence**: behavior differs under `SQLITE_OMIT_*`, `SQLITE_DEBUG`, `SQLITE_ENABLE_STAT4`, WAL/shared-cache options.

### Study Notes
- Track three core invariants while reading:
1. **Lock invariant**: many functions assume caller holds specific mutexes (`assert(sqlite3_mutex_held(...))`).
2. **Mem invariant**: flags must match backing storage and destructor semantics.
3. **Opcode invariant**: unresolved negative jump labels must be fixed in `resolveP2Values()` before execution.
- Good tracing path:
1. `sqlite3_backup_step()` (copy flow + transaction gates),
2. `sqlite3VdbeMemSetStr()` (value ownership rules),
3. `sqlite3VdbeHalt()` (final commit/rollback decision tree).

### Chunk 14: `chunk-fac3f7ceeb0b-00014-of-00036`

## Chunk Notes: `sqlite3-binding.c` (chunk `fac3f7ceeb0b-00014-of-00036`)

### Purpose
This chunk covers core VDBE internals in SQLite’s amalgamation: record/key comparison, index-key decoding, statement lifecycle APIs (`step/reset/finalize`), value/binding/result APIs, pre-update hooks, SQL trace expansion, and the beginning of the opcode execution engine (`sqlite3VdbeExec`) including many fundamental opcodes.

### Important symbols and configuration
- Key comparison path:
  - `sqlite3VdbeRecordCompareWithSkip`, `sqlite3VdbeRecordCompare`
  - Fast paths: `vdbeRecordCompareInt`, `vdbeRecordCompareString`
  - Selector: `sqlite3VdbeFindCompare`
- Index helpers:
  - `sqlite3VdbeIdxRowid`, `sqlite3VdbeIdxKeyCompare`
- Statement lifecycle and execution:
  - `sqlite3_finalize`, `sqlite3_reset`, `sqlite3_step`, internal `sqlite3Step`
  - WAL callback bridge: `doWalCallbacks`
- Value/result/bind API surface:
  - `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_bind_*`
  - Shared bind helper: `vdbeUnbind`, `bindText`
- Pre-update hook support (`SQLITE_ENABLE_PREUPDATE_HOOK`):
  - `sqlite3VdbePreUpdateHook`, `sqlite3_preupdate_old/new/count/depth/blobwrite`
- Trace SQL expansion (`SQLITE_OMIT_TRACE` gated):
  - `sqlite3VdbeExpandSql`, `findNextHostParameter`
- Execution engine bootstrap and opcode bodies (`vdbe.c`):
  - Helpers like `applyAffinity`, `computeNumericType`, `allocateCursor`, `vdbeColumnFromOverflow`
  - Opcode implementations shown: control flow, arithmetic, comparisons, row/column materialization, transaction/savepoint setup.
- Heavy compile-time branching: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_THREADSAFE`, `SQLITE_ENABLE_API_ARMOR`, etc.

### Dependencies
- Core structs/types: `Vdbe`, `Mem`, `UnpackedRecord`, `KeyInfo`, `VdbeCursor`, `BtCursor`, `Table`, `Column`.
- Subsystems: B-tree/pager/WAL (`sqlite3Btree*`, `sqlite3PagerWalCallback`), mutex/thread safety, collation, serial-type encoding/decoding, VM register machine.
- Error propagation patterns rely on `sqlite3ApiExit`, per-handle error state, and `MEM_*` flag discipline.

### Integration role
This is the execution and API backbone beneath Go’s `mattn/go-sqlite3` binding: C entrypoints exposed via cgo eventually route through these routines for parameter binding, stepping statements, retrieving columns, transaction control, and trace/profiling behavior.

### Risks and sharp edges
- Corruption-sensitive parsing paths (header/serial-type bounds) are complex and easy to regress.
- Subtle sort/null ordering semantics (`KEYINFO_ORDER_DESC`, `KEYINFO_ORDER_BIGNULL`, NaN behavior).
- Memory ownership is delicate (`MEM_Ephem/Dyn/Static`, destructor callbacks, shallow vs deep copy).
- Mutex/state correctness around `step/reset/finalize` and busy/expired statements is critical.
- Behavior changes significantly by compile flags; bugs can hide in rarely built code paths.
- Chunk ends mid-`OP_Transaction` logic, so final schema-change branch handling is only partially visible here.

### Study notes
- Follow end-to-end path: `sqlite3_step` → `sqlite3Step` → `sqlite3VdbeExec`.
- Learn record format coupling: `OP_MakeRecord` (encode) vs `OP_Column` / compare routines (decode/compare).
- Track `Mem.flags` transitions; most correctness/perf decisions hinge on them.
- Use this chunk as the “API + VM core” reference point before digging into later opcode cases and full transaction/schema error recovery flow.

### Chunk 15: `chunk-fac3f7ceeb0b-00015-of-00036`

### `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `chunk-fac3f7ceeb0b-00015-of-00036`)

**Purpose in this chunk**
- Continues the SQLite VDBE opcode execution loop (`vdbe.c`) for core cursor, seek, insert/delete, schema, virtual table, trigger, FK, aggregate, journal/WAL, and control-flow opcodes.
- Includes VDBE global error-exit path (`abort_due_to_error`, `vdbe_return`) and transitions into two subsystems:
  - `vdbeblob.c`: incremental BLOB API (`sqlite3_blob_*`)
  - `vdbesort.c`: external/multithreaded sorter internals (`VdbeSorter`, PMA merge pipeline)

**Important symbols/configuration**
- Opcode handlers: `OP_OpenRead/OpenWrite/ReopenIdx`, `OP_Seek*`, `OP_Found/NotFound/NoConflict/IfNoHope`, `OP_Insert/Delete/IdxInsert/IdxDelete`, `OP_DeferredSeek/FinishSeek`, `OP_ParseSchema`, `OP_Program/Param`, `OP_V*` (virtual table family), `OP_AggStep/AggFinal`, `OP_Filter/Add`.
- Cursor/state invariants are enforced with heavy `assert()` usage (`CURTYPE_*`, `nullRow`, `deferredMoveto`, `seekOp`, `seekResult`, cache invalidation).
- Compile-time feature gates are everywhere (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_MAX_WORKER_THREADS`, `SQLITE_MAX_MMAP_SIZE`), meaning behavior/available opcodes vary by build.
- Sorter constants/structures introduced:
  - `SORTER_MAX_MERGE_COUNT`, `SQLITE_MAX_PMASZ`
  - `SorterFile`, `SorterList`, `MergeEngine`, `SortSubtask`, `VdbeSorter`, `PmaReader`, `IncrMerger`, `PmaWriter`.

**Dependencies**
- Tight coupling to SQLite internals: B-Tree layer (`sqlite3Btree*`), pager/WAL, VFS I/O, VDBE memory/register system (`Mem`, `VdbeCursor`, `VdbeFrame`), schema/cache machinery, and virtual table module callbacks (`xOpen/xFilter/xColumn/xNext/xUpdate/...`).
- Sorter depends on temp-file APIs and optional threading primitives (`sqlite3ThreadCreate/Join`).
- Blob API depends on a synthesized VDBE program plus borrowed BT cursor lifecycle.

**Integration role**
- This chunk is central runtime machinery: query execution correctness, DML effects, hooks/counters, and transactional side effects all route through these opcode cases.
- `vdbeblob.c` exposes incremental BLOB read/write by reusing VDBE transactional/locking semantics rather than bypassing engine internals.
- `vdbesort.c` provides scalable ORDER BY / CREATE INDEX sorting (in-memory when small, PMA external merge when large, optional background workers).

**Risks / sharp edges**
- Opcode sequencing assumptions are strict (many comments/asserts rely on exact predecessor ops); planner/codegen regressions can break invariants.
- State-heavy error paths (`abort_due_to_error`) must preserve schema reset, statement invalidation, and mutex/lock release correctness.
- Incremental BLOB handle invalidation is intentional but easy to misuse: once statement/cursor is finalized/aborted, later blob ops return `SQLITE_ABORT`.
- Sorter threading and PMA merge logic are concurrency-sensitive; incorrect join/swap/error propagation could cause stalls or corruption.
- Many optimizations are “correctness-preserving hints” only if flags are set correctly (`OPFLAG_USESEEKRESULT`, `BTREE_SEEK_EQ`, seek-hit/IN early-out).

**Study notes**
- Read opcode families together (open/seek/scan/mutate) rather than one-by-one.
- Track `VdbeCursor` fields (`nullRow`, `deferredMoveto`, `seekOp`, `seekResult`) across handlers; most subtle behavior lives there.
- For sorter, follow lifecycle: `Init -> Write -> Flush/PMA -> Rewind -> Next/Rowkey`.
- For blob API, focus on `blobSeekToRow()` and the mini VDBE program it drives (`OP_NotExists`, `OP_Column`, `OP_ResultRow`).

### Chunk 16: `chunk-fac3f7ceeb0b-00016-of-00036`

## Chunk `chunk-fac3f7ceeb0b-00016-of-00036` Notes (`sqlite3-binding.c`)

### Scope and purpose
This chunk spans multiple SQLite amalgamated modules and covers critical runtime internals:
- External sorter merge-tree setup/execution (`vdbesort.c` tail).
- Bytecode inspection virtual tables (`vdbevtab.c`).
- In-memory/spillable rollback journal (`memjournal.c`).
- Generic AST walker (`walker.c`).
- Name resolution and semantic checks (`resolve.c`).
- Expression typing/collation/duplication/const-analysis/codegen helpers (`expr.c`, partial).

### Important symbols and configuration
- `SQLITE_MAX_WORKER_THREADS`: gates threaded incremental merge paths (`INCRINIT_NORMAL/TASK/ROOT`, background init routines).
- Sorter internals: `IncrMerger`, `MergeEngine`, `PmaReader`, `vdbeSorterSetupMerge`, `sqlite3VdbeSorterRewind/Next/Rowkey/Compare`.
- `SQLITE_ENABLE_BYTECODE_VTAB` and optional `SQLITE_ENABLE_STMT_SCANSTATUS`: enables `bytecode()` / `tables_used()` vtabs and `nexec`/`ncycle` columns.
- Journal behavior: `sqlite3JournalOpen(..., nSpill)` controls memory-only vs spill-to-disk journal implementation.
- Resolver/walker flags: `NC_*`, `EP_*`, `SF_*`, `TK_*` drive SQL semantics (name binding, aggregate/window legality, alias rewriting, correlated subquery tracking).
- Expr depth guard: `SQLITE_MAX_EXPR_DEPTH` and `sqlite3ExprCheckHeight`.

### Dependencies and integration role
- Integrates deeply with VDBE execution (`sqlite3Vdbe*`, opcodes, `Parse`, `Select`, `Expr`, `NameContext`).
- Depends on schema/catalog objects (`Table`, `Index`, `Schema`, `SrcList`) for resolution and optimizer metadata (`colUsed`, rowid handling, join-side constraints).
- Journal layer bridges VFS APIs (`sqlite3OsOpen/Write/Close`) with transient memory buffering.
- Sorter code bridges temp files, PMA readers, and optional worker threads for large ORDER BY / index builds.
- `bytecode` vtab exposes internal compiled statement op array (`Op`) for introspection/debug tooling.

### Risks and edge cases visible in this chunk
- Threading hazards are explicitly handled but complex: `INCRINIT_TASK` avoids self-join deadlocks; incorrect task/thread assignment would be fragile.
- Memory ownership is intricate (`exprDup`, deferred delete, `TK_SELECT_COLUMN` shared ownership patterns); easy source of leaks/UAF in modifications.
- Name resolution contains many legacy/compat paths (double-quoted string fallback, alias-in-WHERE extension); behavior can surprise users and affect diagnostics.
- FULL/RIGHT/LEFT join name matching logic and `USING` ambiguity handling is subtle; regressions here can silently change query semantics.
- `memjrnlCreateFile` rollback logic restores in-memory state on spill failure, but partial I/O failure paths are high-risk for correctness.
- Virtual table `bytecodevtabFilter` accepts SQL text or stmt-pointer; misuse/error reporting path is explicit but potentially security-sensitive in embedding contexts.

### Study notes
- Read sorter flow in order: `sqlite3VdbeSorterRewind` -> `vdbeSorterSetupMerge` -> merge-tree init (`vdbePmaReaderIncr*`) -> `sqlite3VdbeSorterNext`.
- For semantic behavior, follow `resolveExprStep()` + `lookupName()` with `walker.c` traversal rules; this is core for SQL name binding and aggregate/window legality.
- `expr.c` here is foundational utility code used by planner and codegen; changes ripple widely.
- Chunk ends mid-`sqlite3FindInIndex()` logic (IN-operator optimization), so index-selection rules are only partially visible in this slice.

### Chunk 17: `chunk-fac3f7ceeb0b-00017-of-00036`

## Chunk `chunk-fac3f7ceeb0b-00017-of-00036` (`sqlite3-binding.c`, bytes 4194304-4456448)

### Purpose
This chunk covers three major internals in the SQLite amalgamation:
1. Tail of `expr.c`: expression planning/codegen (especially `IN`, subqueries, boolean logic, constants, register allocation, aggregate analysis helpers).
2. Beginning of `alter.c`: implementation of `ALTER TABLE` (`RENAME TABLE/COLUMN`, `ADD COLUMN`, `DROP COLUMN`) via schema SQL rewriting and validation.
3. Beginning of `analyze.c`: setup for `ANALYZE` statistics collection (`sqlite_stat1/4`) and sampling state machine.

### Important symbols and configuration
- Expression / IN-path:
  - `sqlite3FindInIndex`, `sqlite3CodeRhsOfIN`, `sqlite3ExprCodeIN`, `sqlite3CodeSubselect`.
  - Reuse markers/signatures: `EP_Subrtn`, `SubrtnSig`, `findCompatibleInRhsSubrtn`.
  - IN execution opcodes: `OP_OpenEphemeral`, `OP_Found`/`OP_NotFound`, `OP_Filter` (Bloom path), `OP_SeekRowid`.
- Expression codegen core:
  - `sqlite3ExprCodeTarget`, `sqlite3ExprCodeTemp`, `sqlite3ExprCodeRunJustOnce`, `sqlite3ExprIfTrue/False`.
  - Register/temp utilities: `sqlite3GetTempReg/Range`, `sqlite3ReleaseTempReg/Range`, `sqlite3ClearTempRegCache`.
- Optimizer reasoning helpers:
  - `sqlite3ExprCompare`, `sqlite3ExprImpliesExpr`, `sqlite3ExprImpliesNonNullRow`, `sqlite3ExprCoveredByIndex`.
- Aggregate analysis:
  - `analyzeAggregate`, `findOrCreateAggInfoColumn`, `sqlite3ExprAnalyzeAggregates`.
- ALTER TABLE:
  - Table guards: `isAlterableTable`, `isRealTable`.
  - Schema rewrite/validation: `renameTestSchema`, `renameFixQuotes`, `renameReloadSchema`.
  - Rename token tracking: `RenameToken`, `sqlite3RenameTokenMap/Remap`, `renameEditSql`, walkers.
  - Internal SQL functions: `sqlite_rename_column`, `sqlite_rename_table`, `sqlite_rename_test`, `sqlite_drop_column`, `sqlite_rename_quotefix`.
- ANALYZE bootstrap:
  - `openStatTable`, `StatAccum`, `StatSample`, `stat_init`, `stat_push`, `stat_get` (start).
- Compile-time gates heavily shape behavior:
  - `SQLITE_OMIT_SUBQUERY`, `SQLITE_ENABLE_BLOOMFILTER`, `SQLITE_OMIT_GENERATED_COLUMNS`,
    `SQLITE_OMIT_ALTERTABLE`, `SQLITE_ENABLE_STAT4`, `SQLITE_OMIT_AUTHORIZATION`, etc.

### Dependencies and integration role
- Tight coupling to VDBE bytecode layer (`sqlite3VdbeAddOp*`, opcodes), parser state (`Parse`), schema objects (`Table`, `Index`, `Expr`, `Select`), and name resolution/walker infrastructure.
- `expr.c` code directly feeds planner/runtime behavior; correctness here impacts SQL semantics and query performance.
- `alter.c` depends on parsing/re-parsing existing DDL text and internal UDFs invoked via `sqlite3NestedParse`; this is central to schema migration safety.
- `analyze.c` integrates with planner statistics (`sqlite_stat1/4`) that drive cost estimation and index selection.

### Risks / fragile areas
- Many branches depend on subtle NULL tri-state semantics (`IN`, `IS`, `NOT IN`, vector comparisons); regressions can silently change query answers.
- Reuse of IN/subquery subroutines (`EP_Subrtn`, signature matching) can misbehave if affinity/collation/signature fields drift.
- ALTER TABLE works by SQL text surgery + reparse; token mapping and quoting edge cases are high-risk for schema corruption bugs.
- Generated columns and expression-index substitution include loop-prevention flags (`COLFLAG_BUSY`) and subtype protections; easy to break with refactors.
- Register reuse/cache and constant factoring are performance-critical and correctness-sensitive in subroutine contexts.
- ANALYZE sample logic (STAT4) is heuristic and stateful; off-by-one or sampling-order bugs skew planner decisions.

### Study notes
- Read this chunk alongside upstream docs:
  - `in-operator.md` (referenced in comments) for IN algorithm steps.
  - SQLite ALTER TABLE documentation for expected user-visible guarantees.
  - STAT4 format/planner notes to map `StatAccum` fields to `sqlite_stat4` output.
- For comprehension, trace one path end-to-end:
  1. `x IN (...)` parse node -> `sqlite3FindInIndex` -> `sqlite3ExprCodeIN` opcodes.
  2. `ALTER TABLE ... RENAME COLUMN` -> `renameColumnFunc` token collection -> `renameEditSql`.
- Keep compile flags in view while reading; several functions are partially compiled depending on build options in this vendored `go-sqlite3` context.

### Chunk 18: `chunk-fac3f7ceeb0b-00018-of-00036`

## Chunk Notes: `sqlite3-binding.c` (bytes 4,456,448–4,718,592)

### Purpose in this chunk
This slice is SQLite core logic for:
- `ANALYZE` statistics generation and loading (`analyze.c` tail).
- `ATTACH`/`DETACH` database handling plus schema-fixing walkers (`attach.c`).
- Authorizer API plumbing (`auth.c`).
- Large part of schema/build pipeline (`build.c`): table/index creation, drop/reindex paths, source-list handling, transaction/savepoint codegen, and VDBE finalization.

### Important symbols and behaviors
- Stats/ANALYZE path:
  - `statGet`, `callStatGet`, `analyzeOneTable`, `analyzeDatabase`, `analyzeTable`, `sqlite3Analyze`.
  - `decodeIntArray`, `analysisLoader`, `sqlite3AnalysisLoad`, `loadStat4`, `loadStatTbl`, `initAvgEq`.
  - Builds/reads `sqlite_stat1` and optionally `sqlite_stat4` samples for planner estimates.
- Attach/detach path:
  - `attachFunc`, `detachFunc`, `codeAttach`, `sqlite3Attach`, `sqlite3Detach`.
  - Handles db slot allocation (`db->aDb` growth/collapse), schema reload, pager/locking mode propagation, and detach safety checks.
- Authorization:
  - `sqlite3_set_authorizer`, `sqlite3AuthCheck`, `sqlite3AuthRead`, `sqlite3AuthReadCol`, context push/pop.
  - Converts authorizer decisions into parse errors or expression rewrites (`TK_NULL` on `SQLITE_IGNORE` reads).
- Build/schema core:
  - Schema lookup and validation: `sqlite3FindTable`, `sqlite3LocateTable`, `sqlite3FindIndex`, `sqlite3CheckObjectName`.
  - DDL assembly: `sqlite3StartTable`, `sqlite3AddColumn`, `sqlite3AddPrimaryKey`, `sqlite3CreateIndex`, `sqlite3EndTable`.
  - WITHOUT ROWID conversion: `convertToWithoutRowidTable`.
  - Drop/reindex/refill: `sqlite3DropTable`, `sqlite3DropIndex`, `sqlite3RefillIndex`, `sqlite3Reindex`.
  - Parse/VDBE finishing: `sqlite3FinishCoding`, `sqlite3BeginWriteOperation`, `sqlite3MayAbort`, transaction/savepoint emitters.

### Compile-time/config controls seen
- `SQLITE_ENABLE_STAT4`, `SQLITE_OMIT_ANALYZE`.
- `SQLITE_OMIT_ATTACH`, `SQLITE_OMIT_AUTHORIZATION`.
- `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_AUTOINCREMENT`, `SQLITE_OMIT_REINDEX`.
- `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_COSTMULT`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_ENABLE_SORTER_REFERENCES`.
- Behavior pivots on defensive/runtime flags like `SQLITE_Defensive`, writable schema mode, and analysis limits (`db->nAnalysisLimit`).

### Dependencies and integration role
- Tight coupling with parser/VDBE layers: `Parse`, `Vdbe`, opcode emitters (`OP_*`), nested parse SQL generation.
- Uses schema/hash tables (`tblHash`, `idxHash`, `fkeyHash`) and btree/pager APIs for on-disk changes.
- Feeds query planner statistics (`Index.aiRowLogEst`, `Index.aSample`, `Table.nRowLogEst`) and keeps them synchronized with `sqlite_stat*`.
- Works with connection-global state (`db->aDb`, schema cookies, auth callback pointers, lookaside controls).

### Risk hotspots
- Heavy statefulness across parse + runtime codegen; small ordering mistakes can cause schema-cookie/versioning bugs.
- Feature-flag combinatorics (`STAT4`, virtual tables, WITHOUT ROWID, generated columns) create many divergent paths.
- Memory ownership is delicate (`sqlite3DbMalloc*`, `sqlite3DbFree`, reused arrays, sample buffers with corruption padding).
- ATTACH/DETACH modifies shared connection structures and must preserve invariants under errors/partial init.
- Security-sensitive checks rely on correct authorizer and object-name filtering; bypasses in special parse/init modes are intentional but subtle.

### Study notes
- Read flow in this order for comprehension: `sqlite3Analyze` → `analyzeOneTable` → `sqlite3AnalysisLoad`; then `sqlite3StartTable` → `sqlite3CreateIndex` → `sqlite3EndTable`.
- Track `Parse` fields (`nTab`, `nMem`, `cookieMask`, `writeMask`, `isMultiWrite`, `mayAbort`) to understand statement safety and transaction behavior.
- Pay special attention to WITHOUT ROWID transformation and index tail-column logic; it affects uniqueness semantics and planner metadata.
- This chunk ends mid-function (`sqlite3KeyInfoOfIndex`), so key-info construction details continue beyond the provided bytes.

### Chunk 19: `chunk-fac3f7ceeb0b-00019-of-00036`

## Chunk `chunk-fac3f7ceeb0b-00019-of-00036` (sqlite3 amalgamation: `build.c`→`callback.c`→`delete.c`→`func.c`→`fkey.c`→`insert.c`)

### Purpose
This chunk covers core SQLite internals for:
- CTE/`WITH` object lifecycle management.
- Collation/function lookup and registration.
- Schema cleanup/init.
- `DELETE` statement VDBE code generation (including views, triggers, FK, one-pass and truncate paths).
- Built-in scalar/aggregate/window SQL functions and their registration.
- Foreign-key enforcement and FK action-trigger synthesis.
- Early `INSERT` helpers (table opening, affinity/type checks, generated columns, autoincrement, multi-VALUES coroutine strategy).

### Important symbols and configuration
- CTE/WITH: `sqlite3CteNew`, `sqlite3WithAdd`, `sqlite3WithDelete`.
- Collations/functions: `sqlite3FindCollSeq`, `sqlite3GetCollSeq`, `sqlite3LocateCollSeq`, `sqlite3FindFunction`, `matchQuality`.
- Schema lifecycle: `sqlite3SchemaClear`, `sqlite3SchemaGet`.
- DELETE pipeline: `sqlite3DeleteFrom`, `sqlite3GenerateRowDelete`, `sqlite3GenerateRowIndexDelete`, `sqlite3GenerateIndexKey`, `sqlite3LimitWhere`, `sqlite3MaterializeView`.
- Built-ins: `minmaxFunc`, `patternCompare`, `likeFunc`, `groupConcat*`, `sum/avg/total`, percentile family (`percentStep`, `percentCompute`), `sqlite3RegisterBuiltinFunctions`.
- FK engine: `sqlite3FkLocateIndex`, `sqlite3FkCheck`, `fkLookupParent`, `fkScanChildren`, `fkActionTrigger`, `sqlite3FkActions`, `sqlite3FkRequired`.
- INSERT helpers: `sqlite3OpenTable`, `sqlite3TableAffinity`, `sqlite3ComputeGeneratedColumns`, `autoIncBegin/Step/End`, `sqlite3MultiValues`.
- Compile-time gates heavily shape behavior: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_CASE_SENSITIVE_LIKE`, `SQLITE_SOUNDEX`, `SQLITE_ENABLE_PERCENTILE`, `SQLITE_ENABLE_MATH_FUNCTIONS`, `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_AUTOINCREMENT`.

### Dependencies
- Parser/codegen structures: `Parse`, `Expr`, `ExprList`, `Select`, `Table`, `Index`, `FKey`, `Trigger`, `SrcList`.
- VDBE interfaces/opcodes (`OP_Delete`, `OP_FkCounter`, `OP_Affinity`, `OP_TypeCheck`, `OP_Open*`, `OP_RowSet*`, `OP_VUpdate`, etc.).
- Schema/hash/btree subsystems (`sqlite3Hash*`, `sqlite3Btree*`, `Schema`).
- Runtime value/memory/encoding APIs (`sqlite3_value_*`, `sqlite3_result_*`, UTF helpers, allocators).

### Integration role
This is central glue between SQL parsing and execution:
- Converts high-level SQL semantics into low-level VDBE opcode programs.
- Enforces semantic constraints (collation presence, read-only restrictions, FK correctness, trigger behavior).
- Provides built-in SQL function runtime implementations.
- Initializes per-connection/global registries that query planning and execution depend on.

### Risks and edge cases
- Missing collation can permanently deactivate an index (`bNoQuery`) until schema reload.
- `DELETE` paths are correctness-sensitive with one-pass optimization, triggers, deferred seeks, views, virtual tables, and FK interaction.
- `patternCompare()` is documented worst-case `N^2`; LIKE/GLOB pattern length limits mitigate abuse.
- FK deferred-counter model is simple but noted to have diagnostic limitations and pre-existing-violation caveats.
- Generated column evaluation has dependency-loop detection; cyclic definitions surface runtime parse errors.
- Feature matrix complexity: behavior changes significantly across compile flags.

### Study notes
- For control-flow understanding, trace `sqlite3DeleteFrom` end-to-end first, then `sqlite3GenerateRowDelete` + FK hooks.
- For constraint behavior, follow `sqlite3FkCheck` + `fkLookupParent`/`fkScanChildren` and action trigger generation.
- For function subsystem, map `sqlite3RegisterBuiltinFunctions` entries back to implementations in this chunk.
- For typing/affinity, compare strict (`OP_TypeCheck`) vs legacy (`OP_Affinity`) paths in `sqlite3TableAffinity`.

### Chunk 20: `chunk-fac3f7ceeb0b-00020-of-00036`

## Chunk Notes: `sqlite3-binding.c` (partial amalgamation: `insert.c` -> `legacy.c` -> `loadext.c` -> `pragma.c`)

### Purpose
This chunk covers SQLite’s DML write path and several public/control surfaces:
- Core `INSERT` codegen (`sqlite3Insert`) and constraint/index enforcement (`sqlite3GenerateConstraintChecks`, `sqlite3CompleteInsertion`).
- Table/index cursor setup (`sqlite3OpenTableAndIndices`) and bulk-copy fast path (`xferOptimization`).
- Legacy convenience API execution loop (`sqlite3_exec`).
- Dynamic extension loading infrastructure (`sqlite3_api_routines`, `sqlite3LoadExtension`, auto-extension registry).
- PRAGMA dispatch metadata (`pragma.h` table) and substantial PRAGMA execution logic (`sqlite3Pragma` and helpers).

### Important symbols / configuration
- Insert/constraints:
  - `sqlite3Insert`, `sqlite3GenerateConstraintChecks`, `sqlite3CompleteInsertion`.
  - Conflict actions: `OE_Rollback/Abort/Fail/Ignore/Replace/Update`.
  - UPSERT handling via `Upsert`, `sqlite3UpsertAnalyzeTarget`, `sqlite3UpsertDoUpdate`.
  - Rowid/PK paths: `HasRowid`, `WITHOUT ROWID`, `sqlite3PrimaryKeyIndex`.
  - Generated/hidden columns: `COLFLAG_*`, `TF_HasGenerated`, `sqlite3ComputeGeneratedColumns`.
- Transfer optimization:
  - `xferOptimization`, `xferCompatibleIndex`.
  - Strict schema/affinity/collation/default/check/index-compat checks before raw btree transfer.
- Extension system:
  - `struct sqlite3_api_routines` ABI table (append-only compatibility contract).
  - `sqlite3LoadExtension`, `sqlite3_enable_load_extension`, `sqlite3_auto_extension`.
- PRAGMA:
  - Generated pragma registry: `PragmaName aPragmaName[]`, `PragTyp_*`, `PragFlg_*`.
  - Helpers: `getSafetyLevel`, `sqlite3GetBoolean`, `pragmaLocate`, `setPragmaResultColumnNames`, `sqlite3JournalModename`.

Compile-time gates are pervasive: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_OS_*`, `SQLITE_THREADSAFE`, `SQLITE_ENABLE_PREUPDATE_HOOK`, etc.

### Dependencies and call relationships
- Heavy reliance on VDBE opcode generation (`sqlite3VdbeAddOp*`, labels/jumps, register allocation).
- Interacts with parser/schema/auth layers (`Parse`, `Table`, `Index`, `sqlite3AuthCheck`, `sqlite3ReadSchema`).
- Uses btree/pager/vfs subsystems (`sqlite3Btree*`, `sqlite3Pager*`, `sqlite3_file_control`, `sqlite3OsDl*`).
- Trigger/FK/check logic crosses modules (`sqlite3CodeRowTrigger`, `sqlite3FkCheck`, `sqlite3ExprReferencesUpdatedColumn`).

### Integration role in SQLite
- This is central write-path machinery: it translates SQL INSERT/UPSERT semantics into low-level bytecode with correctness guarantees for constraints, triggers, and FK behavior.
- It also exposes key API-level control planes:
  - `sqlite3_exec` for simple client execution.
  - Extension loading for runtime feature expansion.
  - PRAGMA runtime configuration/introspection that touches pager, schema, and connection flags.

### Risks / complexity hotspots
- Constraint ordering and conflict-policy interaction are subtle (especially UPSERT + REPLACE + triggers + FK).
- `bIdListInOrder` optimization explicitly warns false positives can corrupt DB; correctness depends on strict mapping logic.
- REPLACE-trigger recheck path copies conflict-check opcodes and is easy to regress.
- `xferOptimization` has many semantic guardrails; relaxing one can silently violate constraints/collations/default semantics.
- Extension loading is security-sensitive; guarded by `SQLITE_LoadExtension` flag, but misuse can enable arbitrary code loading.
- PRAGMA handlers mutate global/connection state (temp/data directories, safety flags, writable schema); transactional/state coupling is non-trivial.

### Study notes
- Read in call-chain order: `sqlite3Insert` -> `sqlite3GenerateConstraintChecks` -> `sqlite3CompleteInsertion`.
- Track register conventions (`regRowid`, `regData`, `aRegIdx`) while reading VDBE generation.
- For UPSERT behavior, focus on index iteration ordering and `OE_Update` branches.
- Treat `pragma.h` as generated source-of-truth for supported pragmas and result schemas.
- Chunk ends mid-`PRAGMA integrity_check` type-validation logic, so final validation branches continue beyond this excerpt.

### Chunk 21: `chunk-fac3f7ceeb0b-00021-of-00036`

## Chunk `chunk-fac3f7ceeb0b-00021-of-00036` — `sqlite3-binding.c` (partial)

### Purpose (what this chunk covers)
This slice spans three major SQLite internals inside the amalgamation:

1. Tail of `pragma.c`: runtime codegen for many `PRAGMA` commands (integrity checks, encoding, header cookies, WAL, optimize, memory/thread limits), plus eponymous pragma virtual-table support.
2. Core of `prepare.c`: schema loading/validation and SQL statement preparation (`sqlite3_prepare*`, reprepare path, schema-lock checks).
3. Early/mid `select.c`: SELECT AST utilities plus heavy codegen paths for DISTINCT/ORDER BY/sorter use, compound SELECT handling (`UNION/EXCEPT/INTERSECT`), flattening logic, and cursor renumbering/substitution machinery.

### Important symbols and behaviors
- PRAGMA execution/codegen:
  - `PragTyp_*` switch arms (e.g. `PragTyp_OPTIMIZE`, `PragTyp_WAL_CHECKPOINT`, `PragTyp_THREADS`, `PragTyp_ANALYSIS_LIMIT`).
  - `OP_*` VDBE op emission (`OP_SqlExec`, `OP_Checkpoint`, `OP_SetCookie`, `OP_ResultRow`, etc.).
  - `pragmaVtab*` (`Connect/BestIndex/Filter/Next/Column/...`) and `sqlite3PragmaVtabRegister()` expose pragmas as eponymous virtual tables.
- Prepare/schema path:
  - `corruptSchema()`, `sqlite3InitCallback()`, `sqlite3InitOne()`, `sqlite3Init()`, `sqlite3ReadSchema()`, `schemaIsValid()`.
  - `sqlite3Prepare()` + `sqlite3LockAndPrepare()` retry loop (`SQLITE_ERROR_RETRY`, one-shot schema reset on `SQLITE_SCHEMA`).
  - Public APIs: `sqlite3_prepare`, `sqlite3_prepare_v2/v3`, UTF-16 variants, and `sqlite3Reprepare()`.
- SELECT planning/codegen:
  - AST lifecycle: `sqlite3SelectNew/Delete`, `clearSelect`.
  - Join/ON/USING rewrites: `sqlite3ProcessJoin`, `sqlite3SetJoinExpr`, `unsetJoinExpr`.
  - Inner-loop and sorter pipeline: `selectInnerLoop`, `pushOntoSorter`, `generateSortTail`, `codeDistinct`, `fixDistinctOpenEph`.
  - Compound SELECT engines: `multiSelect`, `multiSelectOrderBy`, `generateOutputSubroutine`, recursive CTE path `generateWithRecursiveQuery`.
  - Flattening/substitution internals: `flattenSubquery`, `substExpr/substSelect`, cursor remapping (`renumberCursors`).

### Compile-time flags / configuration gates seen
- Feature gates: `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_PRAGMA`, `SQLITE_OMIT_UTF16`, `SQLITE_OMIT_WAL`, `SQLITE_OMIT_CTE`, `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_EXPLAIN`.
- Diagnostics/debug/test gates: `SQLITE_DEBUG`, `SQLITE_TEST`, `SQLITE_COVERAGE_TEST`, `SQLITE_ENABLE_SORTER_REFERENCES`, `SQLITE_ENABLE_COLUMN_METADATA`, `SQLITE_ENABLE_API_ARMOR`.
- Runtime flags influencing behavior: `SQLITE_Defensive`, `SQLITE_IgnoreChecks`, `DBFLAG_EncodingFixed`, `SQLITE_PREPARE_PERSISTENT`, `SQLITE_PREPARE_SAVESQL`.

### Dependencies and integration role
- Tight coupling with VDBE codegen (`sqlite3VdbeAddOp*`, opcode semantics).
- Uses parser/AST objects (`Parse`, `Select`, `Expr`, `SrcList`, `ExprList`) and btree/schema primitives.
- Bridges SQL surface to execution internals:
  - PRAGMA text -> VDBE op programs.
  - SQL text -> prepared VM with schema consistency guarantees.
  - SELECT syntax -> optimized bytecode (sorting, distinctness, merge/compound execution, flattening).

### Risks / sensitive areas
- Subtle correctness dependencies in flattening and join-tag propagation (`EP_OuterON`, `w.iJoin`) can cause semantic regressions.
- Compound SELECT ORDER BY merge and DISTINCT paths depend on exact `KeyInfo`/collation/permutation setup.
- PRAGMA writes to schema cookies and encoding are safety-sensitive; defensive mode handling (`schema_version` no-op) is critical.
- Reprepare/schema-lock handling is concurrency-sensitive; mistakes lead to stale-schema execution or false failures.
- Many paths are macro-gated; build-variant drift can hide bugs.

### Study notes (next passes)
- Trace one end-to-end path: `sqlite3_prepare_v3` -> `sqlite3LockAndPrepare` -> `sqlite3Prepare` -> `sqlite3RunParser` -> SELECT codegen.
- For SELECT performance behavior, focus on:
  - `selectInnerLoop` + `pushOntoSorter` + `generateSortTail`.
  - `multiSelectOrderBy` coroutine merge algorithm.
- For PRAGMA understanding, map each `PragTyp_*` arm to emitted opcodes and runtime side effects.
- Keep in mind this is an amalgamated vendor file; logical ownership is split across upstream `pragma.c`, `prepare.c`, and `select.c`.

### Chunk 22: `chunk-fac3f7ceeb0b-00022-of-00036`

## Chunk Notes: `sqlite3-binding.c` (partial amalgamation: `select.c` → `table.c` → `trigger.c` → `update.c`)

### Purpose
This chunk is a core planner/codegen region for `SELECT`, plus adjacent utility/API modules:
- Late-stage `SELECT` rewrites and optimizer passes (constant propagation, push-down, aggregate/min-max/count shortcuts, EXISTS-to-JOIN, coroutine/materialization decisions).
- Full `sqlite3Select()` pipeline orchestration (prep, rewrite, WHERE planning, aggregate codegen, sort/distinct handling, VDBE emission).
- Legacy result API wrappers (`sqlite3_get_table`/`sqlite3_free_table`).
- Trigger construction, validation, storage, and row-trigger bytecode generation.
- Beginning of `UPDATE` planning/codegen (column mapping, trigger/FK/index impact analysis).

### Important Symbols / Configuration
- Optimizer transforms:
  - `propagateConstants()`, `propagateConstantExprRewrite*()`
  - `pushDownWhereTerms()`, `pushDownWindowCheck()`
  - `disableUnusedSubqueryResultColumns()`
  - `countOfViewOptimization()`, `existsToJoin()`, `havingToWhere()`
- Select expansion/prep:
  - `convertCompoundSelectToSubquery()`, `selectExpander()`, `sqlite3SelectExpand()`, `sqlite3SelectPrep()`
  - CTE resolution: `searchWith()`, `resolveFromTermToCte()`, `sqlite3WithPush()`
- Aggregate path:
  - `minMaxQuery()`, `isSimpleCount()`
  - `analyzeAggFuncArgs()`, `updateAccumulator()`, `finalizeAggFunctions()`
- Trigger path:
  - `sqlite3BeginTrigger()`, `sqlite3FinishTrigger()`, `sqlite3CodeRowTrigger*()`, `getRowTrigger()`
- Update path:
  - `sqlite3Update()` setup, `updateFromSelect()`, index-change detectors
- Compile-time gates heavily shape behavior:
  - `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_OMIT_CTE`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_GET_TABLE`, `SQLITE_OMIT_VIRTUALTABLE`
  - `SQLITE_ALLOW_ROWID_IN_VIEW`, `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`
- Runtime optimizer toggles via `OptimizationEnabled/Disabled(...)` and `SQLITE_*` flags (e.g., `SQLITE_PropagateConst`, `SQLITE_PushDown`, `SQLITE_CountOfView`, `SQLITE_Coroutines`).

### Dependencies and Integration Role
- Deeply coupled to parser/analyzer structures: `Parse`, `Select`, `Expr`, `SrcList`, `AggInfo`, `Trigger`, `Table`, `Index`.
- Emits VM ops through VDBE APIs (`sqlite3VdbeAddOp*`) and delegates planning to `sqlite3WhereBegin/End`.
- This region is the bridge between SQL AST and executable bytecode:
  - Rewrites AST for legality/performance.
  - Preserves semantic edge-cases (affinity/collation/join-side correctness).
  - Chooses execution strategy (flatten, materialize, coroutine, one-pass/multi-pass loops).

### Risks / Correctness Hotspots
- Affinity/collation-sensitive rewrites:
  - Constant propagation avoids unsafe substitutions (`EP_FixedCol`, blob/text affinity guards).
  - Compound `ORDER BY ... COLLATE` rewrite prevents merge-sort collation mismatch bugs.
- Join semantics:
  - ON-clause right-reference checks (`sqlite3SelectCheckOnClauses`) guard invalid cross-side references.
  - Push-down has many explicit restrictions to prevent LEFT/RIGHT/FULL join regressions.
- Window and recursive CTE constraints:
  - Push-down blocked for unsafe window-partition or recursive contexts.
- Trigger side-effects:
  - BEFORE triggers may mutate/delete target row; update path explicitly re-reads and rechecks.
- Optimization safety:
  - `count(*)` and count-of-view shortcuts are conservative; false positives would be correctness-critical.

### Study Notes
- Read order that matches execution lifecycle:
  1. `sqlite3SelectPrep()` path (`sqlite3SelectExpand`, name/type resolution).
  2. `sqlite3Select()` milestone comments (`tag-select-0100` ... `1000`) as roadmap.
  3. Aggregate helpers (`minMaxQuery`, accumulator/reset/finalize).
  4. Subquery strategy (`pushDownWhereTerms`, coroutine/materialize decisions).
  5. Trigger compile/execute path, then `sqlite3Update()` interactions.
- Key invariant to track: many rewrites annotate expressions (`EP_*`, `SF_*`) instead of textual substitution; codegen later interprets those flags for semantic correctness.

### Chunk 23: `chunk-fac3f7ceeb0b-00023-of-00036`

## Chunk Notes: `sqlite3-binding.c` (partial amalgamation slice)

### Scope in this chunk
This slice spans multiple embedded SQLite source regions inside the amalgamated file:
- tail of virtual-table UPDATE code (`update.c`),
- full UPSERT handling core (`upsert.c`),
- VACUUM command implementation (`vacuum.c`),
- virtual table framework internals (`vtab.c`),
- planner structs/flags (`whereInt.h`),
- major WHERE codegen paths (`wherecode.c`),
- beginning of WHERE expression analysis (`whereexpr.c`).

### Purpose and integration role
- This is core engine plumbing between parser/optimizer and VDBE bytecode generation.
- It defines how SQLite:
  - resolves/confirms UPSERT conflict targets,
  - executes VACUUM/VACUUM INTO safely,
  - registers/calls virtual table modules and transactions,
  - models WHERE planning state (`WhereLoop`, `WhereLevel`, `WhereTerm`, `WhereInfo`),
  - emits execution bytecode for index scans, IN-loops, OR-optimization, LEFT/RIGHT join handling, Bloom filter usage, and EQP text.

### Important symbols, flags, and configuration
- Compile-time gates:
  - `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_UPSERT`, `SQLITE_OMIT_VACUUM`, `SQLITE_OMIT_ATTACH`,
  - optional behavior/features: `SQLITE_ENABLE_API_ARMOR`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_OMIT_LIKE_OPTIMIZATION`.
- Key structs:
  - `Upsert`, `VtabCtx`, `Module`, `VTable`,
  - `WhereInfo`, `WhereLoop`, `WhereLevel`, `WhereTerm`, `WhereClause`.
- Key planner/loop flags:
  - `WO_*` operator masks, `TERM_*` term metadata, `WHERE_*` loop strategy flags.
- Key VM ops seen:
  - `OP_VUpdate`, `OP_VFilter`, `OP_VNext`, `OP_Seek*`, `OP_Idx*`, `OP_Filter/OP_FilterAdd`, `OP_Explain`, `OP_Vacuum`.

### Dependencies and coupling
- Heavy dependency on internal subsystems:
  - parser/name resolution (`Parse`, `Expr`, `SrcList`, `sqlite3ResolveExpr*`),
  - schema/index metadata (`Table`, `Index`, PK helpers),
  - VDBE builder (`sqlite3VdbeAddOp*`, `sqlite3ExprCode*`),
  - btree/pager layers (`sqlite3Btree*`, `sqlite3Pager*`) for VACUUM,
  - virtual table module callbacks (`xCreate/xConnect/xBestIndex/xFilter/xUpdate/xSync/...`).
- Strong cross-module invariants:
  - join semantics bits (`EP_OuterON`, join masks),
  - one-pass/ephemeral-table behavior,
  - term disablement rules to avoid wrong-result optimizations.

### Notable risks and correctness hotspots
- UPSERT:
  - conflict-target/index matching is strict; duplicate ON CONFLICT clauses can be silently marked `isDup`, which may hide logical redundancy.
- VACUUM:
  - temporarily toggles defensive/constraint-related DB flags; restoration paths are critical.
  - executes SQL reconstructed from `sqlite_schema` with filtering (`CRE`/`INS`) to reduce injection-from-corruption risk.
- Virtual tables:
  - lifecycle/refcount correctness (`sqlite3VtabLock/Unlock`, deferred disconnect list) is easy to break.
  - constructor contract enforcement (`sqlite3_declare_vtab` must run) is strict.
- WHERE codegen:
  - aggressive term disabling, transitive constraints, OR-flattening, LIKE range rewrites, and RIGHT/LEFT join deferrals are high-risk logic areas for subtle wrong-result bugs.
  - many optimizations are guarded by exact flags; changing one path can invalidate assumptions elsewhere.

### Study notes
- Read in this order for comprehension:
  1. `whereInt.h` data model and flags,
  2. `whereexpr.c` term classification/transforms,
  3. `wherecode.c` loop code emission by strategy.
- For virtual table behavior, track call chains:
  - module registration (`create_module*`) -> constructor (`xConnect/xCreate`) -> transaction hooks (`xBegin/xSync/xCommit/xRollback`) -> teardown.
- For UPSERT, focus on:
  - `sqlite3UpsertAnalyzeTarget()` (constraint/index matching),
  - `sqlite3UpsertDoUpdate()` (conflict-row lookup + UPDATE path).

### Chunk 24: `chunk-fac3f7ceeb0b-00024-of-00036`

## Chunk `chunk-fac3f7ceeb0b-00024-of-00036` (`sqlite3-binding.c`)

### Purpose
This chunk spans the end of SQLite `whereexpr.c` and early/mid `where.c` logic inside the amalgamation. It covers:
- WHERE-term analysis and rewrite (`exprAnalyze`) to derive indexable constraints and virtual terms.
- Expression/table-usage masking (`sqlite3WhereExprUsage*`) for dependency tracking.
- Conversion of parsed WHERE terms into candidate access paths (`WhereLoop`) for b-tree tables and virtual tables.
- Cost/selectivity estimation (including `STAT4`) and path pruning/selection in the planner.

### Important symbols and configuration
- Core analyzers: `exprSelectUsage`, `exprMightBeIndexed*`, `exprAnalyze`, `sqlite3WhereExprAnalyze`.
- WHERE-clause structures: `WhereClause`, `WhereTerm`, `WhereMaskSet`.
- Loop/path planner: `whereLoopAddBtree*`, `whereLoopAddVirtual*`, `whereLoopAddOr`, `wherePathSolver`.
- Cost helpers: `whereRangeScanEst`, `whereEqualScanEst`, `whereInScanEst`, `whereSortingCost`.
- Virtual table bridge: `allocateIndexInfo`, `vtabBestIndex`, `sqlite3_vtab_collation`, `sqlite3_vtab_in`, `sqlite3_vtab_rhs_value`.
- Compile-time/feature gates seen here:
  - `SQLITE_OMIT_*` (BETWEEN/LIKE/OR/VIRTUALTABLE/AUTOMATIC_INDEX/WINDOWFUNC)
  - `SQLITE_ENABLE_STAT4`
  - `SQLITE_ENABLE_STMT_SCANSTATUS`
  - `SQLITE_BloomFilter`, `SQLITE_BloomPulldown`, `SQLITE_SkipScan`, `SQLITE_StarQuery`, `SQLITE_OrderByIdxJoin`
  - tracing/debug blocks (`WHERETRACE_ENABLED`, `SQLITE_DEBUG`).

### Dependencies and integration role
- Integrates parser AST (`Expr`, `Select`, `ExprList`) with planner internals (`WhereInfo`, `WhereLoop`, `WherePath`).
- Emits metadata that later drives VDBE codegen (`OP_OpenAutoindex`, `OP_FilterAdd`, `OP_IdxInsert`, `OP_Copy` rewrites, etc.).
- Enforces join semantics correctness (LEFT/RIGHT join ON-term restrictions) while still extracting optimizable predicates.
- Connects core planner with virtual table API (`xBestIndex`) including LIMIT/OFFSET/order propagation.

### Risks and sensitive areas
- Correctness risk around outer-join constraints (`EP_OuterON`/`EP_InnerON`) and term commutation/virtualization.
- Heuristic-heavy costing (auto-index, skip-scan, bloom filter, star-query adjustments) can regress plan quality on edge workloads.
- Virtual table planning contract is brittle: malformed `xBestIndex` outputs trigger planner errors; IN/LIMIT interactions require retries.
- Memory-lifecycle complexity (`TERM_DYNAMIC`, `whereLoopXfer`, `freeIndexInfo`, parser cleanup callbacks) is easy to break in refactors.
- Behavior diverges significantly by compile-time flags, complicating reproducibility across builds.

### Study notes
- Read flow in this order: `exprAnalyze` → `sqlite3WhereExprAnalyze` → `whereLoopAddBtree/Virtual/Or` → `wherePathSolver`.
- Track invariants in comments/tags (e.g., `tag-20220128a`, `tag-20230504-1`, join compatibility notes) because many rewrites depend on them.
- For performance investigations, focus first on `whereRangeScanEst`/`STAT4` paths and `whereLoopInsert` pruning decisions.
- For vtab issues, inspect `allocateIndexInfo` term mapping and `whereLoopAddVirtualOne` constraint usability/omit handling.

### Chunk 25: `chunk-fac3f7ceeb0b-00025-of-00036`

## Chunk Notes: `sqlite3-binding.c` (amalgamated SQLite core, partial)

### 1) Query Planner + WHERE Codegen (`where.c` segment)
- **Purpose**: Finalize join/path selection and emit VDBE loop code for `WHERE` processing (`sqlite3WhereBegin()` / `sqlite3WhereEnd()`).
- **Important symbols/config**:
  - Planning heuristics: `whereInterstageHeuristic`, `whereShortCut`, `whereOmitNoopJoin`, `whereCheckIfBloomFilterIsUseful`.
  - Path/ordering/distinct handling: `wherePathSolver`, `wherePathSatisfiesOrderBy`, `WHERE_WANT_DISTINCT`, `WHERE_DISTINCTBY`, `WHERE_SORTBYGROUP`.
  - Codegen entry/exit: `sqlite3WhereBegin`, `sqlite3WhereEnd`.
  - Feature flags: `WHERETRACE_ENABLED`, `SQLITE_ENABLE_STAT4`, `SQLITE_BloomFilter`, `SQLITE_OmitNoopJoin`, `SQLITE_ReverseOrder`.
- **Dependencies**: `Parse`, `WhereInfo`, `WhereLoop`, `WhereLevel`, `SrcList`, `Expr/ExprList`, `Table/Index`, `Vdbe` op emitters (`OP_OpenRead`, `OP_OpenWrite`, `OP_Next`, `OP_Seek*`, etc.).
- **Integration role**: Core bridge from AST/planner metadata to executable VM loops for `SELECT`/`UPDATE`/`DELETE`, including one-pass decisions and join semantics (LEFT/RIGHT JOIN handling).
- **Risks**:
  - High semantic coupling: small changes can silently alter plan quality or correctness.
  - Bitmask-driven limits (`BMS`/join term limits, ORDER BY term limits).
  - Heuristic regressions (interstage disabling, noop-join omission, bloom filter enabling).
  - Opcode rewrite pass in `sqlite3WhereEnd()` is fragile if index-coverage assumptions are wrong.
- **Study notes**:
  - Trace data flow: `whereLoopAddAll` → `wherePathSolver` (1st pass) → optional interstage heuristic → `wherePathSolver` (ORDER BY-aware pass) → loop/code emission.
  - Focus on when flags mutate (`wsFlags`, `wctrlFlags`, `eDistinct`, `revMask`), especially around RIGHT JOIN and covering-index rewrites.

### 2) Window Functions + Rewrite Engine (`window.c` segment)
- **Purpose**: Rewrite window queries and generate VM logic for window frame execution.
- **Important symbols/config**:
  - Built-ins: `row_number`, `rank`, `dense_rank`, `percent_rank`, `cume_dist`, `ntile`, `lead`, `lag`, `first_value`, `last_value`, `nth_value`.
  - Registration: `sqlite3WindowFunctions` (`WINDOWFUNCALL`, `WINDOWFUNCNOOP`, `WINDOWFUNCX`).
  - Rewrite/normalization: `sqlite3WindowRewrite`, `sqlite3WindowUpdate`, `sqlite3WindowChain`, `sqlite3WindowCompare`.
  - Runtime codegen: `sqlite3WindowCodeInit`, `sqlite3WindowCodeStep`, helpers `windowAggStep`, `windowAggFinal`, `windowCodeOp`, `windowCodeRangeTest`.
  - Guard: `#ifndef SQLITE_OMIT_WINDOWFUNC`.
- **Dependencies**: `Select`, `Window`, `Expr/ExprList`, function metadata (`FuncDef`), `Vdbe` op stream, temporary ephemeral cursors/tables.
- **Integration role**: Converts SQL window syntax into a subquery + buffering plan, then computes per-row window results via aggregate API or inline VM logic.
- **Risks**:
  - Very stateful frame/cursor choreography (`start/current/end`), prone to off-by-one and peer-boundary bugs.
  - Memory/perf sensitivity for partition buffering and EXCLUDE modes.
  - Frame coercion/validation paths can change SQL-visible behavior (intentional but subtle).
- **Study notes**:
  - Start from top comment (“SELECT REWRITING”) and map to `sqlite3WindowRewrite`.
  - Then follow `sqlite3WindowCodeInit` → `sqlite3WindowCodeStep` control paths for `ROWS`/`GROUPS`/`RANGE` and `<expr> PRECEDING/FOLLOWING` variants.

### 3) Parser Engine (generated `parse.c` segment, beginning)
- **Purpose**: Lemon-generated LR parser tables and parser runtime scaffolding for SQL syntax.
- **Important symbols/config**:
  - Parser helpers: `parserSyntaxError`, `disableLookaside`, `parserDoubleLinkSelect`, `tokenExpr`.
  - Generated constants/tables: token IDs (`TK_*`), `yy_action`, `yy_lookahead`, `yy_shift_ofst`, `yy_reduce_ofst`, `yy_default`, fallback map `yyFallback`.
  - Compile controls: `YYNOERRORRECOVERY`, `YYSTACKDEPTH`, `YYFALLBACK`, `sqlite3Parser_ENGINEALWAYSONSTACK`.
- **Dependencies**: tokenizer token stream, Lemon parser runtime, parse-time AST builders (`Expr`, `Select`, `Window`, etc.).
- **Integration role**: Front door from SQL text to AST; downstream planner/codegen behavior depends on parse-tree shape built here.
- **Risks**:
  - This is generated code; manual edits are brittle and should be done in `parse.y`.
  - Table corruption or token-ID drift causes catastrophic parse failures.
- **Study notes**:
  - Treat this section as generated artifact; inspect grammar intent in `parse.y` when behavior questions arise.
  - Use token/fallback tables to debug keyword-vs-identifier edge cases.

### Chunk 26: `chunk-fac3f7ceeb0b-00026-of-00036`

### Chunk Notes: `sqlite3-binding.c` (parser + tokenizer + init/config paths)

**Purpose**
- This chunk is the core SQL front-end pipeline of SQLite’s amalgamation: Lemon-generated parser tables/actions (`parse.c`), lexical scanning (`tokenize.c` + generated `keywordhash.h`), statement-completeness checker (`complete.c`), and part of core library init/config/connection APIs (`main.c`).
- It converts SQL text into parse actions and AST structures, runs semantic handlers (`sqlite3CreateIndex`, `sqlite3SelectNew`, `sqlite3Insert`, etc.), and drives execution setup/teardown.

**Important symbols/configuration**
- Parser internals: `sqlite3Parser()`, `yy_find_shift_action`, `yy_reduce`, `yy_destructor`, `yyGrowStack`, `sqlite3ParserInit/Alloc/Free/Finalize`.
- Grammar coverage shown in rule arrays (`yyRuleName`, `yyRuleInfoLhs`, `yyRuleInfoNRhs`) including modern SQL features: CTE/materialization, window functions, `RETURNING`, UPSERT, generated columns, `STRICT`, `WITHOUT ROWID`.
- Tokenization: `sqlite3GetToken`, `aiClass[]`, `IdChar`, `sqlite3KeywordCode`, `keywordCode`, with generated hash tables (`aKWHash`, `aKWNext`, `aKWCode`).
- Parse entrypoint: `sqlite3RunParser(Parse*, const char*)`.
- Optional features via macros: `YYGROWABLESTACK`, `YYCOVERAGE`, `YYTRACKMAXSTACKDEPTH`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_ENABLE_NORMALIZE`, `SQLITE_OMIT_COMPLETE`, `SQLITE_ASCII`/`SQLITE_EBCDIC`, `sqlite3Parser_ENGINEALWAYSONSTACK`.
- Main init/config APIs: `sqlite3_initialize`, `sqlite3_shutdown`, `sqlite3_config`, `sqlite3_db_config`, builtin extension initializer array (`sqlite3BuiltinExtensions`).

**Dependencies**
- Heavy dependency on internal SQLite subsystems: AST memory management (`sqlite3ExprDelete`, `sqlite3SelectDelete`), schema/DDL/DML builders, VDBE setup, pager/btree, mutex/malloc/global config.
- `keywordhash.h` is auto-generated by `tool/mkkeywordhash.c`; parser sections are generated from Lemon grammar, not hand-written.

**Integration role**
- This chunk is the boundary between raw SQL text and internal execution objects.
- In this vendored context (`go-sqlite3` amalgamation), it is a foundational upstream payload; higher layers depend on its ABI/behavior rather than editing it directly.
- `sqlite3RunParser` orchestrates tokenization + parser invocation + error reporting + cleanup, then hands off to execution/planner layers.

**Risks**
- Generated sections are brittle to manual edits; changes should be made in upstream grammar/generators, then regenerated.
- Keyword/fallback/window disambiguation (`WINDOW`/`OVER`/`FILTER`) is subtle; incorrect tweaks can silently change valid SQL interpretation.
- Tokenizer rules around numeric literals, blob literals, comments, and variable tokens can affect compatibility and security posture.
- Compile-time flags materially change behavior and grammar surface; downstream assumptions may break across build variants.

**Study notes**
- Trace flow to understand parsing lifecycle: `sqlite3RunParser` -> `sqlite3GetToken`/keyword classify -> `sqlite3Parser` shift/reduce -> semantic action calls.
- For SQL feature behavior, inspect specific reduce cases (e.g., UPSERT, window frame assembly, `RETURNING`) in `yy_reduce`.
- For debugging parse errors, follow `yy_syntax_error`, `sqlite3ErrorMsg`, and token class dispatch in `sqlite3GetToken`.
- Treat this chunk as upstream-generated core logic; prefer behavioral tests over direct refactors.

### Chunk 27: `chunk-fac3f7ceeb0b-00027-of-00036`

## `sqlite3-binding.c` (chunk `fac3f7ceeb0b-00027-of-00036`)

### Purpose in this chunk
Covers core SQLite connection lifecycle and API surface in the amalgamation, then transitions into unlock-notify and FTS3 internals:
- DB close/zombie cleanup, rollback, busy/progress/interrupt handlers.
- User-defined functions/collations/hooks/URI parsing/open path/error reporting.
- Test-control and filename/URI helper APIs.
- Start of `notify.c` (`SQLITE_ENABLE_UNLOCK_NOTIFY`) and `fts3.c`/`fts3Int.h` (`SQLITE_ENABLE_FTS3/FTS4`) with FTS data format and core structs.

### Important symbols and configuration
- Connection lifecycle: `sqlite3_close`, `sqlite3_close_v2`, `sqlite3LeaveMutexAndCloseZombie`, `sqlite3RollbackAll`.
- Busy/interrupt: `sqlite3_busy_handler`, `sqlite3_busy_timeout`, `sqlite3InvokeBusyHandler`, `sqlite3_interrupt`, `sqlite3_is_interrupted`.
- Function/collation registration: `sqlite3CreateFunc`, `createFunctionApi`, `sqlite3_create_function*`, `createCollation`, `sqlite3_create_collation*`.
- Open/URI path: `sqlite3ParseUri`, `openDatabase`, `sqlite3_open*`, URI helpers (`sqlite3_uri_parameter`, `sqlite3_create_filename`, etc.).
- WAL/snapshots/hooks: `sqlite3_wal_*`, `sqlite3_snapshot_*`, commit/update/rollback/autovacuum hooks.
- Limits/errors: `aHardLimit`, `sqlite3_limit`, `sqlite3_errmsg*`, `sqlite3_errcode`, `sqlite3_errstr`.
- Compile-time gates heavily alter behavior:
  - `SQLITE_ENABLE_API_ARMOR`, `SQLITE_OMIT_WAL`, `SQLITE_ENABLE_SETLK_TIMEOUT`
  - `SQLITE_ENABLE_UNLOCK_NOTIFY`, `SQLITE_ENABLE_FTS3`, `SQLITE_ENABLE_FTS4`
  - `SQLITE_OMIT_UTF16`, `SQLITE_DQS`, `SQLITE_TEMP_STORE`, many `SQLITE_DEFAULT_*`.

### Dependencies and coupling
- Tight coupling to internal subsystems: btree/pager/vfs/vdbe/schema/hash/extension loading.
- Uses SQLite global config (`sqlite3GlobalConfig`) for mutexing, URI policy, extension and logging hooks.
- `notify.c` relies on process-global blocked-connection list protected by `SQLITE_MUTEX_STATIC_MAIN`.
- FTS3 section depends on virtual table subsystem and tokenizer/hash abstractions (`fts3_tokenizer.h`, `fts3_hash.h`).

### Integration role in this repository
- This is vendored upstream SQLite amalgamation inside `mattn/go-sqlite3`.
- It is the low-level implementation backing Go driver behavior for open/close, busy handling, hooks, WAL, and FTS features used by higher layers (e.g., container tooling relying on SQLite through Go bindings).

### Risks and edge cases
- Close semantics are subtle: `sqlite3_close()` may return `SQLITE_BUSY`; `close_v2()` zombifies and defers final free.
- URI parsing has security/compatibility branches (`authority`, `%00`, `mode`/`cache` constraints).
- Function/collation replacement blocked by active VMs (`SQLITE_BUSY`), causing runtime surprises.
- Hook callbacks and destructors must remain ownership-safe; callback ordering matters.
- Unlock-notify uses global linked-list state; deadlock detection exists but misuse can still stall apps.
- FTS3 internals are corruption-sensitive; many paths assume encoded doclist/varint invariants.

### Study notes
- Trace call flow for open/close first: `sqlite3_open_v2 -> openDatabase -> sqlite3ParseUri` and `sqlite3_close_v2 -> sqlite3Close -> sqlite3LeaveMutexAndCloseZombie`.
- Map compile-time flags actually enabled in this build; many APIs are conditional.
- For FTS work, start with `fts3Int.h` structs (`Fts3Table`, `Fts3Cursor`, `Fts3Expr`) and varint/doclist comments—they define most downstream behavior.
- Treat this file as generated/vendor code: patch minimally and prefer upstream-aligned changes.

### Chunk 28: `chunk-fac3f7ceeb0b-00028-of-00036`

## Chunk Notes: `sqlite3-binding.c` (FTS3/FTS4 core + aux/tokenizer modules)

### Purpose
This chunk is the heart of SQLite FTS3/FTS4 query execution and tokenizer plumbing inside the vendored amalgamation. It covers:
- Doclist/poslist merge logic (`OR`, phrase distance, NEAR handling, deferred-token evaluation).
- FTS virtual table methods (`xFilter`, `xNext`, `xColumn`, transaction/savepoint hooks, integrity, rename).
- FTS module/function registration (`fts3`, `fts4`, `fts4aux`, `fts3tokenize`, overloaded `snippet/offsets/matchinfo/optimize`).
- MATCH parser implementation (`fts3_expr.c`) and expression-tree balancing.
- Tokenizer infrastructure (`fts3_tokenizer.c`, `simple`, `porter`) and hash table backend.
- Start of write-path definitions (`fts3_write.c` structs/constants).

### Important symbols/configuration
- Doclist encoding/merge:
  - `fts3GetDeltaVarint3`, `fts3PutDeltaVarint3`, `DOCID_CMP`
  - `fts3DoclistOrMerge`, `fts3DoclistPhraseMerge`, `sqlite3Fts3DoclistNext/Prev`
- Query runtime:
  - `fts3TermSelect*`, `fts3Eval*` family (`Start`, `NextRow`, `TestDeferred`, `NearTest`, `PhraseStats`, etc.)
  - Deferred-token selection heuristic: `fts3EvalTokenCosts`, `fts3EvalSelectDeferred`
- Vtab interface:
  - `fts3FilterMethod`, `fts3NextMethod`, `fts3ColumnMethod`, `fts3RowidMethod`, `fts3SyncMethod`, savepoint/rollback handlers
- Registration/init:
  - `sqlite3Fts3Init`, `fts3Module`, tokenizer hash (`hashDestroy`)
- Parser:
  - `sqlite3Fts3ExprParse`, `fts3ExprParse`, `fts3ExprBalance`, `fts3ExprCheckDepth`
  - Syntax switch via `sqlite3_fts3_enable_parentheses` and `SQLITE_ENABLE_FTS3_PARENTHESIS`
- Build flags seen:
  - `SQLITE_ENABLE_FTS3`, `SQLITE_CORE`, `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_ENABLE_ICU`, `SQLITE_TEST`
- Tokenizer exposure/security:
  - `fts3TokenizerEnabled()` gate for pointer-based `fts3_tokenizer()` access

### Dependencies and integration role
- Tight coupling to SQLite core APIs (`sqlite3_prepare_v3`, `sqlite3_step`, `sqlite3_db_config`, vtab/module APIs, varint helpers).
- Depends on other FTS internals not fully in chunk (`fts3Poslist*`, `sqlite3Fts3Msr*`, pending-term flush/merge paths).
- Integrates read-path (query evaluation), metadata/introspection (`fts4aux`), and tokenizer tooling into one runtime.

### Risks / sharp edges
- Memory ownership is intricate (many malloc/free handoffs in merges and deferred lists); easy leak/UAF surface if modified.
- Delta-varint + ascending/descending docid handling is correctness-critical; sign/direction mistakes silently corrupt match results.
- Deferred-token optimization trades correctness complexity for performance; bugs can appear in NEAR/OR combinations.
- Pointer blob tokenizer APIs are sensitive; guarded, but still a security-relevant surface.
- Parser behavior changes with compile flags (legacy vs parenthesized syntax), so tests must cover both modes when enabled.

### Study notes
- Best trace for query flow: `xFilter -> fts3EvalStart -> fts3EvalNext/fts3EvalNextRow -> sqlite3Fts3EvalTestDeferred`.
- For ranking/snippets correctness, focus on `fts3EvalNearTest`, `fts3EvalDeferredPhrase`, and `sqlite3Fts3EvalPhrasePoslist`.
- For tokenizer behavior/debugging, inspect `fts3_tokenizer.c` (`fts3_tokenizer`, `fts3tokenize` vtab) plus `simple`/`porter` implementations.
- This chunk begins `fts3_write.c` with core constants/structs; write/merge execution details continue in later chunks.

### Chunk 29: `chunk-fac3f7ceeb0b-00029-of-00036`

## `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `fac3f7ceeb0b-00029-of-00036`)

### Purpose
This chunk covers core FTS3/FTS4 write-path and maintenance logic plus snippet/matchinfo/unicode tokenizer internals inside the SQLite amalgamation:
- Statement preparation/binding cache for FTS shadow-table SQL.
- Index mutation pipeline (insert/delete/update, pending terms, flush, merge, incremental merge, optimize/rebuild/integrity-check).
- Segment reader/writer machinery for `%_segments` and `%_segdir`.
- Query-time helpers for `snippet()`, `offsets()`, and `matchinfo()`.
- Start of Unicode tokenizer and Unicode classification table.

### Important symbols / configuration
- SQL statement dispatch: `fts3SqlStmt()`, `fts3SqlExec()`, `azSql[]` (mapped by `SQL_*` enum IDs).
- Shadow tables: `%_content`, `%_segments`, `%_segdir`, `%_docsize`, `%_stat`.
- Level mapping: `getAbsoluteLevel()` using `FTS3_SEGDIR_MAXLEVEL` (1024-level blocks per langid/index).
- Pending-term path: `fts3PendingTermsAdd*`, `sqlite3Fts3PendingTermsFlush()`.
- Segment IO/readers: `sqlite3Fts3ReadBlock()`, `Fts3SegReader*`, `sqlite3Fts3SegReaderStep()`.
- Merge ops: `fts3SegmentMerge()`, `sqlite3Fts3Incrmerge()`, hint storage via `%_stat` (`FTS_STAT_INCRMERGEHINT`).
- Maintenance commands via special insert: `"optimize"`, `"rebuild"`, `"integrity-check"`, `"merge=A,B"`, `"automerge=X"`, `"flush"`.
- Snippet/matchinfo flags: `FTS3_MATCHINFO_*` (`p,c,n,a,l,s,x,y,b`), default `"pcx"`.
- Unicode tokenizer options: `remove_diacritics=0|1|2`, `tokenchars=...`, `separators=...`.

### Dependencies
- Heavy use of SQLite C APIs: prepared statements, blob I/O (`sqlite3_blob_*`), tokenizer module callbacks, varint encode/decode helpers.
- Relies on FTS internal structs/functions (`Fts3Table`, `Fts3Expr`, `Fts3MultiSegReader`, hash/doclist utilities, deferred-token evaluation).
- Conditional compilation gates behavior (`SQLITE_ENABLE_FTS3/FTS4`, `SQLITE_DISABLE_FTS3_UNICODE`, debug/test blocks).

### Integration role
- This is the operational core of FTS3/FTS4 index lifecycle:
  - `xUpdate` calls update shadow tables, pending terms, docsize/stat totals.
  - Pending terms flush into segments, then segment merge/promote/incremental merge maintain index shape.
  - Query-side functions (`snippet`, `offsets`, `matchinfo`) consume phrase/doclist state from the same segment infrastructure.
  - Unicode tokenizer module plugs into tokenizer interface used by both indexing and query highlighting/stats.

### Risks / sharp edges
- Corruption-sensitive paths: many `FTS_CORRUPT_VTAB` checks on varints, doclists, term ordering, segment boundaries.
- Locking sensitivity: explicit shared-cache write-lock acquisition (`fts3Writelock`) to avoid commit-time lock failures.
- Complex incremental-merge state: appendable-segment markers, negative leaf-data signaling, hint blob push/pop; easy to break if invariants drift.
- Memory pressure points: repeated realloc/grow buffers in pending lists, segment/node writers, snippet/matchinfo buffers.
- Ordering assumptions are strict (term monotonicity/docid deltas); violations can silently cascade into bad merges or wrong query stats.

### Study notes
- Best entry flow to trace: `sqlite3Fts3UpdateMethod()` → `fts3InsertData()/fts3DeleteByRowid()` → pending terms → `sqlite3Fts3PendingTermsFlush()`.
- For merge behavior, trace `fts3SegmentMerge()` and `sqlite3Fts3Incrmerge()` side-by-side; they share reader/writer primitives but differ in output allocation and truncation/chomp logic.
- For query diagnostics, compare how `snippet()`, `offsets()`, and `matchinfo()` each consume phrase poslists; same raw data, different aggregation/output contracts.
- Unicode tokenizer behavior is partly data-driven (`sqlite3FtsUnicodeIsalnum()` table); normalization and exception rules are critical for token consistency across index/query phases.

### Chunk 30: `chunk-fac3f7ceeb0b-00030-of-00036`

## Chunk `chunk-fac3f7ceeb0b-00030-of-00036` Research Notes

### 1) FTS Unicode tail (`fts3_unicode2.c` end)
- **Purpose:** Final part of FTS3/FTS4 Unicode normalization utilities used for token folding/search matching.
- **Important symbols:**
  - `remove_diacritic(int c, int bComplex)`: maps accented lowercase codepoints to base ASCII letter when possible.
  - `sqlite3FtsUnicodeIsdiacritic(int c)`: checks combining diacritic range.
  - `sqlite3FtsUnicodeFold(int c, int eRemoveDiacritic)`: uppercase-to-lowercase folding + optional diacritic stripping.
- **Implementation pattern:** large static lookup tables + binary search for fast codepoint mapping.
- **Config gates:** compiled only with `SQLITE_ENABLE_FTS3` or `SQLITE_ENABLE_FTS4`, and not `SQLITE_DISABLE_FTS3_UNICODE`.
- **Risk notes:** behavior for uppercase diacritic stripping is explicitly “undefined”; correctness relies on table integrity and assumptions via `assert()`.

### 2) `json.c` core: JSON/JSON5/JSONB engine
- **Purpose:** Core JSON subsystem in SQLite, including text JSON parsing, JSON5 extensions, binary JSONB encoding/decoding, mutation, validation, and SQL function frontends.
- **Key types/symbols:**
  - JSONB type tags: `JSONB_NULL..JSONB_OBJECT`.
  - `JsonParse`, `JsonString`, `JsonCache`.
  - Parsing/encoding: `jsonTranslateTextToBlob()`, `jsonConvertTextToBlob()`, `jsonTranslateBlobToText()`, `jsonTranslateBlobToPrettyText()`.
  - Validation: `jsonbPayloadSize()`, `jsonbValidityCheck()`, `jsonValidFunc()`, `jsonErrorFunc()`.
  - Path/edit: `jsonLookupStep()`, `jsonBlobEdit()`, `jsonInsertIntoBlob()`, `jsonRemoveFunc()`, `jsonSetFunc()`.
  - Merge patch: `jsonMergePatch()` (RFC 7396 behavior).
- **Configuration/flags:**
  - `#ifndef SQLITE_OMIT_JSON`
  - `JSON_MAX_DEPTH` from `SQLITE_JSON_MAX_DEPTH` (default 1000)
  - `SQLITE_BUG_COMPATIBLE_20250510` affects `\0` escape behavior in JSON5 parsing.
  - `JSON_BLOB`, `JSON_JSON`, `JSON_SQL`, `JSON_ISSET`, `JSON_ABPATH` control function behavior.
- **Dependencies:** deep usage of SQLite internals (`sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_get/set_auxdata`, `sqlite3DbMalloc*`, RCStr APIs, virtual table APIs).
- **Integration role:** this chunk contains the core runtime implementation and function registration path via `sqlite3RegisterJsonFunctions()`.

### 3) JSON SQL surface + virtual tables
- **Scalar/aggregate functions registered:** `json`, `jsonb`, `json_extract`, `json_set`, `json_insert`, `json_replace`, `json_patch`, `json_valid`, `json_type`, `json_pretty`, `json_quote`, plus `json_group_array/object` and JSONB variants.
- **Virtual table support (`json_each` / `json_tree` / JSONB variants):**
  - Cursor/state types: `JsonEachCursor`, `JsonParent`, `JsonEachConnection`.
  - Module entrypoints: `jsonEachConnect/Open/Filter/Next/Column/BestIndex` and `jsonEachModule`.
  - Path walking and projection are done over JSONB parse blobs.
- **Risk notes:**
  - Mixed text/BLOB semantics are intentionally backward-compatible (BLOB can fall back to text interpretation in some paths).
  - Superficial JSONB validation (`jsonArgIsJsonb`) can accept blobs later found malformed in deeper traversal.
  - Many error paths depend on careful `oom`/`eErr` state transitions.

### 4) `rtree.c` beginning (partial)
- **Purpose in this chunk:** starts R-Tree/R*-Tree virtual table implementation and low-level node encoding/decoding.
- **Important symbols shown:**
  - Core structs: `Rtree`, `RtreeNode`, `RtreeCursor`, `RtreeCell`, `RtreeConstraint`, `RtreeSearchPoint`.
  - Node I/O and lifecycle: `nodeAcquire()`, `nodeWrite()`, `nodeRelease()`, hash table helpers.
  - Serialization helpers: `readInt16/readCoord/readInt64`, `writeInt16/writeCoord/writeInt64`.
  - Query queue primitives: `rtreeSearchPoint*`, priority queue logic, constraint checks.
- **Configuration gates/macros:**
  - Enabled under `SQLITE_ENABLE_RTREE` and virtual table support.
  - `SQLITE_RTREE_INT_ONLY`, endianness (`SQLITE_BYTEORDER`), compiler intrinsics (`GCC_VERSION`, `MSVC_VERSION`).
- **Integration role:** establishes storage format and core traversal/update machinery for RTree module; remainder continues beyond this chunk.

## Cross-cutting risks and study pointers
- **Risks:**
  - Large table-driven logic and manual binary formats (JSONB/RTree node blobs) are sensitive to off-by-one/size accounting errors.
  - Heavy reliance on conditional compilation means behavior varies significantly by build flags.
  - Some checks are debug-only (`assert`, `SQLITE_DEBUG` paths), so release behavior can differ.
- **Study notes:**
  - Trace JSON flow: `jsonParseFuncArg()` → parse/cache → `jsonLookupStep()` edits/extract → `jsonReturnParse()/jsonReturnFromBlob()`.
  - For JSONB internals, focus on header/payload sizing (`jsonbPayloadSize`) and in-place edit growth/shrink (`jsonBlobChangePayloadSize`, `jsonBlobEdit`).
  - For RTree, follow node lifecycle and cursor priority-queue traversal (`rtreeStepToLeaf`) in next chunk(s).

### Chunk 31: `chunk-fac3f7ceeb0b-00031-of-00036`

## `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `fac3f7ceeb0b-00031-of-00036`)

**Purpose**
- This chunk spans multiple SQLite extension subsystems embedded in the amalgamation:
  - Core R-Tree mutation/query/integrity logic (`rtree.c` tail).
  - Optional Geopoly extension built on R-Tree internals (`geopoly.c`).
  - ICU integration for collation/LIKE/REGEXP/case mapping (`icu.c`).
  - FTS3 ICU tokenizer (`fts3_icu.c`).
  - Beginning of Resumable Bulk Update engine (`sqlite3rbu.c`/`sqlite3rbu.h`).

**Important symbols and configuration**
- R-Tree structural maintenance: `AdjustTree`, `SplitNode`, `splitNodeStartree`, `deleteCell`, `removeNode`, `fixBoundingBox`, `rtreeInsertCell`, `rtreeDeleteRowid`.
- Mapping/shadow-table ops: `rowidWrite`, `parentWrite`, `updateMapping`; shadow tables are `%_node`, `%_parent`, `%_rowid`.
- Constraint/error paths: `rtreeConstraintError`, corruption guards via `RTREE_IS_CORRUPT`, `SQLITE_CORRUPT_VTAB`.
- VTAB hooks: `rtreeModule` (`xUpdate`, transaction/savepoint, `xShadowName`, `xIntegrity`), plus `rtreeSqlInit`, `rtreeInit`.
- Debug/integrity helpers: `rtreenode`, `rtreedepth`, `rtreecheck`, `rtreeIntegrity`.
- Geopoly module: `geopolyModule`, `geopolyFilter`, `geopolyBestIndex`, `geopolyUpdate`, plus geometry functions (`geopoly_overlap`, `geopoly_within`, `geopoly_bbox`, etc.).
- ICU module registration: `sqlite3IcuInit`; key funcs `icuLikeFunc`, `icuRegexpFunc`, `icuCaseFunc16`, `icuLoadCollation`.
- FTS3 ICU tokenizer: `icuCreate/open/next/close`, `sqlite3Fts3IcuTokenizerModule`.
- RBU setup and state machine constants: `RBU_STATE_*`, `RBU_STAGE_*`, object iterator machinery (`RbuObjIter`), and fossil-delta patching (`rbuDeltaApply`, `rbuFossilDeltaFunc`).
- Compile-time gates: `SQLITE_ENABLE_GEOPOLY`, `SQLITE_ENABLE_ICU`, `SQLITE_ENABLE_FTS3`, `SQLITE_ENABLE_RBU`, `SQLITE_RTREE_INT_ONLY`, `RBU_ENABLE_DELTA_CKSUM`.

**Dependencies**
- Heavy SQLite internal API usage: `sqlite3_prepare_v2/v3`, virtual table module interfaces, statement binding/reset/finalize, sqlite3_str/sqlite3_mprintf builders.
- ICU library headers/types/APIs: `uregex`, `ucol`, `ustring`, `ubrk`, UTF helpers.
- Geopoly and RBU both depend on lower-level R-Tree/SQLite internals and careful blob/layout handling.

**Integration role**
- This vendored amalgamation is where go-sqlite3 gets optional advanced capabilities at compile time.
- The chunk shows extension registration points (`sqlite3RtreeInit`, `sqlite3_geopoly_init`, `sqlite3IcuInit`) that control feature availability in the final SQLite binary used by Buildah tooling.

**Risks and edge cases**
- R-Tree correctness is sensitive to parent/rowid mapping consistency; many corruption checks exist, indicating high fragility if shadow tables drift.
- Float coordinate rounding (`rtreeValueDown/Up`) is intentionally directional; subtle numeric behavior can affect spatial boundary correctness.
- Geopoly parsing/overlap logic is non-trivial and memory-allocation-heavy; malformed JSON/BLOB and degenerate geometry are key risk zones.
- ICU LIKE implementation is recursive for `%` patterns; guarded by `SQLITE_MAX_LIKE_PATTERN_LENGTH` to mitigate pathological cases.
- RBU has explicit caveats (rename portability, crash consistency windows, external writer interference); resumability depends on faithful `rbu_state`.

**Study notes**
- Treat this chunk as a seam between subsystems: R-Tree core → Geopoly spatial layer → ICU text layer → RBU bulk-update layer.
- For targeted auditing, follow entry points first:
  - Spatial writes: `rtreeUpdate` / `geopolyUpdate`.
  - Spatial integrity: `rtreecheck`/`rtreeIntegrity`.
  - Text behavior: `sqlite3IcuInit` registration map.
  - Bulk update flow: `sqlite3rbu_*` API + `RBU_STATE_*` transitions.
- This chunk ends mid-function in RBU SQL preparation, so final control-flow for statement assembly continues in the next chunk.

### Chunk 32: `chunk-fac3f7ceeb0b-00032-of-00036`

## Chunk `chunk-fac3f7ceeb0b-00032-of-00036` notes (`sqlite3-binding.c`)

### Purpose in this chunk
This slice is the handoff between several major SQLite extension subsystems compiled into the amalgamation file:

- Tail of **RBU** (`sqlite3rbu.c`): resumable bulk update/vacuum engine + custom VFS shim.
- Full **dbstat** virtual table (`dbstat.c`): page-level storage introspection.
- Full **sqlite_dbpage** virtual table (`dbpage.c`): raw page read/write interface.
- Full **carray** virtual table (`carray.c`): expose C arrays as table-valued input.
- Start of **session/changeset** engine (`sqlite3session.c`): capture/serialize row changes.

### Important symbols and configuration gates
- RBU stage machine: `RBU_STAGE_OAL`, `RBU_STAGE_MOVE`, `RBU_STAGE_CKPT`, `RBU_STAGE_DONE`.
- RBU APIs: `sqlite3rbu_step`, `sqlite3rbu_open`, `sqlite3rbu_vacuum`, `sqlite3rbu_close`, `sqlite3rbu_savestate`, `sqlite3rbu_state`, `sqlite3rbu_progress`.
- RBU VFS hooks: `rbuVfsOpen/Read/Write/Lock/Shm*`, `sqlite3rbu_create_vfs`, `sqlite3rbu_destroy_vfs`.
- Compile-time gates:
  - `SQLITE_ENABLE_RBU`
  - `SQLITE_ENABLE_DBSTAT_VTAB`
  - `SQLITE_ENABLE_DBPAGE_VTAB`
  - `SQLITE_ENABLE_CARRAY`
  - `SQLITE_ENABLE_SESSION && SQLITE_ENABLE_PREUPDATE_HOOK`
- dbstat module API: `sqlite3DbstatRegister`.
- dbpage module API: `sqlite3DbpageRegister`.
- carray registration/bind: `sqlite3CarrayRegister`, `sqlite3_carray_bind`.
- session API beginnings: `sqlite3session_create/delete/attach/...`, changeset iterator startup.

### Dependencies and integration role
- Heavy dependency on SQLite internals (`Btree`, `Pager`, `DbPage`, VFS IO methods, preupdate hook APIs).
- RBU integrates at filesystem and transaction layers:
  - Intercepts WAL/OAL and SHM behavior.
  - Uses file controls (`SQLITE_FCNTL_RBU`, `SQLITE_FCNTL_RBUCNT`, zipvfs controls).
  - Persists resumable state in `rbu_state`.
- dbstat/dbpage are virtual-table modules registered into a connection and used by tooling/debug/low-level maintenance.
- carray bridges host memory to SQL execution via pointer binding, often used for set-style parameter passing.
- session module hooks into `sqlite3_preupdate_hook` to track row deltas and emit changeset/patchset formats.

### Risks and edge cases visible here
- RBU correctness is stage-sensitive; mismatched `rbu_state` or cookie drift triggers `SQLITE_BUSY`/`SQLITE_CORRUPT`.
- WAL/OAL file rename and checkpoint flows are sensitive to lock behavior and VFS semantics.
- RBU intentionally blocks EXCLUSIVE locks in non-done stages to prevent unintended checkpoint on close.
- dbstat parses raw page structures; corrupt pages can produce `"corrupted"` outputs and must avoid unsafe reads.
- dbpage writes raw pages directly; defensive mode blocks writes, and malformed page blobs are rejected.
- carray uses raw pointers from host; type/count/pointer mismatch can cause invalid reads at application level.
- session code has strict schema/PK assumptions; schema drift can yield `SQLITE_SCHEMA` and requires table reinit.

### Study notes
- Treat this chunk as “extension plumbing” rather than query engine logic.
- For RBU, track lifecycle: open → OAL apply → MOVE rename → CKPT frame copy → DONE.
- For virtual tables (`dbstat`, `dbpage`, `carray`), `xBestIndex/xFilter/xColumn` are the key control points.
- For session, focus on record wire format and hash-table tracking of row identity; much logic is about stable serialization and conflict-ready deltas.
- The `sqlite3session.c` section here is partial and ends mid-deserializer (`sessionReadRecord`), so full iterator/apply semantics continue in later chunks.

### Chunk 33: `chunk-fac3f7ceeb0b-00033-of-00036`

## CHUNK Notes — `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (bytes `8388608-8650752`)

### Purpose
This chunk spans two major SQLite subsystems inside the amalgamation:

1. **Session extension tail** (`sqlite3session.c`): parsing, iterating, inverting, applying, concatenating, and rebasing changesets/patchsets.
2. **FTS5 start** (`fts5.c`): public extension/tokenizer APIs, internal FTS5 interface declarations, generated parser tables, and built-in auxiliary functions (`snippet`, `highlight`, `bm25`, `fts5_get_locale`), plus early buffer utilities.

### Important symbols and configuration
- Session iterator/parsing path:
  - `sessionReadRecord`, `sessionChangesetBufferTblhdr`, `sessionChangesetBufferRecord`, `sessionChangesetReadTblhdr`
  - `sessionChangesetNextOne`, `sessionChangesetNext`
  - Public accessors: `sqlite3changeset_next/op/pk/old/new/conflict/fk_conflicts/finalize`
- Changeset transforms:
  - `sessionChangesetInvert`, `sqlite3changeset_invert`, `sqlite3changeset_invert_strm`
- Apply engine:
  - `SessionApplyCtx` (prepared statements, PK metadata, deferred constraints, rebase buffer, flags)
  - `sessionUpdateFind` (+ `SESSION_UPDATE_CACHE_SZ`), `sessionDeleteRow`, `sessionSelectRow`, `sessionInsertRow`, `sessionStat1Sql`
  - `sessionConflictHandler`, `sessionApplyOneOp`, `sessionApplyOneWithRetry`, `sessionRetryConstraints`, `sessionChangesetApply`
  - API wrappers: `sqlite3changeset_apply*` and `*_strm*`
- Changegroup/rebaser:
  - `sqlite3_changegroup`, `sessionChangeMerge`, `sessionChangesetToHash`, `sessionChangegroupOutput`
  - APIs: `sqlite3changegroup_*`, `sqlite3changeset_concat*`
  - Rebase path: `sqlite3_rebaser`, `sessionRebase`, `sqlite3rebaser_*`
- Session global config:
  - `sqlite3session_config(SQLITE_SESSION_CONFIG_STRMSIZE)`
- Compile guards in this span:
  - End of `#if defined(SQLITE_ENABLE_SESSION) && defined(SQLITE_ENABLE_PREUPDATE_HOOK)`
  - Start of FTS5 under `#if !defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS5)`

### Dependencies
- Heavy reliance on SQLite core APIs: statement prep/bind/step/reset, value objects, memory allocators, mutex/savepoint/pragma execution.
- Session code depends on internal serialization helpers (`sessionVarintGet`, `sessionAppendValue`, `sessionInputBuffer`, etc.) defined elsewhere in amalgamation.
- FTS5 aux/ranking logic depends on `Fts5ExtensionApi` callbacks (`xInst*`, `xTokenize_v2`, `xColumnLocale`, etc.).
- `bm25` uses `<math.h>` (`log`).

### Integration role
- This is core vendored DB behavior for `go-sqlite3` in Buildah’s dependency tree.
- Session code enables replication/sync-style workflows (changeset capture/apply/rebase/merge) and conflict resolution semantics.
- FTS5 code establishes full-text extension ABI, parser, tokenizer contracts, and built-in ranking/snippet UX functions used by FTS queries.

### Risks / maintenance hotspots
- **Untrusted input parsing:** many `SQLITE_CORRUPT_BKPT` checks exist, but the iterator/record decoding path is complex and security-sensitive.
- **Conflict logic complexity:** deferred constraints, retry modes (`REPLACE`, `OMIT`, `ABORT`), invert mode, and patchset-vs-changeset branches are easy to regress.
- **Dynamic SQL generation:** correctness depends on identifier quoting helpers (`sessionAppendIdent`) and careful bind ordering.
- **Memory ownership churn:** frequent allocate/free/reset around `sqlite3_value*`, iterator buffers, cached update statements; high leak/UAF regression risk in edits.
- **FTS5 parser/aux coupling:** generated parser tables + callback-heavy aux functions are performance-sensitive and hard to modify safely.
- **Notable oddity to review during audits:** allocation formula in `sessionUpdateFind` (`sizeof(SessionUpdate) * nU32*sizeof(u32)`) is non-obvious and deserves verification before refactors.

### Study notes
- Treat session apply flow as a state machine: `next -> bind/step -> detect conflict -> handler -> optional retry/rebase`.
- Track the three data forms distinctly: **changeset**, **patchset**, **rebase buffer**.
- For FTS5, separate layers mentally: public ABI (`fts5.h`), internal contracts (`fts5Int.h`), parser (`fts5parse`), then aux implementations (`highlight/snippet/bm25`).

### Chunk 34: `chunk-fac3f7ceeb0b-00034-of-00036`

## Chunk Notes: `sqlite3-binding.c` (FTS5 internals, bytes `8650752-8912896`)

### Purpose
This chunk implements core FTS5 runtime internals in SQLite’s amalgamated C source:
- Poslist/buffer utilities for encoding/decoding token positions.
- FTS5 table option/config parsing (`CREATE VIRTUAL TABLE ... USING fts5(...)` directives).
- MATCH expression parsing, AST construction, and iterator execution (`AND`/`OR`/`NOT`/phrase/`NEAR`/synonyms/column filters).
- In-memory term hash table (`term -> doclist`) used before flushing segments.
- Low-level index data structures and `%_data`/`%_idx` access, including segment/doclist-index/tombstone mechanics.

### Important Symbols / Configuration
- Defaults and limits:
  - `FTS5_DEFAULT_PAGE_SIZE`, `FTS5_DEFAULT_AUTOMERGE`, `FTS5_DEFAULT_USERMERGE`, `FTS5_DEFAULT_CRISISMERGE`, `FTS5_MAX_PAGE_SIZE`.
  - `FTS5_DEFAULT_DELETE_AUTOMERGE`.
- Config parse path:
  - `sqlite3Fts5ConfigParse()`, `fts5ConfigParseSpecial()`, `sqlite3Fts5ConfigSetValue()`, `sqlite3Fts5ConfigLoad()`.
  - Handles options like `prefix`, `tokenize`, `content`, `contentless_delete`, `contentless_unindexed`, `columnsize`, `locale`, `detail`, `tokendata`, runtime keys like `pgsz`, `automerge`, `rank`, `secure-delete`, `insttoken`.
- Expression engine:
  - Types: `Fts5Expr`, `Fts5ExprNode`, `Fts5ExprPhrase`, `Fts5ExprTerm`, `Fts5ExprNearset`.
  - Parser entry: `sqlite3Fts5ExprNew()` using lemon-generated parser.
  - Node executors: `fts5ExprNodeNext_*`, `fts5ExprNodeTest_*`.
- Pending index hash:
  - `Fts5Hash`, `Fts5HashEntry`, `sqlite3Fts5HashWrite()`, `sqlite3Fts5HashQuery()`, scan/sort helpers.
- On-disk/index format and addressing:
  - Structure row IDs/macros: `FTS5_STRUCTURE_ROWID`, `FTS5_SEGMENT_ROWID`, `FTS5_DLIDX_ROWID`, `FTS5_TOMBSTONE_ROWID`.
  - Structure format marker: `FTS5_STRUCTURE_V2` (used for `contentless_delete=1` support metadata).
- Iterators/storage I/O:
  - `Fts5SegIter`, `Fts5Iter`, `Fts5DlidxIter`, `fts5DataRead()`, `fts5LeafSeek()`, `fts5SegIterNext*()`, `fts5MultiIterNext()`.

### Dependencies
- Heavy SQLite core API usage:
  - Memory: `sqlite3_malloc64`, `sqlite3_free`, `sqlite3_realloc64`.
  - SQL exec: prepared statements (`sqlite3_prepare_v2/v3`, bind/step/reset/finalize).
  - Blob I/O: `sqlite3_blob_open/reopen/read/close`.
  - UDF/tokenization APIs, varint helpers, string compare helpers.
- Depends on other FTS5 components/types and generated parser interfaces (from `fts5Int.h`, `fts5parse.y` output).

### Integration Role
- Sits at the center of FTS5 query and index lifecycle:
  1. Parse table config/options.
  2. Parse/compile MATCH expressions.
  3. Run expression iterators over segment iterators.
  4. Build/merge poslists and enforce `detail`/`colset` semantics.
  5. Buffer writes in hash table, then map to `%_data`/`%_idx` physical storage layout.

### Risks / Fragile Areas
- Varint/page-boundary parsing is complex; corruption checks are frequent and critical.
- Many mode branches (`detail=full|columns|none`, contentless flags, reverse iteration) increase edge-case surface.
- Ownership/lifetime is subtle (shared/temporary poslists, synonym buffers, refcounted structure/tombstone arrays).
- Reverse and dlidx-assisted seek logic is intricate and easy to regress.
- Some operations are intentionally simple but potentially expensive (`colset` linear scans, repeated merges).

### Study Notes
- Good trace order:
  1. `sqlite3Fts5ConfigParse()` / `sqlite3Fts5ConfigLoad()`
  2. `sqlite3Fts5ExprNew()` and `fts5ExprNodeFirst()/Next()`
  3. `sqlite3Fts5HashWrite()` and hash scan/query paths
  4. `fts5StructureDecode()/Write()` + rowid macros
  5. `fts5SegIterSeekInit()` and `fts5MultiIterNext()`
- Pay attention to `detail!=full` behavior changes (phrase/NEAR limitations and poslist semantics).
- The long format comments in this chunk are authoritative for `%_data` record layout and should be treated as primary spec while reading adjacent code.

### Chunk 35: `chunk-fac3f7ceeb0b-00035-of-00036`

### CHUNK: `sqlite3-binding.c` (FTS5 index + VT core, partial)

**Purpose**
- This chunk covers core FTS5 internals for:
  - reading/formatting iterator outputs (including column filtering),
  - writing segment leaf/doclist data,
  - segment merge/automerge/crisis-merge/optimize flows,
  - secure-delete and contentless-delete tombstone handling,
  - query iterator setup (normal/prefix/tokendata),
  - integrity-check and debug decode helpers,
  - transition into FTS5 virtual table planning/filter/update/transaction/cursor code.
- The chunk starts/ends mid-function, so some entry/exit context is outside this view.

**Important symbols and configuration**
- Detail modes drive encoding/decoding behavior:
  - `FTS5_DETAIL_NONE`, `FTS5_DETAIL_COLUMNS`, `FTS5_DETAIL_FULL`.
- Iterator output dispatch:
  - `fts5IterSetOutputs_None/Nocolset/ZeroColset/Col/Col100/Full`,
  - selected by `fts5IterSetOutputCb()`.
- Query/scan flags:
  - `FTS5INDEX_QUERY_*` (e.g. `SCAN`, `SKIPEMPTY`, `NOOUTPUT`, `DESC`, `PREFIX`, `NOTOKENDATA`).
- Merge/write controls:
  - `nAutomerge`, `nCrisisMerge`, `nWorkUnit`, `nUsermerge`.
- Secure delete:
  - `FTS5_CURRENT_VERSION_SECUREDELETE`,
  - `fts5DoSecureDelete()`, `fts5SecureDeleteOverflow()`, `%_idx` cleanup.
- Tokendata mode:
  - `bTokendata`, `Fts5TokenDataIter`, `Fts5TokenDataMap`,
  - prefix/full-token mapping for `xInstToken()` support.
- Contentless-delete tombstones:
  - segment tombstone pages (`nPgTombstone`), rehash/rebuild logic.

**Dependencies**
- Heavy dependence on FTS5 internals (`Fts5Index`, `Fts5Iter`, `Fts5SegIter`, `Fts5Structure`, `Fts5Data`, `Fts5Buffer`).
- SQLite APIs: statements, blobs, vtab methods, memory allocation.
- Coupled modules: storage (`sqlite3Fts5Storage*`), expression engine (`sqlite3Fts5Expr*`), tokenizer (`sqlite3Fts5Tokenize`), structure/page IO helpers (`fts5DataRead/Write`, `fts5StructureRead/Write`), hash layer (`sqlite3Fts5Hash*`).

**Integration role**
- This is the indexing “engine room” beneath FTS5 SQL-facing behavior:
  - write path: `BeginWrite`/`IndexWrite` -> hash -> flush to level-0 segments -> automerge/optimize,
  - read path: `IndexQuery` -> multi-segment iterators -> optional colset/tokendata shaping,
  - maintenance path: secure-delete/contentless-delete/integrity-check,
  - vtab path: `xBestIndex`, `xFilter`, `xNext`, `xUpdate`, transaction callbacks.
- It bridges low-level page/doclist encoding with high-level MATCH/rank/rowid query plans.

**Key risks and edge cases**
- Page-boundary and varint math is delicate (doclist/poslist spanning leaves, footer/pgidx shifts).
- Secure-delete rewrite paths are complex and corruption-sensitive; many `FTS5_CORRUPT_*` guards indicate high fragility.
- Merge trimming (`fts5TrimSegments`) can corrupt if segment page ownership assumptions are violated (explicitly noted in comments).
- Memory pressure paths are numerous (`realloc`, dynamic buffers, iterator arrays) with frequent OOM branching.
- Tokendata map accumulation/sorting can be large for broad prefix matches.
- Planner/filter logic mixes MATCH/rank/rowid/pattern constraints; subtle behavior differences by table mode (`contentless`, `tokendata`, locale, detail mode).

**Study notes**
- Follow these control paths first:
  1. `sqlite3Fts5IndexWrite()` -> `fts5FlushOneHash()` -> `fts5WriteAppend*()` -> `fts5WriteFinish()`.
  2. `fts5IndexMerge()` / `fts5IndexMergeLevel()` for compaction policy.
  3. `sqlite3Fts5IndexQuery()` and tokendata branches (`fts5SetupTokendataIter`, `fts5SetupPrefixIter`).
  4. `fts5DoSecureDelete()` and overflow helpers for physical data removal.
  5. `fts5BestIndexMethod()` + `fts5FilterMethod()` to map SQL constraints to iterator plans.
- The chunk includes debug/test-only decode and virtual-table helpers (`fts5_decode`, `fts5_structure`) useful for inspecting on-disk state during research.

### Chunk 36: `chunk-fac3f7ceeb0b-00036-of-00036`

## Chunk Notes: `sqlite3-binding.c` (chunk-fac3f7ceeb0b-00036-of-00036)

### Purpose
This final chunk contains the tail of SQLite’s amalgamated FTS5 implementation plus the `sqlite_stmt` virtual table extension and source-id footer. It covers:
- FTS5 extension API surface used by auxiliary/rank functions.
- FTS5 storage lifecycle (content/docsize/config shadow tables, delete/rebuild/integrity/sync).
- Built-in FTS5 tokenizers (`unicode61`, `ascii`, `trigram`, `porter`) and tokenizer registration/bridging v1↔v2.
- Unicode folding/diacritic/category tables and varint encode/decode utilities.
- `fts5vocab` virtual table module (`row`, `col`, `instance` views of index terms).
- `sqlite_stmt` eponymous virtual table exposing prepared statement stats.

### Important symbols and configuration
- FTS5 API dispatch:
  - `sFts5Api` function table, `fts5Api*` helpers (`InstCount`, `Inst`, `QueryPhrase`, `ColumnSize`, `ColumnLocale`, auxdata getters/setters).
- Cursor/materialization flags:
  - `FTS5CSR_REQUIRE_INST`, `FTS5CSR_REQUIRE_DOCSIZE`, `FTS5CSR_REQUIRE_POSLIST`.
- Detail modes affecting behavior:
  - `FTS5_DETAIL_FULL`, `FTS5_DETAIL_COLUMNS`, `FTS5_DETAIL_NONE`.
- Content modes and shadow-table behavior:
  - `FTS5_CONTENT_NORMAL`, `FTS5_CONTENT_EXTERNAL`, `FTS5_CONTENT_UNINDEXED`, `FTS5_CONTENT_NONE`.
  - Optional features: `bColumnsize`, `bLocale`, `bContentlessDelete`.
- Tokenizer plumbing:
  - `fts5CreateTokenizer`, `fts5CreateTokenizer_v2`, `fts5FindTokenizer*`, `fts5VtoVCreate`.
  - Built-ins registered in `sqlite3Fts5TokenizerInit`.
- Vtab module wiring:
  - FTS5 module `fts5Mod` in `fts5Init`.
  - Vocab module in `sqlite3Fts5VocabInit`.
  - Statement module in `sqlite3StmtVtabInit`.
- Compile-time gates:
  - `SQLITE_CORE`, `SQLITE_ENABLE_FTS5`, `SQLITE_ENABLE_STMTVTAB`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_AMALGAMATION`.

### Dependencies and internal coupling
- Heavy coupling to internal FTS5 subsystems:
  - Expression engine (`sqlite3Fts5Expr*`), index (`sqlite3Fts5Index*`), storage/config/tokenizer utilities.
- Uses SQLite VM/runtime APIs extensively:
  - `sqlite3_prepare_v3`, `sqlite3_step/reset/finalize`, `sqlite3_create_module_v2`, `sqlite3_create_function`, `sqlite3_stmt_status`, etc.
- Generated tables for Unicode/category/folding and Porter steps are embedded static data/code.

### Integration role
- Acts as the runtime boundary between SQL-visible features and internal FTS5/index logic:
  - Exposes SQL functions (`fts5`, `fts5_source_id`, `fts5_locale`, `fts5_insttoken`).
  - Routes auxiliary function invocation from SQL into `Fts5ExtensionApi`.
  - Keeps index and shadow tables consistent across insert/update/delete/savepoint/rollback.
  - Enables metadata/introspection via `fts5vocab` and `sqlite_stmt`.

### Risks and edge cases
- Corruption-sensitive paths:
  - Many paths return `FTS5_CORRUPT` when position lists, docsize blobs, or counts mismatch.
- Memory pressure:
  - Dynamic realloc growth for instance arrays/token buffers; frequent malloc/free in tokenization and vtab scans.
- Locale and nochange update semantics:
  - Correctness depends on `pSavedRow` and locale-encoded value handling during updates.
- Behavior changes by detail/content mode:
  - Counting, vocab offsets/columns, and integrity checks differ significantly by `eDetail` and `eContent`.
- Large generated tables:
  - Hard to audit manually; bugs here can affect Unicode tokenization/folding globally.

### Study notes
- Read this chunk as three layers:
  1. FTS5 runtime API + storage maintenance.
  2. Tokenizer implementations + Unicode/varint primitives.
  3. Vtab adapters (`fts5vocab`, `sqlite_stmt`).
- For debugging ranking/token issues, focus first on:
  - `fts5ApiInst*`, `fts5ApiPhrase*`, tokenizer `xTokenize` callbacks, and `fts5Storage*` docsize/totals updates.
- For integrity mismatches, trace:
  - `sqlite3Fts5StorageIntegrity` → checksum/token walk → index integrity check.
- This is a generated/vendor amalgamation segment; safest changes are usually via upstream SQLite source generation rather than direct local edits.
