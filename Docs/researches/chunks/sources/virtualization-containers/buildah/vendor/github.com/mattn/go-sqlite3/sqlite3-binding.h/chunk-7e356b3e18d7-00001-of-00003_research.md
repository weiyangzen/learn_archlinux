## `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h` (chunk `00001/00003`, bytes `0-262144`)

### Purpose
This chunk is the front half of SQLite’s public C API header (vendored into `go-sqlite3`). It defines ABI-facing macros, core opaque types, constants, and function prototypes that client code (via cgo) compiles against.

### Important symbols and configuration
- Version identity:
  - `SQLITE_VERSION "3.51.3"`
  - `SQLITE_VERSION_NUMBER 3051003`
  - `SQLITE_SOURCE_ID`/SCM metadata for exact source provenance.
- Linkage/calling-convention macros:
  - `SQLITE_API`, `SQLITE_EXTERN`, `SQLITE_CDECL`, `SQLITE_APICALL`, `SQLITE_CALLBACK`, `SQLITE_SYSAPI`.
- Core opaque handles/types:
  - `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_mutex`, `sqlite3_file`, `sqlite3_vfs`.
  - integer typedefs: `sqlite3_int64`, `sqlite3_uint64`.
- Result codes:
  - Primary: `SQLITE_OK`, `SQLITE_BUSY`, `SQLITE_ERROR`, etc.
  - Extended families: many `SQLITE_IOERR_*`, `SQLITE_BUSY_*`, `SQLITE_CONSTRAINT_*`, etc.
- Open/VFS constants:
  - `SQLITE_OPEN_*`, lock levels (`SQLITE_LOCK_*`), sync flags (`SQLITE_SYNC_*`), shared-memory lock flags (`SQLITE_SHM_*`), access flags (`SQLITE_ACCESS_*`).
- VFS interfaces:
  - `sqlite3_io_methods` and `sqlite3_vfs` structs define filesystem/runtime abstraction points.
  - File-control opcode space `SQLITE_FCNTL_*` is extensively documented.
- Global/db config surfaces:
  - `sqlite3_config()` options (`SQLITE_CONFIG_*`) and per-connection `sqlite3_db_config()` options (`SQLITE_DBCONFIG_*`).
- Connection/statement APIs covered in this chunk:
  - open/close (`sqlite3_open*`, `sqlite3_close*`)
  - exec/prepare/step lifecycle docs
  - bind APIs (`sqlite3_bind_*`)
  - tracing/progress/authorizer hooks
  - busy handlers, interrupt, error reporting, memory allocators.

### Dependencies
- Direct include: `<stdarg.h>` for varargs APIs.
- Relies on compile-time feature macros (examples in this chunk):  
  `SQLITE_OMIT_COMPILEOPTION_DIAGS`, `SQLITE_THREADSAFE`, `SQLITE_OMIT_AUTOINIT`, `SQLITE_ENABLE_NORMALIZE`, `SQLITE_ENABLE_COLUMN_METADATA`, plus many optional build toggles referenced in docs.

### Integration role in this repository
- Acts as the stable compile-time contract for `github.com/mattn/go-sqlite3` inside Buildah’s vendored tree.
- cgo wrappers in the Go driver depend on these exact signatures/constants; runtime behavior and available features are shaped by the compile options documented here.

### Risks / sharp edges
- Header/runtime mismatch risk (especially if building with system SQLite vs bundled one).
- Threading mode confusion (`SQLITE_THREADSAFE`, `sqlite3_config` modes, `NOMUTEX/FULLMUTEX` flags) can cause unsafe concurrent use.
- Ownership/lifetime traps in bind/malloc APIs (`SQLITE_STATIC` vs `SQLITE_TRANSIENT`, `sqlite3_free` expectations).
- Deprecated/legacy APIs still present (`sqlite3_trace`, `sqlite3_profile`, `sqlite3_get_table`) may tempt accidental use.
- VFS/file-control APIs are powerful but easy to misuse; many opcodes are internal/diagnostic and not app-facing.
- Security-sensitive toggles (load extension, trusted schema, writable schema, URI params like `immutable`/`nolock`) can weaken safety if misconfigured.

### Study notes
- This chunk is mostly API contract and behavior spec, not implementation.
- For research continuity, track these domains separately:
  1. Result/error code model (primary vs extended).
  2. VFS + file-control surface.
  3. Global config vs per-DB config split.
  4. Statement lifecycle: prepare → bind → step → reset/finalize.
- Chunk ends mid-`sqlite3_step()` documentation, so execution semantics continue in the next chunk.
