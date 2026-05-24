### Chunk `chunk-0705c8edb70c-00010-of-00037` (`sources/gaming/wine/libs/sqlite3/sqlite3.c`)
This chunk covers the tail of SQLite `pager.c` and the beginning of `wal.c` inside the amalgamation.

**Purpose**
- Implements core durability/recovery paths for rollback-journal and WAL modes.
- Manages pager state transitions for read/write transactions, savepoints, rollback, commit phase 1/2, file truncation/sync, page fetch, and locking.
- Starts WAL subsystem definitions: file format, wal-index/shared-memory layout, frame checksum/encoding, and lock protocol.

**Important symbols / configuration**
- Core pager flows: `pager_playback_one_page`, `pager_playback`, `pagerPlaybackSavepoint`, `sqlite3PagerRollback`, `sqlite3PagerCommitPhaseOne`, `sqlite3PagerCommitPhaseTwo`, `syncJournal`, `pager_write_pagelist`, `pager_write`, `sqlite3PagerWrite`.
- Lock/journal helpers: `hasHotJournal`, `pager_wait_on_lock`, `pagerSyncHotJournal`, `sqlite3PagerSharedLock`, `pager_open_journal`, `openSubJournal`, `subjournalPage`.
- Page I/O/cache paths: `readDbPage`, `getPageNormal`, `getPageMMap`, `sqlite3PagerGet`, `sqlite3PagerLookup`, `pagerStress`, `sqlite3PagerFlush`.
- WAL bridge points from pager: `pagerRollbackWal`, `pagerWalFrames`, `pagerBeginReadTransaction`, `sqlite3PagerOpenWal`, `sqlite3PagerCloseWal`, `sqlite3PagerCheckpoint`.
- WAL format/types begin: `Wal`, `WalIndexHdr`, `WalCkptInfo`, `WalIterator`, `walChecksumBytes`, `walEncodeFrame`, `walDecodeFrame`, lock macros (`WAL_WRITE_LOCK`, `WAL_READ_LOCK(i)`), constants (`WAL_HDRSIZE`, `WAL_FRAME_HDRSIZE`, `WAL_MAGIC`).
- Compile-time feature gates heavily shape behavior: `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_ATOMIC_WRITE`, `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`, `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_USE_SEH`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_TEST`, `SQLITE_DEBUG`.

**Dependencies**
- VFS/file APIs: `sqlite3OsOpen/Read/Write/Sync/Truncate/FileSize/Access/Delete/ShmLock/ShmMap/FileControl`.
- Page cache and journaling support: `sqlite3Pcache*`, `sqlite3Bitvec*`, `sqlite3Journal*`.
- WAL subsystem: `sqlite3Wal*` APIs for begin read/write, frame logging, undo, checkpoint, snapshot, close.
- Backup integration: `sqlite3BackupUpdate`, `sqlite3BackupRestart`.

**Integration role**
- Pager is the transaction/recovery coordinator between B-Tree users and storage primitives.
- This chunk is the handoff boundary between rollback-journal logic and WAL internals.
- Commit/rollback paths here enforce ordering guarantees: journal durability before DB writes, then DB sync before journal finalization.

**Risks / edge cases noted in code**
- Hot-journal detection has acknowledged race windows; false positives are tolerated and resolved during playback.
- Savepoint rollback has obscure cases where pages may be absent from cache; code recreates dirty cache entries to preserve correctness.
- Assumptions around temp buffer size vs `mxPathname` are explicitly called out as TODO-risk.
- Sector-size/page-size mismatch path (`pagerWriteLargeSector`) is correctness-critical and easy to regress.
- mmap and external file mutation/rename handling are subtle (`databaseIsUnmoved`, explicit unfetch/reset).
- WAL correctness relies on shared-memory lock discipline and checksum/salt validation.

**Study notes**
- Track pager state machine (`PAGER_OPEN/READER/WRITER_* /ERROR`) while reading each function; most invariants are state-driven.
- Follow durability order in `CommitPhaseOne`: change-counter update -> journal sync/header update -> DB page writes -> truncate/grow -> DB sync.
- Compare rollback-journal playback vs WAL undo paths to understand why pager behavior differs by mode.
- Use WAL header/frame comments as canonical format reference; they are unusually complete and define recovery semantics directly.
