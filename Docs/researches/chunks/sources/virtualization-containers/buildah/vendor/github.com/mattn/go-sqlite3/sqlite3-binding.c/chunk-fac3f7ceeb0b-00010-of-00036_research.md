## Chunk `chunk-fac3f7ceeb0b-00010-of-00036` (`sqlite3-binding.c`, partial)

### Purpose
This chunk is the tail of **pager.c** plus the start of **wal.c** inside SQLite’s amalgamated source.  
It covers core durability/concurrency mechanics:

- Pager transaction lifecycle: open/read/write/commit/rollback/savepoints/close.
- Rollback-journal and WAL mode switching and coordination.
- WAL format, wal-index format, locking model, checksum/validation, and recovery bootstrapping.

### Important symbols and configuration
- Pager write paths:
  - `pagerWalFrames`, `pager_write_pagelist`, `syncJournal`, `pagerStress`, `sqlite3PagerWrite`.
  - `sqlite3PagerCommitPhaseOne/Two`, `sqlite3PagerRollback`, `pagerPlaybackSavepoint`.
- Locking/journal control:
  - `sqlite3PagerSharedLock`, `pager_wait_on_lock`, `hasHotJournal`, `pagerSyncHotJournal`.
  - `sqlite3PagerSetFlags`, `sqlite3PagerSetJournalMode`, `sqlite3PagerOpenWal/CloseWal`.
- File/memory mapping:
  - `sqlite3PagerOpen`, `sqlite3PagerClose`, `pagerFixMaplimit`, `getPageNormal/getPageMMap`.
- WAL structures/constants:
  - `Wal`, `WalIndexHdr`, `WalCkptInfo`, `WalIterator`.
  - `WAL_HDRSIZE`, `WAL_FRAME_HDRSIZE`, `WAL_MAGIC`, hash-table constants (`HASHTABLE_*`).
- Compile-time feature gates seen heavily:
  - `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_ATOMIC_WRITE`,
    `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`, `SQLITE_ENABLE_SETLK_TIMEOUT`,
    `SQLITE_USE_SEH`, `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_TEST`.

### Dependencies
- VFS/OS abstraction layer (`sqlite3Os*`: open/read/write/sync/lock/shm/file-control).
- Page cache (`sqlite3Pcache*`) and page headers (`PgHdr`).
- WAL module APIs (`sqlite3Wal*`) and backup integration (`sqlite3Backup*`).
- Bitvec/savepoint tracking (`sqlite3Bitvec*`), fault/test hooks (`sqlite3FaultSim`, debug asserts).

### Integration role
- This code is the durability backbone under B-Tree/SQL execution.
- Pager orchestrates:
  - lock state machine,
  - journaling strategy (rollback vs WAL),
  - cache coherency and spill behavior,
  - commit ordering guarantees (journal sync -> DB writes -> DB sync -> journal finalization).
- WAL section defines on-disk/in-shm invariants and recovery/checkpoint primitives used by pager’s WAL path.

### Risks and sharp edges
- Correctness relies on strict lock/sync order; regressions can cause silent corruption.
- Hot-journal detection intentionally tolerates false positives due to races; logic is subtle.
- `PGHDR_NEED_SYNC`, savepoint bitvecs, and large-sector journaling are easy to break during refactors.
- Mixed mmap/cached page paths require careful lifetime handling (`xFetch/xUnfetch`).
- WAL checksum endianness and salt handling are format-critical; any mismatch breaks recovery.
- Many branches are compile-option dependent, so behavior differs significantly per build.

### Study notes
- Read flow in this order:
  1. `sqlite3PagerBegin` -> `sqlite3PagerWrite` -> `CommitPhaseOne/Two` -> `Rollback`.
  2. WAL equivalents (`pagerWalFrames`, `sqlite3Wal*` interactions).
  3. Recovery paths (`hasHotJournal`, `pager_playback`, `walIndexRecover`).
- Track state transitions (`PAGER_OPEN/READER/WRITER_* /ERROR`) while reading.
- Validate mental model with compile-flag matrix: rollback-journal only, WAL-only, mmap on/off, atomic-write on/off.
