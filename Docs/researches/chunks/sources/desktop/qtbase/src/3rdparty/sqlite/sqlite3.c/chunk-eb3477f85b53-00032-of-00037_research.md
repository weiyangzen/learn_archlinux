## CHUNK Notes — `sqlite3.c` (RBU + dbstat/dbpage/carray + session prelude)

### Purpose
This chunk is a dense integration zone in the SQLite amalgamation:
- Implements **RBU** (Resumable Bulk Update) engine + its custom **VFS shim**.
- Implements virtual tables: **`dbstat`** (storage analysis), **`sqlite_dbpage`** (raw page I/O), **`carray`** (C array table-valued source).
- Starts **session/changeset** machinery definitions and wire-format helpers.

### Important symbols / configuration

#### RBU core
- Stage/state constants: `RBU_STAGE_OAL`, `RBU_STAGE_MOVE`, `RBU_STAGE_CAPTURE`, `RBU_STAGE_CKPT`, `RBU_STAGE_DONE`, and `RBU_STATE_*`.
- Main structs: `sqlite3rbu`, `RbuObjIter`, `RbuState`, `RbuFrame`, `rbu_vfs`, `rbu_file`.
- Public APIs:
  - Lifecycle: `sqlite3rbu_open`, `sqlite3rbu_vacuum`, `sqlite3rbu_close`
  - Execution/progress: `sqlite3rbu_step`, `sqlite3rbu_progress`, `sqlite3rbu_bp_progress`, `sqlite3rbu_state`, `sqlite3rbu_savestate`
  - VFS stack: `sqlite3rbu_create_vfs`, `sqlite3rbu_destroy_vfs`
  - Rename hook: `sqlite3rbu_rename_handler`
  - Temp limits: `sqlite3rbu_temp_size_limit`, `sqlite3rbu_temp_size`
- Compile-time toggle: `RBU_ENABLE_DELTA_CKSUM` (controls fossil-delta checksum verification).
- URI option: `rbu_exclusive_checkpoint`.

#### RBU SQL/function plumbing
- UDFs: `rbu_fossil_delta`, `rbu_tmp_insert`, `rbu_target_name`, `rbu_index_cnt`.
- Core prep/cleanup helpers: `prepareAndCollectError`, `resetAndCollectError`, `rbuFinalize`, `rbuMPrintfExec`.

#### RBU VFS shim behavior
- File-control constants: `SQLITE_FCNTL_RBU`, `SQLITE_FCNTL_RBUCNT`, ZIPVFS pointer control.
- Intercepts `xOpen/xAccess/xRead/xWrite/xShm*` to:
  - route `*-wal` to `*-oal` during OAL stage,
  - capture checkpoint frame mapping in CAPTURE stage,
  - block unsafe EXCLUSIVE locking / auto-checkpoint paths.

#### `dbstat` virtual table
- Schema constant `zDbstatSchema` with page-level metrics columns.
- Key methods: `statBestIndex`, `statFilter`, `statNext`, `statDecodePage`, `statColumn`.
- Guard: enabled under `SQLITE_ENABLE_DBSTAT_VTAB` or tests.

#### `sqlite_dbpage` virtual table
- Exposes raw pages (`pgno`, `data`, hidden `schema`), supports updates/inserts/truncate-via-NULL.
- Key methods: `dbpageBestIndex`, `dbpageFilter`, `dbpageColumn`, `dbpageUpdate`, `dbpageSync`.
- Guard: `SQLITE_ENABLE_DBPAGE_VTAB` or tests.

#### `carray` virtual table/function
- Hidden args: pointer/count/ctype; supports `int32`, `int64`, `double`, `char*`, `struct iovec`.
- APIs: `sqlite3_carray_bind_v2`, `sqlite3_carray_bind`.
- Guard: `SQLITE_ENABLE_CARRAY`.

#### Session prelude
- Defines changeset/patchset record format comments and helpers:
  - varint helpers, endian encoding (`sessionPutI64`, `sessionGetI64`),
  - value serialization (`sessionSerializeValue`),
  - hash/key matching (`sessionPreupdateHash`, `sessionChangeHash`, `sessionChangeEqual`).
- Guard: `SQLITE_ENABLE_SESSION && SQLITE_ENABLE_PREUPDATE_HOOK`.

### Dependencies
- Heavy dependence on internal SQLite subsystems: pager, btree, VFS/file-control, schema tables, pragma introspection, virtual table module API, preupdate hooks.
- RBU explicitly coordinates with WAL semantics and optional ZIPVFS/multiplexor stacking.
- dbstat/dbpage rely on internal page decoding and pager APIs (not just public SQL layer).

### Integration role
- This chunk bridges **SQL-level operations** to **storage-level behavior**:
  - RBU performs resumable bulk mutation with custom WAL/OAL/checkpoint choreography.
  - dbstat/dbpage expose low-level file/page introspection and mutation tools.
  - carray injects host memory into SQL execution.
  - session machinery standardizes change capture/serialization formats used by session/changegroup/rebase flows.

### Risks / edge cases
- RBU VFS lifetime is manual for explicit VFS creation; destroying in-use VFS is undefined.
- RBU rejects/guards WAL-mode conflict paths; lock choreography is subtle (BUSY/NOTICE paths).
- Checkpoint resume validity depends on WAL-index checksum continuity.
- Imposter-table and trigger-based pathways are complex; malformed `rbu_control` masks become runtime errors.
- `dbpage` can directly overwrite raw pages; misuse can corrupt DB.
- `dbstat` page parsing tolerates some corruption but still traverses low-level structures.
- carray pointer typing/binding correctness is caller-critical (pointer lifetime/type safety).

### Study notes
- Best way to read RBU flow: `openRbuHandle()` → stage setup (`rbuSetupOal` / `rbuSetupCheckpoint`) → repeated `sqlite3rbu_step()` stage switch.
- For VFS behavior, trace `rbuVfsOpen`, `rbuVfsAccess`, `rbuVfsRead/Write`, `rbuVfsShmLock/Map`.
- For virtual tables, map each module’s `xBestIndex` + `xFilter` + `xNext` first; then inspect write paths (`dbpageUpdate`, carray bind APIs).

