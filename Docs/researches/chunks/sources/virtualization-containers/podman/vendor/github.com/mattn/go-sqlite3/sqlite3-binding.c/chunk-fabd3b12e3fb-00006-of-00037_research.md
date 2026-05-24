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

