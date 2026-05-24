## CHUNK Notes: `sqlite3-binding.c` (RBU + virtual table modules + session prelude)

### Purpose
This chunk is the core of SQLite’s **RBU (Resumable Bulk Update)** implementation plus several optional extension modules:
- `sqlite3rbu` API and internals for resumable update/vacuum/checkpoint workflows.
- RBU custom VFS shim that intercepts WAL/SHM/file-control behavior.
- `dbstat` virtual table (page-level storage introspection).
- `sqlite_dbpage` virtual table (raw page read/write).
- `carray` virtual table / table-valued function (bind C arrays as rows).
- Start of `sqlite3session` change-record format and hashing logic.

### Important symbols / configuration
- RBU state keys/stages:
  - `RBU_STATE_*` (`STAGE`, `TBL`, `IDX`, `ROW`, `PROGRESS`, `CKPT`, `COOKIE`, `OALSZ`, `PHASEONESTEP`, `DATATBL`)
  - `RBU_STAGE_OAL`, `MOVE`, `CAPTURE`, `CKPT`, `DONE`
- RBU operation types:
  - `RBU_INSERT`, `RBU_DELETE`, `RBU_REPLACE`, `RBU_IDX_DELETE`, `RBU_IDX_INSERT`, `RBU_UPDATE`
- Major RBU structs:
  - `sqlite3rbu`, `RbuObjIter`, `RbuState`, `rbu_vfs`, `rbu_file`, `RbuFrame`
- Public RBU APIs in this chunk:
  - `sqlite3rbu_open`, `sqlite3rbu_vacuum`, `sqlite3rbu_step`, `sqlite3rbu_close`
  - `sqlite3rbu_savestate`, `sqlite3rbu_state`, `sqlite3rbu_progress`, `sqlite3rbu_bp_progress`
  - `sqlite3rbu_create_vfs`, `sqlite3rbu_destroy_vfs`, `sqlite3rbu_temp_size_limit`
- Compile-time controls seen:
  - `RBU_ENABLE_DELTA_CKSUM`
  - `SQLITE_ENABLE_8_3_NAMES`
  - `SQLITE_ENABLE_DBSTAT_VTAB`
  - `SQLITE_ENABLE_DBPAGE_VTAB`
  - `SQLITE_ENABLE_CARRAY`
  - `SQLITE_ENABLE_SESSION` + `SQLITE_ENABLE_PREUPDATE_HOOK`

### Dependencies
- Heavy dependency on SQLite internals and pager/btree/VFS/file-control APIs:
  - `sqlite3_file_control`, `sqlite3_test_control(SQLITE_TESTCTRL_IMPOSTER)`
  - pager/shm locks, WAL checkpoint primitives, schema pragmas, `sqlite_schema`
- Fossil delta logic embedded for `rbu_fossil_delta()` (`rbuDeltaApply`, checksum optional).
- Virtual tables (`dbstat`, `dbpage`, `carray`) rely on internal SQLite objects (`Btree`, `Pager`, `DbPage`) not just public API.

### Integration role
- This is infrastructure glue used by higher-level consumers (here vendored via `go-sqlite3`) to:
  - Apply large updates incrementally and resumably across process restarts.
  - Control WAL/OAL transitions safely, including staged checkpoint continuation.
  - Expose low-level inspection/debugging (`dbstat`, `dbpage`) and C-array parameterization (`carray`).
  - Prepare for session/changeset processing (format/hashing code starts at end of chunk).

### Risks / sharp edges
- **State-machine correctness is critical**: mismatch in `rbu_state` values leads to corrupt/error paths.
- **VFS lifetime risk**: explicit warning that VFS objects are not ref-counted; destroying while handles exist is undefined.
- **Locking complexity**: custom SHM lock behavior in capture/OAL stages can cause `SQLITE_BUSY`/`SQLITE_NOTICE` surprises.
- **SQL string composition** via `sqlite3_mprintf` is pervasive; OOM/error propagation must remain exact.
- **Imposter-table/test-control usage** is powerful but delicate and SQLite-version-sensitive.
- `dbpage` permits raw page writes/truncation; guarded by defensive mode but still high-impact.
- `carray` pointer-based mode can be unsafe if caller lifetime/ctype is wrong.

### Study notes
- Follow RBU flow in order: `openRbuHandle()` → stage setup (`rbuSetupOal` / `rbuSetupCheckpoint`) → `sqlite3rbu_step()` per stage → `rbuSaveState()`/`close`.
- For debugging resume issues, trace:
  - `rbuLoadState()` + `rbuSetupOal()` matching logic (`zTbl`, `zIdx`, `zDataTbl`, `nRow`).
- For WAL behavior, focus on:
  - `rbuMoveOalFile()`, `rbuSetupCheckpoint()`, `rbuCaptureWalRead()/rbuCaptureDbWrite()`.
- For extension surface area, map registration points:
  - `sqlite3DbstatRegister`, `sqlite3DbpageRegister`, `sqlite3CarrayRegister`.
