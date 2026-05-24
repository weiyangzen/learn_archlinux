## CHUNK Notes — `sqlite3-binding.c` (btree/pager core)

### Purpose in this chunk
This segment implements a large part of SQLite’s B-Tree engine behavior:
- Btree handle lifecycle (`sqlite3BtreeClose`, temp-space allocation/free).
- Runtime tuning hooks (cache/spill/page-size/mmap/sync/autovacuum setters/getters).
- File/header validation and DB bootstrap (`lockBtree`, `newDatabase`).
- Transaction control (begin/commit/rollback/savepoints, cursor invalidation).
- Auto-vacuum page relocation and pointer-map maintenance.
- Cursor creation/navigation/payload access (including overflow chains).
- Page allocation/free-list management.
- Page balancing/rebuild paths after insert/delete (`balance_*`, `insertCell*`, `dropCell`, `editPage`).
- Record insert/delete paths (`sqlite3BtreeInsert`, `sqlite3BtreeDelete`, transfer row helpers).

### Important symbols and configuration
- Core structs: `Btree`, `BtShared`, `BtCursor`, `MemPage`, `Pager`, `CellArray`.
- State/flags: `BTS_*` (`BTS_READ_ONLY`, `BTS_PAGESIZE_FIXED`, `BTS_SECURE_DELETE`, `BTS_OVERWRITE`, etc.), cursor states (`CURSOR_VALID`, `CURSOR_INVALID`, `CURSOR_FAULT`, `CURSOR_REQUIRESEEK`, `CURSOR_SKIPNEXT`).
- Pointer-map/autovacuum types: `PTRMAP_BTREE`, `PTRMAP_OVERFLOW1/2`, `PTRMAP_FREEPAGE`, `PTRMAP_ROOTPAGE`.
- Transaction levels: `TRANS_NONE/READ/WRITE`.
- Compile-time gates heavily shape behavior:
  - `SQLITE_OMIT_AUTOVACUUM`
  - `SQLITE_OMIT_WAL`
  - `SQLITE_OMIT_SHARED_CACHE`
  - `SQLITE_ENABLE_SETLK_TIMEOUT`
  - `SQLITE_DIRECT_OVERFLOW_READ`
  - `SQLITE_MAX_MMAP_SIZE`, `SQLITE_OMIT_PAGER_PRAGMAS`
  - debug/diagnostics via `SQLITE_DEBUG`, `NDEBUG`
- Key balancing helpers: `balance_quick`, `balance_deeper`, `balance_nonroot`.

### Dependencies and cross-module coupling
- Tight coupling to pager API: `sqlite3Pager*` family (locks, page IO, journaling, savepoints, WAL hooks, commit phases).
- Depends on page-format helpers/macros: `get4byte/put4byte`, varint parsing, `findCell`, `xParseCell`, `xCellSize`.
- Integrates with higher SQL layers via:
  - schema/header metadata (`sqlite3BtreeGetMeta`, schema version reads),
  - row/blob behavior (`sqlite3BtreePayloadChecked`, incrblob invalidation),
  - busy-handler and shared-cache locking.
- Autovacuum logic relies on pointer-map consistency across page moves and overflow chains.

### Integration role
This is the storage-engine “hot path” chunk. It bridges:
- Logical operations (open cursor, seek, insert/delete, transaction commands)
- Physical page operations (allocate/free/relocate/rebalance/journal sync).

Most table/index correctness, crash safety, and corruption detection in normal DML execution flows through these routines.

### Risks and fragility points
- High invariant density: many assumptions about page layout, refcounts, and cursor/page state.
- Overflow-chain handling is delicate; stale overflow caches or bad pointer-map updates can corrupt data.
- Shared-cache and transaction upgrade/downgrade paths can deadlock or misreport lock errors if altered incorrectly.
- Balancing code (`balance_nonroot`) is complex and sensitive to off-by-one/index mistakes.
- Compile-time option matrix changes control flow significantly; behavior differs across builds.
- Corruption-handling paths intentionally defensive; “optimization” edits can weaken safety checks.

### Study notes
- Read in this order:
  1. Cursor/page primitives (`moveToRoot/Child/Parent`, `accessPayload`).
  2. Transaction/lock flow (`btreeBeginTrans`, commit/rollback, cursor tripping).
  3. Free-list allocation/free (`allocateBtreePage`, `freePage2`).
  4. Rebalance pipeline (`insertCell*`, `editPage/rebuildPage`, `balance_*`).
  5. DML wrappers (`sqlite3BtreeInsert`, `sqlite3BtreeDelete`).
- Track invariants while reading:
  - `pPage->nCell/nOverflow/nFree` consistency,
  - cursor `eState` transitions,
  - pointer-map updates whenever page ownership changes.
- For debugging, focus first on transitions that touch both pager and btree state (begin/commit/rollback, relocate/balance).
