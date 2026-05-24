## Chunk Notes — `sources/gaming/wine/libs/sqlite3/sqlite3.c` (RBU + vtab modules)

### Purpose
This chunk is the core of SQLite’s **RBU (Resumable Bulk Update/Vacuum)** engine plus adjacent virtual-table modules (`dbstat`, `sqlite_dbpage`, `carray`) and the opening of `sqlite3session`.  
It implements resumable bulk apply/checkpoint logic, custom VFS interception, low-level page inspection/editing vtabs, and session/change-tracking serialization foundations.

### Important symbols / configuration
- RBU state and iterators:
  - `struct sqlite3rbu`, `RbuObjIter`, `RbuFrame`, `rbu_vfs`, `rbu_file`
  - Stage/operation enums: `RBU_STAGE_OAL/MOVE/CKPT/DONE`, `RBU_INSERT/DELETE/REPLACE/...`
  - PK type enums: `RBU_PK_NONE/IPK/EXTERNAL/WITHOUT_ROWID/VTAB`
- RBU key paths:
  - `sqlite3rbu_step()`, `rbuObjIterPrepareAll()`, `rbuStep()`, `rbuMoveOalFile()`, `rbuSetupCheckpoint()`
  - state persistence/restart: `rbuSaveState()`, `rbuLoadState()`, `rbuSetupOal()`
  - imposter-table creation: `rbuCreateImposterTable*()`
- RBU VFS shim methods:
  - `rbuVfsOpen/Read/Write/Lock/Shm*` + `sqlite3rbu_create_vfs()` / `sqlite3rbu_destroy_vfs()`
- Fossil delta support in RBU:
  - `rbuDeltaApply()`, `rbuFossilDeltaFunc()` (`rbu_fossil_delta` SQL function)
- Feature flags in this chunk:
  - `SQLITE_ENABLE_RBU`, `RBU_ENABLE_DELTA_CKSUM`
  - `SQLITE_ENABLE_DBSTAT_VTAB`, `SQLITE_ENABLE_DBPAGE_VTAB`, `SQLITE_ENABLE_CARRAY`
  - `SQLITE_ENABLE_SESSION` + `SQLITE_ENABLE_PREUPDATE_HOOK`

### Dependencies
- Heavy dependence on SQLite internals/APIs:
  - SQL prepare/step/reset/finalize and dynamic SQL (`sqlite3_mprintf`, `sqlite3_exec`)
  - VFS/file-control/pager/btree/shm locks (`xRead/xWrite/xShmMap/xShmLock/xSync`)
  - virtual-table module interfaces (`xBestIndex`, `xFilter`, `xColumn`, etc.)
- `dbstat`/`dbpage` use pager/btree internals and page-format parsing.
- `carray` depends on pointer binding (`sqlite3_bind_pointer`, `sqlite3_value_pointer`).

### Integration role
- RBU module provides resumable bulk updates/vacuum with crash-safe phase transitions and checkpoint capture/replay.
- RBU VFS interposes WAL/OAL and SHM behavior so bulk-update semantics work without standard WAL flow.
- `dbstat` and `sqlite_dbpage` expose storage internals for diagnostics and raw page manipulation.
- `carray` exposes C arrays as TVF input to SQL.
- `sqlite3session` section starts change-record format and hashing/serialization logic used by sessions/changesets.

### Risks / sharp edges
- Dynamic SQL construction and schema introspection paths are numerous; quoting/edge-case correctness is critical.
- RBU restart correctness is state-heavy (`rbu_state`, cookies, WAL checksum, stage transitions); mismatch leads to `BUSY/CORRUPT` paths.
- VFS lock/shm interception is concurrency-sensitive; incorrect stage/lock handling can corrupt checkpoint flow.
- Index SQL span parsing (`rbuObjIterGetIndexWhere`) is hand-rolled and potentially fragile with unusual SQL text.
- `dbpage` allows raw page writes/truncation; misuse is dangerous by design.
- `carray` pointer lifetime/type correctness depends on caller discipline.

### Study notes
- Best reading order:
  1. `sqlite3rbu_step()` state machine,
  2. `rbuObjIterPrepareAll()` SQL generation/imposter flow,
  3. VFS shim (`rbuVfs*`) stage-specific behavior,
  4. checkpoint capture/apply (`rbuSetupCheckpoint`, `rbuCapture*`, `rbuCheckpointFrame`).
- Verify invariants while studying:
  - `eStage` transitions, `nPhaseOneStep` adjustments, and `rbu_control` decoding.
  - PK mode branching (`RBU_PK_*`) for WHERE/INSERT/UPDATE statement generation.
- For adjacent modules, focus on:
  - `dbstat`: page decode/payload accounting/corruption handling.
  - `dbpage`: update/truncate semantics and transaction scope.
  - `carray`: `idxNum` planning and pointer-bind modes (single-arg bind vs pointer/count/ctype).
