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
