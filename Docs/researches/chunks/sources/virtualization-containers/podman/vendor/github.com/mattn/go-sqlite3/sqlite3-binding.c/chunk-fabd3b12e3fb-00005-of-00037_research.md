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
