## CHUNK `chunk-fabd3b12e3fb-00010-of-00037` (`sqlite3-binding.c`, pager.c tail + wal.c start)

### Purpose
This chunk covers core SQLite pager transaction machinery (rollback journal + WAL paths), then transitions into WAL internals. It is the durability/concurrency control layer between higher-level B-Tree logic and VFS I/O.

### Important symbols and configuration
- Pager rollback/commit flow:
  - `pager_playback()`, `pager_playback_one_page()`, `pagerPlaybackSavepoint()`
  - `sqlite3PagerBegin()`, `sqlite3PagerCommitPhaseOne()`, `sqlite3PagerCommitPhaseTwo()`, `sqlite3PagerRollback()`
  - `syncJournal()`, `pager_write_pagelist()`, `pager_truncate()`, `sqlite3PagerSync()`
- Journal/super-journal handling:
  - `pager_delsuper()`, `readSuperJournal()`, `writeSuperJournal()`
- Locking/hot journal:
  - `hasHotJournal()`, `sqlite3PagerSharedLock()`, `pager_wait_on_lock()`
- WAL path hooks:
  - `pagerRollbackWal()`, `pagerWalFrames()`, `pagerBeginReadTransaction()`
- Page access/cache:
  - `readDbPage()`, `getPageNormal()`, `getPageMMap()`, `sqlite3PagerGet()`, `sqlite3PagerUnref*()`
- Page/journal metadata:
  - `pager_write_changecounter()`, `pPager->dbFileVers`, `PGHDR_NEED_SYNC`, `PGHDR_WRITEABLE`
- Compile-time feature switches used heavily:
  - `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_ATOMIC_WRITE`, `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`
  - `SQLITE_USE_SEH`, `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_ENABLE_SETLK_TIMEOUT`
  - `SQLITE_TEST`, `SQLITE_DEBUG`

### Dependencies
- VFS API (`sqlite3OsOpen/Read/Write/Sync/Truncate/Access/FileControl/Shm*`)
- Page cache (`sqlite3Pcache*`)
- WAL subsystem (`sqlite3Wal*`)
- Backup subsystem (`sqlite3BackupUpdate/Restart`)
- Bitvec/savepoint tracking (`sqlite3Bitvec*`, `PagerSavepoint`)
- Journal helpers (`sqlite3JournalOpen/Create/...`)

### Integration role
- Ensures atomic commit semantics for rollback-journal mode and WAL mode.
- Maintains lock transitions (`SHARED/RESERVED/EXCLUSIVE`) and hot-journal recovery.
- Synchronizes on-disk state with cache state and backup consumers.
- Exposes pager APIs consumed by upper layers (`btree`, SQL execution) for page fetch/write/savepoint/txn lifecycle.

### Risks and edge cases in this chunk
- `pager_delsuper()` loads entire super-journal into memory (explicit TODO: could exceed comfortable buffer expectations).
- Subtle lock race in hot-journal detection acknowledged in comments (possible false-positive; recovered by later playback logic).
- Many correctness paths hinge on `PGHDR_NEED_SYNC` and ordering of journal sync vs database writes.
- Complex mode matrix (rollback vs WAL, temp/mem db, exclusive mode, atomic-write capability) increases regression risk.
- Error-state transitions (`PAGER_ERROR`, `SQLITE_ABORT` paths) must remain consistent or cache/database divergence can occur.

### Study notes
- Good flow to trace:
  1. `sqlite3PagerBegin()`
  2. `sqlite3PagerWrite()/pager_write()`
  3. `sqlite3PagerCommitPhaseOne()` + `syncJournal()/pager_write_pagelist()`
  4. `sqlite3PagerCommitPhaseTwo()`  
  Then compare with rollback via `sqlite3PagerRollback()` / `pager_playback()`.
- For WAL-specific understanding, this chunk starts `wal.c` with file-format, lock model, wal-index layout, and key structures (`Wal`, `WalIndexHdr`, `WalCkptInfo`), which are foundational for frame lookup and checkpoint behavior.
