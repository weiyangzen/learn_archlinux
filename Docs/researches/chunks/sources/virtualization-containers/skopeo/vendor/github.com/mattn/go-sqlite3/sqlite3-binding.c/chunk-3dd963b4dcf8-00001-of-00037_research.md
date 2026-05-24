## Chunk Notes: `sqlite3-binding.c` (bytes 0-262144)

### Purpose
This chunk is the front matter and early API surface of the SQLite amalgamation (`3.53.0`) embedded in `go-sqlite3`. It sets platform/compiler feature macros, pulls in internal headers (`sqliteInt.h`, `msvc.h`, `vxworks.h`), then inlines the public `sqlite3.h` declarations and documentation.

### Important symbols / configuration
- Build gating:
  - `#ifndef USE_LIBSQLITE3` means this file provides bundled SQLite when not linking a system library.
  - `SQLITE_CORE`, `SQLITE_AMALGAMATION`, `SQLITE_PRIVATE`.
- Version identity:
  - `SQLITE_VERSION "3.53.0"`, `SQLITE_VERSION_NUMBER 3053000`, `SQLITE_SOURCE_ID ...`.
- Platform/compiler setup:
  - LFS macros (`_FILE_OFFSET_BITS 64`, `_LARGEFILE_SOURCE`) unless `SQLITE_DISABLE_LFS`.
  - `GCC_VERSION`, `MSVC_VERSION`, C99 math gating, `_GNU_SOURCE`, `_BSD_SOURCE`.
  - MinGW handling (`_USE_32BIT_TIME_T`), optional `SQLITE_CUSTOM_INCLUDE`.
- Core ABI and API macros:
  - `SQLITE_API`, `SQLITE_EXTERN`, calling convention macros.
- Major constant groups introduced:
  - Result/extended error codes (`SQLITE_OK`, `SQLITE_IOERR_*`, etc.).
  - Open flags (`SQLITE_OPEN_*`), I/O capability flags (`SQLITE_IOCAP_*`).
  - File control opcodes (`SQLITE_FCNTL_*`).
  - Global config (`SQLITE_CONFIG_*`) and per-DB config (`SQLITE_DBCONFIG_*`).
  - Limits (`SQLITE_LIMIT_*`) and prepare flags (`SQLITE_PREPARE_*`).

### Key interfaces/types in this chunk
- Connection lifecycle: `sqlite3_open*`, `sqlite3_close*`, `sqlite3_initialize/shutdown`, `sqlite3_config`, `sqlite3_db_config`.
- Execution and statements: `sqlite3_exec`, `sqlite3_prepare*`, `sqlite3_step`-related docs, `sqlite3_stmt*` metadata helpers.
- Error/reporting: `sqlite3_errcode`, `sqlite3_errmsg`, `sqlite3_extended_result_codes`.
- Concurrency/locking controls: busy handlers/timeouts, setlk timeout, interrupt API.
- VFS boundary:
  - `sqlite3_file`, `sqlite3_io_methods`, `sqlite3_vfs`.
  - URI filename helpers and filename translation helpers.
- Memory subsystem:
  - `sqlite3_malloc/realloc/free`, `sqlite3_mem_methods`, memory stats APIs.
- Security/inspection hooks:
  - Authorizer (`sqlite3_set_authorizer`), tracing/profiling (`sqlite3_trace_v2`), progress handler.

### Dependencies
- Standard/system headers: `stdarg.h`, optional `vxWorks.h`, `pthread.h`, MinGW headers.
- Heavy reliance on compile-time feature flags to shape behavior and ABI details.
- VFS and OS interactions are abstracted through function-pointer tables, not direct syscalls in this section.

### Integration role in repo
- This is vendored upstream SQLite C code inside `vendor/github.com/mattn/go-sqlite3`.
- In this project tree, it likely provides the embedded SQL engine for Go/cgo consumers when external `libsqlite3` is not selected.
- It forms a low-level dependency layer; most project code should consume it indirectly via Go APIs, not by editing this file.

### Risks / cautions
- High upgrade/patch risk: manual edits are likely to be lost on vendor refresh.
- Behavior depends strongly on compile flags; mismatches can change thread-safety, URI handling, locking, memory, and extension loading behavior.
- Security-sensitive toggles exist (`TRUSTED_SCHEMA`, extension loading, comments/attach controls, `writable_schema` paths).
- VFS/file-control misuse can cause subtle data corruption or locking issues.

### Study notes
- Treat this chunk mainly as ABI/config contract reference.
- For behavior debugging, map symptoms to:
  1. compile-time macros,
  2. VFS/open flags and file controls,
  3. db/global config verbs.
- Next chunks should contain implementations behind these declarations; correlate API docs here with actual code paths later.
