### `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h` (chunk `2ffc49e0cca1-00002-of-00003`)

**Purpose**
- This chunk is the central SQLite C API surface for statement execution, value extraction/conversion, user-defined SQL functions/collations, virtual tables, BLOB I/O, VFS/mutex/page-cache hooks, backup/WAL controls, and runtime status telemetry.
- It is mostly declarations plus authoritative behavioral contracts in comments (lifetime rules, threading rules, return-code semantics, and security warnings).

**Important symbols / configuration**
- Statement lifecycle and row access: `sqlite3_step`, `sqlite3_data_count`, `sqlite3_column_*`, `sqlite3_finalize`, `sqlite3_reset`.
- Type/encoding constants: `SQLITE_INTEGER/FLOAT/TEXT/BLOB/NULL`, `SQLITE_UTF8/UTF16*`, `SQLITE_UTF8_ZT`.
- UDF creation and safety flags: `sqlite3_create_function*`, `sqlite3_create_window_function`, flags `SQLITE_DETERMINISTIC`, `SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`, `SQLITE_SUBTYPE`, `SQLITE_RESULT_SUBTYPE`, `SQLITE_SELFORDER1`.
- Value/result APIs: `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_result_subtype`, `SQLITE_STATIC`, `SQLITE_TRANSIENT`.
- Collation APIs: `sqlite3_create_collation*`, `sqlite3_collation_needed*`.
- Connection/file globals and platform knobs: `sqlite3_temp_directory`, `sqlite3_data_directory`, `sqlite3_win32_set_directory*`.
- Hooks and transactional introspection: `sqlite3_commit_hook`, `sqlite3_rollback_hook`, `sqlite3_update_hook`, `sqlite3_wal_hook`, `sqlite3_wal_checkpoint_v2`, `sqlite3_txn_state`.
- Virtual table core: `sqlite3_module`, `sqlite3_index_info`, constraint opcodes (`SQLITE_INDEX_CONSTRAINT_*`), module registration, `sqlite3_vtab_*` helper APIs (distinct/in/rhs/collation/on_conflict/nochange).
- Low-level extension points: VFS (`sqlite3_vfs_*`), mutex (`sqlite3_mutex_*`, `sqlite3_mutex_methods`), page cache (`sqlite3_pcache_methods2`), backup API (`sqlite3_backup_*`), unlock notify.
- Build/feature guards and deprecations appear throughout (`SQLITE_OMIT_DEPRECATED`, `SQLITE_ENABLE_CEROD`, `SQLITE_ENABLE_UNLOCK_NOTIFY`, shared-cache caveats, deprecated APIs).

**Dependencies**
- Heavy internal type coupling: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_vtab`, `sqlite3_vfs`, `sqlite3_blob`, `sqlite3_backup`, `sqlite3_mutex`, `sqlite3_pcache`.
- Uses SQLite compile-time options and version-gated fields/behavior (`estimatedRows`, `idxFlags`, strict subtype behavior, shared-cache semantics).
- Assumes caller obeys strict thread and lifetime contracts around connection-owned buffers/pointers.

**Integration role (in this repo context)**
- From path, this is a vendored amalgamation header for `go-sqlite3` under Podman’s vendor tree.
- It defines ABI/contracts that the C portion of the binding and cgo boundary depend on; mistakes here propagate into Go-level DB behavior (error handling, type conversion, threading safety, extension/vtab capability).

**Key risks / pitfalls**
- Undefined behavior zones are frequent: wrong call order (`step/reset/finalize`), out-of-range columns, cross-thread access, use-after-finalize, invalid pointer lifetime after type conversion.
- Security-sensitive toggles: extension loading (`sqlite3_enable_load_extension`), schema-triggered function execution (lack of `DIRECTONLY`/careless `INNOCUOUS`), client-data APIs.
- Callback reentrancy restrictions: commit/rollback/update hooks, autovacuum callback, unlock-notify callback.
- Global mutable state hazards: `sqlite3_temp_directory`/`sqlite3_data_directory` are not thread-safe to mutate during active DB use.
- Virtual table contracts are subtle; incorrect `xBestIndex` outputs (`orderByConsumed`, constraint handling, uniqueness flags) can produce wrong results or rollback anomalies.
- Incremental BLOB handles can become expired on row changes and then return `SQLITE_ABORT`; write semantics are non-obvious around transaction boundaries.
- Shared-cache mode is explicitly discouraged and platform-sensitive.

**Study notes**
- Treat this header as behavioral spec, not just declarations; comments define correctness requirements.
- For wrapper work, prioritize: pointer lifetime rules, conversion invalidation rules, and per-API thread affinity.
- For extension/UDF work, audit all function flags and conflict with trusted-schema settings.
- For virtual tables, study `sqlite3_module` + `sqlite3_index_info` + `sqlite3_vtab_*` helpers together as one planning/execution contract.
- Chunk ends mid-document (scanstatus section continues in next chunk).
