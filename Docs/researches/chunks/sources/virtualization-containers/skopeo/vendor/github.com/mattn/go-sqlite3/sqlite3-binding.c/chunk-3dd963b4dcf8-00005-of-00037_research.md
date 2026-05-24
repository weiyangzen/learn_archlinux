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
