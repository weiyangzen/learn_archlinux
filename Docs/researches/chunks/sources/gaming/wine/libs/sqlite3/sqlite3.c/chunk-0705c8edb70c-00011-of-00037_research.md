## CHUNK Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes `2621440-2883584`)

### Purpose in this chunk
This segment covers the core of SQLite WAL lifecycle and concurrency, then transitions into B-Tree internals (`btmutex.c`, `btreeInt.h`, early `btree.c`) inside the amalgamation.  
It implements:
- WAL recovery/index rebuild, read/write transaction lock protocol, checkpoint/backfill, frame lookup/write/undo/savepoint logic.
- Shared-cache B-Tree mutex orchestration and lock bookkeeping.
- On-disk B-Tree page format structures/macros and low-level page parsing/allocation/defragmentation primitives.

### Important symbols and configuration
- WAL control path:
  - `walIndexRecover`, `walIndexReadHdr`, `walTryBeginRead`, `walCheckpoint`, `walFrames`, `sqlite3WalCheckpoint`, `sqlite3WalBeginReadTransaction`, `sqlite3WalBeginWriteTransaction`, `sqlite3WalUndo`.
- WAL locking primitives/state:
  - `WAL_WRITE_LOCK`, `WAL_CKPT_LOCK`, `WAL_RECOVER_LOCK`, `WAL_READ_LOCK(i)`, `pWal->readLock/writeLock/ckptLock`, `aReadMark[]`, `nBackfill`, `nBackfillAttempted`.
- WAL iterator/sorting internals:
  - `walIteratorInit/Next`, `walMergesort`, `walMerge`.
- Resilience/OS-specific switches:
  - `SQLITE_ENABLE_SETLK_TIMEOUT` (blocking lock timeout path).
  - `SQLITE_USE_SEH` (structured exception recovery around invalid shm mappings).
  - `SQLITE_ENABLE_SNAPSHOT` (snapshot open/check/recover path).
  - `SQLITE_SAFER_WALINDEX_RECOVERY` (word-wise copy instead of `memcpy` during wal-index recovery).
- B-Tree core structures introduced:
  - `MemPage`, `Btree`, `BtShared`, `BtCursor`, `BtLock`, `CellInfo`.
  - Page flags: `PTF_INTKEY`, `PTF_ZERODATA`, `PTF_LEAFDATA`, `PTF_LEAF`.
  - Pointer-map macros/types for autovacuum: `PTRMAP_*`, `ptrmapPageno`, `ptrmapPut/Get`.

### Dependencies and coupling
- Strong dependencies on Pager/VFS/OS abstraction:
  - `sqlite3OsRead/Write/Sync/Truncate/FileSize/Open/ShmMap/ShmUnmap/FileControl`.
- Uses SQLite atomics and memory barriers for shm safety:
  - `AtomicLoad/AtomicStore`, `walShmBarrier`.
- Uses busy-handler and sleep backoff:
  - `sqlite3InvokeBusyHandler`, `sqlite3OsSleep`.
- Integrates with higher pager/cache and schema layers:
  - Read-transaction cache invalidation signals (`*pChanged`), cursor save/restore states, shared-cache table locks.

### Integration role
This code is the concurrency and durability backbone between pager I/O and SQL execution:
- WAL section guarantees crash recovery, consistent snapshots, and writer/checkpointer/readers coordination.
- B-Tree section defines page/cell layout semantics and locking rules used by table/index cursors.
- Shared-cache mutex code prevents deadlocks by ordered lock acquisition across multiple `Btree` handles.

### Key risks and fragility points
- Race-heavy paths (`walIndexTryHdr`, `walTryBeginRead`, checkpoint read-mark updates) depend on strict lock/barrier ordering.
- Retry protocol (`WAL_RETRY`, `WAL_RETRY_PROTOCOL_LIMIT`) can escalate to `SQLITE_PROTOCOL` under persistent contention/protocol violations.
- Corruption defenses are pervasive; many paths intentionally return `SQLITE_CORRUPT_*` on malformed headers/free-lists/cell geometry.
- Overwrite-in-place WAL frame rewrites (`walRewriteChecksums`) are correctness-sensitive; checksum chain integrity is critical.
- SEH paths imply platform-specific exceptional control flow; lock cleanup correctness is essential to avoid stuck locks.

### Study notes
- Read flow in this order for comprehension:
  1. `walIndexReadHdr` + `walTryBeginRead` (reader snapshot acquisition),
  2. `walCheckpoint`/`sqlite3WalCheckpoint` (backfill lifecycle),
  3. `walFrames` (write/commit path, sync/padding/checksum rewrite),
  4. `btreeInt.h` structs (`MemPage`, `BtCursor`, `BtShared`),
  5. `btmutex.c` (`sqlite3BtreeEnter/Leave`) and early `btree.c` page primitives.
- Pay special attention to invariants enforced by asserts; they document the intended lock/state machine more precisely than comments alone.
