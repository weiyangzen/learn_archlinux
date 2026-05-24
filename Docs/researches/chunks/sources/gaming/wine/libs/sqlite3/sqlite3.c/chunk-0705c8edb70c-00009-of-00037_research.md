## Chunk Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes `2097152-2359296`)

### `os_win.c` (tail)
- Purpose: Windows VFS path handling, DLL loading, randomness/time, last-error plumbing, and VFS registration.
- Important symbols: `winFullPathnameNoMutex`, `winFullPathname`, `winDlOpen/DlSym/DlClose`, `winRandomness`, `winCurrentTimeInt64`, `sqlite3_os_init`, `sqlite3_os_end`.
- Configuration gates: `SQLITE_OS_WINCE`, `SQLITE_OS_WINRT`, `SQLITE_WIN32_HAS_WIDE`, `SQLITE_OMIT_LOAD_EXTENSION`, `SQLITE_OMIT_WAL`, `__CYGWIN__`.
- Dependencies: Win32 API wrappers (`osGetFullPathNameW/A`, `osLoadLibraryW/A`, `osGetSystemTimeAsFileTime`, etc.), global `sqlite3_data_directory`, VFS registry.
- Integration role: registers multiple Windows VFS flavors (`win32`, `win32-longpath`, `win32-none`, `win32-longpath-none`) used by pager/file IO.
- Risks: platform-specific path canonicalization edge cases (UNC/Cygwin prefixes), mixed UTF-8/UTF-16 conversions, simulated IO-error code paths affecting correctness tests.

### `memdb.c`
- Purpose: in-memory VFS plus `sqlite3_serialize()` / `sqlite3_deserialize()` support.
- Important symbols: `MemStore`, `MemFile`, global `memdb_g`, `memdb_vfs`, `memdb_io_methods`, `sqlite3_serialize`, `sqlite3_deserialize`, `sqlite3MemdbInit`.
- Key behavior: shared stores keyed by absolute-like names (`/name`), per-store mutexing, resize rules (`SQLITE_DESERIALIZE_RESIZEABLE`), mmap fetch/unfetch reference counting (`nMmap`).
- Dependencies: lower/original VFS via `ORIGVFS(p)` for dlopen/randomness/sleep/time/error, pager/btree APIs for serialization of non-memdb DBs.
- Integration role: lets SQLite treat memory buffers as database files and enables zero-copy-ish serialization paths.
- Risks: subtle refcount/mutex/list ownership invariants (`nRef`, global store array), resize blocked while mapped pages exist, flag-driven ownership (`FREEONCLOSE`, `READONLY`) must match caller intent.

### `bitvec.c`
- Purpose: adaptive fixed-size bitset used for sparse-to-dense page tracking.
- Important symbols: `Bitvec`, `sqlite3BitvecCreate/Test/Set/Clear/Destroy`, constants `BITVEC_*`, hash/recursive subdivision logic.
- Representation strategy: small sizes use direct bitmap, medium sparse sets use open-address hash, denser sets rehash into recursive sub-bitvecs.
- Dependencies: SQLite allocators (`sqlite3MallocZero`, `sqlite3StackAllocRaw`), randomness/test harness under `SQLITE_UNTESTABLE`.
- Integration role: used by pager/savepoints/journal bookkeeping to track page membership efficiently.
- Risks: clear-path requires caller-provided temp buffer (`BITVEC_SZ`), recursive transitions are correctness-sensitive, OOM during rehash/set must propagate cleanly.

### `pcache.c`
- Purpose: page-cache middleware over pluggable `sqlite3_pcache_methods2`.
- Important symbols: `PCache`, dirty-list manager `pcacheManageDirtyList`, fetch pipeline `sqlite3PcacheFetch/FetchStress/FetchFinish`, dirty/clean transitions.
- Dependencies: global `sqlite3GlobalConfig.pcache2`, pager stress callback (`xStress`), `PgHdr` flags (`PGHDR_DIRTY`, `PGHDR_NEED_SYNC`, etc.).
- Integration role: central dirty-page ordering and eviction coordination between pager and low-level cache backend.
- Risks: dirty-list invariants (`pDirty`, `pDirtyTail`, `pSynced`) are delicate; spill decisions affect transaction latency and sync behavior.

### `pcache1.c`
- Purpose: default implementation of pluggable page cache backend.
- Important symbols: `PCache1`, `PgHdr1`, `PGroup`, global `pcache1`, alloc/free paths (`pcache1Alloc`, `pcache1AllocPage`), fetch (`pcache1Fetch*`), LRU and hash management.
- Configuration knobs: `SQLITE_CONFIG_PAGECACHE`, `SQLITE_ENABLE_MEMORY_MANAGEMENT`, `SQLITE_THREADSAFE`, `pcache1.separateCache`.
- Dependencies: sqlite memory/status/mutex subsystems, optional global pagecache buffer.
- Integration role: backing store used by `pcache.c` when app does not override cache methods.
- Risks: concurrency discipline around group mutex and LRU/hash mutation is critical; memory-pressure heuristics can change eviction behavior significantly.

### `rowset.c`
- Purpose: rowid set for VDBE execution with insert/test/sorted-next operations.
- Important symbols: `RowSet`, `RowSetEntry`, `sqlite3RowSetInsert/Test/Next/Clear/Delete`.
- Key behavior: chunked allocation, lazy sorting/forest merge by batch, no inserts allowed after `Next()`.
- Dependencies: DB allocator (`sqlite3DbMalloc*`), internal merge/tree conversion helpers.
- Integration role: execution-time set membership and ordered extraction for query operators.
- Risks: API misuse (mixing `Test`/`Next` flows improperly) can violate assumptions; complexity spikes during batch-boundary merges.

### `wal.h` + `pager.c` (early section)
- Purpose: WAL interface contracts and pager core state machine/journal mechanics.
- Important symbols: `sqlite3Wal*` API set, `Pager` struct, pager states (`PAGER_OPEN`..`PAGER_ERROR`), lock helpers (`pagerLockDb`, `pagerUnlockDb`), journal header read/write, `pager_end_transaction`, `pager_error`.
- Dependencies: VFS IO methods, `pcache`, `bitvec`, WAL module.
- Integration role: pager is SQLite’s ACID core coordinating cache, locking, rollback journal, and WAL.
- Risks: crash-consistency logic is highly sensitive; `UNKNOWN_LOCK` handling and hot-journal detection are subtle; checksum is lightweight corruption detection, not strong integrity proof.

## Study Notes
- Focus on cross-module contracts: `pager` ↔ `pcache` dirty flags, `pager` ↔ `bitvec` savepoint tracking, `memdb` ↔ core VFS expectations.
- Re-read the pager state/invariant comments; they are effectively the correctness spec for rollback mode.
- If auditing behavior, start from transaction end paths: `pager_end_transaction()`, journal finalization mode branches, and cache cleanup decisions.
