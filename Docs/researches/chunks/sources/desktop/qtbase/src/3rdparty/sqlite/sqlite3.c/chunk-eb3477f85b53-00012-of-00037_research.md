## CHUNK: `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (bytes `2883584-3145728`)

### Purpose
This chunk is core SQLite B-tree engine logic: shared-handle lifecycle, transaction boundaries, page/header validation, cursor navigation, payload/overflow IO, freelist allocation/freeing, page balancing, and row insert/delete mechanics.

### Important symbols and configuration
- Handle/page lifecycle:
  - `sqlite3BtreeClose`, `lockBtree`, `unlockBtreeIfUnused`, `newDatabase`
  - `allocateTempSpace`/`freeTempSpace` (temp cell buffer with alignment/valgrind-safe zeroing)
- Transaction flow:
  - `btreeBeginTrans` / `sqlite3BtreeBeginTrans`
  - `sqlite3BtreeCommitPhaseOne/Two`, `sqlite3BtreeRollback`, `sqlite3BtreeSavepoint`, `sqlite3BtreeBeginStmt`
- Pager/Btree tuning APIs:
  - `sqlite3BtreeSetCacheSize`, `sqlite3BtreeSetSpillSize`, `sqlite3BtreeSetMmapLimit`, `sqlite3BtreeSetPagerFlags`, `sqlite3BtreeSetPageSize`
- Auto-vacuum/pointer map:
  - `setChildPtrmaps`, `modifyPagePointer`, `relocatePage`, `incrVacuumStep`, `autoVacuumCommit`, `finalDbSize`
- Cursor operations:
  - open/close: `btreeCursor`, `sqlite3BtreeCloseCursor`
  - movement/search: `moveToRoot/Child/Parent/Leftmost/Rightmost`, `sqlite3BtreeTableMoveto`, `sqlite3BtreeIndexMoveto`, `sqlite3BtreeNext/Previous`
  - payload: `accessPayload`, `getOverflowPage`, `sqlite3BtreePayload*`, `sqlite3BtreePayloadFetch`
- Mutation/balance:
  - cell/page ops: `fillInCell`, `dropCell`, `insertCell`, `insertCellFast`, `rebuildPage`, `editPage`
  - rebalance: `balance_quick`, `balance_nonroot`, `balance_deeper`, `balance`
  - DML: `sqlite3BtreeInsert`, `sqlite3BtreeDelete`, `sqlite3BtreeTransferRow`
- Compile-time gates/macros seen:
  - `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_DIRECT_OVERFLOW_READ`, `SQLITE_OMIT_INCRBLOB`
  - `BTS_*`, `PTRMAP_*`, `BTALLOC_*`, `BTREE_*`, `CURSOR_*`, `PAGER_*`

### Dependencies
- Strongly coupled to Pager layer: `sqlite3Pager*` APIs (locking, journaling, savepoints, page IO, truncation, mmap, WAL).
- Uses page primitives/helpers: `btreeGetPage`, `getAndInitPage`, `releasePage`, `put4byte/get4byte`, varint encode/decode, cell parsers.
- Shared-cache and DB-handle coordination: connection mutexes, table-lock checks, busy handler, schema/version fields on page 1.

### Integration role
This is the operational core between SQL execution (VDBE) and on-disk format:
- Validates/loads DB header and runtime geometry (`pageSize`, `usableSize`, reserved bytes).
- Enforces transactional correctness and lock-state transitions.
- Maintains structural invariants of B-tree pages during inserts/deletes via rebalance.
- Maintains autovacuum pointer-map correctness during page movement and overflow handling.

### Risks and fragile areas
- Heavy invariant dependence; many corruption exits (`SQLITE_CORRUPT_*`) signal how sensitive pointer, cell-size, and page-boundary checks are.
- Overflow-chain handling is complex; stale `aOverflow` caches must be invalidated on moves/vacuum/commits.
- Multiple compile-time paths alter behavior significantly (WAL, autovacuum, direct overflow read, timeout locking).
- Rebalance/edit logic is dense and stateful (`nOverflow`, sibling packing, pointer-map updates); subtle ordering errors can corrupt tree state.
- Shared-cache cursor interactions are delicate (save/restore/trip cursors on rollback and conflicting writes).

### Study notes
- Read this chunk in pipelines:
  1. transaction entry/exit (`btreeBeginTrans`, commit/rollback),
  2. cursor movement/search,
  3. payload/overflow read-write,
  4. page allocation/free,
  5. rebalance and insert/delete.
- Track key invariants while reading:
  - `pPage->isInit`, `nCell`, `nFree`, `nOverflow`,
  - cursor state machine (`CURSOR_VALID/INVALID/REQUIRESEEK/FAULT/SKIPNEXT`),
  - page-1 header fields (magic, page size, usable size, db size).
- For autovacuum understanding, focus on pointer-map updates around `relocatePage`, `incrVacuumStep`, and `balance_nonroot`.
