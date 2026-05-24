## CHUNK Notes — `sources/gaming/wine/include/winsqlite/winsqlite3.h` (chunk `00002/00003`)

### Purpose
This chunk documents and declares a large mid-section of the SQLite C API surface exposed via `winsqlite3.h` (Windows/Wine-facing header). It is primarily contract/spec text plus macros and function prototypes for runtime behavior, threading, virtual tables, extension loading, WAL, backup, BLOB I/O, memory/status, and function/collation registration.

### Important symbols and configuration
- Statement execution and result access lifecycle:
  - `sqlite3_step`, `sqlite3_data_count`, `sqlite3_column_*`, `sqlite3_finalize`, `sqlite3_reset`
  - Datatype macros: `SQLITE_INTEGER`, `SQLITE_FLOAT`, `SQLITE_TEXT`, `SQLITE_BLOB`, `SQLITE_NULL`
- Application-defined SQL functions:
  - `sqlite3_create_function*`, `sqlite3_create_window_function`
  - Function property flags: `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`
- Value/context APIs for UDFs:
  - `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_aggregate_context`, `sqlite3_get/set_auxdata`, `sqlite3_get/set_clientdata`
- Collations:
  - `sqlite3_create_collation*`, `sqlite3_collation_needed*`
- Global/Win32 path controls:
  - `sqlite3_temp_directory`, `sqlite3_data_directory`
  - `sqlite3_win32_set_directory*`, `SQLITE_WIN32_*_DIRECTORY_TYPE`
- Hooks/callbacks:
  - commit/rollback/update/WAL hooks, autovacuum pages callback, unlock notify
- Virtual tables:
  - Core structs: `sqlite3_module`, `sqlite3_vtab`, `sqlite3_vtab_cursor`, `sqlite3_index_info`
  - Registration and planner interfaces: `sqlite3_create_module*`, `sqlite3_vtab_*`, constraint/operator macros
- Low-level/platform/runtime:
  - VFS registration (`sqlite3_vfs_*`), mutex APIs/types (`sqlite3_mutex_*`, `sqlite3_mutex_methods`)
  - File control/testing (`sqlite3_file_control`, `sqlite3_test_control`)
  - Status telemetry (`sqlite3_status*`, `sqlite3_db_status*`, `sqlite3_stmt_status`)
- Storage/transfer APIs:
  - Incremental BLOB I/O (`sqlite3_blob_*`)
  - Online backup (`sqlite3_backup_*`)
  - WAL checkpoint/autocheckpoint (`sqlite3_wal_checkpoint*`, `SQLITE_CHECKPOINT_*`)

### Dependencies and coupling
- Heavy dependency on core SQLite opaque types and callback ABI (`sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vfs`, etc.).
- API semantics are gated by compile-time options and version features (e.g., shared-cache settings, subtype strictness, ordered-set aggregates, unlock notify, pcache hooks).
- Thread-safety and ownership rules are deeply coupled to calling context (`xBestIndex`, `xFilter`, UDF callbacks, statement state transitions).

### Integration role
- Acts as the integration boundary between Wine/Windows consumers and SQLite runtime behavior.
- Defines both user-facing API contracts and extension/plugin interfaces (virtual tables, custom functions, collations, VFS/mutex/page-cache substitutions).
- Serves as authoritative behavior documentation for error handling, memory ownership, callback constraints, and lifecycle sequencing.

### Risks and failure modes
- Misordered statement lifecycle calls (`step/reset/finalize`) can yield undefined behavior or misuse errors.
- Pointer lifetime hazards (`sqlite3_column_*`, `sqlite3_value_*`, `sqlite3_str_value`) due to conversion, reset/finalize, or subsequent calls.
- Threading hazards:
  - Many APIs are valid only in specific callback/thread contexts.
  - Hook callbacks are often explicitly non-reentrant.
- Security-sensitive surfaces:
  - Extension loading (`sqlite3_load_extension`/`sqlite3_enable_load_extension`)
  - Function exposure without `DIRECTONLY`/`INNOCUOUS` discipline
  - Client data APIs explicitly warn about abuse potential.
- Version/feature mismatch risks for structs/fields added in later SQLite versions (`estimatedRows`, `idxFlags`, etc.).
- Global mutable path variables (`sqlite3_temp_directory`, `sqlite3_data_directory`) are race-prone and legacy.

### Study notes
- Treat this header as a behavioral spec, not just declarations.
- Track APIs by subsystem for comprehension: statement/value APIs, UDF/collation, vtab planner contract, WAL/backup, mutex/VFS/pcache, status/diagnostics.
- For virtual tables and UDFs, pay special attention to:
  - what is input vs output in structs,
  - ownership/destructor rules,
  - “only callable from X method” constraints,
  - flags that alter planner/security behavior.

