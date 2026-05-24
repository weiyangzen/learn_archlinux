### Chunk Notes: `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h` (bytes 262144–524288)

**Purpose**
- This chunk is a large mid-file slice of SQLite’s public C API declarations plus extensive contract docs.
- It defines behavior-critical rules for statement execution, result/value access, custom SQL functions, virtual tables, BLOB I/O, VFS/mutex/page-cache hooks, backup/WAL operations, and runtime status APIs.
- In this vendored context, it is the ABI/spec surface that `go-sqlite3` (via cgo) relies on.

**Important symbols and configuration**
- Statement lifecycle and row access: `sqlite3_step`, `sqlite3_data_count`, `sqlite3_column_*`, `sqlite3_finalize`, `sqlite3_reset`.
- Fundamental type codes: `SQLITE_INTEGER`, `SQLITE_FLOAT`, `SQLITE_TEXT`, `SQLITE_BLOB`, `SQLITE_NULL`.
- Function registration: `sqlite3_create_function*`, `sqlite3_create_window_function`.
- Function flags: `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`.
- Value/result APIs: `sqlite3_value_*`, `sqlite3_result_*`, subtype APIs, aux/client data APIs.
- Collation APIs: `sqlite3_create_collation*`, `sqlite3_collation_needed*`.
- Hooks/callbacks: commit/rollback/update/WAL/autovacuum hooks.
- Virtual table core: `sqlite3_module`, `sqlite3_index_info`, constraint op macros, `sqlite3_create_module*`, `sqlite3_vtab_*` helpers (`distinct`, `in`, `rhs_value`, `collation`, `on_conflict`, `nochange`).
- Incremental BLOB APIs: `sqlite3_blob_open/reopen/read/write/close`.
- Low-level platform/runtime: VFS registration, mutex APIs/types, file control, shared-cache toggle, heap limit APIs, status/dbstatus/stmtstatus/scanstatus.
- Compile-time gates visible in docs/macros: `SQLITE_OMIT_DEPRECATED`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_ENABLE_UNLOCK_NOTIFY`, `SQLITE_ENABLE_ORDERED_SET_AGGREGATES`, `SQLITE_OMIT_SHARED_CACHE`, etc.

**Dependencies**
- Relies on core SQLite opaque types and callback contracts (`sqlite3`, `sqlite3_stmt`, `sqlite3_context`, `sqlite3_value`, `sqlite3_vfs`, etc.), many declared elsewhere in the header.
- Behavior depends heavily on compile-time options and SQLite runtime version (multiple notes about version-added fields/flags).
- Thread-safety semantics depend on selected mutex/threading mode and callback restrictions.

**Integration role**
- This header governs how the vendored SQLite amalgamation is called by Go bindings.
- It encodes API guarantees and undefined-behavior boundaries that wrapper code must respect to avoid crashes/corruption.
- It also defines feature availability and security posture (extension loading, function flags, shared cache, virtual table safety tags).

**Risks and sharp edges**
- Many APIs are explicitly undefined if called in wrong order/state/thread (common around `step/reset/finalize`, column/value access, callbacks).
- Pointer lifetimes are fragile: `sqlite3_column_*`/`sqlite3_value_*` pointers can be invalidated by conversions or subsequent calls.
- Security-sensitive surfaces: extension loading and application-defined functions without `DIRECTONLY`/careful policy.
- Reentrancy prohibitions in hooks/callbacks; violating them can deadlock/crash/corrupt.
- Global directory variables (`sqlite3_temp_directory`, `sqlite3_data_directory`) are thread-unsafe legacy globals.
- Virtual table contracts are strict; incorrect `xBestIndex`/`orderByConsumed`/constraint handling can yield wrong query results.
- Version-gated fields (`estimatedRows`, `idxFlags`) require runtime-version awareness to avoid undefined behavior with older engines.

**Study notes**
- Treat this as a contract reference, not just declarations; docs here define correctness.
- Prioritize mastering:
  1. Statement/value lifetime and conversion rules.
  2. Destructor ownership (`SQLITE_STATIC` vs `SQLITE_TRANSIENT`).
  3. Virtual table planning APIs (`sqlite3_index_info` + constraint helpers).
  4. Hook/callback threading and reentrancy limits.
  5. WAL/backup/status APIs for observability and operational control.
- Chunk ends mid-symbol (`sqlite3_d...`), so this is a partial view, not the file tail.
