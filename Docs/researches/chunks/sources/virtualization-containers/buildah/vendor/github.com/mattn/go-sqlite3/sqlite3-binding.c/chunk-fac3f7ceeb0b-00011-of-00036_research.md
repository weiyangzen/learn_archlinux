## Chunk Notes: `sqlite3-binding.c` (WAL + B-Tree internals transition)

**Scope in this chunk**
- Continues deep WAL logic (`wal.c`) and then transitions into `btmutex.c`, `btreeInt.h`, and early `btree.c` (SQLite amalgamation boundaries shown inline).

**Purpose**
- Implements WAL checkpoint/read/write transaction mechanics, including recovery and snapshot handling.
- Defines core B-Tree in-memory/on-disk structures and locking model for shared-cache/thread-safe operation.
- Starts core B-Tree page management routines (page format decode, free-space accounting, defragmentation, page fetch/init, DB open/lock).

**Important symbols/configuration**
- WAL control flow:
  - `sqlite3WalCheckpoint()`, `walCheckpoint()`, `walIndexReadHdr()`, `walTryBeginRead()`, `walBeginReadTransaction()`
  - `sqlite3WalBeginWriteTransaction()`, `sqlite3WalEndWriteTransaction()`, `walFrames()`, `sqlite3WalFrames()`
  - `walFindFrame()`, `sqlite3WalReadFrame()`, `sqlite3WalDbsize()`
- WAL retry/locking constants:
  - `WAL_RETRY`, `WAL_RETRY_PROTOCOL_LIMIT`, `WAL_RETRY_BLOCKED_MASK`
  - Read/write/checkpoint lock slots (`WAL_READ_LOCK`, `WAL_WRITE_LOCK`, `WAL_CKPT_LOCK`, `WAL_RECOVER_LOCK`)
- Compile-time feature gates:
  - `SQLITE_USE_SEH` (structured exception handling paths)
  - `SQLITE_ENABLE_SETLK_TIMEOUT` (blocking lock timeout behavior)
  - `SQLITE_ENABLE_SNAPSHOT` (snapshot get/open/check/recover path)
  - `SQLITE_OMIT_WAL`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_THREADSAFE`, `SQLITE_OMIT_AUTOVACUUM`
- B-Tree core structs/macros introduced:
  - `MemPage`, `Btree`, `BtShared`, `BtCursor`, `CellInfo`, `BtLock`
  - Page flags: `PTF_INTKEY`, `PTF_ZERODATA`, `PTF_LEAFDATA`, `PTF_LEAF`
  - State/lock flags: `TRANS_*`, `READ_LOCK`/`WRITE_LOCK`, `BTS_*`, `BTCF_*`, `CURSOR_*`
  - Page/cell helpers: `MX_CELL_SIZE`, `MX_CELL`, `BT_MAX_LOCAL`, `BTCURSOR_MAX_DEPTH`

**Dependencies**
- OS/VFS and file primitives: `sqlite3OsRead/Write/Sync/Truncate/FileSize/FileControl/Lock/ShmMap/Delete`.
- Pager subsystem: `sqlite3PagerGet/Write/Unref/Begin/SharedLock/OpenWal/SetPagesize/...`.
- Concurrency primitives: atomics, mutex APIs, shared-memory barriers.
- Busy-handler and interruption path via `sqlite3` handle (`db->u1.isInterrupted`).

**Integration role**
- WAL code here is the concurrency/consistency backbone between pager and disk:
  - Chooses snapshot frame boundaries for readers.
  - Serializes writer access and checkpoint backfill.
  - Maintains wal-index/header coherence across processes.
- B-Tree code here is the structural layer above pager:
  - Interprets on-disk page layout, manages page free space/cells, and coordinates shared-cache locks.
  - Bridges SQL-layer cursor operations to low-level page access rules.

**Risks and edge cases surfaced**
- High contention paths can escalate retries to `SQLITE_PROTOCOL` after repeated `WAL_RETRY`.
- WAL/index divergence handling is delicate (`walIndexTryHdr`, recovery fallback, unreliable SHM mode).
- Multiple corruption guards rely on strict bounds/order checks in freeblock/cell parsing.
- Snapshot validity depends on WAL salt and backfill-attempt markers; stale snapshots return `SQLITE_ERROR_SNAPSHOT`.
- Feature-flag complexity creates many behavior branches (SEH, snapshot, shared-cache, timeout locking).

**Study notes**
- Best learning path from this chunk:
  1. Read WAL read-transaction acquisition path: `walTryBeginRead()` -> read-mark selection -> consistency recheck.
  2. Read WAL write/commit path: `sqlite3WalBeginWriteTransaction()` -> `walFrames()` -> wal-index/header updates.
  3. Map checkpoint modes (`PASSIVE/FULL/RESTART/TRUNCATE`) to lock behavior and WAL truncation/reset semantics.
  4. Then follow B-Tree page lifecycle: `btreeGetPage/getAndInitPage` -> `btreeInitPage` -> cell/space helpers (`allocateSpace`, `freeSpace`, `defragmentPage`).

