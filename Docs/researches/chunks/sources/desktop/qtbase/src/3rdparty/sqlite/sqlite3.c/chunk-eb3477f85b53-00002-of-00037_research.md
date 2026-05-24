## File: `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (chunk `262144-524288`)

### Purpose
This chunk is a large **public API contract block** (docs + declarations + constants) inside SQLite’s amalgamation. It defines behavior, lifetimes, threading rules, and feature flags for core runtime interfaces rather than implementing algorithms.

### Important symbols / configuration
- **Prepared statement lifecycle & data access**
  - `sqlite3_bind_*`, `sqlite3_step`, `sqlite3_reset`, `sqlite3_finalize`
  - `sqlite3_column_*`, `sqlite3_data_count`, `sqlite3_bind_parameter_*`
- **Type/encoding constants**
  - `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`
  - `SQLITE_UTF8/UTF16*`, `SQLITE_UTF8_ZT`
  - Destructor sentinels: `SQLITE_STATIC`, `SQLITE_TRANSIENT`
- **User-defined SQL extensibility**
  - `sqlite3_create_function*`, `sqlite3_result_*`, `sqlite3_value_*`
  - Flags: `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`
- **Collation & extension loading**
  - `sqlite3_create_collation*`, `sqlite3_load_extension`, `sqlite3_enable_load_extension`, auto-extension APIs
- **Virtual table ABI**
  - `sqlite3_module`, `sqlite3_vtab`, `sqlite3_vtab_cursor`, `sqlite3_index_info`
  - Constraint/scan flags: `SQLITE_INDEX_CONSTRAINT_*`, `SQLITE_INDEX_SCAN_*`
  - Config APIs: `sqlite3_vtab_config`, `sqlite3_vtab_on_conflict`, `sqlite3_vtab_nochange`
- **I/O and system integration**
  - Incremental BLOB I/O (`sqlite3_blob_*`)
  - VFS registration (`sqlite3_vfs_*`)
  - Mutex API/types (`sqlite3_mutex_*`, `sqlite3_mutex_methods`)
  - Page cache plugin ABI (`sqlite3_pcache_methods2`)
  - Backup/WAL/status APIs (`sqlite3_backup_*`, `sqlite3_wal_*`, `sqlite3_status*`, `sqlite3_db_status*`, `sqlite3_stmt_status`)
- **Compile-time gated features mentioned**
  - Examples: `SQLITE_ENABLE_COLUMN_METADATA`, `SQLITE_ENABLE_CEROD`, `SQLITE_ENABLE_UNLOCK_NOTIFY`, `SQLITE_OMIT_DEPRECATED`, shared-cache and memory-management options.

### Dependencies
- Relies on core opaque types: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vfs`, etc.
- Behavior varies by **build flags** and **platform VFS/mutex implementations**.
- Many callbacks require caller-provided functions with strict signature/lifetime/threading contracts.

### Integration role
- Serves as the **stable ABI surface** used by Qt’s embedded SQLite third-party copy.
- Defines how higher-level Qt/consumer code should bind values, execute statements, extend SQL, manage BLOBs, hooks, WAL, and custom storage primitives.

### Risks / sharp edges
- Frequent **undefined behavior** zones: invalid statement state, wrong encoding flag, bad pointer lifetime, cross-thread misuse.
- Callback APIs are often **non-reentrant**; calling back into SQLite from certain hooks can deadlock/crash.
- Security-sensitive APIs: extension loading and application-defined functions without `DIRECTONLY/INNOCUOUS`.
- Global mutable dirs (`sqlite3_temp_directory`, `sqlite3_data_directory`) are thread-unsafe and legacy-prone.
- Virtual table `xBestIndex` contracts are version-sensitive (`estimatedRows`, `idxFlags` availability by SQLite version).

### Study notes
- Treat this chunk as a **reference spec** for API semantics and ownership rules.
- Focus first on:
  1. Statement lifecycle (`prepare -> bind -> step -> column -> reset/finalize`)
  2. Function/collation registration + destructor ownership
  3. Virtual table planner contract (`sqlite3_index_info`)
  4. WAL/backup concurrency constraints
- When reviewing call sites, verify: encoding correctness, destructor choice (`STATIC` vs `TRANSIENT`), thread affinity, and compile-time feature assumptions.
