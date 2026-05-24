## Chunk Notes: `sqlite3-binding.c` (WAL + B-Tree internals segment)

### Purpose
This chunk is core SQLite storage-engine logic inside the amalgamation:
- Tail of `wal.c`: WAL recovery, open/close, read/write transactions, checkpointing, frame lookup/write, snapshot handling.
- `btreeInt.h` definitions: on-disk B-Tree format, in-memory structs/macros (`MemPage`, `Btree`, `BtShared`, `BtCursor`, flags/states).
- `btmutex.c`: shared-cache B-Tree mutex/lock orchestration.
- Early `btree.c`: page parsing, free-space management, cursor save/restore, pointer-map/autovacuum helpers, B-Tree open/bootstrap.

### Important symbols/configuration
- WAL lifecycle/API: `sqlite3WalOpen`, `sqlite3WalClose`, `sqlite3WalBeginReadTransaction`, `sqlite3WalBeginWriteTransaction`, `sqlite3WalFrames`, `sqlite3WalCheckpoint`.
- WAL internals: `walIndexReadHdr`, `walIndexTryHdr`, `walIndexRecover`, `walCheckpoint`, `walTryBeginRead`, `walFindFrame`, `walRewriteChecksums`.
- Sorting/iteration used by checkpoint backfill: `walIteratorInit`, `walIteratorNext`, `walMerge`, `walMergesort`.
- Compile-time feature gates:
  - `SQLITE_ENABLE_SETLK_TIMEOUT` (blocking lock timeouts),
  - `SQLITE_USE_SEH` (structured exception handling around SHM faults),
  - `SQLITE_ENABLE_SNAPSHOT`,
  - `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_THREADSAFE`, `SQLITE_OMIT_AUTOVACUUM`.
- B-Tree core structs/constants:
  - structs: `MemPage`, `BtLock`, `Btree`, `BtShared`, `BtCursor`, `CellInfo`.
  - page/cell flags: `PTF_*`, cursor states `CURSOR_*`, lock types `READ_LOCK`/`WRITE_LOCK`, `BTS_*` flags.
  - file/page format helpers: `get2byte`, `get2byteNotZero`, `PTRMAP_*`.

### Dependencies
- Pager/VFS/OS abstraction: heavy use of `sqlite3Os*`, `sqlite3Pager*`, SHM mapping/locking, fsync/truncate/file-control hints.
- Global DB state: mutexes, busy handler, schema/index metadata, snapshot objects.
- Utility subsystems: varint decode, checksums, bitvec (`pHasContent`), fault-sim/test macros, atomic load/store barriers.

### Integration role
- This code is the durability/concurrency backbone for SQLite in the vendored `go-sqlite3` C amalgamation.
- WAL path coordinates readers/writer/checkpointer safety with SHM lock protocol and header checksums.
- B-Tree path handles physical page layout, cell packing/overflow, freelist accounting, and shared-cache table locks.
- Together these paths implement transactional correctness exposed through SQL operations used by higher layers.

### Risks / sharp edges
- Concurrency-heavy code paths: lock ordering, WAL retry protocol, and read-mark races are subtle; regressions can cause `SQLITE_BUSY(_RECOVERY/_SNAPSHOT)` or protocol failures.
- Compile-flag-dependent behavior significantly changes runtime semantics (timeouts, SEH, shared-cache, snapshots).
- Corruption-handling is strict; malformed headers/free-lists quickly map to `SQLITE_CORRUPT*`.
- WAL checksum rewrite path (`walRewriteChecksums`) and overwrite-in-place logic are correctness-critical for partial frame rewrites.
- `memcpy`-based wal-index page copy has an explicitly documented atomicity caveat; safer fallback exists behind `SQLITE_SAFER_WALINDEX_RECOVERY`.

### Study notes
- Best WAL reading path entry points: `walTryBeginRead` -> `walIndexReadHdr` -> `walFindFrame`.
- Best WAL write path: `sqlite3WalBeginWriteTransaction` -> `walFrames` -> `walIndexAppend`/`walIndexWriteHdr`.
- Checkpoint flow: `sqlite3WalCheckpoint` -> `walCheckpoint` -> `walIteratorInit/Next`.
- B-Tree memory/page correctness hotspots: `btreeInitPage`, `btreeComputeFreeSpace`, `allocateSpace`, `freeSpace`, `defragmentPage`.
- Shared-cache locking behavior is concentrated in `btmutex.c` (`sqlite3BtreeEnter/Leave`, lock ordering to prevent deadlocks).
