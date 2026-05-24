### `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.h` (chunk `d5a3b56ba53b-00002-of-00003`)
This chunk is a large middle section of SQLite’s public C API contract, focused on statement execution, value/result conversion, user-defined SQL extensions, virtual tables, blob I/O, VFS/mutex/page-cache plumbing, backup/WAL hooks, and runtime status/telemetry.

**Purpose**
- Defines callable API surface and behavioral rules (including many “undefined behavior” boundaries) for embedding SQLite.
- Encodes lifecycle contracts: `prepare -> step -> column access -> reset/finalize`, plus callback-driven extension points.
- Documents security-sensitive features (extension loading, function flags, vtab flags).

**Important symbols / configuration**
- Datatype and encoding constants: `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`, `SQLITE_UTF8/UTF16*`, `SQLITE_UTF8_ZT`.
- Function registration flags: `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`.
- Statement/value APIs: `sqlite3_step`, `sqlite3_column_*`, `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_reset`, `sqlite3_finalize`.
- Virtual table core structs/APIs: `sqlite3_module`, `sqlite3_vtab`, `sqlite3_vtab_cursor`, `sqlite3_index_info`, `sqlite3_create_module*`, `sqlite3_vtab_*`.
- Hooks/ops: commit/rollback/update hooks, WAL hooks/checkpoint APIs, autovacuum callback.
- Storage/runtime subsystems: incremental blob APIs, VFS registration, mutex APIs, custom page cache (`sqlite3_pcache_methods2`), backup API.
- Status families: `sqlite3_status*`, `sqlite3_db_status*`, `sqlite3_stmt_status` with `SQLITE_STATUS_*`, `SQLITE_DBSTATUS_*`, `SQLITE_STMTSTATUS_*`.
- Compile-time gates seen in docs/macros: `SQLITE_OMIT_DEPRECATED`, `SQLITE_OMIT_AUTORESET`, `SQLITE_ENABLE_CEROD`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_ENABLE_MEMORY_MANAGEMENT`, `SQLITE_ENABLE_UNLOCK_NOTIFY`, `SQLITE_ENABLE_ORDERED_SET_AGGREGATES`, `SQLITE_STRICT_SUBTYPE`.

**Dependencies**
- Heavy use of opaque core handles: `sqlite3*`, `sqlite3_stmt*`, `sqlite3_value*`, `sqlite3_context*`, `sqlite3_vfs*`.
- Tight coupling to SQLite compile-time options and runtime config (`sqlite3_config`, pragma behavior, VFS/mutex/pagecache implementations).
- ABI-sensitive structs with versioned fields (`sqlite3_module.iVersion`, `sqlite3_index_info` fields added across versions).

**Integration role**
- This header is the integration boundary for Qt’s bundled SQLite copy: wrappers/drivers must obey these exact ownership, threading, and callback contracts.
- Enables advanced embedding: custom SQL functions/collations/vtabs, extension loading policy, custom memory + VFS backends, backup/checkpoint orchestration, runtime diagnostics.

**Risks / footguns**
- Frequent undefined behavior edges: wrong call order, using finalized statements, cross-thread misuse, invalid pointer lifetimes after conversion.
- Pointer invalidation risks in `sqlite3_column_*`/`sqlite3_value_*` conversion paths.
- Security exposure if enabling `sqlite3_enable_load_extension()` broadly; docs recommend narrower `SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION`.
- Global mutable directory vars (`sqlite3_temp_directory`, `sqlite3_data_directory`) are explicitly thread-unsafe and legacy-prone.
- Hook callbacks are often non-reentrant; modifying same connection inside callbacks can deadlock/corrupt behavior.
- Virtual table planner contracts (`orderByConsumed`, DISTINCT modes, constraint handling flags) can silently cause wrong query results if misused.
- Version-compat hazards when using newer struct fields without runtime gating (`sqlite3_libversion_number` checks).

**Study notes**
- Treat this file as normative behavioral spec, not just declarations.
- Prioritize mastering:
  1. Statement/value/result lifetime rules.
  2. UDF registration flags + subtype semantics.
  3. Virtual table `xBestIndex` protocol (`aConstraintUsage`, IN handling, `rhs_value`, `distinct`).
  4. WAL/backup concurrency semantics.
  5. Status APIs for observability.
- This chunk ends mid `sqlite3_stmt_scanstatus` docs, so scanstatus metrics are incomplete in this excerpt.
