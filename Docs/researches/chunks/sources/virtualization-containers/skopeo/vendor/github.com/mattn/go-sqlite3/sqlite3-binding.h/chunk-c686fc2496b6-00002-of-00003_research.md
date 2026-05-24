## `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h` (chunk 2/3)

- **Purpose:** Mid-section of the SQLite C API header defining core runtime interfaces for statement execution, value extraction/conversion, user-defined SQL functions/collations, virtual tables, BLOB I/O, VFS/mutex/page-cache hooks, backup/WAL/checkpointing, and runtime status/introspection.

- **Important symbols/configuration:**
  - **Statement/result APIs:** `sqlite3_step`, `sqlite3_data_count`, `sqlite3_column_*`, `sqlite3_finalize`, `sqlite3_reset`; datatype constants `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`.
  - **Function registration + safety flags:** `sqlite3_create_function*`, `sqlite3_create_window_function`; flags `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`; encoding constants `SQLITE_UTF8/UTF16*`.
  - **Function argument/result handling:** `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_result_subtype`, `sqlite3_aggregate_context`, `sqlite3_get/set_auxdata`, `sqlite3_get/set_clientdata`.
  - **Extension/collation:** `sqlite3_load_extension`, `sqlite3_enable_load_extension`, `sqlite3_auto_extension`, `sqlite3_create_collation*`, collation-needed callbacks.
  - **Virtual tables:** `sqlite3_module`, `sqlite3_index_info`, `sqlite3_create_module*`, `sqlite3_vtab_*`, `SQLITE_INDEX_CONSTRAINT_*`, `SQLITE_VTAB_*`, distinct/IN/RHS helpers.
  - **Storage/runtime systems:** incremental BLOB APIs (`sqlite3_blob_*`), VFS registration (`sqlite3_vfs_*`), mutex API/types (`sqlite3_mutex_*`, `sqlite3_mutex_methods`), page-cache plugin API (`sqlite3_pcache_methods2`), backup API (`sqlite3_backup_*`), WAL hooks/checkpoint APIs.
  - **Status/limits:** `sqlite3_status`, `sqlite3_db_status`, `sqlite3_stmt_status`, heap limit APIs, memory release APIs.
  - **Platform/deprecated/global knobs:** `sqlite3_temp_directory`, `sqlite3_data_directory`, Win32 directory setters, deprecated APIs guarded by `SQLITE_OMIT_DEPRECATED`.

- **Dependencies and integration role:**
  - This vendored header is the ABI contract consumed by `go-sqlite3` CGO bindings.
  - Behavior is strongly affected by SQLite compile-time options (`SQLITE_ENABLE_*`, `SQLITE_OMIT_*`, debug flags), so runtime capability depends on build configuration, not just header presence.
  - Many callbacks depend on SQLite-owned lifetimes and same-thread execution guarantees.

- **Risks and gotchas:**
  - **Undefined behavior traps:** calling column/value accessors outside valid `SQLITE_ROW` window; using statements after finalize/reset misuse; cross-thread misuse of unprotected values/callback contexts.
  - **Pointer lifetime invalidation:** `sqlite3_column_text/blob/...` and `sqlite3_value_text/blob/...` buffers can be invalidated by later conversion/size calls.
  - **Security exposure:** enabling extension loading, permissive app-defined SQL functions without `DIRECTONLY`, misuse of clientdata interfaces.
  - **Reentrancy constraints:** commit/rollback/update/autovacuum/unlock callbacks explicitly non-reentrant for DB-modifying operations.
  - **Version-sensitive structs:** `sqlite3_index_info` fields (`estimatedRows`, `idxFlags`, `colUsed`) require minimum SQLite versions.
  - **Global mutable state:** temp/data directory globals are thread-unsafe and legacy-biased.

- **Study notes:**
  - Prefer `prepare_v2/v3` semantics (better error propagation from `sqlite3_step`).
  - Follow safe extraction order: `column_text/blob` first, then `column_bytes`; avoid mixed UTF-8/UTF-16 byte-count calls.
  - For virtual tables, understand `xBestIndex` contract deeply (`argvIndex`, `omit`, ordering, DISTINCT modes, IN all-at-once flow).
  - This chunk ends mid-documentation of scanstatus opcodes, so related definitions continue in the next chunk.
