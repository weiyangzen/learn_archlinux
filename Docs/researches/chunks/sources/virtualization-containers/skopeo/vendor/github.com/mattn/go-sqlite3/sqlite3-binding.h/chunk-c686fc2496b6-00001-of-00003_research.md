## `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h` (chunk `00001/00003`, bytes `0-262144`)

### Purpose
This chunk is the front half of SQLite’s public C API header (vendored via `go-sqlite3`), defining ABI contracts, core types, constants, and function prototypes used by the binding layer and any C/CGo callers.

### Important symbols and configuration
- Version/identity macros: `SQLITE_VERSION` = `3.53.0`, `SQLITE_VERSION_NUMBER`, `SQLITE_SOURCE_ID`, SCM metadata.
- Linkage/calling-convention macros: `SQLITE_API`, `SQLITE_EXTERN`, `SQLITE_CDECL`, `SQLITE_APICALL`, `SQLITE_CALLBACK`, `SQLITE_SYSAPI`.
- Core opaque types: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_mutex`, `sqlite3_vfs`, `sqlite3_file`, `sqlite3_io_methods`.
- Global/connection config entrypoints: `sqlite3_config()`, `sqlite3_db_config()` and large option sets:
  - `SQLITE_CONFIG_*` (threading, allocators, page cache, URI, mmap, logging, etc.)
  - `SQLITE_DBCONFIG_*` (FKs, triggers, trusted schema, defensive mode, attach controls, comments, FP digits, etc.)
- Result code model:
  - Primary: `SQLITE_OK`, `SQLITE_BUSY`, `SQLITE_ERROR`, etc.
  - Extended: `SQLITE_IOERR_*`, `SQLITE_CONSTRAINT_*`, `SQLITE_CANTOPEN_*`, etc.
- Open/VFS and file-control ecosystem:
  - `SQLITE_OPEN_*` flags (including `SQLITE_OPEN_EXRESCODE`, `SQLITE_OPEN_NOFOLLOW`)
  - `SQLITE_FCNTL_*` opcodes
  - I/O capability, lock, sync, shared-memory flags.
- Statement lifecycle and execution APIs:
  - open/close: `sqlite3_open*`, `sqlite3_close*`
  - prepare: `sqlite3_prepare*` + `SQLITE_PREPARE_*`
  - bind: `sqlite3_bind_*`
  - metadata/introspection: `sqlite3_sql`, `sqlite3_expanded_sql`, column-name/origin APIs, readonly/explain checks.
- Runtime controls/hooks: busy handler/timeout, setlk timeout, interrupt/progress callbacks, tracing (`sqlite3_trace_v2`), authorizer.

### Dependencies
- Direct include: `<stdarg.h>` for varargs APIs.
- C/C++ compatibility via `extern "C"`.
- Conditional compilation gates many features (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_THREADSAFE`, `SQLITE_ENABLE_COLUMN_METADATA`, etc.), so API availability varies by build.

### Integration role
- Serves as the canonical interface boundary between vendored SQLite implementation and Go’s `go-sqlite3` CGO glue.
- Encodes compile-time feature surface and ABI expectations that the surrounding vendored package depends on.
- Also defines contracts custom VFS/extension code must follow if enabled in this dependency tree.

### Risks and gotchas
- Header/library mismatch risk: documented need for version/source-id alignment between compile-time header and runtime library.
- Threading pitfalls: compile-time `SQLITE_THREADSAFE` vs runtime mode (`sqlite3_config`) can diverge from assumptions.
- Reentrancy constraints: busy handler, authorizer, progress callbacks must not mutate the same connection in unsafe ways.
- Memory lifetime hazards:
  - bind destructor semantics (`SQLITE_STATIC`/`SQLITE_TRANSIENT`)
  - ownership of strings from `sqlite3_mprintf`/`sqlite3_expanded_sql`
  - invalid pointer use in `sqlite3_free`, URI filename helpers, VFS filename translators.
- VFS contract strictness: incorrect `xRead` short-read zero-fill, bad lock/state handling, or unsupported `xFileControl` behavior can corrupt DBs or cause subtle failures.
- Security posture depends on opting into controls (`TRUSTED_SCHEMA` off, defensive mode on, extension loading rules, URI parameters like `immutable`/`nolock`).

### Study notes
- This chunk is API-heavy and normative; comments are effectively spec text.
- For follow-up chunks, track:
  - remaining statement/column/value APIs and execution engine details,
  - extension/module APIs,
  - transaction/WAL/checkpoint and virtual table interfaces,
  - any repo-local patches diverging from upstream SQLite semantics.
