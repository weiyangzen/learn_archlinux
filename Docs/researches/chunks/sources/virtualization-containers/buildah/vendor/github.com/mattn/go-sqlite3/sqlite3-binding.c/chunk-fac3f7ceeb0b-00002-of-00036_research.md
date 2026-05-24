## CHUNK `chunk-fac3f7ceeb0b-00002-of-00036` — `sqlite3-binding.c` (bytes 262144–524288)

### Purpose
This chunk is a large API declaration/documentation block from the SQLite amalgamation vendored by `go-sqlite3`. It defines core public C interfaces and constants for statement execution, value access, UDFs, virtual tables, blob I/O, VFS/mutex integration, status/telemetry, WAL/checkpointing, and backup operations.

### Important symbols and configuration
- Prepared statement/binding/result APIs: `sqlite3_bind_*`, `sqlite3_step`, `sqlite3_column_*`, `sqlite3_reset`, `sqlite3_finalize`.
- Type and encoding constants: `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`, `SQLITE_UTF8/UTF16*`.
- UDF registration and behavior flags:
  - `sqlite3_create_function*`, `sqlite3_create_window_function`
  - flags: `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`.
- Value/context/result APIs for function implementations:
  - `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_aggregate_context`, aux/client data APIs.
- Virtual table framework:
  - structs `sqlite3_module`, `sqlite3_vtab`, `sqlite3_vtab_cursor`, `sqlite3_index_info`
  - APIs `sqlite3_create_module*`, `sqlite3_vtab_config`, `sqlite3_vtab_in*`, `sqlite3_vtab_distinct`.
- Incremental blob I/O: `sqlite3_blob_open/read/write/reopen/close`.
- System integration surfaces:
  - VFS registration (`sqlite3_vfs_*`), mutex interfaces (`sqlite3_mutex_*`, `sqlite3_mutex_methods`), file control/testing (`sqlite3_file_control`, `sqlite3_test_control`).
- Observability/status:
  - `sqlite3_status*`, `sqlite3_db_status*`, `sqlite3_stmt_status` plus many `SQLITE_STATUS_*`, `SQLITE_DBSTATUS_*`, `SQLITE_STMTSTATUS_*` constants.
- Checkpoint/WAL/backup:
  - `sqlite3_wal_hook`, `sqlite3_wal_checkpoint_v2`, `sqlite3_backup_*`.
- Compile-time gates noted in docs:
  - e.g. `SQLITE_ENABLE_COLUMN_METADATA`, `SQLITE_ENABLE_UNLOCK_NOTIFY`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_OMIT_DEPRECATED`, `SQLITE_ENABLE_CEROD`.

### Dependencies
- Relies on core SQLite opaque types and runtime (`sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vfs`, `sqlite3_blob`, etc.).
- Many APIs depend on connection/threading mode semantics and optional compile-time features.
- Wrapper behavior in Go (`mattn/go-sqlite3`) will map to these C APIs via cgo.

### Integration role in repository
- This vendored file is the ABI/API contract surface for SQLite used by the container tooling’s vendored Go SQLite driver.
- Even if not all APIs are called by the project, this block defines symbols and semantics that govern correctness for bindings, UDF extensions, virtual tables, and runtime tuning hooks.

### Risks and sharp edges
- Lifetime/thread-safety hazards are explicit:
  - column/value pointers can be invalidated by conversion/reset/step/finalize;
  - many callbacks are non-reentrant and must not call mutating SQLite APIs.
- Security-sensitive surfaces:
  - extension loading (`sqlite3_load_extension`, `sqlite3_enable_load_extension`);
  - function registration flags (`DIRECTONLY`/`INNOCUOUS`) matter for schema-triggered execution.
- Deprecated/legacy APIs still present; accidental use can lock in fragile behavior.
- Global mutable variables (`sqlite3_temp_directory`, `sqlite3_data_directory`) are thread-risky and platform-specific.
- Virtual table `xBestIndex` contracts are strict; wrong `orderByConsumed`/constraint signaling can return incorrect query results.

### Study notes
- Treat this chunk as normative API semantics documentation rather than algorithmic implementation.
- For debugging driver issues, focus first on:
  - statement lifecycle (`prepare` → `bind` → `step` → `reset/finalize`);
  - conversion/pointer invalidation rules;
  - callback restrictions (commit/update hooks, UDF, virtual table methods).
- For secure embedding, review function flags and extension-loading controls before enabling advanced features.
