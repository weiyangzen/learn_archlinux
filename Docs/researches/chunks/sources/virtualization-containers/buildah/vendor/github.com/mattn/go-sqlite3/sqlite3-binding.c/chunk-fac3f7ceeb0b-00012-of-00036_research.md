## `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `...00012-of-00036`)

### Purpose (this chunk)
Core of SQLite B-Tree runtime behavior: transaction boundaries, auto-vacuum page relocation, cursor navigation/payload access, page allocation/free-list management, balancing/rebalancing, insert/delete paths, table create/drop/clear, and integrity-check internals.

### Important symbols/configuration
- Transaction and commit/rollback:
  - `sqlite3BtreeBeginTrans`, `sqlite3BtreeCommitPhaseOne/Two`, `sqlite3BtreeRollback`, `sqlite3BtreeSavepoint`, `sqlite3BtreeBeginStmt`
- Auto-vacuum and pointer-map:
  - `setChildPtrmaps`, `modifyPagePointer`, `relocatePage`, `incrVacuumStep`, `finalDbSize`, `autoVacuumCommit`
- Cursor and payload:
  - `btreeCursor`, `moveToRoot/Child/Parent`, `sqlite3BtreeTableMoveto`, `sqlite3BtreeIndexMoveto`
  - `accessPayload`, `getOverflowPage`, overflow cache via `BtCursor.aOverflow` + `BTCF_ValidOvfl`
- Page lifecycle:
  - `allocateBtreePage`, `freePage2`, `clearCellOverflow`, `fillInCell`, `dropCell`, `insertCell/insertCellFast`
- Rebalancing:
  - `balance_quick`, `balance_nonroot`, `balance_deeper`, `balance`
- Data mutation:
  - `sqlite3BtreeInsert`, `sqlite3BtreeDelete`, `btreeOverwriteCell`, `sqlite3BtreeTransferRow`
- Compile-time branches:
  - `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_INCRBLOB`, `SQLITE_DIRECT_OVERFLOW_READ`, `SQLITE_DEBUG`, `SQLITE_OMIT_INTEGRITY_CHECK`

### Dependencies and integration role
- Heavy dependence on pager APIs (`sqlite3PagerWrite/Get/Unref/Commit/Rollback/Savepoint/TruncateImage/Rekey`), page cache state, and file I/O (`sqlite3OsRead` fast path).
- Uses shared-cache locking/mutex discipline (`sqlite3BtreeEnter/Leave`, `sqlite3_mutex_held`, table lock checks).
- Integrates with pointer-map and freelist metadata on page 1 (`aData` offsets like 28/32/36/40).
- This is the storage-engine core used underneath SQL/VDBE operations; correctness here governs durability, MVCC behavior, and corruption detection.

### Key risks/fragility seen in this chunk
- Many corruption-sensitive pointer/offset manipulations (`get4byte/put4byte`, cell offsets, overflow chains); off-by-one or stale pointers are high-impact.
- Overflow cache invalidation is subtle (vacuum/commit/table creation/other cursor writes); stale `aOverflow` risks misreads/writes.
- Balancing logic is complex (`balance_nonroot`) with many invariants and state transitions; hard to modify safely.
- Auto-vacuum relocation requires coordinated updates of both real pointers and ptrmap entries; mismatch leads to latent corruption.
- Extensive `#ifdef` behavior means code paths differ materially by build options.

### Study notes
- For understanding write-path correctness, trace: `sqlite3BtreeInsert` → `fillInCell`/`insertCellFast` → `balance*`.
- For vacuum/page-move correctness, trace: `incrVacuumStep` → `relocatePage` + ptrmap updates.
- For read-path overflows, trace: `sqlite3BtreePayload` → `accessPayload` → `getOverflowPage`.
- Chunk ends inside integrity-check section; full integrity-check conclusions require the next chunk.
