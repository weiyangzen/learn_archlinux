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
