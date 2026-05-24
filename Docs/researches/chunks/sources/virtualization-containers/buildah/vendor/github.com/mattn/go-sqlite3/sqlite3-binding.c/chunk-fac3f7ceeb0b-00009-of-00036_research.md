## Chunk Notes: `sqlite3-binding.c` (bytes 2,097,152–2,359,296)

This chunk is an SQLite amalgamation slice spanning several embedded modules (`memdb.c`, `bitvec.c`, `pcache.c`, `pcache1.c`, `rowset.c`, start of `pager.c` + `wal.h` interface declarations).

### 1) `memdb` VFS + `sqlite3_serialize`/`sqlite3_deserialize`
- **Purpose:** Implements in-memory VFS file behavior (locking, sizing, mmap-like fetch/unfetch, file-control hooks) and DB serialization/deserialization APIs.
- **Important symbols/config:** `memdbOpen`, `memdbLock`, `memdbUnlock`, `memdbFileControl(SQLITE_FCNTL_VFSNAME/SIZE_LIMIT)`, `memdbFetch`, `memdbFromDbSchema`, `sqlite3_serialize`, `sqlite3_deserialize`, `SQLITE_DESERIALIZE_*` flags.
- **Dependencies:** SQLite VFS API (`sqlite3_vfs`, `sqlite3_file`), global config (`mxMemdbSize`), pager/btree interfaces for non-memdb serialization path.
- **Integration role:** Bridges SQL-level schema handles to memory-backed storage; used by higher layers for snapshot export/import without disk I/O.
- **Risks:** Lock-state accounting (`nRdLock`/`nWrLock`) and shared named memdb lifecycle (`nRef`) are correctness-sensitive; deserialize ownership flags (`FREEONCLOSE`, `READONLY`, `RESIZEABLE`) can cause memory misuse if mismatched.
- **Study notes:** Trace call chain from `sqlite3_deserialize()` through schema attach/reopen path and verify when `zFName==0` gating in `memdbFromDbSchema()` matters.

### 2) `bitvec` (sparse/dense bitset)
- **Purpose:** Tracks page membership efficiently across sparse and dense workloads.
- **Important symbols/config:** `BITVEC_SZ`, `BITVEC_NBIT`, `BITVEC_MXHASH`, adaptive representations (`aBitmap`, `aHash`, recursive `apSub`), `sqlite3BitvecSet/Test/Clear/Destroy`.
- **Dependencies:** SQLite allocators (`sqlite3MallocZero`, `sqlite3StackAllocRaw`), used by pager/savepoint/journal tracking.
- **Integration role:** Core primitive for “page seen/journaled” tests in transaction machinery.
- **Risks:** Rehash/subdivision path is complex; off-by-one conventions (bits numbered from 1) are easy to misuse.
- **Study notes:** Focus on transition threshold from hash to recursive sub-bitvec and memory-failure behavior (`SQLITE_NOMEM_BKPT`).

### 3) `pcache` (middleware around pluggable cache)
- **Purpose:** Manages `PgHdr` lifecycle, dirty lists, spill decisions, and cache policy above `sqlite3_pcache`.
- **Important symbols/config:** `PCache`, dirty-list ops (`pcacheManageDirtyList`), `sqlite3PcacheFetch/FetchStress/FetchFinish`, `sqlite3PcacheMakeDirty/Clean`, `sqlite3PcacheMove/Truncate`.
- **Dependencies:** Global `pcache2` methods from `sqlite3GlobalConfig`, pager stress callback.
- **Integration role:** Main page-cache control plane consumed by pager.
- **Risks:** Dirty-list invariants (`pDirty/pDirtyTail/pSynced`) are fragile; incorrect flag transitions (`PGHDR_NEED_SYNC`, `PGHDR_WRITEABLE`) can break durability ordering.
- **Study notes:** Map how `eCreate` optimization toggles based on purgeable+dirty state and how spill path selects victim pages.

### 4) `pcache1` (default `sqlite3_pcache` implementation)
- **Purpose:** Default hash+LRU cache backend with optional global pagecache buffer and per-cache bulk allocation.
- **Important symbols/config:** `PCache1`, `PGroup`, `PgHdr1`, `pcache1Alloc/Free`, `pcache1Fetch`, `pcache1Unpin`, `pcache1Rekey`, `pcache1Truncate`, `sqlite3PCacheSetDefault`.
- **Dependencies:** `SQLITE_CONFIG_PAGECACHE`, mutex mode (`separateCache` vs global group), memory-pressure checks.
- **Integration role:** Concrete cache engine plugged under `pcache.c`.
- **Risks:** Cross-cache recycling under shared `PGroup` requires strict mutex discipline; pressure heuristics affect eviction behavior and performance cliffs.
- **Study notes:** Compare mode-1 vs mode-2 group behavior and when `pcache1UnderMemoryPressure()` pushes recycling over allocation.

### 5) `rowset`
- **Purpose:** Stores rowids for VM operations with insert/test and sorted extraction modes.
- **Important symbols/config:** `RowSet`, `ROWSET_SORTED`, `ROWSET_NEXT`, `sqlite3RowSetInsert/Test/Next`, chunk allocator (`ROWSET_ALLOCATION_SIZE`).
- **Dependencies:** DB allocator (`sqlite3DbMallocRawNN`), internal sort/merge/tree transforms.
- **Integration role:** Used by execution engine for set-membership and deferred rowid processing.
- **Risks:** API mode constraints are strict (`Test` vs `Next` not mixed after transition); batch semantics in `sqlite3RowSetTest` are subtle.
- **Study notes:** Understand batch boundary behavior (`iBatch`) and why forest-of-trees exists for amortized lookup.

### 6) `pager` + `wal.h` interface (early section)
- **Purpose:** Defines pager state machine, rollback journal invariants, lock semantics, checksum/journal header IO, playback/rollback paths.
- **Important symbols/config:** pager states (`PAGER_OPEN`..`PAGER_ERROR`), `UNKNOWN_LOCK`, `Pager` struct fields (`dbSize/dbOrigSize/dbFileSize`, `doNotSpill`, `errCode`), `read/writeJournalHdr`, `pager_playback_one_page`, `pager_end_transaction`, `pager_error`, WAL APIs (`sqlite3Wal*`).
- **Dependencies:** VFS I/O, pcache/bitvec/backup/wal layers; compile-time options (`SQLITE_OMIT_WAL`, `SQLITE_ENABLE_ATOMIC_WRITE`, mmap settings).
- **Integration role:** Transaction durability and recovery core; coordinates cache, locks, journaling, and WAL.
- **Risks:** Highest criticality area: lock downgrade/upgrade edge cases, hot-journal detection, sync/truncate ordering, and ERROR-state recovery correctness.
- **Study notes:** Follow rollback path `pager_playback()` + `pager_end_transaction()` and confirm invariants around `changeCountDone`, `eLock`, and `pInJournal` lifetimes.
