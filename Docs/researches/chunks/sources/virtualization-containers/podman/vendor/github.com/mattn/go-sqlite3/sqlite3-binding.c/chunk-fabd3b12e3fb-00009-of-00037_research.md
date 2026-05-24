## Chunk Notes: `sqlite3-binding.c` (amalgamation slice)

This chunk spans the end of `os_win.c` and most of `memdb.c`, `bitvec.c`, `pcache.c`, `pcache1.c`, `rowset.c`, plus the start of `pager.c` (including `wal.h` declarations). It is core storage/runtime infrastructure, not app-level Podman code.

### 1) Windows VFS tail (`os_win.c`)
- **Purpose:** Finalizes Win32 VFS behaviors: full-path resolution, DLL loading hooks, randomness, sleep/time, last-error reporting, and VFS registration.
- **Key symbols/config:** `winFullPathname{,NoMutex}`, `winDlOpen/Sym/Close`, `winRandomness`, `winCurrentTimeInt64`, `sqlite3_os_init`; conditional branches on `SQLITE_WIN32_HAS_WIDE`, `SQLITE_OMIT_LOAD_EXTENSION`, `SQLITE_TEST`, `SQLITE_OMIT_WAL`.
- **Dependencies:** Win32 APIs (`GetFullPathName`, `LoadLibrary`, `GetSystemTimeAsFileTime`, etc.) via `os*` wrappers; SQLite mutex and VFS registration APIs.
- **Integration role:** Supplies platform VFS instances (`win32`, `win32-longpath`, `win32-none`, `win32-longpath-none`) used by pager/BTrees.
- **Risks:** Path canonicalization edge cases (UTF-8/UTF-16, UNC/Cygwin transforms), weak entropy quality assumptions, extension loading attack surface when enabled.

### 2) In-memory VFS + serialize/deserialize (`memdb.c`)
- **Purpose:** Implements `memdb` VFS and `sqlite3_serialize/sqlite3_deserialize`.
- **Key symbols/config:** `MemStore`, `MemFile`, global `memdb_g`, `memdbOpen/Close/Read/Write/Lock`, `memdbFetch/Unfetch`; flags `SQLITE_DESERIALIZE_*`; guarded by `#ifndef SQLITE_OMIT_DESERIALIZE`.
- **Dependencies:** SQLite VFS/IO method interfaces, mutex APIs, pager/btree internals, lower VFS passthrough (`ORIGVFS`) for randomness/time/DL APIs.
- **Integration role:** Enables shared or private in-memory DB backends; bridges live DB images to/from byte buffers.
- **Risks:** Concurrency correctness (shared `MemStore` refcount/mutex discipline), resize restrictions with active mmap (`nMmap`), lock-state emulation mismatches vs disk VFS semantics.

### 3) Sparse/dense bitset utility (`bitvec.c`)
- **Purpose:** Tracks page membership efficiently across sparse and dense sets.
- **Key symbols/config:** `Bitvec` with 3 representations (`aBitmap`, `aHash`, `apSub`), `sqlite3BitvecSet/Test/Clear/Destroy`; constants `BITVEC_*`.
- **Dependencies:** SQLite allocators (`sqlite3MallocZero`, stack alloc helpers).
- **Integration role:** Used by pager/savepoint/journal bookkeeping for page-tracking.
- **Risks:** Rehash/subdivision transition complexity; correctness depends on strict index normalization (`i--`, 1-based external indexing).

### 4) Pager cache middleware (`pcache.c`)
- **Purpose:** Manages dirty/clean page lifecycle above pluggable `sqlite3_pcache`.
- **Key symbols/config:** `PCache`, dirty list (`pDirty`, `pDirtyTail`, `pSynced`), `sqlite3PcacheFetch*`, `MakeDirty/Clean`, `Truncate`, `DirtyList`; stress callback path.
- **Dependencies:** Global pcache2 methods (`sqlite3GlobalConfig.pcache2.*`), `PgHdr` semantics/flags.
- **Integration role:** Central policy layer between pager and low-level cache backend (eviction, spill, dirty ordering).
- **Risks:** Dirty-list invariant bugs can cause data loss/corruption; spill decisions sensitive to `PGHDR_NEED_SYNC`.

### 5) Default pluggable cache backend (`pcache1.c`)
- **Purpose:** Default implementation of `sqlite3_pcache_methods2` with hash + LRU + memory-pool integration.
- **Key symbols/config:** `PCache1`, `PgHdr1`, `PGroup`, global `pcache1`; alloc paths (`pcache1Alloc`, bulk-local alloc, configured pagecache pool), `pcache1Fetch/Unpin/Rekey/Truncate`.
- **Dependencies:** SQLite global config (`SQLITE_CONFIG_PAGECACHE`, mutex mode, memory pressure helpers).
- **Integration role:** Actual page-frame allocator/recycler used unless app overrides pcache.
- **Risks:** Global-vs-per-cache group mode has locking tradeoffs; memory-pressure heuristics affect throughput/latency; hash resize and LRU operations are critical for correctness/perf.

### 6) RowSet structure (`rowset.c`)
- **Purpose:** Rowid set supporting insert, membership testing with batching, and sorted extraction.
- **Key symbols/config:** `RowSet`, chunked allocator, `sqlite3RowSetInsert/Test/Next`; flags `ROWSET_SORTED`, `ROWSET_NEXT`.
- **Dependencies:** DB allocator APIs (`sqlite3DbMallocRawNN`, `sqlite3DbFree`).
- **Integration role:** Query engine helper for rowid dedupe/order operations in VM execution plans.
- **Risks:** Mode exclusivity (`Test` vs `Next`) enforced by assertions; batch semantics are subtle and easy to misuse if internal invariants break.

### 7) WAL interface + pager core intro (`wal.h` + `pager.c` start)
- **Purpose:** Declares WAL API contract and documents pager state machine/invariants for rollback-journal mode.
- **Key symbols/config:** `sqlite3Wal*` APIs, `WAL_SYNC_FLAGS`, pager states (`PAGER_OPEN`..`PAGER_ERROR`), `Pager` struct fields (locks, journal offsets, savepoints, mmap, sync flags), helper paths (`pagerUnlockDb`, `pagerLockDb`, journal header read/write, playback primitives).
- **Dependencies:** VFS IO (`sqlite3Os*`), bitvec/savepoint machinery, pcache layer.
- **Integration role:** Transaction durability, locking, journal/WAL coordination, crash recovery.
- **Risks:** Highest-criticality correctness surface: lock transitions, journal header integrity, rollback playback, and error-state recovery (`UNKNOWN_LOCK`, `PAGER_ERROR`) must stay consistent to avoid corruption.

## Study Notes
- This slice is a good map of SQLite’s storage stack layering: **VFS -> pager -> pcache -> page structs -> higher btree/sql layers**.
- Most behavior is compile-time shaped (`SQLITE_OMIT_*`, `SQLITE_THREADSAFE`, WAL toggles). Build flags materially change code paths and guarantees.
- For future deep dive, prioritize:
1. Pager state transitions and journal invariants.
2. `pcache` dirty-list + spill logic.
3. `memdb` lock/refcount rules and deserialize safety.
