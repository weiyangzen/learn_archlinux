## Chunk Notes: `sqlite3-binding.c` (RBU + VTabs + Session start)

### Purpose
This chunk is the core of SQLite’s **RBU (Resumable Bulk Update)** engine plus several built-in virtual table modules (`dbstat`, `sqlite_dbpage`, `carray`) and the beginning of `sqlite3session`.  
The dominant logic here is RBU stateful apply/checkpoint machinery and its custom VFS interception layer.

### Important symbols and configuration
- `RBU_STATE_*` / `RBU_STAGE_*`: persisted state machine for resumable apply (`OAL -> MOVE -> CKPT -> DONE`).
- `sqlite3rbu` struct: central runtime state (db handles, iterators, progress counters, checkpoint frame map, temp-size tracking).
- `RbuObjIter`: table/index iterator that builds per-object SQL (`SELECT/INSERT/DELETE/UPDATE`) and metadata caches.
- `RBU_EXCLUSIVE_CHECKPOINT` URI option: requests exclusive lock behavior during checkpoint.
- `RBU_ENABLE_DELTA_CKSUM`: compile-time toggle for fossil-delta checksum verification.
- `SQLITE_FCNTL_RBU` and `SQLITE_FCNTL_RBUCNT`: file-control hooks used by RBU VFS coordination.
- `sqlite3rbu_*` public APIs: `open`, `vacuum`, `step`, `savestate`, `close`, progress/state getters, temp-size controls.
- `dbstat` vtab schema (`name,path,pageno,pagetype,...`), `dbpage` vtab schema (`pgno,data,schema`), `carray` vtab hidden args (`pointer,count,ctype`).

### Dependencies and interactions
- Heavy dependence on SQLite internals: pager, btree, wal/shm locks, `sqlite_schema`, `PRAGMA` introspection, `sqlite3_test_control(SQLITE_TESTCTRL_IMPOSTER, ...)`.
- RBU uses temp triggers (`rbu_*_tr`) and imposter tables (`rbu_imp_*`, `rbu_imposter2`) to apply table/index changes safely and resumably.
- Fossil delta support is embedded via `rbu_fossil_delta()` SQL function.
- Virtual table modules (`dbstat`, `dbpage`, `carray`) are conditionally compiled by feature macros and registered as SQLite modules.

### Integration role
- Enables large update/vacuum workflows to pause/resume safely across process restarts using `rbu_state`.
- Bridges WAL/OAL lifecycle by moving `*-oal` to `*-wal`, then incremental checkpointing frame-by-frame.
- RBU VFS shim is the critical integration layer that alters lock/shm/wal behavior without changing upper SQL execution paths.
- `dbstat` and `dbpage` provide low-level diagnostics/maintenance surfaces; `carray` provides host-memory table-valued input.

### Risks and edge cases
- VFS lifetime risk: destroying an RBU VFS while handles still use it is explicitly undefined.
- State mismatch/corruption paths (`SQLITE_CORRUPT`, `rbu_state mismatch error`) can abort resume.
- WAL mode constraints: RBU update cannot proceed on pre-existing WAL mode targets in some paths.
- Imposter-table and trigger orchestration is complex; schema oddities (partial indexes, WITHOUT ROWID, virtual tables, external PK) have many branch-specific behaviors.
- Checkpoint safety depends on held shm locks and wal-index checksum stability; concurrent WAL writers can force termination of resumed checkpoint.
- Temp-space control can fail with `SQLITE_FULL` via aggregate temp-size limit.
- `dbpage` allows raw page writes/truncation; misuse can corrupt DB.
- `carray` pointer-based interface relies on correct host binding semantics/lifetimes.

### Study notes
- Follow the control flow: `openRbuHandle()` -> stage init -> `sqlite3rbu_step()` stage switch -> `sqlite3rbu_savestate()/close()`.
- Map each table type (`RBU_PK_*`) to generated SQL paths in `rbuObjIterPrepareAll()`.
- Read VFS hooks (`rbuVfsOpen/Access/Read/Write/ShmLock`) together; behavior is stage-dependent.
- For diagnostics tooling, compare `dbstat` (logical page stats traversal) vs `dbpage` (raw page IO surface).
