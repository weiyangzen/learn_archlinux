## CHUNK Notes — `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes 262144–524288)

### Purpose
This chunk is a large public-API contract section of SQLite’s amalgamation: function prototypes, constants, structs, and behavioral guarantees for statement execution, value conversion, UDFs, virtual tables, BLOB I/O, VFS/mutex hooks, WAL/checkpointing, status counters, and backup APIs.

### Important Symbols / Configuration
- Prepared statement lifecycle and I/O:
  - `sqlite3_bind_*`, `sqlite3_step`, `sqlite3_reset`, `sqlite3_finalize`
  - `sqlite3_column_*`, `sqlite3_data_count`, `sqlite3_clear_bindings`
- Type/constants:
  - `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`
  - destructor semantics: `SQLITE_STATIC`, `SQLITE_TRANSIENT`
- UDF registration and behavior:
  - `sqlite3_create_function*`, `sqlite3_create_window_function`
  - flags: `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`
- Value/context APIs for UDF/VT:
  - `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_aggregate_context`, auxdata/clientdata APIs
- Virtual table core:
  - `struct sqlite3_module`, `sqlite3_index_info`, constraint op constants, scan flags
  - `sqlite3_create_module*`, `sqlite3_vtab_config`, `sqlite3_vtab_distinct`, `sqlite3_vtab_nochange`
- Storage/system hooks:
  - incremental blob: `sqlite3_blob_*`
  - WAL/checkpoint hooks: `sqlite3_wal_hook`, `sqlite3_wal_checkpoint_v2`
  - mutex/VFS/page-cache extension points (`sqlite3_mutex_*`, `sqlite3_vfs_*`, `sqlite3_pcache_methods2`)
- Compile-time gates present in docs:
  - e.g. `SQLITE_ENABLE_COLUMN_METADATA`, `SQLITE_ENABLE_UNLOCK_NOTIFY`, `SQLITE_OMIT_DEPRECATED`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_ENABLE_MEMORY_MANAGEMENT`

### Dependencies
- Heavy callback-based dependency on host app/runtime:
  - allocator, mutex, VFS, custom collation/UDF/vtab/page-cache implementations.
- Behavior depends on connection/thread mode and compile options.
- ABI consumers must follow exact lifetime/threading contracts from comments.

### Integration Role
- Acts as the canonical API surface for all SQLite consumers inside this repo (and transitively Wine components using SQLite).
- Encodes both binary interface and semantic contracts; misuse here propagates into crashes, corruption, or security exposure in callers.

### Risks
- Many APIs explicitly state **undefined behavior** on misuse (finalized stmt reuse, wrong thread, bad callback reentrancy, stale pointers after conversion/reset/step).
- Security-sensitive surfaces:
  - extension loading (`sqlite3_load_extension`, `sqlite3_enable_load_extension`)
  - schema-triggerable function execution unless `DIRECTONLY/INNOCUOUS` used correctly.
- Lifetime traps:
  - column/value text/blob pointers invalidated by later conversions/calls.
  - destructor invocation timing may be immediate in some failure/planning paths.
- Concurrency traps:
  - hooks and callbacks often non-reentrant; same-connection concurrent use can be undefined.

### Study Notes
- Treat comments here as normative API spec, not just documentation.
- For app-defined SQL functions/virtual tables, prioritize:
  - flag correctness (`DETERMINISTIC`, `DIRECTONLY`, subtype flags),
  - thread-affinity rules,
  - destructor ownership rules.
- For performance diagnostics, map `sqlite3_status`, `sqlite3_db_status`, `sqlite3_stmt_status` counters to runtime telemetry.
- For advanced integration, key subsystems to study next: `sqlite3_module/xBestIndex`, WAL checkpoint modes, and `sqlite3_pcache_methods2` contracts.
