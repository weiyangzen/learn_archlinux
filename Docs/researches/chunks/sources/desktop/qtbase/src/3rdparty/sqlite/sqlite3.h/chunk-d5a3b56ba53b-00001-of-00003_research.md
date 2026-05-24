## `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.h` (Chunk `00001/00003`)

### Purpose
This chunk is the front half of SQLite’s public C API header. It defines ABI/linkage macros, version metadata, core opaque types, major API entry points (open/close/prepare/bind/config), VFS interfaces, result/error codes, and many compile-time/runtime configuration constants. It is the authoritative contract between SQLite library binaries and callers.

### Important symbols and configuration
- **ABI/calling convention macros**: `SQLITE_API`, `SQLITE_EXTERN`, `SQLITE_CDECL`, `SQLITE_APICALL`, `SQLITE_CALLBACK`, `SQLITE_SYSAPI`.
- **Version identity**: `SQLITE_VERSION`, `SQLITE_VERSION_NUMBER`, `SQLITE_SOURCE_ID`, SCM metadata (`3.53.1` in this header).
- **Core handles/types**: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_file`, `sqlite3_io_methods`, `sqlite3_vfs`, `sqlite3_mem_methods`.
- **Result codes**: base (`SQLITE_OK`, `SQLITE_BUSY`, `SQLITE_MISUSE`, etc.) and many **extended** codes (`SQLITE_IOERR_*`, `SQLITE_CONSTRAINT_*`, etc.).
- **Open/config flags**:
  - open flags: `SQLITE_OPEN_*` (notably `EXCLUSIVE` is VFS-only/no-op for `sqlite3_open_v2()`).
  - global config: `SQLITE_CONFIG_*`.
  - per-DB config: `SQLITE_DBCONFIG_*`.
  - prepare flags: `SQLITE_PREPARE_*`.
- **VFS/file-control constants**: `SQLITE_FCNTL_*`, lock/sync/io-capability constants, SHM lock flags.

### Dependencies
- C standard: `<stdarg.h>` for varargs APIs.
- Build-time feature macros gate behavior/API availability (`SQLITE_THREADSAFE`, `SQLITE_ENABLE_NORMALIZE`, `SQLITE_OMIT_COMPILEOPTION_DIAGS`, etc.).
- Heavy coupling to SQLite internals via VFS, pager, mutex, allocator, and statement engine contracts.

### Integration role
In this repo, this vendored header is the single public interface definition for the bundled SQLite copy under Qt’s third-party tree. Any module linking to that bundled SQLite must match this header’s ABI and compile-time feature set. It also documents behavior relied on by wrappers/adapters (open modes, authorizer, busy handler, tracing, limits, URI handling).

### Risks / sharp edges
- **Header/library mismatch** can cause subtle ABI/runtime failures (version/source-id checks are explicitly recommended).
- **Threading misuse**: `sqlite3_threadsafe()` reports compile-time mode only; runtime mode can differ via `sqlite3_config()`.
- **Lifetime rules** are strict (bind destructors, `sqlite3_exec()` errmsg ownership, `sqlite3_expanded_sql()` must be freed).
- **VFS contracts are strict** (e.g., short-read zero-fill requirement; undefined behavior if filename utility APIs get invalid pointers).
- **Security-sensitive toggles**: `trusted_schema`, extension loading, URI parameters (`nolock`, `immutable`) can weaken safety if misused.

### Study notes
- This chunk is API-surface heavy and comment-dense; treat it as a spec, not just declarations.
- Group for follow-up reading by subsystem:
  1. Connection lifecycle/open flags
  2. VFS and file-control layer
  3. Config (`sqlite3_config`, `sqlite3_db_config`)
  4. Prepare/step/bind path and statement metadata
  5. Error/reporting and tracing hooks
- Chunk ends mid-documentation (near column declared-type section), so remaining APIs are in later chunks.
