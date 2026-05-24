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
