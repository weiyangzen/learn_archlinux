## `sqlite3-binding.c` (chunk `00012/00037`) — B-tree core lifecycle, transactions, pages, cursors, balancing

### Purpose in this chunk
This segment implements a large portion of SQLite’s B-tree engine behavior: database open/close cleanup, transaction begin/commit/rollback, page-1/header validation, auto-vacuum/incremental-vacuum, cursor navigation/payload access, page allocation/free-list management, and rebalancing/insert/delete table operations.

### Important symbols and configuration
- Lifecycle/config APIs: `sqlite3BtreeClose`, `sqlite3BtreeSetPageSize`, `sqlite3BtreeSetCacheSize`, `sqlite3BtreeSetSpillSize`, `sqlite3BtreeSetPagerFlags`, `sqlite3BtreeSetAutoVacuum`.
- Transaction flow: `btreeBeginTrans`, `sqlite3BtreeCommitPhaseOne/Two`, `sqlite3BtreeRollback`, `sqlite3BtreeSavepoint`, `sqlite3BtreeBeginStmt`.
- File/header bootstrap: `lockBtree`, `newDatabase`, `sqlite3BtreeNewDb`.
- Cursor core: `sqlite3BtreeCursor`, `sqlite3BtreeCloseCursor`, `moveToRoot/Child/Parent`, `sqlite3BtreeFirst/Last/Next/Previous`, `sqlite3BtreeTableMoveto`, `sqlite3BtreeIndexMoveto`.
- Payload/overflow handling: `accessPayload`, `getOverflowPage`, `fillInCell`, `clearCellOverflow`, `btreeOverwriteCell`.
- Space management: `allocateBtreePage`, `freePage2`, `insertCell`, `dropCell`, `rebuildPage`, `editPage`.
- Balancing algorithms: `balance_quick`, `balance_deeper`, `balance_nonroot`, dispatcher `balance`.
- Compile-time feature gates seen here: `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_WAL`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_DIRECT_OVERFLOW_READ`, `SQLITE_OMIT_INCRBLOB`, debug-only paths.

### Dependencies and coupling
- Heavy dependency on Pager layer: `sqlite3Pager*` (locks, writes, savepoints, commit phases, rollback, mmap/cache/spill tuning, WAL integration).
- Depends on page-format helpers and invariants: varints, `findCell*`, `xParseCell`, page headers, ptrmap metadata.
- Synchronization assumptions are explicit: frequent `assert(sqlite3_mutex_held(...))`, `sqlite3BtreeEnter/Leave`.
- Shared-cache and WAL behavior are intertwined with lock acquisition and transaction state transitions.

### Integration role
- This is central glue between SQL/VDBE operations and on-disk B-tree format.
- It enforces consistency boundaries before/after structural mutations.
- It converts high-level operations (insert/delete/moveto/commit) into low-level page edits, overflow chain maintenance, free-list updates, and pointer-map rewrites.

### Risks and fragility points
- High complexity and many state flags (`BTCF_*`, `BTS_*`, transaction states) increase regression risk.
- Corruption-handling paths are numerous; subtle mistakes can turn recoverable corruption into bad page reuse.
- Auto-vacuum pointer-map correctness is critical during relocate/balance/free; stale mappings can cascade corruption.
- Cursor validity and overflow cache invalidation are easy to break when modifying write paths.
- Behavior differs significantly by compile-time options, making test coverage matrix important.

### Study notes
- Read in this order for comprehension: `lockBtree/newDatabase` -> transaction functions -> cursor movement -> payload/overflow -> page alloc/free -> balance -> insert/delete.
- Track invariants while reading: `pPage1` ownership, `nPage`, `nFree`, `nOverflow`, cursor `eState`, and mutex/lock preconditions.
- Use this chunk as the “mechanics layer”; schema/sql semantics are above it, pager/VFS durability below it.
