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

