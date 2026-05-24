## Chunk `chunk-eb3477f85b53-00010-of-00037` — `sqlite3.c` (pager tail + WAL prologue)

### Purpose
This chunk covers the core durability/control plane between SQLite page cache and storage:
- Rollback-journal replay, savepoint replay, and commit/rollback phases (`pager_playback`, `pagerPlaybackSavepoint`, `sqlite3PagerCommitPhaseOne/Two`, `sqlite3PagerRollback`).
- Page I/O/read-path selection (DB file vs WAL vs mmap) and cache lifecycle (`readDbPage`, `getPageNormal`, `getPageMMap`, `pagerStress`, `sqlite3PagerGet`).
- Locking/journal mode transitions and hot-journal recovery (`sqlite3PagerSharedLock`, `hasHotJournal`, `sqlite3PagerSetJournalMode`, `sqlite3PagerOpenWal/CloseWal`).
- Pager object construction/teardown (`sqlite3PagerOpen`, `sqlite3PagerClose`).
- Start of `wal.c`: WAL format, wal-index format, locking model, checksum routines, and early recovery/index helpers.

### Important symbols and configuration
- **Pager state/lock machinery**: `PAGER_OPEN/READER/WRITER_*`, `SHARED/RESERVED/EXCLUSIVE_LOCK`, `pager_wait_on_lock`.
- **Rollback journal path**:
  - Replay/truncate: `pager_playback`, `pager_truncate`.
  - Sync/write ordering: `syncJournal`, `pager_write_pagelist`.
  - Super-journal cleanup: `pager_delsuper`.
- **WAL path**:
  - Begin/read/write/undo: `pagerBeginReadTransaction`, `pagerWalFrames`, `pagerRollbackWal`, `pagerUndoCallback`.
  - WAL entry/opening on demand: `pagerOpenWalIfPresent`, `sqlite3PagerOpenWal`.
- **Page acquisition/writeability**:
  - `sqlite3PagerGet` dispatches to `getPageNormal` / `getPageMMap` / `getPageError`.
  - Write gate: `sqlite3PagerWrite`, `pager_write`, `pagerWriteLargeSector`.
- **Savepoints/subjournal**: `openSubJournal`, `subjournalPage`, `sqlite3PagerSavepoint`, `pagerOpenSavepoint`.
- **Compile-time feature switches** heavily alter behavior:
  - `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_ATOMIC_WRITE`, `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`,
  - `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_USE_SEH`, `SQLITE_TEST/DEBUG`.
- **WAL constants/structures introduced**:
  - `WAL_HDRSIZE`, `WAL_FRAME_HDRSIZE`, `WAL_MAGIC`, `WAL_MAX_VERSION`, `WALINDEX_MAX_VERSION`.
  - `Wal`, `WalIndexHdr`, `WalCkptInfo`, `WalIterator`.
  - Hash/index params: `HASHTABLE_NPAGE`, `HASHTABLE_NPAGE_ONE`, `HASHTABLE_NSLOT`.

### Dependencies
- **VFS layer** (`sqlite3Os*`): open/read/write/sync/truncate/file-control/shm locking/mapping.
- **Page cache layer** (`sqlite3Pcache*`): dirty list, eviction, refcounts, fetch/drop/move.
- **WAL module APIs** (`sqlite3Wal*`): frame lookup/read/write, checkpoint, savepoint undo, lock handling.
- **Bitvec and backup**: `sqlite3Bitvec*`, `sqlite3BackupUpdate/Restart`.
- **B-tree integration** is implicit: pager APIs enforce invariants B-tree relies on (page 1 handling, locking, journaling).

### Integration role
This code is the transactional boundary module:
- Upstream, B-tree asks for pages and writeability.
- Downstream, pager enforces journaling/WAL protocol, lock ordering, sync semantics, and crash-recovery invariants.
- It unifies multiple durability modes (rollback journal, WAL, atomic-write optimizations) behind the same page API.

### Risks and tricky areas
- **State-machine complexity**: many legal paths across `PAGER_*` + WAL/non-WAL branches; easy regression risk.
- **Crash-safety depends on ordering**: subtle sync/header/nRec/update sequencing in `syncJournal` and commit phase.
- **Known assumptions/TODOs in comments**:
  - `pager_delsuper` reads entire super-journal into one allocation (can exceed page size).
  - `pager_playback` assumes `pTmpSpace` is at least `mxPathname+1`.
- **Hot-journal race acknowledged** (`hasHotJournal`): false positives tolerated, corrected by playback under stronger lock.
- **Sector-size > page-size path** (`pagerWriteLargeSector`) is rare and easy to under-test but critical for correctness.
- **mmap + shared-memory reliability** and `SQLITE_USE_SEH` paths are platform-sensitive and nontrivial.

### Study notes
- Trace these flows first:
  1. `sqlite3PagerBegin` -> `sqlite3PagerWrite` -> `sqlite3PagerCommitPhaseOne` -> `sqlite3PagerCommitPhaseTwo`.
  2. Startup read lock path: `sqlite3PagerSharedLock` -> hot-journal detection/replay -> WAL-open-if-present.
  3. Savepoint rollback: `sqlite3PagerSavepoint` -> `pagerPlaybackSavepoint`.
- Build a table of invariants for page 1 (`dbFileVers`, change-counter writes at offsets 24/92/96).
- For WAL understanding in this chunk, focus on:
  - header/frame checksum rules (`walChecksumBytes`, `walEncodeFrame`, `walDecodeFrame`),
  - wal-index lock bytes/read-marks/backfill semantics (`WalCkptInfo`),
  - hash mapping helpers (`walHashGet`, `walIndexAppend`, `walCleanupHash`).
- Chunk ends mid-`walIndexRecover`, so recovery scan completion details are outside this excerpt.
