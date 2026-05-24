# Research: sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c`
Chunk count: 37

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00001-of-00037_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00002-of-00037_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00003-of-00037_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00004-of-00037_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00005-of-00037_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00006-of-00037_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00007-of-00037_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00008-of-00037_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00009-of-00037_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00010-of-00037_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00011-of-00037_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00012-of-00037_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00013-of-00037_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00014-of-00037_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00015-of-00037_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00016-of-00037_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00017-of-00037_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00018-of-00037_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00019-of-00037_research.md` |
| 20 | 4980736-5242880 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00020-of-00037_research.md` |
| 21 | 5242880-5505024 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00021-of-00037_research.md` |
| 22 | 5505024-5767168 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00022-of-00037_research.md` |
| 23 | 5767168-6029312 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00023-of-00037_research.md` |
| 24 | 6029312-6291456 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00024-of-00037_research.md` |
| 25 | 6291456-6553600 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00025-of-00037_research.md` |
| 26 | 6553600-6815744 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00026-of-00037_research.md` |
| 27 | 6815744-7077888 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00027-of-00037_research.md` |
| 28 | 7077888-7340032 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00028-of-00037_research.md` |
| 29 | 7340032-7602176 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00029-of-00037_research.md` |
| 30 | 7602176-7864320 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00030-of-00037_research.md` |
| 31 | 7864320-8126464 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00031-of-00037_research.md` |
| 32 | 8126464-8388608 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00032-of-00037_research.md` |
| 33 | 8388608-8650752 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00033-of-00037_research.md` |
| 34 | 8650752-8912896 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00034-of-00037_research.md` |
| 35 | 8912896-9175040 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00035-of-00037_research.md` |
| 36 | 9175040-9437184 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00036-of-00037_research.md` |
| 37 | 9437184-9488898 | `Docs/researches/chunks/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c/chunk-fabd3b12e3fb-00037-of-00037_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fabd3b12e3fb-00001-of-00037`

### `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `0-262144`)

**Purpose**
- Start of the SQLite 3.53.0 amalgamation embedded in `go-sqlite3` (used when `USE_LIBSQLITE3` is **not** defined).
- Establishes core compile-time/platform setup and inlines the beginning of `sqlite3.h` public C API contract.

**Important symbols / configuration**
- Build identity: `SQLITE_VERSION "3.53.0"`, `SQLITE_VERSION_NUMBER 3053000`, `SQLITE_SOURCE_ID ...`.
- Amalgamation/internal markers: `SQLITE_CORE`, `SQLITE_AMALGAMATION`, `SQLITE_PRIVATE`.
- Platform/compiler setup:
  - MSVC warning suppression (`msvc.h`), `_USE_32BIT_TIME_T` MinGW compatibility.
  - VxWorks branch (`OS_VXWORKS`, `SQLITE_OS_OTHER`, mutex/extension toggles).
  - Large-file support macros (`_FILE_OFFSET_BITS 64`, `_LARGEFILE_SOURCE`) unless `SQLITE_DISABLE_LFS`.
  - Compiler feature detection: `GCC_VERSION`, `MSVC_VERSION`, `SQLITE_HAVE_C99_MATH_FUNCS`.
- Public API surfaces introduced in this chunk:
  - Core handles/types: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vfs`, `sqlite3_io_methods`, `sqlite3_mem_methods`.
  - Result/error constants: `SQLITE_OK`, `SQLITE_BUSY`, extended result codes.
  - Open flags: `SQLITE_OPEN_*` and VFS/FCNTL constants (`SQLITE_FCNTL_*`).
  - Global/db config enums: `SQLITE_CONFIG_*`, `SQLITE_DBCONFIG_*`.
  - Prepare flags: `SQLITE_PREPARE_*`.
  - API declarations for lifecycle, open/close, prepare/step ecosystem, memory, callbacks, busy/progress/trace, URI helpers, authorizer.

**Dependencies**
- Standard C headers (shown here: `stdarg.h`; more appear later in amalgamation).
- Conditional platform headers: `vxWorks.h`, `pthread.h`, optional `mingw.h`/`_mingw.h`.
- Relies heavily on compile-time macros from build system/cgo flags.

**Integration role in repository**
- This vendor file is the ABI and behavior foundation for Podman’s embedded SQLite via `go-sqlite3`.
- Go bindings call into these symbols through cgo; compile-time options here directly shape runtime semantics (threading, VFS behavior, URI handling, extension loading, limits).

**Risks / gotchas**
- **Macro drift risk:** Different build flags across environments can silently change SQLite behavior.
- **Threading mismatch:** `SQLITE_THREADSAFE`/mutex mode and `sqlite3_config()` choices can break concurrent use assumptions.
- **VFS contract hazards:** `xRead` short-read zero-fill requirement is critical; violating it can corrupt databases.
- **Security posture pitfalls:** Options like trusted schema defaults, load extension toggles, and writable schema controls need explicit hardening.
- **URI/open flag misuse:** `immutable`, `nolock`, and unsupported flag combos can cause incorrect reads or corruption.
- **Bundled vs system SQLite divergence:** `USE_LIBSQLITE3` switching changes feature set/version and potentially bug/security profile.

**Study notes**
- Treat this chunk as “contract + configuration layer,” not business logic.
- For deeper understanding, follow:
  1. `sqlite3_open_v2` flags + URI parameter semantics.
  2. VFS interfaces (`sqlite3_vfs`, `sqlite3_io_methods`) and FCNTL ops.
  3. Global vs per-connection configuration (`sqlite3_config` vs `sqlite3_db_config`).
  4. Statement lifecycle (`prepare_v2/v3`, bind, step, reset/finalize) and error propagation.

### Chunk 2: `chunk-fabd3b12e3fb-00002-of-00037`

### `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `00002/00037`)
**Purpose**
- This chunk is the embedded SQLite C API surface (declarations + extensive contract docs), not core algorithmic implementation.
- It defines behavior contracts for statement binding/execution, column/value access, user-defined SQL functions, virtual tables, blobs, VFS/mutex hooks, WAL/checkpointing, backup, status/telemetry, and memory controls.
- In this vendored context, it serves as the ABI/API contract that `go-sqlite3` relies on via CGO.

**Important symbols and configuration**
- Binding/statement lifecycle: `sqlite3_bind_*`, `sqlite3_step`, `sqlite3_reset`, `sqlite3_finalize`, `sqlite3_clear_bindings`, `sqlite3_bind_parameter_*`.
- Result/value APIs: `sqlite3_column_*`, `sqlite3_value_*`, plus datatype constants `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`.
- Function registration: `sqlite3_create_function*`, `sqlite3_create_window_function`, flags `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`.
- Text/encoding and ownership: `SQLITE_UTF8/UTF16*`, `SQLITE_UTF8_ZT`, destructor semantics `SQLITE_STATIC`, `SQLITE_TRANSIENT`.
- Virtual table interfaces: `sqlite3_module`, `sqlite3_index_info`, constraint/scan macros (`SQLITE_INDEX_CONSTRAINT_*`, `SQLITE_INDEX_SCAN_*`), `sqlite3_vtab_config` options.
- Incremental blob I/O: `sqlite3_blob_open/read/write/reopen/close`.
- Concurrency/system integration: mutex APIs (`sqlite3_mutex_*`), VFS registration (`sqlite3_vfs_*`), file control (`sqlite3_file_control`), WAL hooks/checkpoint APIs, commit/rollback/update hooks.
- Build/feature gates visible in docs: `SQLITE_ENABLE_COLUMN_METADATA`, `SQLITE_ENABLE_UNLOCK_NOTIFY`, `SQLITE_OMIT_DEPRECATED`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_ENABLE_MEMORY_MANAGEMENT`, `SQLITE_STRICT_SUBTYPE`, etc.

**Dependencies**
- Depends on SQLite core object types (`sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vfs`, `sqlite3_blob`, `sqlite3_backup`) and callback contracts.
- Interacts with compile-time options and platform-specific paths (notably Win32 directory APIs).
- Consumed by higher layers (here: Go driver bindings) that must honor strict lifetime/threading/error semantics.

**Integration role**
- Acts as the compatibility/stability boundary between application bindings and SQLite internals.
- Provides extension points used by embedders: UDFs, collations, virtual tables, hooks, custom page cache/mutex/VFS implementations.
- Exposes operational controls for runtime tuning and observability (`sqlite3_status`, `sqlite3_db_status`, `sqlite3_stmt_status`, heap limits, cache behavior).

**Risks and sharp edges**
- Many APIs explicitly state undefined behavior on misuse (wrong statement state, finalized handles, wrong thread, invalid encodings, stale pointers).
- Pointer lifetime invalidation is frequent after conversions or subsequent API calls (`sqlite3_column_*`, `sqlite3_value_*`).
- Callback reentrancy restrictions are strict for hooks and some extension callbacks; violating these can deadlock/corrupt state.
- Security-sensitive surfaces: extension loading (`sqlite3_load_extension`/`sqlite3_enable_load_extension`), schema-triggered UDF execution (mitigated by `SQLITE_DIRECTONLY`/`INNOCUOUS`).
- Deprecated/legacy APIs remain present for compatibility and should be avoided in new code paths.
- Shared-cache and global directory globals are documented as discouraged and thread-sensitive.

**Study notes**
- Treat this chunk as a contract reference: preconditions, ownership, and thread model matter more than signatures alone.
- For binding layers, prioritize: statement lifecycle correctness, destructor policy, encoding correctness, and callback safety.
- For virtual table/UDF work, focus on flags and planner contracts (`xBestIndex`, subtype flags, conflict modes), since behavior/perf/security depend on these details.

### Chunk 3: `chunk-fabd3b12e3fb-00003-of-00037`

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

### Chunk 4: `chunk-fabd3b12e3fb-00004-of-00037`

## Chunk Notes: `sqlite3-binding.c` (bytes `786432-1048576`)

### Purpose
This chunk is a large **interface/configuration slab** from SQLite’s amalgamation: it stitches together `btree.h`, `vdbe.h` (including generated `opcodes.h`), `pcache.h`, `mutex.h`, and major `sqliteInt.h` core structs/prototypes. It defines internal contracts more than executable logic.

### Important symbols and configuration
- Storage layers:
  - `sqlite3Pager*` (tail), `sqlite3Btree*`, `sqlite3Pcache*` APIs.
  - Page/header flags like `PGHDR_*`, btree modes like `BTREE_AUTOVACUUM_*`.
- VM layer:
  - `VdbeOp`, `SubProgram`, `SubrtnSig`, `P4_*` tag system, `OP_*` opcode enum, `OPFLG_*` bit properties.
- Core engine objects:
  - `sqlite3`, `Db`, `Schema`, `Table`, `Index`, `Expr`, `Select`, `Parse`, `NameContext`, `Window`, `Trigger`, `Upsert`, `With/Cte`.
- Compile-time feature gates:
  - `SQLITE_OMIT_WAL`, `SQLITE_THREADSAFE`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_OMIT_VIRTUALTABLE`, etc.
- Critical invariant comments:
  - Multiple constants must match across subsystems (example: `BTREE_*` vs `PAGER_*`, `OPFLAG_*` vs btree/function flags).

### Dependencies and integration role
- This chunk is the **cross-module ABI spine** inside the amalgamated C file.
- Parser/codegen (`Parse`, `Expr`, `Select`) depends on VDBE opcodes and btree/pager services.
- Runtime execution uses VDBE + btree/pager/pcache; schema and metadata structs bridge parse-time and execution-time.
- Vendored in `go-sqlite3`, so Go runtime behavior inherits these compile-time choices.

### Risks
- High risk of silent regressions if editing constants/macros with documented equality constraints.
- Feature-flag combinations can drastically change behavior and available APIs.
- `SQLITE_MUTEX_OMIT` / no-op mutex paths are dangerous if thread assumptions are wrong.
- Amalgamation edits are hard to review; duplicate declarations and macro fallbacks can hide mistakes.

### Study notes
- Read in dependency order: `pager/pcache` → `btree` → `vdbe/opcodes` → `sqliteInt` parse/runtime structs.
- Track compile flags used by this vendored build first; many code paths are conditional.
- For behavior tracing, map SQL feature → `Parse/Expr/Select` fields → emitted `OP_*` bytecode → `Btree/Pager` calls.

### Chunk 5: `chunk-fabd3b12e3fb-00005-of-00037`

## Chunk Notes: `sqlite3-binding.c` (bytes `1048576-1310720`)

Source: [sqlite3-binding.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c)

### Purpose
This chunk is a core infrastructure slice of the SQLite amalgamation: internal API declarations plus implementations for global config, compile-option reporting, status counters, VDBE internals, date/time SQL functions, VFS/OS wrappers, fault-injection hooks, memory allocator backends, and mutex abstraction.

### Important symbols/configuration
- Internal declarations in `sqliteInt.h` expose parser, collation, schema, vtab, FK, CTE, UPSERT, WAL, and expression-analysis entry points (`sqlite3Parser`, `sqlite3FindInIndex`, `sqlite3Vtab*`, `sqlite3Fk*`, etc.).
- Heavy feature gating via compile macros: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_TEST`, `SQLITE_DEBUG`, `SQLITE_MEMDEBUG`, `SQLITE_MUTEX_NOOP`, `SQLITE_THREADSAFE`.
- `sqlite3Config` (global singleton) sets defaults for URI behavior, lookaside, mmap, cache sizing, parser stack, sorter tuning, and instrumentation hooks.
- `sqlite3CompileOptions()` and `sqlite3azCompileOpt[]` provide runtime introspection of compile-time switches.
- Global lookup tables: `sqlite3UpperToLower`, `sqlite3CtypeMap`, comparison truth tables (`sqlite3aLTb/EQb/GTb`), standard type arrays.
- `status.c` implements `sqlite3_status64/sqlite3_status` and `sqlite3_db_status64/sqlite3_db_status`.
- `date.c` implements `julianday`, `unixepoch`, `date`, `time`, `datetime`, `strftime`, `timediff`, plus `current_*`.
- `os.c` wraps `sqlite3_file`/`sqlite3_vfs` methods (`sqlite3OsRead/Write/Open/...`) and fault-injection test hooks.
- Allocator backends included here: `mem0` (zero allocator), `mem1` (system malloc), `mem2` (debug allocator), `mem3`/`mem5` (pool allocators).
- Mutex layer routes to configured/default/no-op implementations and exposes `sqlite3_mutex_*`.

### Dependencies
- C runtime and platform APIs: `time.h`, `localtime_r/localtime_s`, `gmtime`, `malloc/realloc/free`, optional Apple zone malloc, optional GLIBC backtrace.
- SQLite VFS ABI (`sqlite3_vfs`, `sqlite3_file` method table), pager/btree/vdbe internals, global mutex/malloc subsystems.

### Integration role
- This is glue code binding SQL execution/runtime internals to platform services (filesystem/time/random/synchronization/memory).
- In this vendored `go-sqlite3` context, these routines are what CGO ultimately compiles and links for database behavior and portability.

### Risks
- Behavior is highly compile-flag-dependent; omitted features become no-ops/macros and can silently change semantics.
- Date/time parsing is complex and modifier-sensitive (`auto`, `unixepoch`, `julianday`, `localtime`, `utc`), with edge-case risk around timezone and range handling.
- Global mutable state (`sqlite3Config`, status vectors, VFS list) requires correct init/locking discipline.
- Wrong mutex/threadsafe config (`noop` paths) can permit unsafe concurrent access.
- Custom allocator paths (`mem2/3/5`) are powerful but increase debugging/fragmentation/correctness surface.
- Test-only fault-injection code paths can alter behavior if test flags leak into production builds.

### Study notes
- Start with compile-time feature map: list active `SQLITE_*` defines for your build.
- Trace date pipeline in order: `isDate` -> `parseDateOrTime` -> `parseModifier` -> `computeJD/YMD/HMS`.
- For runtime diagnostics, read `sqlite3_status64` + `sqlite3_db_status64` switch cases first.
- For I/O behavior, follow wrappers in `os.c` before jumping to platform-specific VFS files.
- For memory behavior, identify which allocator is active (`mem1` default unless overridden).
- Chunk ends mid-`mutex_unix.c`; threading backend details continue in later chunks.

### Chunk 6: `chunk-fabd3b12e3fb-00006-of-00037`

## Chunk `chunk-fabd3b12e3fb-00006-of-00037` — `sqlite3-binding.c` (partial)

### Purpose in this chunk
This slice covers SQLite core runtime infrastructure: mutex backends (POSIX/Win32), memory allocation and OOM policy, formatted string engine, debug tree printers, PRNG, worker-thread abstraction, UTF conversion, utility numeric/string helpers, hash table internals, and start of opcode name table.

### Important symbols and configuration
- `SQLITE_MUTEX_PTHREADS` / `SQLITE_MUTEX_W32`: platform mutex implementations (`sqlite3DefaultMutex()` method table).
- `sqlite3MemoryBarrier()`: cross-platform barrier used by initialization/shared-memory paths.
- `sqlite3_mutex_alloc/free/enter/try/leave`: dynamic vs static mutex handling (`SQLITE_MUTEX_FAST`, `SQLITE_MUTEX_RECURSIVE`, `SQLITE_MUTEX_STATIC_*`).
- `Mem0Global mem0`: global allocator state (`alarmThreshold`, `hardLimit`, `nearlyFull`, `mutex`).
- `sqlite3_soft_heap_limit64()` / `sqlite3_hard_heap_limit64()`: soft/hard memory pressure controls.
- `sqlite3Malloc*`, `sqlite3DbMalloc*`, lookaside paths (`db->lookaside.*`), and OOM latching (`db->mallocFailed`, `sqlite3OomFault`, `sqlite3ApiExit`).
- `sqlite3_str_vappendf()` and `StrAccum`: SQLite’s custom printf/SQL escaping engine (`%q`, `%Q`, `%w`, internal `%T/%S`).
- `sqlite3TreeView*` (`#ifdef SQLITE_DEBUG`): parse/AST/SELECT/WINDOW/TRIGGER debug rendering.
- `sqlite3_randomness()`: ChaCha20-based PRNG state (`sqlite3Prng`), guarded by static PRNG mutex.
- `sqlite3ThreadCreate/Join`: pthread, Win32, and single-thread fallback behind `SQLITE_MAX_WORKER_THREADS`.
- UTF helpers: `sqlite3Utf8Read`, `sqlite3VdbeMemTranslate`, BOM handling, UTF-8/UTF-16 conversions.
- Utility conversion/math: `sqlite3Atoi64`, `sqlite3AtoF`, varint encode/decode, overflow-safe int ops.
- Hash core: `sqlite3HashInit/Clear/Find/Insert`, `rehash`, case-insensitive key hash.
- `sqlite3OpcodeName()`: generated opcode-to-name/help mapping (partial table shown).

### Dependencies
- OS/runtime APIs: `pthread`, Win32 `CRITICAL_SECTION` and interlocked ops, `_beginthreadex`.
- SQLite global config hooks: `sqlite3GlobalConfig.m` allocator vtable, `xLog`, test fault callbacks.
- VFS hooks: `sqlite3_vfs_find`, `sqlite3OsRandomness`, `sqlite3OsGetLastError`.
- Internal structs/macros: `Mem`, `Parse`, `Expr`, `Select`, `SrcItem`, `Window`, `Token`, debug/property flags.

### Integration role
- This code underpins correctness and portability for all higher SQL execution layers in the amalgamation.
- In `go-sqlite3` vendoring, these routines are compiled directly into the CGO extension, so behavior is fixed by compile-time macros chosen by the consumer build.

### Risks and edge cases
- Mutex debug ownership checks rely on assumptions (e.g., `pthread_equal()` atomicity warning in comments).
- Memory/OOM logic is stateful and sticky per-connection; misuse can propagate `mallocFailed` semantics.
- `sqlite3_log()` path must avoid allocator reentrancy issues while memory mutex may be held.
- UTF conversion has conditional behavior for invalid surrogate handling (`SQLITE_REPLACE_INVALID_UTF`).
- Thread abstraction may run tasks synchronously in fallback/testing modes; timing assumptions can break tests.
- Numeric text parsing intentionally approximates in some FP cases (documented rounding limits).

### Study notes
- Treat this as “core substrate” code: allocator, mutex, encoding, and formatting invariants are shared by most subsystems.
- When debugging behavior, first identify active compile-time branches (`SQLITE_THREADSAFE`, `SQLITE_DEBUG`, `SQLITE_OMIT_*`, platform macros).
- For memory bugs, trace both heap allocator paths and lookaside fast paths; both are active in this chunk.

### Chunk 7: `chunk-fabd3b12e3fb-00007-of-00037`

## Chunk Notes: `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `00007/00037`)

### Purpose
This chunk spans three amalgamated regions:
- Tail of VM opcode name/help table (`opcodes.c`).
- Most of `os_kv.c`: an experimental key/value-backed SQLite VFS (`kvvfs`), aimed especially at WASM/browser storage use.
- Early/large part of `os_unix.c`: Unix VFS core (file open/read/write/sync, locking models, shared-memory/WAL plumbing, mmap handling, syscall indirection).

### Important Symbols / Configuration
- `SQLITE_OS_KV`, `SQLITE_OS_KV_OPTIONAL`, `SQLITE_WASM`: gate kvvfs build and JS-overridden storage hooks.
- `KVVfsFile`, `sqlite3_kvvfs_methods`, `sqlite3KvvfsMethods`: kvvfs file state + swappable storage backends.
- `KVRECORD_KEY_SZ` (default `32`), `SQLITE_KVOS_SZ` (`133073`): key and internal buffer sizing limits.
- `kvvfsEncode` / `kvvfsDecode`: binary<->text codec (hex for nonzero bytes; base-26 run-length for zeros).
- `sqlite3OsKvvfsObject`: kvvfs vfs registration object.
- `SQLITE_ENABLE_LOCKING_STYLE`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_WASI`: major Unix VFS behavior switches.
- `unixFile`, `unixInodeInfo`, `unixShmNode`, `unixShm`: core Unix per-fd/per-inode/per-shm state.
- `aSyscall[]`: runtime-overridable syscall table (`open`, `fcntl`, `mmap`, etc.) used for sandboxing/testing/fault injection.
- Lock implementations present: POSIX advisory (`unixLock`), `nolock`, `dotlock`, `flock`, VxWorks semaphore, AFP/NFS variants.

### Dependencies
- Heavy POSIX dependency: `open/read/write/fcntl/fstat/ftruncate/fsync/fdatasync/mmap/munmap/gettimeofday`.
- Optional platform branches: Apple, Linux (F2FS atomic ioctl), VxWorks, WASI, Android behavior workarounds.
- SQLite internals: `sqlite3_vfs`, `sqlite3_io_methods`, mutex APIs, URI parameter parsing, error/log helpers.

### Integration Role
- This is storage/locking infrastructure beneath SQLite pager/WAL layers.
- In this vendored `go-sqlite3` amalgamation, these routines define runtime durability and concurrency semantics for all DB I/O.
- kvvfs is registered either as default (`sqlite3_os_init` when `SQLITE_OS_KV`) or optional (`sqlite3KvvfsInit` under Unix optional mode).
- Unix VFS chooses lock strategy via finder functions (`posixIoFinder`, `dotlockIoFinder`, etc.) and composes them into `sqlite3_io_methods`.

### Risks / Fragility
- kvvfs codec and journal text format are custom; malformed data handling is conservative but brittle (decode failures map to I/O errors).
- kvvfs intentionally weak OS-like behavior (e.g., `xRandomness` returns zeros, minimal lock semantics) may be unsuitable outside intended WASM/browser scenarios.
- Buffer sizing (`SQLITE_KVOS_SZ`) tightly couples max page size and encoding expansion; changes to page size assumptions are high risk.
- Unix locking code is race-sensitive and highly platform-conditional; regressions often appear only on specific filesystems/NFS/AFP/WASI/VxWorks paths.
- Fallback lock styles (`dotlock`, `flock`, semaphore) reduce concurrency to near-exclusive access and can affect throughput.

### Study Notes
- Treat `os_kv.c` as a specialized VFS adapter; focus on key naming (`"sz"`, `"jrnl"`, page-number keys) and sync points (`xSync`, `SQLITE_FCNTL_SYNC`).
- For Unix behavior, start from `fillInUnixFile()` + finder selection, then trace lock transitions in `unixLock()/posixUnlock()`.
- For WAL issues, follow `unixOpenSharedMemory() -> unixShmMap()/unixShmLock()/unixShmUnmap()`.
- Keep compile-time matrix in view; many branches are dead unless specific macros/platforms are active.

### Chunk 8: `chunk-fabd3b12e3fb-00008-of-00037`

## Chunk `chunk-fabd3b12e3fb-00008-of-00037` (from `sqlite3-binding.c`)

### Purpose
This chunk covers a major part of SQLite’s OS abstraction layer:
- Tail of Unix VFS (`os_unix.c`): file open/delete/access/path canonicalization, dynamic loading, randomness/time, proxy-locking (macOS).
- Unix VFS registration (`sqlite3_os_init/sqlite3_os_end`).
- Start of Windows VFS (`os_win.c`): platform feature gates, syscall indirection table, Win32 memory allocator option, file/lock/shm I/O methods, temp path/full path handling.

It is the portability core that lets SQLite run safely across Unix/macOS/Windows with correct locking semantics (including WAL/shared-memory).

### Important symbols and configuration
- Unix VFS ops: `unixOpen`, `unixDelete`, `unixAccess`, `unixFullPathname`, `unixRandomness`, `unixSleep`, `unixCurrentTimeInt64`.
- macOS proxy locking: `proxyLockingContext`, `proxyTakeConch`, `proxyConchLock`, `proxyTransformUnixFile`, `proxyFileControl`.
- VFS registration macro/table: `UNIXVFS(...)`, `aVfs[]`, `sqlite3_vfs_register(...)`.
- Windows VFS core types: `winFile`, `winVfsAppData`, `winShm`, `winShmNode`.
- Windows I/O methods: `winRead`, `winWrite`, `winLock`, `winUnlock`, `winShmMap`, `winFileControl`, `winOpen`, `winDelete`, `winAccess`.
- Compile-time switches heavily shaping behavior:
  - `SQLITE_ENABLE_LOCKING_STYLE`, `SQLITE_PREFER_PROXY_LOCKING`, `__APPLE__`
  - `SQLITE_OS_WIN`, `SQLITE_OS_WINCE`, `SQLITE_WIN32_HAS_ANSI/WIDE`
  - `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_SETLK_TIMEOUT`
  - `SQLITE_WIN32_MALLOC`, `SQLITE_NO_SYNC`, `SQLITE_OMIT_LOAD_EXTENSION`

### Dependencies
- POSIX/Unix: `open`, `unlink`, `fstatfs`, `readlink/lstat/getcwd`, `nanosleep`, `gettimeofday`, `dlopen/dlsym`.
- macOS-specific: `confstr(_CS_DARWIN_USER_TEMP_DIR)`, `gethostuuid`, `statfs` flags, AFP/NFS locking styles.
- Windows APIs (via overrideable syscall table `aSyscall[]`): `CreateFile*`, `LockFileEx`, `MapViewOfFile`, `FormatMessage*`, `GetTempPath*`, etc.
- SQLite internal helpers: `fillInUnixFile`, `robust_open/close`, `sqlite3_randomness`, `sqlite3_vfs_register`, `sqlite3_uri_*`, mutex/memory/logging APIs.

### Integration role
- This code is the low-level I/O backend used by SQLite core in `go-sqlite3` vendor build.
- It translates SQLite pager/WAL lock states into OS-specific locks and shared-memory mappings.
- It also exposes runtime control hooks (`xFileControl`, `xSetSystemCall`) used by higher layers/tests.

### Risks and edge cases
- High complexity from conditional compilation; behavior differs substantially per platform/build flags.
- Proxy-locking is intricate (conch/proxy files, stale-lock breaking, host-ID checks); correctness depends on filesystem semantics.
- Potentially fragile stale lock handling (timing/retry based).
- Antivirus/network-share retry logic on Windows can mask latent I/O races.
- `nolock` modes (`unix-none`, `winIoNolockMethod`) can corrupt DB if used with concurrent writers.
- In this chunk, `proxyCheckReservedLock()` lockless path appears to do `pResOut=0` (pointer assignment) instead of `*pResOut=0`; if not a transcription artifact, that is a correctness risk.

### Study notes
- Read flow for Unix: `unixOpen` -> `fillInUnixFile` -> optional `proxyTransformUnixFile`.
- Read flow for Windows: `winOpen` + `winIoMethod` table + `winLock/winShm*` for WAL.
- Focus on how SQLite lock states map to byte ranges and how WAL shm locks are acquired/released.
- Keep track of URI/env controls: `SQLITE_FORCE_PROXY_LOCKING`, `readonly_shm`, `exclusive`, `psow`.

### Chunk 9: `chunk-fabd3b12e3fb-00009-of-00037`

## Chunk Notes: `sqlite3-binding.c` (amalgamation slice)

This chunk spans the end of `os_win.c` and most of `memdb.c`, `bitvec.c`, `pcache.c`, `pcache1.c`, `rowset.c`, plus the start of `pager.c` (including `wal.h` declarations). It is core storage/runtime infrastructure, not app-level Podman code.

### 1) Windows VFS tail (`os_win.c`)
- **Purpose:** Finalizes Win32 VFS behaviors: full-path resolution, DLL loading hooks, randomness, sleep/time, last-error reporting, and VFS registration.
- **Key symbols/config:** `winFullPathname{,NoMutex}`, `winDlOpen/Sym/Close`, `winRandomness`, `winCurrentTimeInt64`, `sqlite3_os_init`; conditional branches on `SQLITE_WIN32_HAS_WIDE`, `SQLITE_OMIT_LOAD_EXTENSION`, `SQLITE_TEST`, `SQLITE_OMIT_WAL`.
- **Dependencies:** Win32 APIs (`GetFullPathName`, `LoadLibrary`, `GetSystemTimeAsFileTime`, etc.) via `os*` wrappers; SQLite mutex and VFS registration APIs.
- **Integration role:** Supplies platform VFS instances (`win32`, `win32-longpath`, `win32-none`, `win32-longpath-none`) used by pager/BTrees.
- **Risks:** Path canonicalization edge cases (UTF-8/UTF-16, UNC/Cygwin transforms), weak entropy quality assumptions, extension loading attack surface when enabled.

### 2) In-memory VFS + serialize/deserialize (`memdb.c`)
- **Purpose:** Implements `memdb` VFS and `sqlite3_serialize/sqlite3_deserialize`.
- **Key symbols/config:** `MemStore`, `MemFile`, global `memdb_g`, `memdbOpen/Close/Read/Write/Lock`, `memdbFetch/Unfetch`; flags `SQLITE_DESERIALIZE_*`; guarded by `#ifndef SQLITE_OMIT_DESERIALIZE`.
- **Dependencies:** SQLite VFS/IO method interfaces, mutex APIs, pager/btree internals, lower VFS passthrough (`ORIGVFS`) for randomness/time/DL APIs.
- **Integration role:** Enables shared or private in-memory DB backends; bridges live DB images to/from byte buffers.
- **Risks:** Concurrency correctness (shared `MemStore` refcount/mutex discipline), resize restrictions with active mmap (`nMmap`), lock-state emulation mismatches vs disk VFS semantics.

### 3) Sparse/dense bitset utility (`bitvec.c`)
- **Purpose:** Tracks page membership efficiently across sparse and dense sets.
- **Key symbols/config:** `Bitvec` with 3 representations (`aBitmap`, `aHash`, `apSub`), `sqlite3BitvecSet/Test/Clear/Destroy`; constants `BITVEC_*`.
- **Dependencies:** SQLite allocators (`sqlite3MallocZero`, stack alloc helpers).
- **Integration role:** Used by pager/savepoint/journal bookkeeping for page-tracking.
- **Risks:** Rehash/subdivision transition complexity; correctness depends on strict index normalization (`i--`, 1-based external indexing).

### 4) Pager cache middleware (`pcache.c`)
- **Purpose:** Manages dirty/clean page lifecycle above pluggable `sqlite3_pcache`.
- **Key symbols/config:** `PCache`, dirty list (`pDirty`, `pDirtyTail`, `pSynced`), `sqlite3PcacheFetch*`, `MakeDirty/Clean`, `Truncate`, `DirtyList`; stress callback path.
- **Dependencies:** Global pcache2 methods (`sqlite3GlobalConfig.pcache2.*`), `PgHdr` semantics/flags.
- **Integration role:** Central policy layer between pager and low-level cache backend (eviction, spill, dirty ordering).
- **Risks:** Dirty-list invariant bugs can cause data loss/corruption; spill decisions sensitive to `PGHDR_NEED_SYNC`.

### 5) Default pluggable cache backend (`pcache1.c`)
- **Purpose:** Default implementation of `sqlite3_pcache_methods2` with hash + LRU + memory-pool integration.
- **Key symbols/config:** `PCache1`, `PgHdr1`, `PGroup`, global `pcache1`; alloc paths (`pcache1Alloc`, bulk-local alloc, configured pagecache pool), `pcache1Fetch/Unpin/Rekey/Truncate`.
- **Dependencies:** SQLite global config (`SQLITE_CONFIG_PAGECACHE`, mutex mode, memory pressure helpers).
- **Integration role:** Actual page-frame allocator/recycler used unless app overrides pcache.
- **Risks:** Global-vs-per-cache group mode has locking tradeoffs; memory-pressure heuristics affect throughput/latency; hash resize and LRU operations are critical for correctness/perf.

### 6) RowSet structure (`rowset.c`)
- **Purpose:** Rowid set supporting insert, membership testing with batching, and sorted extraction.
- **Key symbols/config:** `RowSet`, chunked allocator, `sqlite3RowSetInsert/Test/Next`; flags `ROWSET_SORTED`, `ROWSET_NEXT`.
- **Dependencies:** DB allocator APIs (`sqlite3DbMallocRawNN`, `sqlite3DbFree`).
- **Integration role:** Query engine helper for rowid dedupe/order operations in VM execution plans.
- **Risks:** Mode exclusivity (`Test` vs `Next`) enforced by assertions; batch semantics are subtle and easy to misuse if internal invariants break.

### 7) WAL interface + pager core intro (`wal.h` + `pager.c` start)
- **Purpose:** Declares WAL API contract and documents pager state machine/invariants for rollback-journal mode.
- **Key symbols/config:** `sqlite3Wal*` APIs, `WAL_SYNC_FLAGS`, pager states (`PAGER_OPEN`..`PAGER_ERROR`), `Pager` struct fields (locks, journal offsets, savepoints, mmap, sync flags), helper paths (`pagerUnlockDb`, `pagerLockDb`, journal header read/write, playback primitives).
- **Dependencies:** VFS IO (`sqlite3Os*`), bitvec/savepoint machinery, pcache layer.
- **Integration role:** Transaction durability, locking, journal/WAL coordination, crash recovery.
- **Risks:** Highest-criticality correctness surface: lock transitions, journal header integrity, rollback playback, and error-state recovery (`UNKNOWN_LOCK`, `PAGER_ERROR`) must stay consistent to avoid corruption.

## Study Notes
- This slice is a good map of SQLite’s storage stack layering: **VFS -> pager -> pcache -> page structs -> higher btree/sql layers**.
- Most behavior is compile-time shaped (`SQLITE_OMIT_*`, `SQLITE_THREADSAFE`, WAL toggles). Build flags materially change code paths and guarantees.
- For future deep dive, prioritize:
1. Pager state transitions and journal invariants.
2. `pcache` dirty-list + spill logic.
3. `memdb` lock/refcount rules and deserialize safety.

### Chunk 10: `chunk-fabd3b12e3fb-00010-of-00037`

## CHUNK `chunk-fabd3b12e3fb-00010-of-00037` (`sqlite3-binding.c`, pager.c tail + wal.c start)

### Purpose
This chunk covers core SQLite pager transaction machinery (rollback journal + WAL paths), then transitions into WAL internals. It is the durability/concurrency control layer between higher-level B-Tree logic and VFS I/O.

### Important symbols and configuration
- Pager rollback/commit flow:
  - `pager_playback()`, `pager_playback_one_page()`, `pagerPlaybackSavepoint()`
  - `sqlite3PagerBegin()`, `sqlite3PagerCommitPhaseOne()`, `sqlite3PagerCommitPhaseTwo()`, `sqlite3PagerRollback()`
  - `syncJournal()`, `pager_write_pagelist()`, `pager_truncate()`, `sqlite3PagerSync()`
- Journal/super-journal handling:
  - `pager_delsuper()`, `readSuperJournal()`, `writeSuperJournal()`
- Locking/hot journal:
  - `hasHotJournal()`, `sqlite3PagerSharedLock()`, `pager_wait_on_lock()`
- WAL path hooks:
  - `pagerRollbackWal()`, `pagerWalFrames()`, `pagerBeginReadTransaction()`
- Page access/cache:
  - `readDbPage()`, `getPageNormal()`, `getPageMMap()`, `sqlite3PagerGet()`, `sqlite3PagerUnref*()`
- Page/journal metadata:
  - `pager_write_changecounter()`, `pPager->dbFileVers`, `PGHDR_NEED_SYNC`, `PGHDR_WRITEABLE`
- Compile-time feature switches used heavily:
  - `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_ATOMIC_WRITE`, `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`
  - `SQLITE_USE_SEH`, `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_ENABLE_SETLK_TIMEOUT`
  - `SQLITE_TEST`, `SQLITE_DEBUG`

### Dependencies
- VFS API (`sqlite3OsOpen/Read/Write/Sync/Truncate/Access/FileControl/Shm*`)
- Page cache (`sqlite3Pcache*`)
- WAL subsystem (`sqlite3Wal*`)
- Backup subsystem (`sqlite3BackupUpdate/Restart`)
- Bitvec/savepoint tracking (`sqlite3Bitvec*`, `PagerSavepoint`)
- Journal helpers (`sqlite3JournalOpen/Create/...`)

### Integration role
- Ensures atomic commit semantics for rollback-journal mode and WAL mode.
- Maintains lock transitions (`SHARED/RESERVED/EXCLUSIVE`) and hot-journal recovery.
- Synchronizes on-disk state with cache state and backup consumers.
- Exposes pager APIs consumed by upper layers (`btree`, SQL execution) for page fetch/write/savepoint/txn lifecycle.

### Risks and edge cases in this chunk
- `pager_delsuper()` loads entire super-journal into memory (explicit TODO: could exceed comfortable buffer expectations).
- Subtle lock race in hot-journal detection acknowledged in comments (possible false-positive; recovered by later playback logic).
- Many correctness paths hinge on `PGHDR_NEED_SYNC` and ordering of journal sync vs database writes.
- Complex mode matrix (rollback vs WAL, temp/mem db, exclusive mode, atomic-write capability) increases regression risk.
- Error-state transitions (`PAGER_ERROR`, `SQLITE_ABORT` paths) must remain consistent or cache/database divergence can occur.

### Study notes
- Good flow to trace:
  1. `sqlite3PagerBegin()`
  2. `sqlite3PagerWrite()/pager_write()`
  3. `sqlite3PagerCommitPhaseOne()` + `syncJournal()/pager_write_pagelist()`
  4. `sqlite3PagerCommitPhaseTwo()`  
  Then compare with rollback via `sqlite3PagerRollback()` / `pager_playback()`.
- For WAL-specific understanding, this chunk starts `wal.c` with file-format, lock model, wal-index layout, and key structures (`Wal`, `WalIndexHdr`, `WalCkptInfo`), which are foundational for frame lookup and checkpoint behavior.

### Chunk 11: `chunk-fabd3b12e3fb-00011-of-00037`

## Chunk `chunk-fabd3b12e3fb-00011-of-00037` Research Notes

### Scope and Purpose
This chunk is a large cross-section of SQLite internals inside the amalgamated `sqlite3-binding.c`, covering:

1. Late `wal.c` (WAL recovery finalization, open/close, read/write/checkpoint paths, snapshots, lock modes).
2. Embedded `btreeInt.h` type/layout definitions.
3. `btmutex.c` shared-cache mutex orchestration.
4. Early `btree.c` page/cell parsing, free-space management, pointer-map and open/lock plumbing.

It shows how SQLite preserves consistency under WAL concurrency, then transitions into B-Tree page format and cache/mutex mechanics.

### Important Symbols and Configuration
Key WAL symbols/functions in this chunk:
- WAL lifecycle: `sqlite3WalOpen`, `sqlite3WalClose`, `sqlite3WalLimit`, `sqlite3WalFile`.
- Read path: `walIndexReadHdr`, `walTryBeginRead`, `walBeginReadTransaction`, `sqlite3WalBeginReadTransaction`, `sqlite3WalEndReadTransaction`, `walFindFrame`, `sqlite3WalReadFrame`.
- Write path: `sqlite3WalBeginWriteTransaction`, `sqlite3WalEndWriteTransaction`, `walFrames`, `sqlite3WalFrames`, `walRestartLog`, `walRewriteChecksums`.
- Checkpoint path: `walCheckpoint`, `sqlite3WalCheckpoint`, `walIteratorInit/Next`, `walMergesort`.
- Snapshot path (`SQLITE_ENABLE_SNAPSHOT`): `sqlite3WalSnapshotGet/Open/Check/Unlock`, `sqlite3WalSnapshotRecover`.
- Error/recovery helpers: `walHandleException` (`SQLITE_USE_SEH`), `walBusyLock`, `WAL_RETRY`, `WAL_RETRY_PROTOCOL_LIMIT`.

Important compile-time switches seen:
- `SQLITE_ENABLE_SETLK_TIMEOUT` (blocking lock timeout support).
- `SQLITE_USE_SEH` (structured exception handling on invalid SHM mappings).
- `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_ENABLE_ZIPVFS`.
- `SQLITE_OMIT_WAL` guard around WAL subsystem.
- In btree area: `SQLITE_THREADSAFE`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_DEBUG`.

B-Tree/format symbols introduced:
- Structures: `MemPage`, `Btree`, `BtShared`, `BtCursor`, `CellInfo`, `IntegrityCk`.
- Page flags/layout: `PTF_*`, `get2byte/get4byte`, `findCell`, `PTRMAP_*`.
- Shared-cache locks: `READ_LOCK`, `WRITE_LOCK`, `BTS_*`.
- Page/cell ops: `btreeInitPage`, `btreeComputeFreeSpace`, `defragmentPage`, `allocateSpace`, `freeSpace`, `cellSize*`, `btreeParseCell*`.

### Dependencies and Coupling
- Heavy dependency on VFS/pager layer (`sqlite3Os*`, `sqlite3Pager*`, `sqlite3OsFileControl*`, SHM map/unmap/locks).
- Uses atomic read/write and memory barriers for WAL header and read-mark visibility.
- WAL lock protocol couples WRITER/CKPT/RECOVER/READ lock bytes to shared-memory layout assertions.
- B-Tree layer depends on pager pages/extras and mutex ownership discipline (`db->mutex`, `BtShared->mutex`).

### Integration Role
- WAL section is the durability/concurrency engine between pager and disk: controls frame append, checksum chains, restart/truncate, checkpoint backfill, and snapshot isolation.
- Shared-cache mutex section (`btmutex.c`) enforces deadlock-safe lock ordering across multiple Btrees in one connection.
- B-Tree section maps raw pages into structured nodes/cells, tracks free space/overflow, and validates on-disk invariants before higher-level cursor/VM logic.

### Risks and Failure Modes
- Concurrency sensitivity: WAL header dirty reads, lock races, retry loops (`WAL_RETRY`), and protocol-failure fallback (`SQLITE_PROTOCOL`).
- SHM reliability edge case: read-only/unreliable SHM falls back to heap-memory index; correctness depends on salt/checksum/frame checks.
- Data-corruption boundaries: many explicit `SQLITE_CORRUPT_*` exits for invalid offsets, freeblock chains, cell bounds, pointer-map anomalies.
- Write-path subtlety: frame overwrite requires checksum rewrite (`walRewriteChecksums`); mistakes here break WAL recovery.
- Checkpoint correctness depends on read-mark negotiation and `nBackfill`/`nBackfillAttempted` semantics.

### Study Notes
- This chunk is core for understanding SQLite WAL snapshot isolation and checkpoint safety under contention.
- For deeper study, follow call chains around `walIndexRecover`, `walIndexAppend`, and later btree balancing/insert/delete functions (chunk ends mid-`allocateTempSpace` comment).
- Assertions in this code are documentation: many encode file-format compatibility and lock-byte ABI contracts.

### Chunk 12: `chunk-fabd3b12e3fb-00012-of-00037`

## CHUNK Notes — `sqlite3-binding.c` (btree/pager core)

### Purpose in this chunk
This segment implements a large part of SQLite’s B-Tree engine behavior:
- Btree handle lifecycle (`sqlite3BtreeClose`, temp-space allocation/free).
- Runtime tuning hooks (cache/spill/page-size/mmap/sync/autovacuum setters/getters).
- File/header validation and DB bootstrap (`lockBtree`, `newDatabase`).
- Transaction control (begin/commit/rollback/savepoints, cursor invalidation).
- Auto-vacuum page relocation and pointer-map maintenance.
- Cursor creation/navigation/payload access (including overflow chains).
- Page allocation/free-list management.
- Page balancing/rebuild paths after insert/delete (`balance_*`, `insertCell*`, `dropCell`, `editPage`).
- Record insert/delete paths (`sqlite3BtreeInsert`, `sqlite3BtreeDelete`, transfer row helpers).

### Important symbols and configuration
- Core structs: `Btree`, `BtShared`, `BtCursor`, `MemPage`, `Pager`, `CellArray`.
- State/flags: `BTS_*` (`BTS_READ_ONLY`, `BTS_PAGESIZE_FIXED`, `BTS_SECURE_DELETE`, `BTS_OVERWRITE`, etc.), cursor states (`CURSOR_VALID`, `CURSOR_INVALID`, `CURSOR_FAULT`, `CURSOR_REQUIRESEEK`, `CURSOR_SKIPNEXT`).
- Pointer-map/autovacuum types: `PTRMAP_BTREE`, `PTRMAP_OVERFLOW1/2`, `PTRMAP_FREEPAGE`, `PTRMAP_ROOTPAGE`.
- Transaction levels: `TRANS_NONE/READ/WRITE`.
- Compile-time gates heavily shape behavior:
  - `SQLITE_OMIT_AUTOVACUUM`
  - `SQLITE_OMIT_WAL`
  - `SQLITE_OMIT_SHARED_CACHE`
  - `SQLITE_ENABLE_SETLK_TIMEOUT`
  - `SQLITE_DIRECT_OVERFLOW_READ`
  - `SQLITE_MAX_MMAP_SIZE`, `SQLITE_OMIT_PAGER_PRAGMAS`
  - debug/diagnostics via `SQLITE_DEBUG`, `NDEBUG`
- Key balancing helpers: `balance_quick`, `balance_deeper`, `balance_nonroot`.

### Dependencies and cross-module coupling
- Tight coupling to pager API: `sqlite3Pager*` family (locks, page IO, journaling, savepoints, WAL hooks, commit phases).
- Depends on page-format helpers/macros: `get4byte/put4byte`, varint parsing, `findCell`, `xParseCell`, `xCellSize`.
- Integrates with higher SQL layers via:
  - schema/header metadata (`sqlite3BtreeGetMeta`, schema version reads),
  - row/blob behavior (`sqlite3BtreePayloadChecked`, incrblob invalidation),
  - busy-handler and shared-cache locking.
- Autovacuum logic relies on pointer-map consistency across page moves and overflow chains.

### Integration role
This is the storage-engine “hot path” chunk. It bridges:
- Logical operations (open cursor, seek, insert/delete, transaction commands)
- Physical page operations (allocate/free/relocate/rebalance/journal sync).

Most table/index correctness, crash safety, and corruption detection in normal DML execution flows through these routines.

### Risks and fragility points
- High invariant density: many assumptions about page layout, refcounts, and cursor/page state.
- Overflow-chain handling is delicate; stale overflow caches or bad pointer-map updates can corrupt data.
- Shared-cache and transaction upgrade/downgrade paths can deadlock or misreport lock errors if altered incorrectly.
- Balancing code (`balance_nonroot`) is complex and sensitive to off-by-one/index mistakes.
- Compile-time option matrix changes control flow significantly; behavior differs across builds.
- Corruption-handling paths intentionally defensive; “optimization” edits can weaken safety checks.

### Study notes
- Read in this order:
  1. Cursor/page primitives (`moveToRoot/Child/Parent`, `accessPayload`).
  2. Transaction/lock flow (`btreeBeginTrans`, commit/rollback, cursor tripping).
  3. Free-list allocation/free (`allocateBtreePage`, `freePage2`).
  4. Rebalance pipeline (`insertCell*`, `editPage/rebuildPage`, `balance_*`).
  5. DML wrappers (`sqlite3BtreeInsert`, `sqlite3BtreeDelete`).
- Track invariants while reading:
  - `pPage->nCell/nOverflow/nFree` consistency,
  - cursor `eState` transitions,
  - pointer-map updates whenever page ownership changes.
- For debugging, focus first on transitions that touch both pager and btree state (begin/commit/rollback, relocate/balance).

### Chunk 13: `chunk-fabd3b12e3fb-00013-of-00037`

## Chunk Notes — `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (bytes `3145728-3407872`)

### Purpose (in this chunk)
This segment spans multiple SQLite amalgamated units:
- tail of **`btree.c`** (table drop/clear, meta access, integrity check, checkpoint, shared-cache/incrblob helpers),
- most of **`backup.c`** (online backup engine),
- large portion of **`vdbemem.c`** (VDBE `Mem` value lifecycle/conversion/memory ownership),
- beginning of **`vdbeaux.c`** (VDBE program/opcode construction and cleanup scaffolding).

It is core engine infrastructure for storage correctness, backup consistency, runtime value typing, and bytecode generation/execution lifecycle.

### Important symbols and configuration
- B-tree/datafile ops:
  - `sqlite3BtreeClearTable`, `btreeDropTable`, `sqlite3BtreeDropTable`
  - `sqlite3BtreeGetMeta`, `sqlite3BtreeUpdateMeta`, `sqlite3BtreeCount`
  - `sqlite3BtreeCheckpoint`, `sqlite3BtreeSetVersion`, `sqlite3BtreeLockTable`
- Integrity check path (`#ifndef SQLITE_OMIT_INTEGRITY_CHECK`):
  - `checkRef`, `checkPtrmap`, `checkList`, `checkTreePage`, `sqlite3BtreeIntegrityCheck`
  - min-heap helpers `btreeHeapInsert`/`btreeHeapPull` used for page coverage/overlap verification
- Backup API:
  - `sqlite3_backup_init/step/finish/remaining/pagecount`
  - internals: `backupOnePage`, `attachBackupObject`, `backupUpdate`, `sqlite3BackupRestart`
- VDBE value system (`Mem`):
  - allocation/mutability: `sqlite3VdbeMemGrow`, `sqlite3VdbeMemMakeWriteable`, `sqlite3VdbeMemSetStr`, `sqlite3VdbeMemSetText`
  - type conversion: `sqlite3VdbeMemNumerify`, `sqlite3VdbeMemCast`, `sqlite3VdbeIntValue`, `sqlite3VdbeRealValue`
  - ownership/release: `sqlite3VdbeMemRelease`, `vdbeMemClearExternAndSetNull`
- VDBE program assembly (`vdbeaux.c` start):
  - `sqlite3VdbeCreate`, `sqlite3VdbeAddOp*`, `sqlite3VdbeChangeP*`, `sqlite3VdbeMakeReady`, `sqlite3VdbeHalt`, `sqlite3VdbeReset`
- Key compile-time gates in this chunk:
  - `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_INTEGRITY_CHECK`, `SQLITE_OMIT_WAL`
  - `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_OMIT_INCRBLOB`
  - `SQLITE_ENABLE_STAT4`, `SQLITE_DEBUG`, `SQLITE_ENABLE_EXPLAIN_COMMENTS`

### Dependencies and coupling
- Heavy coupling to pager/B-tree internals: `Pager`, `BtShared`, page headers, ptrmap, freelist metadata.
- Uses DB mutex and shared-cache lock machinery (`sqlite3BtreeEnter/Leave`, table lock queries).
- Backup path depends on pager I/O and journal/WAL mode constraints.
- VDBE value code depends on tokenizer/expression/value conversion helpers (`sqlite3AtoF`, `sqlite3Atoi64`, affinity and encoding helpers).
- VDBE aux code depends on opcode tables/properties (`sqlite3OpcodeProperty`, jump resolution conventions).

### Integration role
In `go-sqlite3` vendoring, this chunk is fundamental engine behavior, not adapter glue:
- Ensures storage structure consistency checks and metadata correctness.
- Implements robust online backup semantics under concurrent changes.
- Enforces VM value semantics (type affinity, encoding, destructor ownership).
- Builds and finalizes SQL bytecode programs and transactional halt/commit/rollback behavior.

### Risks and sharp edges
- Many paths are correctness-critical and stateful; wrong edits can corrupt DB pages or transaction semantics.
- Backup logic is sensitive to page-size mismatch, WAL/journal modes, pending-byte page handling.
- `Mem` ownership flags (`MEM_Dyn/Ephem/Static`) are easy to misuse; leaks/UAF risk if invariants break.
- Integrity-check and autovacuum branches are compile-time dependent; behavior differs across build flags.
- Label/jump resolution and opcode metadata in `vdbeaux.c` relies on opcode property contracts.

### Study notes
- Treat this as four subsystems in one chunk: `btree` integrity, `backup`, `vdbemem`, `vdbeaux`.
- For review/debug, follow call chains:
  1. Backup flow: `backup_init -> backup_step -> backupOnePage -> backup_finish`
  2. Value coercion flow: `sqlite3VdbeMemSetStr/SetText -> affinity/cast -> sqlite3ValueText`
  3. VM lifecycle: `sqlite3VdbeCreate -> AddOp* -> MakeReady -> Halt/Reset`
- Pay attention to macro-guarded code paths when comparing behavior across builds.

### Chunk 14: `chunk-fabd3b12e3fb-00014-of-00037`

## Chunk Notes: `sqlite3-binding.c` (VDBE core paths)

### Purpose
This chunk covers core SQLite VDBE mechanics: record serialization/deserialization, key comparison, cursor recovery, statement lifecycle APIs (`step/reset/finalize`), bind/result/value APIs, trace SQL expansion, and the start of opcode execution (`sqlite3VdbeExec`).

### Important Symbols and Configuration
- Record codec and sizing:
  - `sqlite3VdbeSerialGet`, `serialGet`, `serialGet7`
  - `sqlite3VdbeSerialTypeLen`, `sqlite3SmallTypeSizes`
- Comparison engine:
  - `sqlite3MemCompare`, `sqlite3IntFloatCompare`, `sqlite3BlobCompare`
  - `sqlite3VdbeRecordCompareWithSkip`, `sqlite3VdbeRecordCompare`
  - Fast paths: `vdbeRecordCompareInt`, `vdbeRecordCompareString`, `sqlite3VdbeFindCompare`
- Index/key helpers:
  - `sqlite3VdbeIdxRowid`, `sqlite3VdbeIdxKeyCompare`, `sqlite3VdbeFindIndexKey`
- Statement and API surface:
  - `sqlite3_finalize`, `sqlite3_reset`, `sqlite3_step`, `sqlite3Step`
  - bind APIs (`sqlite3_bind_*`, `vdbeUnbind`, `bindText`)
  - result/value APIs (`sqlite3_result_*`, `sqlite3_value_*`, `sqlite3_column_*`)
- Trace/debug:
  - `sqlite3VdbeExpandSql` (host-parameter rendering)
  - debug/test counters and branch-coverage scaffolding
- Key compile-time switches seen:
  - `SQLITE_ENABLE_NORMALIZE`, `SQLITE_ENABLE_STMT_SCANSTATUS`
  - `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_CURSOR_HINTS`
  - `SQLITE_MIXED_ENDIAN_64BIT_FLOAT`
  - `SQLITE_OMIT_*` feature gates, `SQLITE_DEBUG`, `SQLITE_TEST`

### Dependencies
- Heavy dependence on internal structs: `Vdbe`, `Mem`, `UnpackedRecord`, `KeyInfo`, `CollSeq`, `VdbeCursor`, `BtCursor`, `sqlite3_context`.
- Tight coupling to btree/pager interfaces:
  - `sqlite3BtreePayload*`, cursor movement/restore, WAL callback plumbing.
- Varint and record format helpers (`getVarint32`, `sqlite3VarintLen`) are foundational for correctness and corruption detection.

### Integration Role
- This is the glue between SQL runtime semantics and low-level storage format.
- It enforces SQLite type ordering, affinity behavior, NULL/NaN rules, collation behavior, and sort-order flags.
- It also exposes stable public C APIs while translating them into VDBE register/memory operations and VM state transitions.

### Risks and Edge Cases
- Corruption-sensitive code paths: many early exits rely on precise bounds checks around header/body varints and serial lengths.
- Fast compare paths assume schema/header constraints; fallback paths are correctness backstops.
- Mixed-endian float handling and NaN-as-NULL behavior are subtle portability points.
- Auxdata lifecycle (`sqlite3_set_auxdata/get_auxdata`) and destructor ownership are easy leak/double-free footguns if altered.
- API mutex/state checks (`vdbeSafety`, READY/RUN/HALT transitions) are critical to avoid misuse regressions.
- Reprepare loop in `sqlite3_step` (`SQLITE_SCHEMA`) is correctness-critical for dynamic schema/function/collation changes.

### Study Notes
- Read in this order for comprehension:
  1. Serial format (`sqlite3VdbeSerialGet` + type-length logic)
  2. `sqlite3MemCompare` and numeric/string/blob ordering
  3. Record compare fast paths vs fallback
  4. `sqlite3Step/sqlite3_step` state machine and error propagation
  5. Bind/value/result APIs and ownership semantics
  6. `sqlite3VdbeExec` opcode loop entry to connect API-level behavior to VM execution.

### Chunk 15: `chunk-fabd3b12e3fb-00015-of-00037`

## `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `00015/00037`)

### Purpose
This chunk is the core of SQLite’s VDBE execution engine plus the start of incremental BLOB and sorter subsystems (amalgamated into `sqlite3-binding.c`). It covers:
- Record decode/encode (`OP_Column`, `OP_MakeRecord`)
- Type/affinity enforcement (`OP_TypeCheck`, `OP_Affinity`)
- Cursor lifecycle and navigation (`Open*`, `Seek*`, `Found/NotFound`, `Next/Prev`, `Rowid/RowData`)
- DML/DDL bytecode (`Insert/Delete/Idx*`, `CreateBtree`, `Destroy/Clear`)
- Transaction/schema/meta operations (`Savepoint`, `AutoCommit`, `Transaction`, `ReadCookie/SetCookie`, `ParseSchema`)
- Trigger/aggregate/function execution (`Program`, `AggStep/AggFinal`, `Function/PureFunc`)
- Virtual table opcodes (`VOpen/VFilter/VColumn/VUpdate/...`)
- VM error exit path (`abort_due_to_error`, `vdbe_return`)
- Incremental blob API implementation (`sqlite3_blob_open/read/write/reopen`)
- Sorter architecture scaffolding (`VdbeSorter`, PMA readers/writers, merge model)

### Important symbols and configuration
- Key runtime structs: `VdbeCursor`, `Mem`, `Table`, `Column`, `BtCursor`, `Incrblob`, `VdbeSorter`, `MergeEngine`, `PmaReader`, `SortSubtask`.
- Critical opcode families:
  - Data format: `OP_Column`, `OP_MakeRecord`
  - Seek/match: `OP_Seek*`, `OP_Idx*`, `OP_Found`, `OP_NotFound`, `OP_IfNoHope`
  - Writes: `OP_Insert`, `OP_Delete`, `OP_IdxInsert`, `OP_IdxDelete`
  - Transactional: `OP_Savepoint`, `OP_AutoCommit`, `OP_Transaction`
  - VTAB: `OP_VFilter`, `OP_VColumn`, `OP_VUpdate`
- Compile-time feature gates heavily shape behavior:
  - `SQLITE_ENABLE_NULL_TRIM`, `SQLITE_OMIT_*` families
  - `SQLITE_ENABLE_PREUPDATE_HOOK`
  - `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_WAL`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_FOREIGN_KEY`
  - `SQLITE_ENABLE_CURSOR_HINTS`, debug/test conditionals
- Important constants/flags:
  - `OPFLAG_*` (e.g., `SEEKEQ`, `USESEEKRESULT`, `NOCHNG`, `PREFORMAT`, `SAVEPOSITION`)
  - Cursor/cache state markers (`deferredMoveto`, `cacheStatus`, `nullRow`, `seekResult`)

### Dependencies and integration role
- Deep dependency on btree/pager/vfs layers (`sqlite3Btree*`, `sqlite3Pager*`, `sqlite3Os*`).
- Depends on schema/parser machinery (`sqlite3InitOne`, `sqlite3LocateTable`, `sqlite3VdbeCreate`).
- Integrates with hooks/callback surfaces (`xUpdateCallback`, preupdate, vtab module methods).
- Blob API (`vdbeblob.c`) reuses VDBE bytecode execution for safe row targeting/locking instead of duplicating btree logic.
- Sorter module (`vdbesort.c`) provides scalable ORDER BY / CREATE INDEX external merge sort with optional worker-thread parallelism.

### Risks and sharp edges
- Very stateful cursor/cache logic; correctness depends on invariants like `deferredMoveto`, `seekOp`, `cacheStatus`.
- Corruption-handling paths intentionally tolerate some malformed record-header cases for legacy compatibility.
- Many behavior branches are compile-time gated; distro build options can materially change semantics/perf.
- Error unwinding is centralized but complex; hook/trigger/vtab callbacks can introduce subtle re-entrancy and failure modes.
- Blob write safety constraints (indexed/FK/generated/virtual/table-without-rowid restrictions) are critical to avoid integrity violations.

### Study notes
- Read this chunk by opcode families, not linearly.
- Track `Mem.flags` transitions (`MEM_Int`, `MEM_Real`, `MEM_IntReal`, `MEM_Null`, `MEM_Zero`) to understand type behavior.
- Follow one end-to-end path: `OP_MakeRecord` -> `OP_Insert` -> `OP_Seek*`/`OP_Column`.
- For blob internals, focus on `blobSeekToRow()` + generated mini-VDBE program (`TableLock/OpenRead/NotExists/Column/ResultRow`).
- For sorting, keep mental model of PMA spill/merge and `MergeEngine` tournament-tree comparisons.

### Chunk 16: `chunk-fabd3b12e3fb-00016-of-00037`

## Chunk Notes: `sqlite3-binding.c` (chunk-fabd3b12e3fb-00016-of-00037)

### Scope in this chunk
This chunk spans multiple SQLite amalgamated subfiles:
- tail/major body of `vdbesort.c` (external sorter, PMA merge, threaded merge)
- full `vdbevtab.c` (bytecode/tables_used virtual tables)
- full `memjournal.c` (in-memory rollback journal with spill-to-disk)
- full `walker.c` (AST walker utilities)
- large middle of `resolve.c` (name resolution and semantic checks)
- beginning/mid `expr.c` (expression affinity/collation/vector/codegen helpers, expr dup/delete/list ops)

---

### 1) `vdbesort.c` (sorting/PMA/merge engine)
**Purpose**
Implements SQLite’s sorter backend: in-memory list collection, spill to PMA temp files, multi-way merge, optional worker-thread acceleration, and row-by-row sorted output.

**Important symbols/config**
- Core types: `VdbeSorter`, `SortSubtask`, `PmaReader`, `PmaWriter`, `MergeEngine`, `IncrMerger`.
- Entry points: `sqlite3VdbeSorterInit`, `sqlite3VdbeSorterWrite`, `sqlite3VdbeSorterRewind`, `sqlite3VdbeSorterNext`, `sqlite3VdbeSorterRowkey`, `sqlite3VdbeSorterCompare`, reset/close.
- Optimized comparators: `vdbeSorterCompareInt`, `vdbeSorterCompareText`, generic `vdbeSorterCompare`.
- Compile/runtime knobs: `SQLITE_MAX_WORKER_THREADS`, `SQLITE_MAX_MMAP_SIZE`, `SORTER_MAX_MERGE_COUNT`, `db->nMaxSorterMmap`, `SQLITE_CONFIG_SMALL_MALLOC`.

**Dependencies**
- VFS/file APIs (`sqlite3OsOpenMalloc`, `Read/Write/Fetch/Unfetch`, file control hints).
- Thread APIs (`sqlite3ThreadCreate/Join`) when enabled.
- VDBE record unpack/compare helpers (`sqlite3VdbeRecordUnpack/Compare`).

**Integration role**
Critical path for `ORDER BY`, index creation sorting, and uniqueness checks (`OP_SorterCompare` path).

**Risks**
- Complex dual paths (mmap vs buffered I/O; single-thread vs multi-thread) increase edge-case surface.
- Thread join/swap sequencing (`vdbeIncrSwap`, join-all) is correctness-sensitive.
- Heavy reliance on cached unpacked records and flag invariants can hide subtle comparison/order bugs.

---

### 2) `vdbevtab.c` (bytecode introspection virtual tables)
**Purpose**
Exposes prepared-statement internals as virtual tables/functions: `bytecode()` and `tables_used()`.

**Important symbols/config**
- Module methods: `bytecodevtabConnect/Open/Filter/Next/Column/BestIndex/...`.
- Registration: `sqlite3VdbeBytecodeVtabInit`.
- Guards: `SQLITE_ENABLE_BYTECODE_VTAB`, `!SQLITE_OMIT_VIRTUALTABLE`.
- Optional columns gated by `SQLITE_ENABLE_STMT_SCANSTATUS`.

**Dependencies**
Uses internal VDBE inspection APIs (`sqlite3VdbeNextOpcode`, `sqlite3VdbeDisplayP4`, opcode metadata, schema hashes).

**Integration role**
Debug/analysis tooling surface; not core query execution path but tightly coupled to internal opcode structures.

**Risks**
- Accepts either SQL text or `stmt-pointer`; statement lifetime/ownership (`needFinalize`) must be correct.
- `tables_used` resolution scans schema hash tables; accuracy tied to opcode metadata and schema state.

---

### 3) `memjournal.c` (in-memory journal)
**Purpose**
Implements `sqlite3_file` journal backend that keeps data in heap chunks and optionally spills to disk.

**Important symbols/config**
- Types: `MemJournal`, `FileChunk`, `FilePoint`.
- Ops: `memjrnlRead/Write/Truncate/Close/FileSize`, spill via `memjrnlCreateFile`.
- Public wrappers: `sqlite3JournalOpen`, `sqlite3MemJournalOpen`, `sqlite3JournalCreate`, `sqlite3JournalIsInMemory`, `sqlite3JournalSize`.
- Knobs: `nSpill`, `MEMJOURNAL_DFLT_FILECHUNKSIZE`, `SQLITE_ENABLE_ATOMIC_WRITE`, `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`.

**Dependencies**
VFS open/write/close methods for spill path; otherwise heap-only chunk list management.

**Integration role**
Transaction rollback journaling for `:memory:` and memory journal mode; performance optimization for small statement journals.

**Risks**
- Spill transition must be lossless (`memjrnlCreateFile` rollback path restores in-memory state on failure).
- Chunk cursor arithmetic/readpoint caching is subtle and easy to regress.

---

### 4) `walker.c` (AST traversal)
**Purpose**
Generic walker framework for expression/select trees with callback-driven traversal control.

**Important symbols**
- `sqlite3WalkExprNN`, `sqlite3WalkExprList`, `sqlite3WalkSelect`, `sqlite3WalkSelectExpr`, `sqlite3WalkSelectFrom`.
- No-op helpers and depth tracking callbacks (`sqlite3WalkerDepthIncrease/Decrease`).
- Window-specific traversal guarded by `!SQLITE_OMIT_WINDOWFUNC`.

**Integration role**
Foundation utility used by resolver and other semantic/transform passes.

**Risks**
- Callback contract (`WRC_Continue/Prune/Abort`) must be respected to avoid partial traversal bugs.
- Deep recursion paths interact with expression-depth constraints elsewhere.

---

### 5) `resolve.c` (name/function resolution, semantic validation)
**Purpose**
Resolves identifiers to table/column/register references, validates function usage, handles aliases, ORDER/GROUP BY mapping, and correlated subquery tracking.

**Important symbols/config**
- Name resolution core: `lookupName`, `resolveAlias`, `resolveExprStep`, `resolveSelectStep`.
- Public APIs: `sqlite3ResolveExprNames`, `sqlite3ResolveExprListNames`, `sqlite3ResolveSelectNames`, `sqlite3ResolveSelfReference`.
- Behavior gates: DQS flags (`SQLITE_DqsDDL/DML`), many `NC_*` flags, trigger/upsert handling, rowid/view/rename conditionals.

**Dependencies**
Parser context (`Parse`, `NameContext`), schema metadata, auth checks, function registry, walker.

**Integration role**
Mandatory semantic phase before planning/codegen; establishes column bindings and aggregate/window legality.

**Risks**
- Extremely branch-heavy logic around JOIN/USING/FULL JOIN, aliases, trigger/upsert pseudo-tables.
- Legacy compatibility behavior (double-quoted string fallback) can mask user errors by design.

---

### 6) `expr.c` (early/mid expression utilities in this chunk)
**Purpose**
Provides expression typing/affinity/collation logic, vector comparison codegen, expression construction/duplication/deletion, and expression-list growth helpers.

**Important symbols/config**
- Affinity/collation: `sqlite3ExprAffinity`, `sqlite3ExprCollSeq`, `sqlite3CompareAffinity`.
- Vector/codegen: `codeVectorCompare`, `sqlite3ExprVectorSize`, `sqlite3ExprForVectorField`.
- Lifecycle: `sqlite3ExprAlloc/PExpr/Delete/Dup`, `sqlite3ExprListAppend*`.
- Limits: `SQLITE_MAX_EXPR_DEPTH` enforcement (`sqlite3ExprCheckHeight`), plus OMIT guards for subquery/window/CTE.

**Dependencies**
VDBE opcode emission, parser allocator, AST node flags (`EP_*` invariants).

**Integration role**
Shared low-level substrate for resolver, planner, and bytecode generation.

**Risks**
- Ownership/aliasing rules in dup/delete for `TK_SELECT_COLUMN` are subtle.
- Flag-driven structure reduction (`EP_Reduced`, `EP_TokenOnly`) is performance-critical but correctness-sensitive.

---

### Study notes
- Follow sorter lifecycle end-to-end: `SorterInit -> Write -> FlushPMA -> SetupMerge -> Rewind/Next`.
- Track `NC_*` and `EP_*` flags as first-class state machines in resolver/expr code.
- For debugging behavior differences, check compile-time feature guards first (`OMIT_*`, `ENABLE_*`, thread/mmap limits).

### Chunk 17: `chunk-fabd3b12e3fb-00017-of-00037`

## Chunk `chunk-fabd3b12e3fb-00017-of-00037` (`sqlite3-binding.c`, partial)

### Purpose
This chunk is the tail of SQLite `expr.c` plus the start of `alter.c` inside the amalgamation.  
It implements:

1. Expression analysis and codegen (constants, `IN`, subqueries, boolean jumps, register/temp management, aggregate analysis, expression comparison/implication checks).
2. `ALTER TABLE` rename/add-column internals, including SQL text rewrite/token remap machinery.

### Important symbols/configuration

- Expression list/vector handling:
  - `sqlite3ExprListAppendVector`, `sqlite3ExprListSetSortOrder`, `sqlite3ExprListSetName`, `sqlite3ExprListDelete`, `sqlite3ExprListFlags`.
- Constant/boolean simplification and checks:
  - `sqlite3ExprIdToTrueFalse`, `sqlite3ExprTruthValue`, `sqlite3ExprSimplifiedAndOr`,
    `sqlite3ExprIsConstant*`, `sqlite3ExprCanBeNull`, `sqlite3ExprNeedsNoAffinityChange`.
- `IN` operator planning/codegen:
  - `sqlite3FindInIndex`, `sqlite3CodeRhsOfIN`, `sqlite3ExprCodeIN`, `exprINAffinity`, `sqlite3ExprCheckIN`.
- Subquery codegen:
  - `sqlite3CodeSubselect`, `findCompatibleInRhsSubrtn`.
- Core expression code paths:
  - `sqlite3ExprCodeTarget`, `sqlite3ExprIfTrue`, `sqlite3ExprIfFalse`,
    `sqlite3ExprCodeTemp`, `sqlite3ExprCodeExprList`, `sqlite3ExprCodeRunJustOnce`.
- Expression equivalence/inference:
  - `sqlite3ExprCompare`, `sqlite3ExprListCompare`, `sqlite3ExprImpliesExpr`,
    `sqlite3ExprImpliesNonNullRow`, `sqlite3ExprCoveredByIndex`, `sqlite3ReferencesSrcList`.
- Aggregate plumbing:
  - `sqlite3ExprAnalyzeAggregates`, `findOrCreateAggInfoColumn`, `analyzeAggregate`.
- Temp register allocator:
  - `sqlite3GetTempReg`, `sqlite3ReleaseTempReg`, `sqlite3GetTempRange`, `sqlite3ClearTempRegCache`.
- `ALTER TABLE` entry points:
  - `sqlite3AlterRenameTable`, `sqlite3AlterFinishAddColumn`, `sqlite3AlterBeginAddColumn`,
    `sqlite3AlterRenameColumn`.
- Rename rewrite/token mapping:
  - `sqlite3RenameTokenMap`, `sqlite3RenameTokenRemap`, `renameParseSql`, `renameEditSql`,
    `renameColumnFunc`, `renameTableFunc` (partial in chunk).

Compile-time gates visible here:
- `SQLITE_OMIT_SUBQUERY`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_OMIT_FLOATING_POINT`,
  `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_OMIT_ALTERTABLE`, `SQLITE_OMIT_VIEW`,
  `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_AUTHORIZATION`, `SQLITE_OMIT_FOREIGN_KEY`,
  `SQLITE_ENABLE_UNKNOWN_SQL_FUNCTION`, `SQLITE_ENABLE_OFFSET_SQL_FUNC`, `SQLITE_DEBUG`.

### Dependencies
- Strong coupling to parser/AST (`Parse`, `Expr`, `ExprList`, `Select`, `SrcList`, `Walker`).
- VDBE bytecode layer (`Vdbe`, `sqlite3VdbeAddOp*`, opcodes like `OP_Found`, `OP_Once`, `OP_Return`).
- Schema/catalog and DDL internals (`Table`, `Index`, `Column`, `FKey`, `Trigger`, `sqlite_schema` updates).
- Function registry/collation (`FuncDef`, `sqlite3FindFunction`, collation resolution).
- Memory/error discipline via `db->mallocFailed`, parse error propagation.

### Integration role
- This is central glue between SQL semantics and executable bytecode.
- Query planning/codegen uses these routines to:
  - decide const-ness and valid rewrites,
  - optimize `IN` via index reuse/ephemeral tables/subroutines,
  - preserve SQL 3-valued logic (`TRUE/FALSE/NULL`) in jumps.
- DDL rename/add-column flows use these routines to:
  - parse existing schema SQL,
  - map parse nodes back to original tokens,
  - rewrite SQL text safely,
  - reload/validate schema after mutation.

### Risks
- Correctness-sensitive heuristics: many functions explicitly prefer false negatives over false positives; wrong positive can change query results.
- `IN`/NULL behavior is intricate; subtle branch errors can mis-handle UNKNOWN vs FALSE.
- Subroutine reuse (`EP_Subrtn`, signatures) is complex; signature mismatch risks wrong RHS reuse.
- Token remap relies on pointer identity/lifetime in parse trees; fragile if parse object ownership changes.
- ALTER rewrite operates on stored SQL text; malformed legacy SQL or edge quoting can produce migration failures.

### Study notes
1. Trace `TK_IN` end-to-end: `sqlite3ExprCodeIN` -> `sqlite3FindInIndex` -> `sqlite3CodeRhsOfIN`.
2. Compare boolean code paths: `sqlite3ExprCodeTarget` vs `sqlite3ExprIfTrue/IfFalse`.
3. Follow constant factoring lifecycle: `sqlite3ExprIsConstantNotJoin` -> `sqlite3ExprCodeRunJustOnce` -> `pConstExpr`.
4. For ALTER RENAME, follow parse/rewrite pipeline: `renameParseSql` -> walker token collection -> `renameEditSql` -> schema reload/test.

### Chunk 18: `chunk-fabd3b12e3fb-00018-of-00037`

## Chunk Notes — `sqlite3-binding.c` (bytes 4456448–4718592)

This chunk spans the end of SQLite `alter.c`, then large portions of `analyze.c`, `attach.c`, `auth.c`, and early `build.c` inside the amalgamation.

### 1) ALTER TABLE internals (end of `alter.c`)
- **Purpose:** Implements schema-text rewriting and runtime data migration for `ALTER TABLE` operations (`DROP COLUMN`, drop/add constraints, set/drop `NOT NULL`, quote-fix, post-rename validation).
- **Important symbols:**
  - Rename/validation UDFs: `renameQuotefixFunc`, `renameTableTest`
  - SQL text tokenizers/editors: `getConstraintToken`, `getConstraint`, `quotedCompare`, `skipCreateTable`
  - Constraint/column SQL UDFs: `dropColumnFunc`, `dropConstraintFunc`, `addConstraintFunc`, `findConstraintFunc`, `failConstraintFunc`
  - Parse/codegen entrypoints: `sqlite3AlterDropColumn`, `sqlite3AlterDropConstraint`, `sqlite3AlterSetNotNull`, `sqlite3AlterAddConstraint`
  - Registration: `sqlite3AlterFunctions`
- **Configuration gates:** `SQLITE_ALTER_TABLE`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_AUTHORIZATION`, `SQLITE_OMIT_GENERATED_COLUMNS`.
- **Dependencies:** Parse/walker machinery (`Parse`, `Walker`, `renameParseSql`), `sqlite_schema` SQL rewrites via `sqlite3NestedParse`, VDBE op emission, schema reload (`renameReloadSchema`), auth hook toggling.
- **Integration role:** These functions are internal UDF-assisted building blocks used by parser/codegen paths to transform DDL text and keep schema+data consistent after ALTER operations.
- **Risks:** Token-offset string surgery is sensitive to malformed/corrupt SQL text; behavior diverges with `writable_schema`; constraint-drop only supports specific constraint classes; row rewrite path for drop-column is complex and regression-prone.

### 2) ANALYZE/statistics pipeline (`analyze.c`)
- **Purpose:** Collects and loads planner stats (`sqlite_stat1`, optionally `sqlite_stat4`) for index/table cardinality and histogram guidance.
- **Important symbols:**
  - Table prep: `openStatTable`
  - State structs: `StatAccum`, `StatSample`
  - UDF trio: `statInit`, `statPush`, `statGet` (+ `callStatGet`)
  - Codegen: `analyzeOneTable`, `analyzeDatabase`, `analyzeTable`, `sqlite3Analyze`
  - Stat parsing/loading: `decodeIntArray`, `analysisLoader`, `loadStatTbl`, `loadStat4`, `sqlite3AnalysisLoad`
- **Configuration gates:** `SQLITE_OMIT_ANALYZE`, `SQLITE_ENABLE_STAT4`, `SQLITE_STAT4_SAMPLES`, `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_COSTMULT`.
- **Dependencies:** VDBE program generation (`OP_OpenRead`, `OP_Count`, `OP_Insert`, `OP_LoadAnalysis`), index metadata (`Index.aiRowLogEst`, samples), schema hash iteration, internal SQL execution.
- **Integration role:** Bridges runtime sampling and planner metadata hydration; affects query plan quality globally after `ANALYZE` or analysis reload.
- **Risks:** STAT4 adds memory/CPU overhead and complex sample selection logic; stale/corrupt stat rows can skew plans; sampling-limit path (`nAnalysisLimit`) trades precision for speed.

### 3) ATTACH/DETACH and schema-fixing (`attach.c` portion)
- **Purpose:** Implements `ATTACH`/`DETACH` execution and schema reference-fixing for DDL objects (views/triggers/indexes) so cross-db references are controlled.
- **Important symbols:**
  - Execution UDFs: `attachFunc`, `detachFunc`
  - Parser bridge: `codeAttach`, `sqlite3Attach`, `sqlite3Detach`
  - Fixer walkers: `fixExprCb`, `fixSelectCb`, `sqlite3FixInit`, `sqlite3FixSrcList`, `sqlite3FixSelect`, `sqlite3FixExpr`, `sqlite3FixTriggerStep`
- **Configuration gates:** `SQLITE_OMIT_ATTACH`, `SQLITE_OMIT_AUTHORIZATION`, `SQLITE_OMIT_TRIGGER`.
- **Dependencies:** Btree/VFS open/close, schema re-init, auth callbacks, trigger hash updates on detach.
- **Integration role:** Maintains connection-level database array and enforces semantic correctness for object definitions scoped to a schema.
- **Risks:** Attach/detach interacts with transaction state, schema resets, and lock state; failure paths must unwind `db->aDb[]` cleanly.

### 4) Authorization hooks (`auth.c` portion)
- **Purpose:** Provides compile-time permission checks via `sqlite3_set_authorizer` and helper checks during parse/resolution.
- **Important symbols:** `sqlite3_set_authorizer`, `sqlite3AuthReadCol`, `sqlite3AuthRead`, `sqlite3AuthCheck`, `sqlite3AuthContextPush/Pop`.
- **Configuration gate:** `SQLITE_OMIT_AUTHORIZATION`.
- **Integration role:** Central policy gate used broadly by parser and DDL/DML codegen.
- **Risks:** Incorrect callback return handling can deny valid operations or mask reads (`SQLITE_IGNORE` mutates expressions to `TK_NULL`).

### 5) Core schema/build helpers (start of `build.c` in this chunk)
- **Purpose:** Foundational DDL infrastructure: table locks, parse finalization, schema lookups/reset, table/index lifecycle, CREATE TABLE/VIEW plumbing, WITHOUT ROWID transforms, DROP TABLE path.
- **Important symbols (high-impact in this slice):**
  - Finalization/code orchestration: `sqlite3FinishCoding`, `sqlite3NestedParse`
  - Schema lookup/reset: `sqlite3FindTable`, `sqlite3LocateTable`, `sqlite3FindIndex`, `sqlite3ResetAllSchemasOfConnection`
  - Table creation path: `sqlite3StartTable`, `sqlite3AddColumn`, `sqlite3AddPrimaryKey`, `sqlite3EndTable`, `convertToWithoutRowidTable`
  - Drop path: `sqlite3CodeDropTable`, `sqlite3DropTable`, `destroyTable`
- **Integration role:** This is the central glue that most parser reductions feed into.
- **Risks:** High coupling to parser state (`Parse` registers/opcodes/tokens); many branches gated by compile-time flags and special parse modes.

## Study Notes
1. For ALTER behavior, trace: parser entrypoint (`sqlite3Alter*`) -> internal UDF SQL rewrite -> `renameReloadSchema` -> validation pass.  
2. For ANALYZE, focus on `stat_init/push/get` lifecycle and where `STAT_GET_*` values are consumed in VDBE loops.  
3. For schema safety, pay attention to places temporarily disabling auth (`db->xAuth = 0`) and restoring it on all exits.  
4. In this amalgamated file, logical module boundaries (`alter.c`, `analyze.c`, etc.) are critical for navigation; treat each as its original source unit.

### Chunk 19: `chunk-fabd3b12e3fb-00019-of-00037`

## Chunk `chunk-fabd3b12e3fb-00019-of-00037` (`sqlite3-binding.c`, partial)

### Purpose
This chunk spans several SQLite amalgamation units and mainly covers SQL compilation/runtime plumbing for:
- Index creation/rebuild/drop and index metadata/statistics.
- Source-list (`FROM`) AST construction and lifecycle.
- Transaction/savepoint/schema-verification codegen.
- Collation/function lookup/registration internals.
- `DELETE` statement planning and VDBE code generation.
- Built-in scalar/aggregate/window SQL function implementations and registration.
- Beginning of foreign-key enforcement internals.

### Important symbols and configuration
- Index pipeline: `sqlite3CreateIndex`, `sqlite3RefillIndex`, `sqlite3DropIndex`, `sqlite3DefaultRowEst`, `sqlite3KeyInfoOfIndex`.
- Parse tree containers: `sqlite3SrcListAppend*`, `sqlite3SrcListDelete`, `sqlite3IdList*`, `sqlite3SrcItemAttachSubquery`.
- Transaction/codegen: `sqlite3BeginTransaction`, `sqlite3EndTransaction`, `sqlite3Savepoint`, `sqlite3BeginWriteOperation`, `sqlite3MultiWrite`, `sqlite3MayAbort`.
- Collation/function internals: `sqlite3FindCollSeq`, `sqlite3GetCollSeq`, `sqlite3LocateCollSeq`, `sqlite3FindFunction`, `matchQuality`.
- DELETE path: `sqlite3DeleteFrom`, `sqlite3GenerateRowDelete`, `sqlite3GenerateRowIndexDelete`, `sqlite3GenerateIndexKey`.
- Built-ins in `func.c`: string/numeric/meta/aggregate/window functions, plus registration in `sqlite3RegisterBuiltinFunctions`.
- FK start: `sqlite3FkLocateIndex`, `fkLookupParent`, helper expression builders.
- Key compile-time gates: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_CASE_SENSITIVE_LIKE`, `SQLITE_ENABLE_PERCENTILE`, `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_FOREIGN_KEY`.

### Dependencies
- Heavy use of VDBE opcode emission (`OP_*`) and parser state (`Parse`, `Expr`, `SrcList`, `Index`, `Table`).
- Depends on schema/hash/collation/function registries (`Schema`, `Hash`, `CollSeq`, `FuncDef`).
- Tied to B-tree/pager/vfs interfaces for temp DB and schema/file handling.
- Interacts with auth hooks, triggers, FK engine, and query planner (`WhereInfo`, one-pass delete).

### Integration role
This is core compiler/runtime glue: it converts SQL AST into bytecode, manages schema objects, resolves collations/functions, and enforces runtime semantics (constraints, triggers, delete behavior). It is central to correctness and performance across DDL, DML, and expression/function evaluation.

### Risks and edge cases
- High behavior variability from compile-time flags and `#ifdef` branches.
- Index/collation edge handling is strict; missing collation can mark index `bNoQuery`.
- DELETE one-pass/triggers/FK interactions are complex and easy regression points.
- LIKE/GLOB matcher has guarded pattern-length limits due to potential worst-case `N^2`.
- Deferred FK counter design is intentionally simple but has known diagnostic limitations.
- Multiple memory-allocation paths with OOM-sensitive cleanup logic.
- Chunk ends mid-`fkey.c` (`fkScanChildren`), so FK flow is incomplete in this view.

### Study notes
- Trace end-to-end flows:
  - `CREATE INDEX` -> `sqlite3CreateIndex` -> `sqlite3RefillIndex`.
  - `DELETE` -> `sqlite3DeleteFrom` -> `sqlite3GenerateRowDelete` -> index/FK/trigger actions.
  - function call resolution: `sqlite3FindFunction` + `matchQuality`.
- Track where `sqlite3MayAbort`/`sqlite3MultiWrite` are set; they control statement journaling safety.
- For feature work, always verify active compile options first; many functions are conditionally compiled.

### Chunk 20: `chunk-fabd3b12e3fb-00020-of-00037`

### Chunk Scope (partial `sqlite3-binding.c` amalgamation)
This chunk is a **cross-file slice inside one amalgamated C source** and covers tails/starts of: `fkey.c`, `insert.c`, `legacy.c`, `loadext.c` (plus embedded `sqlite3ext.h`), and generated `pragma.h`.

### 1) `fkey.c` tail — FK enforcement, action trigger synthesis, cleanup
**Purpose**
- Generates VDBE code for foreign-key validation and actions (check parent/child existence, deferred counters, cascade/set-null/set-default/restrict behavior).
- Maintains FK trigger cache and FK metadata lifecycle.

**Important symbols / config**
- Core routines: `sqlite3FkCheck`, `sqlite3FkActions`, `sqlite3FkRequired`, `fkActionTrigger`, `sqlite3FkDropTable`, `sqlite3FkDelete`.
- Helper predicates: `fkChildIsModified`, `fkParentIsModified`, `isSetNullAction`.
- VDBE ops seen: `OP_FkCounter`, `OP_FkIfZero`, `OP_IsNull`, `OP_HaltConstraint`.
- Feature gates: `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_TRIGGER`, `SQLITE_DeferFKs`, `SQLITE_FkNoAction`.

**Dependencies / integration role**
- Tightly coupled with parser/codegen (`Parse`, `Expr`, `SrcList`, `WhereBegin/End`, trigger subsystem).
- Called in DML paths (insert/update/delete) and schema-drop flow.

**Risks**
- High semantic complexity around deferred/immediate counters and trigger interactions.
- Special-case behavior during `DROP TABLE` and missing parent tables can be subtle.
- Action-trigger caching must be invalidated on schema changes (`sqlite3FkClearTriggerCache`).

**Study notes**
- Trace `sqlite3FkCheck()` in both parent-side and child-side loops.
- Pay attention to self-referential FK handling and WITHOUT ROWID differences.

---

### 2) `insert.c` (large middle) — INSERT pipeline, constraints, UPSERT, xfer opt
**Purpose**
- Main INSERT code generator (`sqlite3Insert`) and supporting routines for table/index opening, affinity/type checks, generated columns, autoincrement, constraint checks, and completion.

**Important symbols / config**
- Entrypoint: `sqlite3Insert`.
- Key helpers:  
  - Open/cursor: `sqlite3OpenTable`, `sqlite3OpenTableAndIndices`  
  - Affinity/type: `sqlite3TableAffinity`, `sqlite3IndexAffinityStr`, `sqlite3TableAffinityStr`  
  - Generated cols: `sqlite3ComputeGeneratedColumns`  
  - Autoinc: `autoIncBegin`, `sqlite3AutoincrementBegin/End`, `autoIncStep`  
  - Constraint engine: `sqlite3GenerateConstraintChecks`, `sqlite3CompleteInsertion`  
  - Multi-row VALUES coroutine: `sqlite3MultiValues`, `sqlite3MultiValuesEnd`  
  - Fast path: `xferOptimization`, `xferCompatibleIndex`
- Conflict handling paths include `OE_*` modes plus UPSERT (`OE_Update`, `sqlite3UpsertDoUpdate`).
- Extensive compile-time gates: `SQLITE_OMIT_*`, `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_NULL_TRIM`, etc.

**Dependencies / integration role**
- Central hub tying parser AST (`Select`, `ExprList`, `Upsert`) to VDBE bytecode ops and storage engine cursors.
- Integrates with triggers, FK checks (`sqlite3FkCheck`), schema/metadata, and transaction semantics.

**Risks**
- Very high control-flow complexity (4 insert templates, many feature flags).
- Correctness sensitive around:
  - rowid/IPK generation and replacement,
  - uniqueness rechecks after REPLACE-trigger side effects,
  - generated columns + STRICT type checks,
  - coroutine/temp-table switching to avoid read/write self-conflicts.
- Performance-sensitive branches (xfer optimization, seek-result flags) can hide edge-case regressions.

**Study notes**
- Follow the staged pipeline: source row production → column mapping/defaults → triggers → rowid/gen cols → constraints → FK → final writes.
- For debugging behavior, inspect conflict-resolution branches in `sqlite3GenerateConstraintChecks()` first.

---

### 3) `legacy.c` — `sqlite3_exec` convenience API
**Purpose**
- Implements `sqlite3_exec`: prepare/step/finalize loop over possibly multiple SQL statements with optional callback.

**Important symbols**
- `sqlite3_exec`, callback flow (`xCallback`), `SQLITE_NullCallback` behavior.

**Dependencies / role**
- Uses prepare/step/finalize APIs; mutex-protected connection access; translates errors to `pzErrMsg`.

**Risks**
- Callback abort path (`SQLITE_ABORT`) and OOM handling need care.
- Not performance-optimized for repeated execution compared to prepared statements.

**Study notes**
- Good reference for canonical statement execution lifecycle and error unwinding.

---

### 4) `loadext.c` + embedded `sqlite3ext.h` — extension ABI and dynamic loading
**Purpose**
- Defines extension API thunk table (`sqlite3_api_routines`) and runtime extension loading/registration lifecycle.

**Important symbols / config**
- Loader APIs: `sqlite3_load_extension`, `sqlite3_enable_load_extension`, `sqlite3CloseExtensions`.
- Auto-extension APIs: `sqlite3_auto_extension`, `sqlite3_cancel_auto_extension`, `sqlite3_reset_auto_extension`, `sqlite3AutoLoadExtensions`.
- Static thunk table: `sqlite3Apis`.
- Security gate: `SQLITE_LoadExtension` flag must be enabled.
- Feature-based NULLing of APIs via `#ifdef SQLITE_OMIT_*`.

**Dependencies / role**
- Depends on VFS dynamic loader hooks (`sqlite3OsDlOpen/DlSym/DlClose`).
- Serves as ABI boundary for loadable extensions across SQLite versions.

**Risks**
- Security-sensitive: enabling extension loading broadens attack surface.
- ABI compatibility relies on append-only growth of `sqlite3_api_routines`.
- Entry-point name fallback logic is platform/path sensitive.

**Study notes**
- Review default entry-point resolution and authorization checks before using in embedded products.

---

### 5) `pragma.h` (generated table start) — pragma metadata registry
**Purpose**
- Generated lookup table for PRAGMA name/type/flags/column schemas (`aPragmaName`, `pragCName`, `PragTyp_*`, `PragFlg_*`).

**Important symbols**
- `PragmaName` entries encode behavior categories and parser/runtime flags.
- Comment indicates source of truth is generator script (`mkpragmatab.tcl`), not manual edits.

**Dependencies / role**
- Consumed by `pragma.c` dispatcher for fast pragma resolution and result-shape control.

**Risks**
- Manual edits to generated file are fragile and may be overwritten.
- Build-flag conditionals alter available pragmas; tests must match compile configuration.

**Study notes**
- Treat this as declarative metadata; implementation behavior lives in `pragma.c` switch logic.

### Chunk 21: `chunk-fabd3b12e3fb-00021-of-00037`

### Chunk Notes: `sqlite3-binding.c` (pragma.c → prepare.c → select.c transition)

- **Purpose:** This chunk covers three core subsystems in SQLite’s amalgamation: PRAGMA execution (`sqlite3Pragma` and helpers), SQL/schema preparation (`sqlite3Prepare*`, `sqlite3Init*`), and early SELECT execution/planning helpers (`select.c` setup, DISTINCT/sorter/join handling).
- **Scope boundary:** It begins mid-`pragma.c`, includes a large PRAGMA switch and pragma virtual table module, then transitions into `prepare.c`, and finally into the opening/mid sections of `select.c` (ending mid-function).

- **Key symbols and behavior (PRAGMA):**
- `SQLITE_DEFAULT_OPTIMIZE_LIMIT` defaulted to `2000`; used by `PRAGMA optimize` to cap ANALYZE runtime.
- Parsers/helpers: `getSafetyLevel`, `sqlite3GetBoolean`, `getLockingMode`, `getAutoVacuum`, `getTempStore`.
- Core dispatcher: `sqlite3Pragma(...)` does auth checks, optional `SQLITE_FCNTL_PRAGMA` handoff to VFS, pragma lookup (`pragmaLocate`), then opcode generation per pragma type.
- High-impact handlers shown: `journal_mode`, `synchronous`, `cache_size`, `cache_spill`, `mmap_size`, `temp_store(_directory)`, `auto_vacuum`, `integrity_check/quick_check`, `optimize`, `wal_checkpoint`, `analysis_limit`, heap/thread limits.
- Introspection output handlers: `table_info`, `table_list`, `index_info`, `function_list`, `module_list`, `pragma_list`, etc.
- Virtual-table bridge: `pragmaVtab*` and `sqlite3PragmaVtabRegister` expose pragmas as eponymous virtual tables (`pragma_*`).

- **Key symbols and behavior (prepare/init):**
- Corruption/error path: `corruptSchema`.
- Schema bootstrap/read: `sqlite3InitCallback`, `sqlite3InitOne`, `sqlite3Init`, `sqlite3ReadSchema`, `schemaIsValid`.
- Statement compile/retry path: `sqlite3Prepare`, `sqlite3LockAndPrepare`, `sqlite3Reprepare`, API entrypoints `sqlite3_prepare*` and UTF-16 variants.
- Parse lifecycle management: `sqlite3ParseObjectInit`, `sqlite3ParseObjectReset`, `sqlite3ParserAddCleanup`.
- Important retry/robustness constant: `SQLITE_MAX_PREPARE_RETRY` (default 25).

- **Key symbols and behavior (select.c portion):**
- Core structs: `DistinctCtx`, `SortCtx`, `RowLoadInfo`.
- Construction/cleanup: `sqlite3SelectNew`, `sqlite3SelectDelete`, `clearSelect`.
- Join normalization/rewrites: `sqlite3JoinType`, `sqlite3ProcessJoin`, `sqlite3SetJoinExpr`, `unsetJoinExpr`.
- Inner-loop data flow: `innerLoopLoadRow`, `makeSorterRecord`, `pushOntoSorter`, `selectInnerLoop`.
- DISTINCT machinery: `codeDistinct`, `fixDistinctOpenEph`.
- Sort tail emission: `generateSortTail`.
- Metadata/type propagation: `columnTypeImpl`, `generateColumnTypes`, `sqlite3GenerateColumnNames`, `sqlite3ColumnsFromExprList`, `sqlite3SubqueryColumnTypes`.
- Compound/recursive SELECT flow appears with `multiSelect*`, including recursive CTE queue/distinct logic.

- **Compile-time configuration dependencies:**
- Heavy use of feature gates: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_OS_WIN`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_SORTER_REFERENCES`, `SQLITE_OMIT_CTE`, `SQLITE_OMIT_UTF16`, etc.
- Behavior materially changes per build flags (available pragmas, introspection, UTF16 APIs, virtual tables, locking style, integrity checks).

- **Integration role in system:**
- PRAGMA layer is the control plane for connection/runtime/storage tuning and diagnostics.
- Prepare/init layer is the compiler front door plus schema loading/validation safety net.
- Select layer ties parser output to VDBE bytecode for row production, ordering, distinctness, and compound query execution.

- **Risks / sharp edges:**
- PRAGMA side effects can be connection-wide (`flags`, pager settings) and sometimes all-database (`locking_mode`, `cache_spill` behavior paths).
- Some pragmas are restricted by transaction state or defensive mode (`synchronous` in txn, `journal_mode=off`, `schema_version` writes).
- `integrity_check` and `optimize` can be expensive on large schemas; runtime limits are heuristic.
- Schema loading is corruption-sensitive; malformed `sqlite_schema` can trigger partial-load/no-schema-error fallback modes.
- Complex SELECT rewrite/bytecode paths are easy regression points (especially JOIN ON/USING semantics, DISTINCT strategy, sorter-reference optimization).

- **Study notes (recommended reading path):**
- Start with `sqlite3Pragma` dispatch + `PragmaName` table usage.
- Then trace `sqlite3_prepare_v3` → `sqlite3LockAndPrepare` → `sqlite3Prepare` → `sqlite3RunParser`.
- For query execution, follow `selectInnerLoop` + `pushOntoSorter` + `generateSortTail`, then compound paths (`multiSelect*`).

### Chunk 22: `chunk-fabd3b12e3fb-00022-of-00037`

## Source Chunk Notes: [`sqlite3-binding.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c)

### Purpose
This chunk is a core optimizer/codegen slice from SQLite’s `select.c` (plus start of `table.c` and `trigger.c`), implementing:
- SELECT result routing and compound-SELECT merge execution.
- Subquery flattening, predicate push-down, constant propagation, cursor renumbering, and wildcard expansion.
- Aggregate planning/codegen (`GROUP BY`, `DISTINCT`, `min/max`, `count(*)` fast-path).
- FROM-term subquery execution strategy (coroutine/materialize/reuse CTE/view).
- Legacy API wrapper (`sqlite3_get_table`) and trigger creation/deletion plumbing.

### Important symbols and configuration
- Output/codegen: `generateOutputSubroutine()`, `multiSelectByMerge()`, `sqlite3Select()`.
- Flatten/substitution: `SubstContext`, `substExpr*()`, `flattenSubquery()`, `renumberCursors()`.
- Predicate/constant optimizations: `pushDownWhereTerms()`, `propagateConstants()`, `disableUnusedSubqueryResultColumns()`.
- Aggregate pipeline: `minMaxQuery()`, `isSimpleCount()`, `assignAggregateRegisters()`, `resetAccumulator()`, `updateAccumulator()`, `finalizeAggFunctions()`.
- SELECT prep/expansion: `selectExpander()`, `sqlite3SelectExpand()`, `sqlite3SelectPrep()`.
- CTE resolution/materialization control: `searchWith()`, `resolveFromTermToCte()`, `sqlite3WithPush()`.
- Compile-time gates heavily shape behavior: `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_CTE`, `SQLITE_OMIT_COMPOUND_SELECT`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_ALLOW_ROWID_IN_VIEW`, `SQLITE_ENABLE_NULL_TRIM`, debug/trace flags.

### Dependencies and integration role
- Deeply coupled with VDBE op emission (`OP_*` instructions), expression walkers, `where.c` planner outputs, and parser cleanup/lifetime management.
- This is the planner-to-bytecode bridge for SELECT: rewrites AST, chooses execution strategy, then emits low-level VM program.
- `table.c` and `trigger.c` portions provide compatibility API plumbing and DDL/runtime trigger integration used by higher SQL layers.

### Risks / correctness hotspots
- JOIN semantics safety: flattening and ON-clause movement have many restrictions; wrong bypass risks semantic regressions (especially LEFT/RIGHT/FULL joins).
- Affinity/collation correctness: constant propagation and compound merge rely on precise collation/affinity handling.
- Memory/lifetime complexity: many dup/free/deferred-cleanup paths; OOM/error branches are non-trivial.
- CTE recursion/materialization: misuse can cause circular-reference or duplicate-use behavior bugs.
- Aggregate + DISTINCT/ORDER BY/window interactions are highly stateful and easy to regress.

### Study notes
- Follow `tag-select-0100`..`1000` milestones inside `sqlite3Select()` to understand control flow.
- Read in this order: `sqlite3SelectPrep()` → FROM-clause optimizations (`flattenSubquery`, push-down, coroutine/materialize) → aggregate path (`updateAccumulator`/`finalizeAggFunctions`).
- Treat comments above flattening/push-down as normative rules; they encode historical bug fixes and edge-case constraints.

### Chunk 23: `chunk-fabd3b12e3fb-00023-of-00037`

## Chunk Notes: `sqlite3-binding.c` (trigger/update/upsert/vacuum/vtab/wherecode slice)

### Purpose in this chunk
This slice is core SQLite execution/compiler logic for:
- Trigger subprogram compilation and dispatch.
- `UPDATE` planning/codegen for rowid, WITHOUT ROWID, view, virtual table, `UPDATE ... FROM`, triggers, FK, generated columns, and one-pass optimizations.
- UPSERT target analysis and `DO UPDATE` execution path.
- `VACUUM`/`VACUUM INTO` orchestration.
- Virtual table module lifecycle (`create/connect/declare/config/transaction hooks`).
- WHERE planner internal structs/flags and early codegen helpers for scan/explain/range/in-loop handling.

### Important symbols and configuration
- Trigger pipeline:
  - `codeTriggerProgram`, `codeRowTrigger`, `getRowTrigger`, `sqlite3CodeRowTriggerDirect`, `sqlite3CodeRowTrigger`, `sqlite3TriggerColmask`.
  - RETURNING integration via `codeReturningTrigger` and subquery/expr resolution.
- UPDATE pipeline:
  - `sqlite3Update`, `updateFromSelect`, `updateVirtualTable`, `sqlite3ColumnDefault`.
  - Optimization helpers: `indexColumnIsBeingUpdated`, `indexWhereClauseMightChange`, `codeAllEqualityTerms`, `codeEqualityTerm`, `codeINTerm`.
- UPSERT:
  - `sqlite3UpsertAnalyzeTarget`, `sqlite3UpsertDoUpdate`, `sqlite3UpsertOfIndex`, `sqlite3UpsertNextIsIPK`.
- VACUUM:
  - `sqlite3Vacuum` (parse/codegen) and `sqlite3RunVacuum` (runtime implementation), helpers `execSql`, `execSqlF`.
- Virtual tables:
  - `sqlite3_create_module[_v2]`, `sqlite3VtabCallConnect/Create/Destroy`, `sqlite3_declare_vtab`, `sqlite3_vtab_config`, `sqlite3_vtab_on_conflict`.
  - Ref/lifetime controls: `sqlite3VtabLock/Unlock`, `vtabDisconnectAll`, `sqlite3VtabUnlockList`.
- Planner internals:
  - Structs `WhereInfo`, `WhereLoop`, `WhereLevel`, `WhereTerm`, `WhereClause`, `WhereMaskSet`.
  - Flags/macros like `WO_*`, `WHERE_*`, planner limits `SQLITE_QUERY_PLANNER_LIMIT(_INCR)`.
- Feature gates in this chunk:
  - `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_UPSERT`, `SQLITE_OMIT_VACUUM`, `SQLITE_OMIT_ATTACH`,
    `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_ENABLE_CURSOR_HINTS`,
    `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_ENABLE_EXPLAIN_COMMENTS`,
    `SQLITE_LIKE_DOESNT_MATCH_BLOBS`, `SQLITE_ENABLE_API_ARMOR`.

### Dependencies and integration role
- Heavy coupling to parser/AST (`Parse`, `Expr`, `ExprList`, `SrcList`, `Select`), VM builder (`Vdbe` opcodes), schema objects (`Table`, `Index`, `Trigger`, `Module`, `VTable`), btree/pager, FK/constraint subsystems.
- `sqlite3Update` is a central coordinator: it bridges name resolution, where-planning, trigger firing, FK checks/actions, constraint checks, index maintenance, and result counting.
- Trigger code is compiled once into `SubProgram` and reused via `OP_Program`, with recursion policy controlled by `SQLITE_RecTriggers`.
- Virtual table paths integrate both SQL planner (`WHERE_VIRTUALTABLE`) and runtime callbacks (`xFilter/xNext/xUpdate/xSync/...`), including transaction/savepoint propagation.
- WHERE codegen helpers in this slice show how loop terms become concrete VDBE seek/range/filter instructions and EQP/scanstatus metadata.

### Risks and sharp edges
- Correctness-sensitive optimization points:
  - Index-update pruning (`indexColumnIsBeingUpdated`, partial-index checks) must avoid false negatives.
  - One-pass update eligibility and cursor reuse can misbehave if constraints are underestimated.
  - Trigger column masks and BEFORE-trigger reload logic are subtle and easy to regress.
- Virtual table lifecycle/concurrency:
  - Refcount and deferred disconnect (`pDisconnect`) are mutex-sensitive.
  - `sqlite3_declare_vtab` misuse or incomplete declaration causes hard failures.
- VACUUM safety:
  - Temporary attach/copy flow manipulates global DB flags and schema state; errors must restore state exactly.
  - `VACUUM INTO` rejects pre-existing non-empty targets.
- UPSERT ambiguity:
  - Duplicate ON CONFLICT targets are tolerated (`isDup`) for compatibility, which can hide dead clauses.
- Amalgamation maintenance risk:
  - Many compile-time branches create behavior drift across builds; testing must match enabled macros.

### Study notes
- Trace update flow starting at `sqlite3Update` with these decision forks:
  - `IsVirtual`, `isView`, `nChangeFrom`, `pUpsert`, `eOnePass`, `chngKey`.
- For trigger behavior, follow `sqlite3CodeRowTrigger` → `sqlite3CodeRowTriggerDirect` → `OP_Program`.
- For UPSERT debugging, map conflict target resolution in `sqlite3UpsertAnalyzeTarget` before inspecting `sqlite3UpsertDoUpdate`.
- For vtab issues, inspect constructor path (`vtabCallConstructor`) and transaction hooks (`sqlite3VtabBegin/Sync/Commit/Rollback/Savepoint`).
- For planner/codegen understanding, pair `WhereLoop.wsFlags` meanings with `sqlite3WhereCodeOneLoopStart` branches (IPK, indexed range, virtual table, OR paths).

### Chunk 24: `chunk-fabd3b12e3fb-00024-of-00037`

## CHUNK Notes: `sqlite3-binding.c` (wherecode/whereexpr/where.c slice)

**Purpose**
This chunk covers a core path of SQLite query planning/execution for `WHERE` processing:
- Finishing loop codegen for OR-optimized scans and outer joins (`wherecode.c` tail).
- Expression-term analysis and rewriting into index-usable forms (`whereexpr.c`).
- Core planner loop/cost machinery and index/virtual-table integration (`where.c` start/middle).

**Important symbols and behavior**
- OR-loop codegen: duplicate elimination via `RowSet` (`OP_RowSetTest`) or ephemeral PK index for `WITHOUT ROWID` tables (`OP_OpenEphemeral`, `OP_Found`, `OP_IdxInsert`), then `OP_Gosub` into shared loop body.
- `sqlite3WhereRightJoinLoop()`: builds unmatched-row pass for RIGHT JOIN using match index + bloom-like filter (`OP_Filter`/`OP_FilterAdd`) and nulling prior loop cursors.
- Term construction/analysis:
  - `whereClauseInsert()`, `exprAnalyze()`, `exprAnalyzeOrTerm()`, `whereCombineDisjuncts()`.
  - Rewrites include OR→IN conversion, BETWEEN decomposition, vector-comparison slicing, LIKE range constraints, NOT NULL virtual constraints.
  - Tracks dependencies with `prereqAll/prereqRight`, term lineage with parent/child flags (`TERM_VIRTUAL`, `TERM_DYNAMIC`, `TERM_COPIED`, etc.).
- Planner internals:
  - `whereScanInit()/whereScanNext()` term scanner with transitive equivalence (`WO_EQUIV`).
  - Loop management and dominance pruning: `whereLoopInsert()`, `whereLoopFindLesser()`, `whereLoopAdjustCost()`.
  - B-tree path enumeration: `whereLoopAddBtree()`, `whereLoopAddBtreeIndex()`, range/equality estimates.
  - Automatic index construction: `constructAutomaticIndex()` with optional bloom filter setup.
  - Virtual-table prep structures: `HiddenIndexInfo`, `allocateIndexInfo()`, `vtabBestIndex()`.

**Configuration/compile-time switches seen**
`SQLITE_OMIT_OR_OPTIMIZATION`, `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_LIKE_OPTIMIZATION`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_AUTOMATIC_INDEX`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_ENABLE_STAT4`, `SQLITE_ENABLE_COSTMULT`, `WHERETRACE_ENABLED`, bloom/skip-scan/transitive optimizations.

**Dependencies**
Heavy coupling to parser/planner/VDBE internals:
`Parse`, `Expr`, `WhereClause`, `WhereTerm`, `WhereLoop`, `WhereInfo`, `Index`, `SrcList`, VDBE op emitters, collation/affinity helpers, and vtab module callbacks (`xBestIndex`, `xFindFunction`).

**Integration role**
This is the optimizer’s transformation and loop-selection engine between SQL AST and executable bytecode:
1. Normalize/split/analyze terms.
2. Generate candidate loops (table/index/auto-index/vtab).
3. Cost and prune plans.
4. Emit VDBE control flow for chosen loop strategy, including join semantics and duplicate handling.

**Risks and sharp edges**
- Join correctness is fragile (LEFT/RIGHT/ON-term timing, `EP_OuterON/EP_InnerON`, deferred WHERE checks).
- Rewrites rely on strict affinity/collation checks; mistakes can change semantics.
- Memory ownership is intricate (`TERM_DYNAMIC` and nested OR/AND info cleanup).
- Heuristic costing (LIKE pattern length, skip-scan thresholds, auto-index penalties) can cause plan instability/regressions.
- Vector and subquery-related exclusions (notably push-down restrictions) indicate prior correctness bugs.

**Study notes**
- Trace `exprAnalyze()` term lifecycle end-to-end; most later planner behavior depends on its flags/fields.
- Follow one OR query path from `exprAnalyzeOrTerm()` to OR loop bytecode emission to understand duplicate suppression.
- Compare rowid vs `WITHOUT ROWID` handling in OR and RIGHT JOIN paths.
- For performance work, inspect `whereLoopAddBtreeIndex()` + `whereLoopOutputAdjust()` + STAT4 branches together (cost model is distributed).

### Chunk 25: `chunk-fabd3b12e3fb-00025-of-00037`

## Chunk Notes: `sqlite3-binding.c` (bytes 6291456–6553600)

### Purpose in this chunk
This segment is the tail of SQLite `where.c`, start/middle of `window.c`, and start of generated `parse.c` inside the amalgamated `sqlite3-binding.c`. It covers:
- Query planner loop construction/selection (`WHERE` core).
- Window-function rewrite and runtime VM code generation.
- Parser scaffolding/constants initialization.

### Important symbols and configuration
- Virtual table planning:
  - `whereLoopAddVirtualOne`, `whereLoopAddVirtual`, `sqlite3_vtab_collation`, `sqlite3_vtab_in`, `sqlite3_vtab_rhs_value`, `sqlite3_vtab_distinct`.
  - `HiddenIndexInfo` sidecar is assumed adjacent to `sqlite3_index_info` (strict memory-layout contract).
- Loop enumeration and costing:
  - `whereLoopAddOr`, `whereLoopAddAll`, `wherePathSatisfiesOrderBy`, `whereSortingCost`, `wherePathSolver`.
  - Heuristics: `computeMxChoice` (star-schema tuning), `whereInterstageHeuristic`, `whereShortCut`.
- Join/order optimizations:
  - `whereOmitNoopJoin`, `whereCheckIfBloomFilterIsUseful`, `whereReverseScanOrder`.
- Main planner/codegen entrypoints:
  - `sqlite3WhereBegin`, `sqlite3WhereEnd`.
- Feature flags/macros affecting behavior:
  - `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_STAT4`, `SQLITE_StarQuery`, `SQLITE_BloomFilter`, `SQLITE_OmitNoopJoin`, `SQLITE_OrderByIdxJoin`, `SQLITE_OrderBySubq`, `SQLITE_ReverseOrder`, `SQLITE_OnePass`, `WHERETRACE_ENABLED`, plus window-related `SQLITE_OMIT_WINDOWFUNC`.
- Window subsystem:
  - Built-ins: `row_number`, `rank`, `dense_rank`, `percent_rank`, `cume_dist`, `ntile`, `lead`, `lag`, `first_value`, `last_value`, `nth_value`.
  - Rewrite/codegen: `sqlite3WindowRewrite`, `sqlite3WindowUpdate`, `sqlite3WindowCodeInit`, `sqlite3WindowCodeStep`.
- Parser section start:
  - Lemon-generated parser setup (`YYNOERRORRECOVERY`, token enum `TK_*`, parser stack helpers).

### Dependencies
- Strong coupling to internal SQLite subsystems:
  - AST/expr model (`Expr`, `ExprList`, walkers).
  - Planner structs (`WhereInfo`, `WhereLoop`, `WhereTerm`, `WhereClause`).
  - VDBE bytecode emission (`sqlite3VdbeAddOp*`, labels, op rewrites).
  - Catalog/index metadata (`Table`, `Index`, collations, stats).
- Virtual table API contracts (`xBestIndex`) are validated defensively and can surface malfunction errors.

### Integration role
- This is core planner/runtime glue:
  - Chooses access paths, join order, sort strategy, distinct strategy, and emits low-level VM loops.
  - Bridges SQL window semantics into executable subquery rewrite + frame-processing bytecode.
  - Starts parser implementation block that feeds later planning stages.

### Risks and sharp edges
- Virtual table plugin correctness is critical:
  - Bad `xBestIndex` outputs (non-contiguous `argvIndex`, invalid term refs, wrong omit usage) cause hard planner errors.
- Heuristic sensitivity:
  - Star-query and interstage heuristics can change plan shape significantly; regressions are possible across data distributions.
- ORDER BY/GROUP BY correctness complexity:
  - Many flag combinations (`DISTINCTBY`, `ORDERBY_LIMIT`, `BIGNULL`, reverse scan mask) increase edge-case risk.
- Window runtime cost:
  - Some frames/functions force partition buffering and extra ephemeral cursors, raising memory and CPU cost.
- Amalgamation maintainability:
  - `parse.c` is generated; direct edits are unsafe and should target `parse.y`.

### Study notes
- Best reading flow for this chunk:
  1. `sqlite3WhereBegin`/`sqlite3WhereEnd` lifecycle.
  2. `whereLoopAddAll` → `wherePathSolver` path search/cost model.
  3. Virtual-table branch (`whereLoopAddVirtual*`) and `xBestIndex` contract checks.
  4. Window rewrite (`sqlite3WindowRewrite`) before execution (`sqlite3WindowCodeStep`).
- For debugging plans, focus on `WHERETRACE` paths and where `wsFlags`/`wctrlFlags` are set and consumed.

### Chunk 26: `chunk-fabd3b12e3fb-00026-of-00037`

## `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `chunk-fabd3b12e3fb-00026-of-00037`)

### Purpose
This chunk is the core of SQLite’s generated SQL front-end:
- Lemon-generated parser engine (`parse.c` section): parser tables, stack machine, shift/reduce logic, semantic actions.
- Start of tokenizer (`tokenize.c`): character classification, keyword recognition setup.
- Generated keyword hash (`keywordhash.h` inline): fast mapping from identifier text to token codes.

### Important symbols / configuration
- Parser control macros and limits:
  - `YYCODETYPE`, `YYACTIONTYPE`, `YYMINORTYPE`, `YYSTACKDEPTH` (default 50), `YYDYNSTACK=1`, `YYFALLBACK=1`.
  - Parser size constants: `YYNSTATE=600`, `YYNRULE=412`, `YYNTOKEN=187`.
- Core parser tables:
  - `yy_action`, `yy_lookahead`, `yy_shift_ofst`, `yy_reduce_ofst`, `yy_default`.
  - `yyFallback[]` maps many keywords to `ID` fallback.
- Parser runtime structures/functions:
  - `yyStackEntry`, `yyParser`.
  - `yyGrowStack`, `sqlite3ParserInit/Alloc/Finalize/Free`.
  - `yy_find_shift_action`, `yy_find_reduce_action`, `yy_shift`, `yy_reduce`, `yy_syntax_error`, `yy_accept`.
- Semantic-value union (`YYMINORTYPE`) carries AST-related types (`Expr*`, `Select*`, `ExprList*`, `SrcList*`, `Window*`, etc.).
- Large reduce-action switch invokes SQL semantic handlers (e.g., `sqlite3SelectNew`, `sqlite3CreateTable`, `sqlite3Insert`, `sqlite3Alter*`, window/upsert/trigger builders).
- Tokenizer setup:
  - Char classes `CC_*`, lookup table `aiClass[]` (ASCII/EBCDIC variants), `charMap`.
  - `keywordCode()` with generated arrays (`aKWHash`, `aKWNext`, `aKWLen`, `aKWOffset`, `aKWCode`, `zKWText`).

### Dependencies
- Internal SQLite types/APIs: `Parse`, `Token`, `Expr`, `Select`, `SrcList`, `With`, `Window`, `TriggerStep`, and many `sqlite3*` semantic/build functions.
- Parser stack alloc hooks: `parserStackRealloc`, `parserStackFree`, `parserStackSizeLimit`.
- Compile-time feature flags: `NDEBUG`, `YYCOVERAGE`, `YYTRACKMAXSTACKDEPTH`, `SQLITE_ASCII`/`SQLITE_EBCDIC`, `YYNOERRORRECOVERY`, `YYFALLBACK`.

### Integration role
- Receives tokens from tokenizer, executes grammar reductions, builds/links AST structures, and triggers statement compilation side effects through semantic callbacks.
- Error/diagnostic path is centralized here (`parserSyntaxError`, `sqlite3ErrorMsg`, stack overflow handling with “Recursion limit”).
- Keyword fallback and wildcard handling provide SQL compatibility behavior (keywords used contextually as identifiers).

### Risks / maintenance concerns
- Generated-table fragility: manual edits are high risk; changes should come from grammar/generator.
- Stack/recursion behavior depends on dynamic growth and size limits; malformed/deep SQL can hit overflow path.
- Memory-lifetime correctness is destructor-driven; mismatch in semantic actions can leak/free wrong AST nodes.
- Heavy compile-time branching makes behavior/debugging differ by build options.
- Keyword hash/classifier tables must stay synchronized with tokenizer/parser tokens.

### Study notes
- For parser debugging, focus on `sqlite3ParserTrace`, `yyTokenName`, `yyRuleName`, and reduce-case numbers.
- To understand a grammar behavior, trace:
  1. token code (`yyTokenName`)  
  2. shift/reduce path (`yy_find_shift_action` / `yy_reduce`)  
  3. corresponding semantic action case calling `sqlite3*` helpers.
- Tokenization and keyword matching are performance-optimized via table lookup and generated hash logic; this is critical to parse throughput.

### Chunk 27: `chunk-fabd3b12e3fb-00027-of-00037`

## Chunk `chunk-fabd3b12e3fb-00027-of-00037` (partial `sqlite3-binding.c`)

### Purpose
This chunk covers core SQLite front-end/runtime plumbing inside the amalgamation:
- SQL tokenization and parser driving (`tokenize.c` tail).
- Statement completeness checker (`complete.c`).
- Large part of public API/runtime core (`main.c`): init/shutdown, config, open/close, hooks, errors, collation/function registration, URI/open handling, WAL/snapshot helpers.
- Unlock-notify coordination (`notify.c`).
- Start of FTS3 internals/docs and interface headers (`fts3.c`, `fts3Int.h`, `fts3_tokenizer.h`, `fts3_hash.h`).

### Important symbols and configuration
- Token/keyword path:
  - `sqlite3KeywordCode`, `sqlite3_keyword_*`, `sqlite3GetToken`, `sqlite3RunParser`.
  - Context-sensitive keyword handling for window syntax: `analyzeWindowKeyword`, `analyzeOverKeyword`, `analyzeFilterKeyword`.
  - `IdChar` macro and `sqlite3IsIdChar()` affect identifier rules.
- Normalization (conditional):
  - `#ifdef SQLITE_ENABLE_NORMALIZE` → `sqlite3Normalize()` canonicalizes SQL (replaces literals with `?`, normalizes case, compresses `IN (...)` lists).
- Complete-statement detection:
  - `sqlite3_complete()`, `sqlite3_complete16()` with trigger-aware FSM (`;END;` handling).
- Core lifecycle/config:
  - `sqlite3_initialize`, `sqlite3_shutdown`, `sqlite3_config`, `sqlite3_db_config`, `sqlite3_limit`.
  - Extensive compile-time gates: `SQLITE_THREADSAFE`, `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`.
- Connection/runtime APIs:
  - Open/close: `openDatabase`, `sqlite3_open*`, `sqlite3Close`, `sqlite3LeaveMutexAndCloseZombie`.
  - Hooks: busy/progress/trace/profile/commit/update/rollback/preupdate/WAL/autovacuum.
  - Error surfaces: `sqlite3_errmsg*`, `sqlite3_errcode`, `sqlite3ErrStr`, `sqlite3_error_offset`.
- URI/file-name model:
  - `sqlite3ParseUri`, `sqlite3_create_filename`, `sqlite3_uri_parameter/key/boolean/int64`, filename split helpers.
- Unlock notify:
  - `sqlite3_unlock_notify`, `sqlite3ConnectionBlocked/Unlocked/Closed`, global blocked list under `STATIC_MAIN` mutex.
- FTS3 interface/constants:
  - Segment/doclist format commentary, merge policy constants (`FTS3_MERGE_COUNT`, `FTS3_MAX_PENDING_DATA`), tokenizer module ABI, hash API, expression/depth limits.

### Dependencies and integration role
- Tight coupling with SQLite subsystems: Lemon parser, VDBE, pager/btree, VFS, mutex, memory allocators, schema/cache.
- Many APIs are thin wrappers over internal state (`sqlite3` handle fields) with mutex discipline.
- FTS3 section establishes contract/types used by later FTS3 implementation files in same amalgamation.

### Risks and sharp edges
- Tokenizer/parser correctness is fragile (context-sensitive keywords, numeric/quoted token edge-cases, comment handling).
- Global runtime config is process-wide; misuse timing (`sqlite3_config` after init) leads to `SQLITE_MISUSE`.
- URI parsing is security-sensitive (authority, `%00`, mode/cache flags); behavior varies by compile flags.
- Callback APIs can create reentrancy/threading complexity (busy, hooks, unlock-notify).
- Close semantics differ (`sqlite3_close` vs `sqlite3_close_v2` zombie behavior) and can leak expectations if statements/backups remain.
- FTS3 constants (merge count, expression depth, pending data thresholds) are performance/memory tradeoff points.

### Study notes
- Treat this as API/control-plane code, not query-engine algorithms.
- For debugging parser issues, start at `sqlite3GetToken` + `sqlite3RunParser` token transitions.
- For connection-lifecycle bugs, trace: `openDatabase` → flags/URI parse → btree open → built-in extension init.
- For lock/wait issues in shared cache, inspect unlock-notify list transitions and deadlock detection path.
- FTS3 comments here are architecture documentation; actual behavior lives in subsequent FTS3 implementation sections.

### Chunk 28: `chunk-fabd3b12e3fb-00028-of-00037`

## Chunk Notes: `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (bytes 7077888–7340032)

### Purpose in this chunk
- Implements major parts of SQLite FTS3/FTS4 internals inside the amalgamated `sqlite3-binding.c`.
- Covers:
  - End of `fts3Int.h` internal declarations and feature flags.
  - Core `fts3.c` virtual table lifecycle, query planning/execution, doclist/poslist merge logic, deferred-token evaluation, and matchinfo/snippet/offsets hooks.
  - Full `fts3_aux.c` (`fts4aux`) virtual table for term statistics.
  - Beginning of `fts3_expr.c` parser for MATCH syntax.

### Important symbols and configuration
- Query/operator enums: `FTSQUERY_NEAR`, `FTSQUERY_NOT`, `FTSQUERY_AND`, `FTSQUERY_OR`, `FTSQUERY_PHRASE`.
- Segment scan controls:
  - Cursor sentinels: `FTS3_SEGCURSOR_PENDING`, `FTS3_SEGCURSOR_ALL`.
  - Filter flags: `FTS3_SEGMENT_REQUIRE_POS`, `...IGNORE_EMPTY`, `...COLUMN_FILTER`, `...PREFIX`, `...SCAN`, `...FIRST`.
- Core structs:
  - `Fts3MultiSegReader`, `Fts3SegFilter`, `TermSelect`, `TokenDoclist`, `Fts3TokenAndCost`.
  - `Fts3auxTable`, `Fts3auxCursor` (for `fts4aux`).
- Build/runtime feature gates:
  - `SQLITE_ENABLE_FTS3`, `SQLITE_DISABLE_FTS4_DEFERRED`, `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_ENABLE_ICU`, `SQLITE_ENABLE_FTS3_PARENTHESIS`.
  - Test/debug toggles like `sqlite3_fts3_may_be_corrupt`.
- Virtual table methods wired in `fts3Module` (xCreate/xConnect/xBestIndex/xFilter/xNext/xColumn/xUpdate/xSync/xIntegrity, etc.).

### Key dependencies in this chunk
- SQLite core APIs: vtab, statement prep/step/reset/finalize, error reporting, tokenizer interfaces, module registration.
- Internal FTS helpers declared earlier: segdir/segment readers, deferred-token cache, expression parse/free, snippet/matchinfo utilities, integrity checker.
- Tokenizer modules loaded in init: `simple`, `porter`, optional `unicode61`, optional `icu`.
- `fts4aux` depends on FTS segment iterators (`sqlite3Fts3SegReader*`) rather than content table scans.

### Integration role
- This chunk is the operational heart of FTS3/FTS4 query execution:
  - Parses MATCH expressions into expression trees.
  - Chooses query strategy (`docid`, fulltext MATCH, or fullscan) in `fts3BestIndexMethod`.
  - Executes row iteration via doclist/poslist merges and deferred token checks.
  - Exposes overloaded SQL functions (`snippet`, `offsets`, `matchinfo`, `optimize`).
- Also provides diagnostics/introspection path through `fts4aux` term statistics vtab.
- Registers both `fts3` and `fts4` modules plus tokenizer table hooks in `sqlite3Fts3Init`.

### Risks and tricky areas
- Heavy pointer arithmetic and varint decoding (`GetVarint*`, reverse scans) are corruption-sensitive.
- In-place position-list mutation (`fts3EvalNearTrim`, zero-padding) can be fragile if invariants break.
- Mixed ascending/descending doclist handling (`DOCID_CMP`, delta encoding) is subtle.
- Deferred-token optimization has complex control flow and multiple fallback paths; correctness depends on precise state sync.
- Lifecycle/resource management is non-trivial (cached seek stmt reuse, seg-reader ownership, cleanup on partial failure).
- Parser behavior differs significantly with parentheses mode enabled/disabled.

### Study notes
- Best reading order for this chunk:
  1. Vtab entry points (`fts3Module`, `fts3FilterMethod`, `fts3NextMethod`).
  2. Expression execution pipeline (`fts3EvalStart` → `fts3EvalNextRow` → `sqlite3Fts3EvalTestDeferred`).
  3. Doclist/poslist primitives (`fts3DoclistOrMerge`, `fts3PoslistPhraseMerge`, `fts3PoslistNearMerge`).
  4. `fts4aux` scan/stat aggregation logic.
  5. `fts3_expr.c` parser differences between legacy and parenthesized syntax.
- When debugging MATCH behavior, inspect both parse tree shape (`FTSQUERY_*`) and whether tokens were deferred/incremental (`pSegcsr`, `bIncr`, `bDeferred`).

### Chunk 29: `chunk-fabd3b12e3fb-00029-of-00037`

## Chunk Notes: `sqlite3-binding.c` (FTS3/FTS4 internals span)

### Scope and purpose
This chunk is a dense section of SQLite FTS3/FTS4 implementation inside the amalgamated `sqlite3-binding.c`, covering:
- FTS expression test hooks (`fts3_exprtest*`).
- Generic FTS hash table (`fts3_hash.c`).
- Built-in tokenizers (`porter`, `simple`) and tokenizer registry API.
- `fts3tokenize` virtual table module.
- Large part of write/merge/index-maintenance engine (`fts3_write.c`), including pending terms, segment readers/writers, incremental merge, optimize/rebuild/integrity-check, and xUpdate path.

### Important symbols/configuration
- Compile guards: `#if !defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS3)`.
- Test-only paths: many `#ifdef SQLITE_TEST` functions/interfaces.
- Security gate for tokenizer pointer API: `SQLITE_DBCONFIG_ENABLE_FTS3_TOKENIZER` via `fts3TokenizerEnabled()`.
- Merge/chunk tuning:
  - `FTS3_NODE_PADDING`
  - `FTS3_NODE_CHUNKSIZE`
  - `FTS3_NODE_CHUNK_THRESHOLD`
  - `FTS_MAX_APPENDABLE_HEIGHT`
- Stat IDs in `%_stat`: `FTS_STAT_DOCTOTAL`, `FTS_STAT_INCRMERGEHINT`, `FTS_STAT_AUTOINCRMERGE`.
- Large SQL statement enum (`SQL_*`) used by `fts3SqlStmt()` statement cache/binder.
- Core structs in write path: `PendingList`, `Fts3SegReader`, `SegmentWriter`, `SegmentNode`, `IncrmergeWriter`, `NodeReader`, `Blob`.

### Dependencies and integration role
- Tight integration with SQLite core APIs (`sqlite3_create_function`, `sqlite3_create_module_v2`, `sqlite3_blob_*`, `sqlite3_prepare_v3`, bind/step/reset lifecycle).
- Tokenizer registry is backed by `Fts3Hash`; tokenizers and virtual table consume the same module interface (`sqlite3_tokenizer_module`).
- Write engine coordinates `%_content`, `%_segments`, `%_segdir`, `%_docsize`, `%_stat` shadow tables.
- Query/runtime integration points:
  - Segment readers reused by query-side code (`fts3.c`) and merge code.
  - Special INSERT commands (`optimize`, `rebuild`, `integrity-check`, `merge=`, `automerge=`, `flush`) invoke maintenance workflows.
  - Deferred token/doclist support for FTS4 query optimization.

### Key behaviors observed
- Hash table supports string/binary keys, dynamic rehash, insert/replace/delete semantics, and optional key-copy ownership.
- Tokenizers:
  - `porter` does ASCII-centric stemming with fallback copier for non-[a-zA-Z]/long/digit-heavy terms.
  - `simple` lowercases ASCII and tokenizes by configurable ASCII delimiter map.
- `fts3tokenize` vtab requires `input = ?` filter and emits `(input, token, start, end, position)`.
- Segment I/O supports incremental blob reads for large nodes, with corruption guards around varint/doclist parsing.
- Merge logic covers:
  - pending-term flush to level segments,
  - level-to-level merges,
  - incremental merges with appendable-segment strategy and hints persisted in `%_stat`,
  - segment promotion/chomp/truncate/repack mechanics.
- Integrity check computes XOR checksums from both index scan and retokenized content table and compares results.

### Risks and sharp edges
- High complexity in varint/doclist parsing and segment mutation paths; corruption/OOB defenses exist but logic is intricate.
- Incremental blob loading plus pointer arithmetic is sensitive; correctness depends on padding and `fts3SegReaderRequire()` discipline.
- `fts3_tokenizer()` pointer blob API is dangerous if misused; mitigated by db-config gating and bind-origin checks.
- Tokenization/stemming behavior is intentionally ASCII-biased in critical places; multilingual expectations may not match.
- Many maintenance operations mutate multiple shadow tables; partial failures rely heavily on caller transaction semantics.

### Study notes
- For understanding data flow, trace: `sqlite3Fts3UpdateMethod` -> pending terms (`fts3PendingTermsAdd*`) -> flush/merge (`fts3SegmentMerge`, `fts3SegWriter*`) -> shadow table writes.
- For query/merge reading, focus on `Fts3SegReader` lifecycle: `...New` -> `...Next` -> docid iteration (`...FirstDocid`, `...NextDocid`).
- For admin operations, review `fts3SpecialInsert()` dispatch and downstream `optimize/rebuild/integrity-check/incrmerge` functions.
- The chunk includes both production and test-only interfaces; separate them mentally when mapping runtime behavior.

### Chunk 30: `chunk-fabd3b12e3fb-00030-of-00037`

## Chunk Scope (`sqlite3-binding.c`, bytes 7,602,176–7,864,320)
This chunk spans the end of FTS3 write/update logic, all of `fts3_snippet.c`, all of `fts3_unicode.c`, all of `fts3_unicode2.c`, and the beginning/middle of `json.c` (stops mid-`jsonEachBestIndex`).

## 1) Tail of FTS3 write path (`fts3_write.c` end)
**Purpose**
- Finalizes FTS3 row update/insert/delete flow, including conflict handling, token/docsize bookkeeping, and optimize transaction wrapper.

**Important symbols/config**
- `fts3SpecialInsert`, `fts3InsertData`, `fts3DeleteByRowid`, `fts3InsertTerms`, `fts3InsertDocsize`, `fts3UpdateDocTotals`.
- Conflict path keyed by `sqlite3_vtab_on_conflict(...)==SQLITE_REPLACE`.
- `sqlite3Fts3Optimize()` wraps `fts3DoOptimize()` in `SAVEPOINT fts3`/`RELEASE`/rollback.

**Dependencies**
- SQLite vtab APIs (`sqlite3_value_*`, `sqlite3_exec`, conflict mode).
- FTS3 segment/docsize internals and pending-term machinery.

**Integration role**
- This is the write-side consistency gate for FTS3/FTS4 virtual tables before snippet/matchinfo consumers read index state.

**Risks**
- Subtle constraint branches (`REPLACE` vs non-`REPLACE`) can produce corruption/mismatch errors if assumptions break.
- Manual size-delta arrays (`aSzDel/aSzIns`) and multi-step mutation require careful error unwinding.

**Study notes**
- Trace `nArg`-based operation modes (DELETE/INSERT/UPDATE) and rowid replacement path first; this explains many downstream invariants.

---

## 2) `fts3_snippet.c`
**Purpose**
- Implements FTS3 user-facing ranking/introspection helpers: `snippet()`, `offsets()`, and `matchinfo()` (plus caching and phrase iteration helpers).

**Important symbols/config**
- Matchinfo format flags: `p`, `c`, `n`, `a`, `l`, `s`, `x`, `y`, `b`; default `"pcx"`.
- Core structs: `MatchInfo`, `MatchinfoBuffer`, `SnippetIter`, `SnippetPhrase`, `SnippetFragment`, `TermOffset`.
- Key entrypoints: `sqlite3Fts3Snippet`, `sqlite3Fts3Offsets`, `sqlite3Fts3Matchinfo`.
- Phrase traversal: `sqlite3Fts3ExprIterate()` skips RHS of `NOT`.
- Snippet scoring: +1 per hit, +1000 for first uncovered phrase in candidate window.

**Dependencies**
- Depends on FTS3 expression tree/evaluator (`sqlite3Fts3EvalPhrasePoslist`, `sqlite3Fts3EvalPhraseStats`, deferred-token handling).
- Depends on tokenizer module (`xNext`, `xClose`) for positional extraction and snippet text reconstruction.
- Uses SQLite statement APIs to fetch column text/blob/docsize rows.

**Integration role**
- Bridges low-level postings/doclists to SQL-visible diagnostics and excerpts; critical for relevance tooling and app-side ranking logic.

**Risks**
- Bitmask limits: phrase/highlight masks use `u64`; >64 phrase behavior is moduloed (`i%64`) in some paths.
- Corruption sensitivity: many `FTS_CORRUPT_VTAB` checks when varints/column lists are malformed.
- Buffer ownership is complex (`MatchinfoBuffer` dual-slot + fallback malloc); misuse can leak/free incorrectly.
- `offsets()` restarts incremental phrase queries (`bIncr`) to avoid stale poslist pointers—easy regression area.

**Study notes**
- Read in this order: `sqlite3Fts3ExprIterate` → `fts3ExprLoadDoclists` → `fts3GetMatchinfo`/`fts3MatchinfoValues`.
- For snippet quality behavior, focus on `fts3BestSnippet` + `fts3SnippetShift` + `fts3SnippetText`.

---

## 3) `fts3_unicode.c`
**Purpose**
- Implements configurable Unicode tokenizer for FTS3/FTS4 (`unicode` tokenizer).

**Important symbols/config**
- Tokenizer structs: `unicode_tokenizer`, `unicode_cursor`.
- Config args in `unicodeCreate()`:
  - `remove_diacritics=0|1|2`
  - `tokenchars=...`
  - `separators=...`
- Character classification override via sorted exception table + binary search (`unicodeIsException`).
- Token emission via `unicodeNext()` using UTF-8 decode/fold/diacritic logic.

**Dependencies**
- Uses `sqlite3FtsUnicodeIsalnum`, `sqlite3FtsUnicodeIsdiacritic`, `sqlite3FtsUnicodeFold` (implemented in `fts3_unicode2.c`).
- Integrates through `sqlite3_tokenizer_module` interface.

**Integration role**
- Provides language-normalized token stream feeding FTS index build/query evaluation.

**Risks**
- Option parsing is strict; unknown tokenizer args return `SQLITE_ERROR`.
- Exception insertion is O(n) per new codepoint due to sorted-array inserts.
- UTF-8 boundary handling correctness is critical; malformed sequences fold to replacement behavior.

**Study notes**
- `remove_diacritics=2` preserves “complex” mappings that `=1` may simplify; verify expected search behavior per language.

---

## 4) `fts3_unicode2.c` (machine-generated)
**Purpose**
- Supplies Unicode data-driven primitives for FTS tokenization:
  - alnum classification
  - diacritic detection/removal
  - case folding

**Important symbols/config**
- `sqlite3FtsUnicodeIsalnum(int c)` with packed range tables + binary search.
- `sqlite3FtsUnicodeIsdiacritic(int c)` mask-based check for combining marks.
- `sqlite3FtsUnicodeFold(int c, int eRemoveDiacritic)` with large fold tables and `remove_diacritic()` helper.
- Guarded by `SQLITE_DISABLE_FTS3_UNICODE` and FTS3/FTS4 compile flags.

**Dependencies**
- Consumed directly by `fts3_unicode.c`.

**Integration role**
- Centralizes Unicode normalization policy used at tokenization time.

**Risks**
- Machine-generated table correctness/versioning is foundational; manual edits are explicitly forbidden.
- Behavior differences from modern Unicode versions are possible depending on table vintage.

**Study notes**
- Treat as generated data+algorithms; validate via tokenizer tests, not manual patching.

---

## 5) `json.c` (partial)
**Purpose**
- Core SQLite JSON subsystem (text JSON + JSON5 acceptance + JSONB binary format), including parsing, rendering, mutation, validation, path lookup, aggregates, and `json_each/json_tree` virtual table logic.

**Important symbols/config**
- JSONB type tags: `JSONB_NULL..JSONB_OBJECT`.
- Parser/storage structs: `JsonParse`, `JsonString`, `JsonCache`.
- Feature/behavior flags:
  - function flags `JSON_JSON`, `JSON_SQL`, `JSON_ABPATH`, `JSON_ISSET`, `JSON_AINS`, `JSON_BLOB`
  - edit ops `JEDIT_DEL/REPL/INS/SET/AINS`
  - depth cap `JSON_MAX_DEPTH` (default 1000)
- Major routines in chunk:
  - Text↔JSONB: `jsonTranslateTextToBlob`, `jsonTranslateBlobToText`, pretty variant.
  - Validation: `jsonArgIsJsonb`, `jsonbValidityCheck`, `jsonValidFunc`, `jsonErrorFunc`.
  - Path/edit engine: `jsonLookupStep`, `jsonBlobEdit`, `jsonInsertIntoBlob`.
  - Merge patch: `jsonMergePatch` (RFC-7396 behavior).
  - SQL funcs: `json_quote`, `json_array`, `json_object`, `json_extract`, `json_set/insert/replace/remove`, `json_type`, `json_pretty`, aggregates.
  - VT start: `json_each`/`json_tree` cursor/connect/column traversal and path tracking.

**Dependencies**
- Heavy SQLite core API use (`sqlite3_value_*`, result APIs, auxdata cache, virtual table interfaces, RCStr memory helpers).
- UTF-8 helpers and numeric conversion utilities from SQLite core.

**Integration role**
- This is the execution engine behind SQLite JSON SQL functions and JSON virtual tables; JSONB provides internal performance-oriented representation.

**Risks**
- Complex mutable-blob editing (`jsonBlobEdit` + payload-size patching) is high-risk for off-by-one/corruption regressions.
- Path semantics are nuanced (abbreviated paths, array negative index via `#-N`, quoted keys, JSON5 escape handling).
- Mixed strict/superficial validation modes can surprise callers if flags are misused.
- Recursive operations rely on depth counters to prevent stack blowups.

**Study notes**
- For correctness understanding, follow lifecycle: `jsonParseFuncArg` → (cache hit or parse) → lookup/edit → `jsonReturnParse`.
- The chunk ends mid-`jsonEachBestIndex`; finish that function in next chunk before drawing conclusions about planner constraints.

### Chunk 31: `chunk-fabd3b12e3fb-00031-of-00037`

## Chunk Notes: `sqlite3-binding.c` (json/rtree/geopoly/icu/fts3_icu/rbu boundary)

### Purpose (in this chunk)
This slice is a major extension hub inside the SQLite amalgamation vendored by `go-sqlite3`:

- Finishes JSON virtual table plumbing (`json_each`/`json_tree`) and JSON function registration.
- Contains most of `rtree.c` (R-Tree virtual table core): node storage, search, update/split/reinsert, integrity checks, and module registration.
- Includes optional `geopoly.c` (polygon ops implemented on top of R-Tree internals).
- Begins ICU integration (`icu.c`): ICU-backed `LIKE`, `REGEXP`, case mapping, and collations.
- Includes ICU tokenizer for FTS3 (`fts3_icu.c`).
- Starts `sqlite3rbu.c` / `sqlite3rbu.h` (resumable bulk update API docs and interfaces).

### Important symbols / configuration
- JSON VT: `jsonEachFilter`, `jsonEachModule`, `sqlite3RegisterJsonFunctions`, `sqlite3JsonVtabRegister`.
- R-Tree module core:
  - Types: `Rtree`, `RtreeNode`, `RtreeCursor`, `RtreeConstraint`, `RtreeSearchPoint`, `RtreeCell`.
  - Limits/macros: `RTREE_MAX_DIMENSIONS`, `RTREE_MAX_DEPTH`, `RTREE_MINCELLS`, `RTREE_MAXCELLS`, `RTREE_CACHE_SZ`.
  - Coord mode: `RTREE_COORD_REAL32` vs `RTREE_COORD_INT32`, `SQLITE_RTREE_INT_ONLY`.
  - VT methods: `rtreeBestIndex`, `rtreeFilter`, `rtreeNext`, `rtreeColumn`, `rtreeUpdate`, `rtreeIntegrity`.
  - Registration: `sqlite3RtreeInit`, `sqlite3_rtree_geometry_callback`, `sqlite3_rtree_query_callback`.
- Optional feature gates:
  - `SQLITE_ENABLE_GEOPOLY` enables `geopolyModule` and geopoly SQL functions.
  - `SQLITE_ENABLE_ICU` / `SQLITE_ENABLE_ICU_COLLATIONS` enable ICU extension pieces.
  - `SQLITE_ENABLE_FTS3` + ICU enables `sqlite3Fts3IcuTokenizerModule`.
- ICU symbols: `icuLikeFunc`, `icuRegexpFunc`, `icuCaseFunc16`, `icuLoadCollation`, `sqlite3IcuInit`.
- Geopoly symbols: `geopolyOverlap`, `geopolyBBox`, `geopolyUpdate`, `geopolyBestIndex`, `sqlite3_geopoly_init`.

### Dependencies
- SQLite virtual table API, statement API, blob I/O API, function registration APIs.
- ICU libraries/headers: `uregex`, `ustring`, `ucol`, `ubrk`, UTF helpers.
- Platform/compiler intrinsics for endianness and byte swap (`GCC_VERSION`, `MSVC_VERSION`, `SQLITE_BYTEORDER`).
- Optional callback contracts from host app:
  - R-Tree MATCH callbacks (`sqlite3_rtree_geometry_callback`, `sqlite3_rtree_query_callback`).
  - ICU collations loaded at runtime via SQL function.

### Integration role in repo
In Podman’s vendored `go-sqlite3` C binding, this chunk provides advanced SQLite capabilities that may be compiled in/out by build tags/CFLAGS. It is not Podman-specific logic; it is upstream SQLite extension machinery embedded in the amalgamated C source.

### Risks / sharp edges
- Heavy compile-time variability: behavior and available SQL functions change with flags (`GEOPOLY`, `ICU`, `FTS3`, `RTREE_INT_ONLY`).
- Complex memory/reference management in R-Tree node cache (`nRef`, parent links, hash table) can fail hard on corruption paths.
- Callback-driven MATCH/query functions can return errors or unexpected scoring/within semantics; correctness depends on caller implementations.
- Geopoly overlap algorithm is nontrivial sweep-line logic; sensitive to numeric precision and edge cases.
- ICU-backed LIKE/REGEXP/collation semantics differ from default SQLite behavior (potential query behavior drift).
- RBU section indicates operational caveats (rename portability, crash consistency windows), though implementation body is beyond this chunk.

### Study notes
- This is a stitched amalgamation region; logical file boundaries are marked by comments (`Begin file ...`).
- For R-Tree behavior, pair this chunk with earlier/later `rtree.c` fragments to track full lifecycle and error propagation.
- For ICU/FTS tokenizer behavior, verify actual compile flags used by this repository’s build to know if code paths are active.

### Chunk 32: `chunk-fabd3b12e3fb-00032-of-00037`

## CHUNK Notes: `sqlite3-binding.c` (RBU + virtual table modules + session prelude)

### Purpose
This chunk is the core of SQLite’s **RBU (Resumable Bulk Update)** implementation plus several optional extension modules:
- `sqlite3rbu` API and internals for resumable update/vacuum/checkpoint workflows.
- RBU custom VFS shim that intercepts WAL/SHM/file-control behavior.
- `dbstat` virtual table (page-level storage introspection).
- `sqlite_dbpage` virtual table (raw page read/write).
- `carray` virtual table / table-valued function (bind C arrays as rows).
- Start of `sqlite3session` change-record format and hashing logic.

### Important symbols / configuration
- RBU state keys/stages:
  - `RBU_STATE_*` (`STAGE`, `TBL`, `IDX`, `ROW`, `PROGRESS`, `CKPT`, `COOKIE`, `OALSZ`, `PHASEONESTEP`, `DATATBL`)
  - `RBU_STAGE_OAL`, `MOVE`, `CAPTURE`, `CKPT`, `DONE`
- RBU operation types:
  - `RBU_INSERT`, `RBU_DELETE`, `RBU_REPLACE`, `RBU_IDX_DELETE`, `RBU_IDX_INSERT`, `RBU_UPDATE`
- Major RBU structs:
  - `sqlite3rbu`, `RbuObjIter`, `RbuState`, `rbu_vfs`, `rbu_file`, `RbuFrame`
- Public RBU APIs in this chunk:
  - `sqlite3rbu_open`, `sqlite3rbu_vacuum`, `sqlite3rbu_step`, `sqlite3rbu_close`
  - `sqlite3rbu_savestate`, `sqlite3rbu_state`, `sqlite3rbu_progress`, `sqlite3rbu_bp_progress`
  - `sqlite3rbu_create_vfs`, `sqlite3rbu_destroy_vfs`, `sqlite3rbu_temp_size_limit`
- Compile-time controls seen:
  - `RBU_ENABLE_DELTA_CKSUM`
  - `SQLITE_ENABLE_8_3_NAMES`
  - `SQLITE_ENABLE_DBSTAT_VTAB`
  - `SQLITE_ENABLE_DBPAGE_VTAB`
  - `SQLITE_ENABLE_CARRAY`
  - `SQLITE_ENABLE_SESSION` + `SQLITE_ENABLE_PREUPDATE_HOOK`

### Dependencies
- Heavy dependency on SQLite internals and pager/btree/VFS/file-control APIs:
  - `sqlite3_file_control`, `sqlite3_test_control(SQLITE_TESTCTRL_IMPOSTER)`
  - pager/shm locks, WAL checkpoint primitives, schema pragmas, `sqlite_schema`
- Fossil delta logic embedded for `rbu_fossil_delta()` (`rbuDeltaApply`, checksum optional).
- Virtual tables (`dbstat`, `dbpage`, `carray`) rely on internal SQLite objects (`Btree`, `Pager`, `DbPage`) not just public API.

### Integration role
- This is infrastructure glue used by higher-level consumers (here vendored via `go-sqlite3`) to:
  - Apply large updates incrementally and resumably across process restarts.
  - Control WAL/OAL transitions safely, including staged checkpoint continuation.
  - Expose low-level inspection/debugging (`dbstat`, `dbpage`) and C-array parameterization (`carray`).
  - Prepare for session/changeset processing (format/hashing code starts at end of chunk).

### Risks / sharp edges
- **State-machine correctness is critical**: mismatch in `rbu_state` values leads to corrupt/error paths.
- **VFS lifetime risk**: explicit warning that VFS objects are not ref-counted; destroying while handles exist is undefined.
- **Locking complexity**: custom SHM lock behavior in capture/OAL stages can cause `SQLITE_BUSY`/`SQLITE_NOTICE` surprises.
- **SQL string composition** via `sqlite3_mprintf` is pervasive; OOM/error propagation must remain exact.
- **Imposter-table/test-control usage** is powerful but delicate and SQLite-version-sensitive.
- `dbpage` permits raw page writes/truncation; guarded by defensive mode but still high-impact.
- `carray` pointer-based mode can be unsafe if caller lifetime/ctype is wrong.

### Study notes
- Follow RBU flow in order: `openRbuHandle()` → stage setup (`rbuSetupOal` / `rbuSetupCheckpoint`) → `sqlite3rbu_step()` per stage → `rbuSaveState()`/`close`.
- For debugging resume issues, trace:
  - `rbuLoadState()` + `rbuSetupOal()` matching logic (`zTbl`, `zIdx`, `zDataTbl`, `nRow`).
- For WAL behavior, focus on:
  - `rbuMoveOalFile()`, `rbuSetupCheckpoint()`, `rbuCaptureWalRead()/rbuCaptureDbWrite()`.
- For extension surface area, map registration points:
  - `sqlite3DbstatRegister`, `sqlite3DbpageRegister`, `sqlite3CarrayRegister`.

### Chunk 33: `chunk-fabd3b12e3fb-00033-of-00037`

### File: `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `fabd3b12e3fb-00033-of-00037`)

**Purpose in this chunk**
- Implements the core of SQLite session/change tracking: row-change capture (preupdate hook), changeset/patchset generation, streaming I/O, apply/conflict handling, inversion, concat/changegroup, and rebase logic.
- Ends the `sqlite3session.c` amalgamated section and begins `fts5.c` with public/internal FTS5 API/type declarations.

**Important symbols and configuration**
- Change merge/build helpers: `sessionMergeValue`, `sessionMergeUpdate`, `sessionAppendUpdate`, `sessionAppendDelete`, `sessionAppendTableHdr`.
- Session table/schema management: `sessionTableInfo`, `sessionInitTable`, `sessionReinitTable`, `sessionUpdateChanges`.
- Preupdate capture path: `xPreUpdate`, `sessionPreupdateOneChange`, `sessionPreupdateEqual`, `sessionGrowHash`.
- Diff path: `sqlite3session_diff`, `sessionDiffFindNew`, `sessionDiffFindModified`, `sessionDiffHooks`.
- Serialization/iteration: `sessionChangesetStart`, `sessionChangesetNext`, `sessionReadRecord`, `sessionChangesetReadTblhdr`.
- Apply/conflict engine: `sessionChangesetApply`, `sessionApplyOneWithRetry`, `sessionConflictHandler`, `sessionRetryConstraints`.
- Rebase/changegroup: `sessionChangeMerge`, `sessionChangesetToHash`, `sessionRebase`, `sqlite3changegroup_*`, `sqlite3rebaser_*`.
- Runtime/session options: `sqlite3session_object_config` (`SIZE`, `ROWID`), `sqlite3session_config` (`STRMSIZE`), apply flags (`INVERT`, `IGNORENOOP`, `NOSAVEPOINT`, `FKNOACTION`).
- Compile guards: `SQLITE_ENABLE_SESSION && SQLITE_ENABLE_PREUPDATE_HOOK`; then FTS5 guarded by `!defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS5)`.

**Dependencies**
- Heavy reliance on SQLite internals/APIs: preupdate hooks, `sqlite3_value*`, prepared statements, varints/serialization helpers, savepoints, mutex/db status.
- Uses custom session structs (`sqlite3_session`, `SessionTable`, `SessionChange`, `SessionBuffer`, `SessionInput`, `sqlite3_changeset_iter`).
- FTS5 section introduces extension/tokenizer interfaces (`Fts5ExtensionApi`, `fts5_api`, `fts5_tokenizer_v2`) and internal config/index/storage declarations.

**Integration role**
- This is vendor-amalgamated SQLite C in `go-sqlite3`; these exported C APIs (`sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`) are the underlying engine for session/change tracking features exposed by higher layers.
- Transition into FTS5 declarations indicates this file bundles multiple SQLite subsystems in one compilation unit.

**Risks / sharp edges**
- Complex stateful conflict/apply behavior (retry/replace/deferred constraints/rebase) is easy to misuse from callers.
- Numerous OOM/corrupt-input branches; correctness depends on careful propagation/reset/finalize paths.
- Schema drift handling is strict; mismatches can yield `SQLITE_SCHEMA` or silent table-skip behavior in filtered paths.
- `sqlite_stat1` special-casing (NULL `idx` normalization) is subtle and can surprise if assumptions differ.
- Streaming parsers (`sessionInputBuffer`, table-header/record buffering) must defend against malformed varints and large sizes.

**Study notes**
- Best way to understand flow:  
  `xPreUpdate` capture → per-table hash (`SessionChange`) → `sessionGenerateChangeset` emit → iterator (`sessionChangesetNext`) parse → `sessionChangesetApply` replay/conflict resolution.
- For merge semantics, focus on `sessionChangeMerge` operation matrix and `sessionMergeUpdate`.
- For apply correctness, trace `sessionSeekToRow` + `sessionConflictHandler` + `sessionApplyOneWithRetry`.
- FTS5 content here is mostly interface scaffolding; implementation behavior is in later `fts5_*` sections.

### Chunk 34: `chunk-fabd3b12e3fb-00034-of-00037`

## CHUNK Notes — `sqlite3-binding.c` (FTS5 core/parser/aux/index internals)

### Purpose in this chunk
This slice is a major FTS5 internals block inside SQLite amalgamation. It wires together:
- Cross-module FTS5 interfaces (`storage`, `expr`, `aux`, `tokenizer`, `vocab`, Unicode helpers).
- Lemon-generated MATCH parser tables/runtime (`fts5parse.y` output).
- Built-in FTS5 auxiliary functions (`highlight`, `snippet`, `bm25`, `fts5_get_locale`).
- FTS5 utility primitives (buffer growth, varint/poslist encoding, termset/hash helpers).
- FTS5 config parsing/validation for virtual table options and runtime config keys.
- Expression tree build/eval engine (`AND/OR/NOT`, phrase/NEAR, colsets, token/synonym handling).
- In-memory token→doclist hash and on-disk `%_data` index format documentation/constants.

### Important symbols and configuration
- Parser/token constants: `FTS5_OR/AND/NOT/...`, Lemon tables (`fts5yy_action`, `fts5yy_lookahead`, rules).
- Parser controls: `fts5YYSTACKDEPTH` (fixed 100), `fts5YYNOERRORRECOVERY=1`, explicit stack overflow error.
- Aux function registration: `sqlite3Fts5AuxInit()` creates `snippet`, `highlight`, `bm25`, `fts5_get_locale`.
- Ranking internals: `Fts5Bm25Data` caches `avgdl`, per-phrase `IDF`; BM25 constants `k1=1.2`, `b=0.75`.
- Config defaults/limits: `FTS5_DEFAULT_PAGE_SIZE`, merge defaults, `FTS5_MAX_PAGE_SIZE`, delete-merge default.
- Special option parsing: `prefix`, `tokenize`, `content`, `content_rowid`, `detail`, `columnsize`, `locale`, `tokendata`, `contentless_*`.
- Runtime config keys: `pgsz`, `hashsize`, `automerge`, `usermerge`, `crisismerge`, `deletemerge`, `rank`, `secure-delete`, `insttoken`.
- Expression depth guard: `SQLITE_FTS5_MAX_EXPR_DEPTH` (default 256).
- Index rowid layout macros: `FTS5_SEGMENT_ROWID`, `FTS5_DLIDX_ROWID`, `FTS5_TOMBSTONE_ROWID`, plus structure format marker `FTS5_STRUCTURE_V2`.

### Dependencies and coupling
- Heavy dependency on SQLite core APIs: memory allocators, SQL prep/step/finalize, UDF APIs, varints.
- Depends on FTS5 interfaces from other units (`fts5_storage.c`, `fts5_expr.c`, `fts5_tokenizer.c`, `fts5_index.c` etc.) but exposed here via amalgamated static symbols.
- Tokenization path depends on tokenizer version (`pApi1` vs `pApi2`) and locale support (`xColumnLocale`, `xTokenize_v2`).
- Expression evaluation tightly coupled to `Fts5IndexIter` cursor semantics (`sqlite3Fts5IterNext/NextFrom/Eof/...`).

### Integration role
- This is the central “glue + engine” layer translating SQL `MATCH` syntax and FTS options into executable query trees and index iterator operations.
- It also provides user-facing scoring/snippet/highlight behavior and validates feature combinations (`detail`, contentless modes, locale, tokendata).
- Index/hash/rowid format constants here define storage contracts that must remain stable across read/write and version transitions.

### Risks and sharp edges
- Parser stack fixed-size by default; deeply nested expressions can overflow (`fts5: parser stack overflow`).
- Feature compatibility is strict; invalid combinations (`contentless_delete` with content table or `columnsize=0`, column queries with `detail=none`) fail at parse/config time.
- `detail!=full` significantly changes phrase/NEAR capabilities; logic branches can surprise callers expecting full positional behavior.
- Complexity in synonym/NEAR/poslist merge paths increases risk of subtle correctness bugs under edge cases.
- Runtime config loading enforces version compatibility; mismatched `%_config` version requires rebuild.
- Memory pressure/OOM handling is pervasive; correctness depends on propagating `rc` and cleanup paths.

### Study notes
- Best reading order for this chunk:
1. FTS5 parser grammar tables and reduce actions (what MATCH grammar accepts).
2. `sqlite3Fts5ParseTerm/Node/SetColset` (AST construction).
3. `fts5ExprNode*` test/next functions (iterator semantics for AND/OR/NOT/NEAR).
4. Aux UDFs (`highlight`, `snippet`, `bm25`) to see how phrase instances are consumed.
5. Config parse/load paths (`sqlite3Fts5ConfigParse`, `sqlite3Fts5ConfigSetValue`, `sqlite3Fts5ConfigLoad`).
6. Hash/index-format sections for ingestion and on-disk mapping expectations.

### Chunk 35: `chunk-fabd3b12e3fb-00035-of-00037`

## Chunk Notes: `sqlite3-binding.c` (FTS5 index internals, partial)

### Purpose
This chunk implements the core of SQLite FTS5 on-disk index lifecycle:  
- segment/page reading and writing (`%_data`, `%_idx`),  
- term/doclist iteration (forward, reverse, one-term seek),  
- doclist-index (`dlidx`) acceleration, tombstone handling,  
- segment merge/automerge/crisis-merge, secure-delete edits,  
- query iterator construction (including `tokendata=1` behavior),  
- integrity-check/debug decode helpers.

### Important symbols and configuration
- Data structures: `Fts5SegIter`, `Fts5Iter`, `Fts5SegWriter`, `Fts5DlidxIter`, `Fts5TombstoneArray`, `Fts5TokenDataIter`.
- Key flags/macros:
  - `FTS5_SEGITER_ONETERM`, `FTS5_SEGITER_REVERSE`
  - `FTS5INDEX_QUERY_*` flags (scan/prefix/desc/skip-empty/no-output/etc.)
  - `FTS5_CORRUPT_*` error helpers
  - `SZ_FTS5STRUCTURE`, `SZ_FTS5DLIDXITER`, `SZ_FTS5TOMBSTONEARRAY`.
- Config-sensitive paths:
  - `eDetail`: `FTS5_DETAIL_NONE`, `FULL`, `COLUMNS`
  - `bSecureDelete`, `bContentlessDelete`, `nAutomerge`, `nCrisisMerge`, `nDeleteMerge`, `nHashSize`
  - structure format switch via `FTS5_STRUCTURE_V2` and origin/tombstone counters.

### Dependencies
- SQLite C API heavily used: `sqlite3_blob_*`, `sqlite3_prepare_v3`, `sqlite3_step/reset/finalize`, bind APIs, alloc APIs.
- FTS5 utility layer: varint encode/decode, buffer ops (`sqlite3Fts5Buffer*`), hash APIs (`sqlite3Fts5Hash*`), config/error helpers.
- Storage contract depends on FTS5 rowid encoding macros (`FTS5_SEGMENT_ROWID`, `FTS5_DLIDX_ROWID`, `FTS5_TOMBSTONE_ROWID`, etc.).

### Integration role
This is the central execution engine between:
- in-memory pending token hash writes, and
- persisted segment B-tree blobs in `%_data` + routing entries in `%_idx`.

It underpins both write path (flush/merge/delete) and read path (search/scan/prefix/tokendata), then validates consistency via integrity-check code.

### Risks / fragility points
- Many manual offset/varint/page-boundary operations; corruption checks are present but logic is dense.
- Complex branching by mode (`detail`, reverse scan, secure-delete, tokendata) increases regression surface.
- Merge + trim + secure-delete mutate segment layout in-place; subtle bugs could desync `%_idx` vs `%_data`.
- Tombstone hash rebuild/rehash paths are non-trivial and sensitive to page sizing/load factors.
- Several `TODO` markers indicate known rough edges.

### Study notes
- Read this in execution order:
  1. low-level page/data read/write (`fts5DataRead/Write/Delete`),
  2. segment iterators (`fts5SegIter*`), then multi-merge iterator (`fts5MultiIter*`),
  3. segment writer/flush (`fts5Write*`) and merge (`fts5IndexMerge*`),
  4. secure-delete/tombstone paths,
  5. query assembly (`sqlite3Fts5IndexQuery`, tokendata helpers),
  6. integrity-check functions.
- Keep a map of page layout fields (`szLeaf`, first-rowid offset, pgidx footer) while tracing.
- For review/debug, prioritize invariants around `iLeafOffset`, `iEndofDoclist`, rowid delta progression, and pgidx term offsets.

### Chunk 36: `chunk-fabd3b12e3fb-00036-of-00037`

### `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `chunk-fabd3b12e3fb-00036-of-00037`)

**Purpose**
- This chunk covers the core of SQLite FTS5 runtime glue inside the amalgamated `sqlite3-binding.c`.
- It includes debug/decode helpers (`fts5_decode`, `fts5_rowid`, `fts5_structure`), main virtual table methods (query planning, filtering, cursor movement, update/transaction hooks), extension API plumbing, storage-layer CRUD/integrity logic, and built-in tokenizer implementations (`unicode61`, `ascii`, `porter`, `trigram`).
- It also includes large generated Unicode fold/category/diacritic tables used by tokenization.

**Important symbols and configuration**
- Debug/test-only decode path: `fts5DecodeFunction`, `fts5DecodeDoclist`, `fts5DecodeRowidList`, `fts5struct*` vtab methods, gated by `SQLITE_TEST || SQLITE_FTS5_DEBUG`.
- Vtab/query planning: `fts5BestIndexMethod`, `fts5FilterMethod`, `fts5NextMethod`, `fts5ColumnMethod`, `fts5UpdateMethod`.
- Cursor/query state: `Fts5Cursor`, `FTS5_PLAN_*`, `FTS5_BI_*`, `FTS5CSR_*`, plus reseek logic via `fts5TripCursors`/`fts5CursorReseek`.
- Global extension registry: `Fts5Global`, `Fts5Auxiliary`, `Fts5TokenizerModule`, `fts5CreateAux`, `fts5CreateTokenizer(_v2)`, `fts5FindTokenizer(_v2)`.
- Locale-aware behavior: `fts5_locale()`, `sqlite3Fts5IsLocaleValue`, `sqlite3Fts5DecodeLocaleValue`, random header `aLocaleHdr`, subtype `FTS5_INSTTOKEN_SUBTYPE`.
- Storage/shadow tables: `Fts5Storage`, statement cache `aStmt[]`, operations for `%_content`, `%_docsize`, `%_config`, `%_data`, `%_idx`, totals/averages handling.
- Tokenizer configs:
  - `unicode61`: `remove_diacritics`, `categories`, `tokenchars`, `separators`.
  - `trigram`: `case_sensitive`, `remove_diacritics`, and pattern optimization mode (`LIKE`/`GLOB`).
  - `porter`: wrapper over another tokenizer (default `unicode61`).

**Dependencies**
- Heavy use of SQLite C API (`sqlite3_create_module_v2`, `sqlite3_prepare_v3`, `sqlite3_create_function`, `sqlite3_vtab_config`, statement stepping/binding/reset/finalize).
- Tight coupling to internal FTS5 subsystems exposed in this amalgamation: `sqlite3Fts5Index*`, `sqlite3Fts5Expr*`, `sqlite3Fts5Storage*`, `sqlite3Fts5Unicode*`.
- Compile-time behavior changes via `SQLITE_CORE`, `SQLITE_AMALGAMATION`, `SQLITE_DEBUG`, `SQLITE_FTS5_ENABLE_TEST_MI`, debug/test macros.

**Integration role**
- This is the central adapter between SQL-level FTS5 virtual table operations and low-level inverted-index/storage/tokenization machinery.
- It defines both runtime query behavior and extension surfaces (custom ranking, auxiliary functions, custom tokenizers), so most FTS5 user-visible behavior flows through code in this chunk.

**Risks and sharp edges**
- Many manual varint/blob decoders with corruption checks; malformed data handling is security/robustness critical.
- Cursor/state flags and reseek behavior are subtle; write operations can invalidate active readers.
- Contentless/contentless-delete/update semantics are complex and easy to regress.
- Locale-tagged blob protocol is strict; mismatch can produce `SQLITE_MISMATCH` or wrong tokenization.
- Generated Unicode tables are large and brittle; accidental edits are high-risk.

**Study notes**
- For read path comprehension, trace: `xBestIndex` -> `xFilter` -> `fts5CursorFirst/fts5SorterNext` -> `xColumn/xRowid/xNext`.
- For write path, trace: `xUpdate` -> storage delete/insert helpers -> index/docsize/totals sync.
- Use debug helpers (`fts5_decode`, `fts5_structure`, `fts5_rowid`) to inspect on-disk FTS structures during troubleshooting.
- This is an amalgamated file segment crossing multiple original FTS5 source units; symbol grouping is more reliable than file-local proximity.

### Chunk 37: `chunk-fabd3b12e3fb-00037-of-00037`

## CHUNK Notes — `sqlite3-binding.c` (chunk `...00037-of-00037`)

### Purpose
This final chunk closes the SQLite amalgamation and includes three main areas:
1. Tail of generated FTS5 Unicode classification tables and lookup helpers.
2. FTS5 varint encode/decode utilities plus the `fts5vocab` virtual table implementation.
3. `stmt.c` eponymous virtual table (`sqlite_stmt`) exposing prepared-statement metadata.

### Important symbols and configuration
- Unicode/FTS5:
  - `sqlite3Fts5UnicodeCategory()`: binary-searches compressed tables (`aFts5UnicodeBlock`, `aFts5UnicodeMap`, `aFts5UnicodeData`) to classify codepoints.
  - `sqlite3Fts5UnicodeAscii()`: precomputes ASCII token-character map.
- Varint routines:
  - `sqlite3Fts5GetVarint32()`, `sqlite3Fts5GetVarint()`, `sqlite3Fts5PutVarint()`, `fts5PutVarint64()`, `sqlite3Fts5GetVarintLen()`.
  - Tuned/unrolled fast paths for 1–3 byte cases; constants `SLOT_2_0`, `SLOT_4_2_0`.
- FTS5 vocab vtab:
  - Types: `FTS5_VOCAB_COL`, `FTS5_VOCAB_ROW`, `FTS5_VOCAB_INSTANCE`.
  - Planner flags: `FTS5_VOCAB_TERM_EQ/GE/LE`, plus `FTS5_VOCAB_COLUSED_MASK`.
  - Core methods: `fts5VocabBestIndexMethod`, `fts5VocabFilterMethod`, `fts5VocabNextMethod`, `fts5VocabColumnMethod`.
  - Registration: `sqlite3Fts5VocabInit()` via `sqlite3_create_module_v2(..., "fts5vocab", ...)`.
- Statement vtab (`stmt.c`):
  - Columns include SQL text plus counters from `sqlite3_stmt_status()` (`FULLSCAN_STEP`, `SORT`, `AUTOINDEX`, `VM_STEP`, `REPREPARE`, `RUN`, `MEMUSED`).
  - Registration: `sqlite3StmtVtabInit()` as module `"sqlite_stmt"`.
  - Extension entrypoint: `sqlite3_stmt_init(...)` when built as loadable extension.
- Compile-time gates:
  - `SQLITE_ENABLE_FTS5`, `SQLITE_ENABLE_STMTVTAB`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_CORE`, `USE_LIBSQLITE3`, and optional `SQLITE_NOINLINE`.

### Dependencies
- Deeply coupled to SQLite internal FTS5/index APIs:
  - `sqlite3Fts5IndexQuery`, `sqlite3Fts5IterNextScan`, `sqlite3Fts5PoslistNext64`, `sqlite3Fts5StructureRef/Test/Release`, `sqlite3Fts5FlushToDisk`, etc.
- Uses virtual-table API contracts (`sqlite3_module`, xBestIndex/xFilter/xNext/xColumn).
- `stmt.c` relies on statement introspection APIs: `sqlite3_next_stmt`, `sqlite3_sql`, `sqlite3_stmt_status`, `sqlite3_stmt_busy`, `sqlite3_stmt_readonly`.

### Integration role
- Provides FTS5 vocabulary introspection (`fts5vocab`) used for term/document/instance analytics against existing FTS5 indexes.
- Provides runtime observability of prepared statements (`sqlite_stmt`) for diagnostics/profiling.
- Ends by exporting `sqlite3_sourceid()` and closing amalgamation guards.

### Risks and edge cases
- Varint code is highly optimized bit-manipulation logic; fragile to local edits.
- `fts5vocab` correctness depends on `eDetail` mode (`FULL/COLUMNS/NONE`) and careful poslist decoding.
- Manual memory lifecycle in cursors (`zLeTerm`, iterators, buffers, linked rows) is error-prone if modified.
- `fts5VocabOpenMethod()` recursion guard (`bBusy`) prevents self-reference loops; regressions here could deadlock/fail unexpectedly.
- Corruption checks (`FTS5_CORRUPT`) appear in column/position decoding paths; malformed index data can terminate scans.

### Study notes
- `idxNum` encoding is worth tracing: lower bits carry `colUsed`, higher bits encode term constraints.
- For `FTS5_VOCAB_ROW`, `cnt` computation is skipped unless requested (`colUsed` optimization).
- `instance` table behavior differs materially when `eDetail==FTS5_DETAIL_NONE` (no position-level output).
- This is vendor amalgamated code; safest maintenance pattern is upstream sync, not local refactor.
