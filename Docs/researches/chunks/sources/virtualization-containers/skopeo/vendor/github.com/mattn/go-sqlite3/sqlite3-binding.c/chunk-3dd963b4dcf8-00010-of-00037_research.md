### Chunk Notes: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (pager.c tail + wal.c start)

**Purpose**
- This chunk covers SQLite’s durability/concurrency core: rollback-journal playback, WAL transaction handling, pager cache/page lifecycle, lock transitions, savepoint rollback, and the start of WAL file/index format and recovery logic.
- It includes both high-level transaction phases (`CommitPhaseOne/Two`, rollback, shared-lock acquisition) and low-level page/journal/WAL frame operations.

**Important symbols and configuration**
- Pager rollback/journal path:
  - `pager_playback()`, `pager_playback_one_page()`, `pager_delsuper()`, `pager_truncate()`, `syncJournal()`, `pager_write_pagelist()`, `sqlite3PagerCommitPhaseOne()`, `sqlite3PagerCommitPhaseTwo()`, `sqlite3PagerRollback()`.
- WAL path:
  - `pagerRollbackWal()`, `pagerWalFrames()`, `pagerBeginReadTransaction()`, `sqlite3PagerOpenWal()`, `sqlite3PagerCloseWal()`.
- Page acquisition/write path:
  - `getPageNormal()`, `getPageMMap()`, `sqlite3PagerGet()`, `sqlite3PagerWrite()`, `pagerWriteLargeSector()`, `pagerAddPageToRollbackJournal()`.
- Locking/hot journal detection:
  - `sqlite3PagerSharedLock()`, `hasHotJournal()`, `pager_wait_on_lock()`.
- Savepoints/sub-journal:
  - `pagerPlaybackSavepoint()`, `subjournalPage()`, `sqlite3PagerSavepoint()`, `pagerOpenSavepoint()`.
- Runtime tuning/config:
  - `sqlite3PagerSetFlags()` (`synchronous`, `fullfsync`, spill controls), `sqlite3PagerSetPagesize()`, `sqlite3PagerSetMmapLimit()`, `sqlite3PagerSetJournalMode()`.
- Compile-time feature gates are central:
  - `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_ATOMIC_WRITE`, `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`, `SQLITE_TEST`, `SQLITE_DEBUG`, `SQLITE_USE_SEH`, `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_ENABLE_SETLK_TIMEOUT`.
- WAL format/constants introduced:
  - `WAL_HDRSIZE`, `WAL_FRAME_HDRSIZE`, `WAL_MAGIC`, `WAL_MAX_VERSION`, `WALINDEX_MAX_VERSION`, `Wal`, `WalIndexHdr`, `WalCkptInfo`, hash-table layout constants.

**Dependencies**
- Heavy reliance on VFS/file APIs: `sqlite3OsOpen/Read/Write/Sync/Truncate/Delete/Access/FileSize/ShmLock/ShmMap/FileControl`.
- Cache/bitvec/backup/wal subsystems:
  - `sqlite3Pcache*`, `sqlite3Bitvec*`, `sqlite3Backup*`, `sqlite3Wal*`.
- Pager state/flags invariants (`PAGER_*` states, lock levels, `PGHDR_*` flags) are enforced with many asserts.

**Integration role**
- This is the consistency boundary between B-Tree operations and OS persistence primitives.
- It coordinates:
  - when data is journaled or WAL-logged,
  - when pages are spillable/writeable,
  - when and how locks are promoted/demoted,
  - how crash recovery/hot-journal playback is triggered,
  - and how backup/snapshot/checkpoint flows stay coherent.

**Risks and sharp edges**
- Correctness depends on subtle ordering (journal sync before DB writes, lock sequencing, change-counter updates).
- Multi-mode complexity (rollback journal vs WAL, temp/mem DB, exclusive mode, mmap) increases regression risk.
- Super-journal handling (`pager_delsuper`) loads full file into memory (explicit TODO); large namesets can stress memory.
- Several paths treat short reads and partial writes specially; behavior under IO faults is delicate.
- WAL index/shared-memory recovery and locking are concurrency-sensitive; small mistakes can cause stale reads or corruption.
- The chunk ends mid-`walIndexRecover()`, so recovery loop details are partial here.

**Study notes**
- Best reading order for understanding flow:
  1. `sqlite3PagerSharedLock()` + `hasHotJournal()`
  2. write path: `sqlite3PagerBegin()` -> `sqlite3PagerWrite()` -> `syncJournal()` -> `sqlite3PagerCommitPhaseOne/Two()`
  3. rollback path: `sqlite3PagerRollback()` -> `pager_playback()` / `pagerRollbackWal()`
  4. WAL internals start: WAL format comments -> `walEncodeFrame()/walDecodeFrame()` -> wal-index hash helpers.
- Track key invariants while reading:
  - `pPager->eState`, `pPager->eLock`, `pPager->journalOff/journalHdr`, `pPager->dbSize/dbFileSize/dbOrigSize`, and `PGHDR_NEED_SYNC/WRITEABLE/DIRTY`.
