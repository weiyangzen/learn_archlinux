## Chunk `chunk-eb3477f85b53-00011-of-00037` (`sqlite3.c`, WAL + B-tree internals)

### Purpose
This chunk spans three tightly coupled internals in SQLite’s amalgamation:
- End of `wal.c`: WAL recovery, open/close, checkpointing, read/write transaction entry, frame lookup/read/write, snapshot support, and lock-mode transitions.
- `btmutex.c`: shared-cache B-tree mutex enter/leave logic and deadlock-avoidant lock ordering.
- Start of `btreeInt.h` + `btree.c`: on-disk B-tree format definitions, core structs (`MemPage`, `BtShared`, `BtCursor`), page/cell parsing, freelist/defrag/space allocation, and B-tree open/page-init plumbing.

### Important symbols and configuration
- WAL flow/control: `walIndexRecover`, `sqlite3WalOpen`, `sqlite3WalClose`, `walCheckpoint`, `sqlite3WalCheckpoint`, `walTryBeginRead`, `sqlite3WalBeginWriteTransaction`, `walFrames`.
- WAL read/write safety: `walIndexTryHdr`, `walIndexReadHdr`, `walFindFrame`, `sqlite3WalReadFrame`, `walRestartHdr`, `walRestartLog`.
- WAL concurrency helpers: `walBusyLock`, `WAL_RETRY`, `WAL_RETRY_PROTOCOL_LIMIT`, read-mark slots (`aReadMark[]`), backfill markers (`nBackfill`, `nBackfillAttempted`).
- Compile-time branches:
  - `SQLITE_ENABLE_SETLK_TIMEOUT` (blocking lock timeout path),
  - `SQLITE_USE_SEH` (Windows-style exception recovery path),
  - `SQLITE_ENABLE_SNAPSHOT` (snapshot get/open/check/recover),
  - `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_THREADSAFE`, `SQLITE_OMIT_AUTOVACUUM`.
- B-tree/page internals: `MemPage`, `BtShared`, `Btree`, `BtCursor`, `CellInfo`, page flags `PTF_*`, pointer-map types `PTRMAP_*`, transaction states `TRANS_*`.

### Dependencies
- VFS/OS layer heavily used: `sqlite3OsRead/Write/Sync/Truncate/FileSize/FileControl/ShmMap/ShmUnmap`.
- Pager layer integration: `sqlite3PagerGet/Write/Unref/Lookup/SetPagesize/ReadFileheader`, plus pager callbacks (`pageReinit`).
- Mutex/locking integration: DB mutex, BtShared mutex, shared-memory byte-range locks (`WAL_*_LOCK`).
- Memory helpers: `sqlite3_malloc64`, `sqlite3_free`, bitvec for page-content tracking.

### Integration role in SQLite
- This is core durability/concurrency machinery: WAL guarantees atomic commits and crash recovery while coordinating readers/writers/checkpointers.
- B-tree code consumes pager pages and enforces on-disk layout invariants; it is the structure layer above raw pages and below SQL execution.
- Shared-cache lock/mutex code ensures multiple connections can safely share `BtShared` without deadlocks.

### Risks and tricky areas
- Header races and dirty shared-memory reads are intentionally handled by double-header read + checksum + barriers; regressions here can cause subtle corruption or false recovery.
- `bShmUnreliable` fallback path is complex and correctness-critical for readonly/unwritable `-shm` cases.
- WAL checkpoint/read-mark protocol has high race complexity; small changes can break snapshot isolation or starvation behavior.
- B-tree free-space/defrag/cell-size logic is corruption-sensitive; many explicit `SQLITE_CORRUPT_*` guards indicate tight invariants.
- Behavior varies significantly by compile-time options, so testing only one build config can miss real bugs.

### Study notes
- Read in this order for comprehension: `walIndexReadHdr` -> `walTryBeginRead` -> `walCheckpoint` -> `walFrames`.
- For B-tree internals, track invariants around page header offsets, cell pointer array, freeblocks, and overflow payload split (`minLocal/maxLocal` math).
- When reviewing bugs, first classify them as lock protocol, WAL index consistency, or page-format invariant violations; the code is structured around those fault domains.
