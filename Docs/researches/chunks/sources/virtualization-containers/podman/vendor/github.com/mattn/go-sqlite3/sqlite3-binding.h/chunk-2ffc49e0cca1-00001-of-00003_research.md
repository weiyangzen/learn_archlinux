## `sqlite3-binding.h` (chunk `2ffc49e0cca1-00001-of-00003`)

### Purpose
Vendored SQLite public C API header (amalgamation-facing) used by `go-sqlite3` in Podman’s vendor tree.  
This chunk defines core ABI surface: versioning, connection lifecycle, VFS/file I/O interfaces, configuration APIs, statement prepare/bind APIs, and many constants/error codes.

### Important symbols and configuration
- Build/ABI macros:
  - `USE_LIBSQLITE3` gate (header content only active when not using system sqlite).
  - Calling/linkage macros: `SQLITE_API`, `SQLITE_EXTERN`, `SQLITE_CDECL`, `SQLITE_APICALL`, `SQLITE_CALLBACK`, `SQLITE_SYSAPI`.
  - Marker macros: `SQLITE_DEPRECATED`, `SQLITE_EXPERIMENTAL`.
- Version identity:
  - `SQLITE_VERSION "3.53.0"`, `SQLITE_VERSION_NUMBER 3053000`.
  - `SQLITE_SOURCE_ID` and SCM metadata (`BRANCH`, `TAGS`, `DATETIME`).
- Core opaque types:
  - `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vfs`, `sqlite3_file`, `sqlite3_io_methods`, `sqlite3_mutex`.
- Result/extended result codes:
  - Base: `SQLITE_OK`, `SQLITE_BUSY`, `SQLITE_LOCKED`, `SQLITE_CONSTRAINT`, etc.
  - Extended families: `SQLITE_IOERR_*`, `SQLITE_CANTOPEN_*`, `SQLITE_CONSTRAINT_*`, etc.
- Open/VFS flags:
  - Open: `SQLITE_OPEN_READONLY/READWRITE/CREATE/URI/MEMORY/NOMUTEX/FULLMUTEX/NOFOLLOW/EXRESCODE`.
  - VFS behavior: I/O capability flags (`SQLITE_IOCAP_*`), locks (`SQLITE_LOCK_*`), sync flags (`SQLITE_SYNC_*`), SHM lock flags (`SQLITE_SHM_*`).
- File-control opcodes:
  - Large matrix of `SQLITE_FCNTL_*` values (`MMAP_SIZE`, `PERSIST_WAL`, `DATA_VERSION`, `BEGIN_ATOMIC_WRITE`, etc.).
- Global and per-DB configuration:
  - `sqlite3_config()` options (`SQLITE_CONFIG_*`).
  - `sqlite3_db_config()` options (`SQLITE_DBCONFIG_*`), including security-relevant toggles (`DEFENSIVE`, `TRUSTED_SCHEMA`, `ENABLE_LOAD_EXTENSION`, attach controls).
- Statement lifecycle/binding:
  - Prepare APIs (`sqlite3_prepare_v2/v3`, UTF-16 variants), prepare flags (`SQLITE_PREPARE_*`).
  - Bind APIs (`sqlite3_bind_*`), parameter inspection APIs.
- Runtime control hooks:
  - Interrupt/progress/busy handlers, authorizer APIs, tracing (`sqlite3_trace_v2` + `SQLITE_TRACE_*`).

### Dependencies
- Direct include: `<stdarg.h>`.
- Expects platform/compiler environment for integer typedef paths (`_MSC_VER`, `SQLITE_INT64_TYPE`).
- Tight coupling to SQLite core implementation and optional compile-time features (`SQLITE_ENABLE_*`, `SQLITE_OMIT_*`, `SQLITE_THREADSAFE`, etc.).

### Integration role in repo
- Acts as the authoritative C API contract for vendored SQLite in `github.com/mattn/go-sqlite3`.
- Provides constants/types/functions that cgo bindings rely on for ABI-compatible calls.
- The `USE_LIBSQLITE3` guard indicates dual mode: bundled SQLite vs external system SQLite.

### Risks
- Header/library mismatch risk:
  - If compiled against this header but linked with a different SQLite runtime, behavior may diverge despite same symbols.
- Threading/mutex misconfiguration:
  - `SQLITE_THREADSAFE`, `NOMUTEX/FULLMUTEX`, and global `sqlite3_config()` choices can create subtle race bugs.
- Security-footgun APIs:
  - `ENABLE_LOAD_EXTENSION`, `WRITABLE_SCHEMA`, URI params like `nolock`/`immutable`, attach-write/create toggles.
- VFS contract strictness:
  - Incorrect `xRead` short-read zero-fill, lock semantics, or file-control handling can corrupt databases.
- Legacy/deprecated APIs still present:
  - `sqlite3_trace`, `sqlite3_profile`, `sqlite3_get_table` remain callable and easy to misuse in new code.

### Study notes
- This chunk ends mid-section (comment truncation near declared datatype docs); remaining chunks are needed for full API coverage.
- For repository-focused research, next step is mapping which of these APIs/flags are actually used by `go-sqlite3` glue code and Podman call paths.
- Pay special attention to compile flags in build scripts/cgo directives, as they materially change behavior documented here.
