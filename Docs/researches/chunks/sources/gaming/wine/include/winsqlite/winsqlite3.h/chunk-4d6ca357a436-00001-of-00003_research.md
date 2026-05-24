## `sources/gaming/wine/include/winsqlite/winsqlite3.h` (CHUNK `chunk-4d6ca357a436-00001-of-00003`)

### Purpose
Public C API header for SQLite (Windows-flavored build surface used by Wine’s `winsqlite` area).  
This chunk defines core ABI contracts: calling conventions, version macros, error/result codes, open/config flags, VFS interfaces, and a large set of connection/statement APIs.

### Important symbols and configuration in this chunk
- **ABI/linkage macros**
  - `SQLITE_API`, `SQLITE_EXTERN`, `SQLITE_CDECL`, `SQLITE_APICALL`, `SQLITE_CALLBACK`, `SQLITE_SYSAPI`
  - Critical for binary compatibility on Windows calling conventions (`__cdecl`, `__stdcall`, `WINAPI`).
- **Version identity**
  - `SQLITE_VERSION "3.51.1"`, `SQLITE_VERSION_NUMBER 3051001`, `SQLITE_SOURCE_ID`, SCM metadata.
- **Core opaque types**
  - `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_mutex`, `sqlite3_file`, `sqlite3_vfs`.
- **Major constants/enums**
  - Primary + extended result codes (`SQLITE_OK`, `SQLITE_BUSY`, `SQLITE_IOERR_*`, etc.).
  - Open flags (`SQLITE_OPEN_*`), lock levels (`SQLITE_LOCK_*`), sync flags (`SQLITE_SYNC_*`), shared-mem lock flags.
  - File-control opcodes (`SQLITE_FCNTL_*`), config verbs (`SQLITE_CONFIG_*`), DB config verbs (`SQLITE_DBCONFIG_*`), prepare flags (`SQLITE_PREPARE_*`), runtime limits (`SQLITE_LIMIT_*`).
- **Key structs**
  - `sqlite3_io_methods`: VFS file-operation virtual table.
  - `sqlite3_vfs`: full OS abstraction surface.
  - `sqlite3_mem_methods`: pluggable allocator contract.
- **Major API families present**
  - Library init/shutdown/config (`sqlite3_initialize`, `sqlite3_config`, `sqlite3_db_config`).
  - Open/close (`sqlite3_open*`, `sqlite3_close*`).
  - Exec/prepare/bind (`sqlite3_exec`, `sqlite3_prepare*_v*`, `sqlite3_bind_*`).
  - Error/diagnostic/tracing/authorizer/progress handlers.
  - Memory APIs (`sqlite3_malloc/free/realloc/msize`), metadata/query helpers.

### Dependencies
- Direct include: `<stdarg.h>` for varargs APIs.
- Assumes Windows-compatible calling-convention macros and types (`__cdecl`, `__stdcall`, `WINAPI`).
- Relies on compile-time feature toggles (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_THREADSAFE`, etc.) that alter API behavior/availability.

### Integration role
- Serves as the **contract boundary** between SQLite implementation and consumers in this repo.
- For Wine, likely provides Windows-expected SQLite symbols/ABI so Windows-targeted code can compile/link consistently.
- VFS/memory/config hooks here are the extension points for platform adaptation and runtime behavior tuning.

### Risks and sharp edges
- **ABI break risk** if calling-convention macros differ from implementation build.
- **Header/library mismatch** risk (version/source-id mismatch) can cause subtle runtime issues.
- Many APIs have strict lifetime/reentrancy rules (busy handler, authorizer, progress callback, bind destructors).
- Numerous “undefined behavior if misused” cases (invalid pointers, wrong flag combos, improper filename objects).
- Threading mode/config interactions can invalidate assumptions (`sqlite3_threadsafe` compile-time vs runtime config).
- Security-sensitive toggles (`writable_schema`, extension loading, trusted schema, URI parameters like `nolock`/`immutable`).

### Study notes
- This chunk is heavily documentation-driven; comments are effectively normative API spec.
- Focus review on:
  1. Calling convention macros and exported symbol expectations.
  2. VFS (`sqlite3_io_methods`/`sqlite3_vfs`) contracts.
  3. Config/DBCONFIG verbs used by this repo.
  4. Error + extended error handling paths.
- Chunk ends mid-comment near column declared-type docs, so remaining APIs are in later chunks.
