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
