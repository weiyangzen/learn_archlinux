## Chunk Notes: `sqlite3-binding.c` (Windows VFS + memdb/bitvec/pcache/rowset/pager internals)

### Scope in this chunk
This chunk crosses multiple embedded SQLite source regions inside the amalgamation:
- end of `os_win.c`
- full/large parts of `memdb.c`, `bitvec.c`, `pcache.c`, `pcache1.c`, `rowset.c`
- beginning of `pager.c` plus embedded `wal.h`

### Purpose
- Implements core storage/runtime plumbing:
  - Windows VFS pathing, dynamic loading, randomness, time, VFS registration.
  - In-memory DB VFS (`memdb`) and `sqlite3_serialize` / `sqlite3_deserialize`.
  - Sparse/dense bitset (`Bitvec`) used by journaling/savepoint bookkeeping.
  - Generic page-cache layer (`pcache`) and default backend (`pcache1`).
  - `RowSet` structure for rowid sets used by VM operations.
  - Pager state machine, journaling/wal interfaces, rollback/commit invariants.

### Important symbols and configuration
- Windows VFS:
  - `winFullPathnameNoMutex`, `winDlOpen/winDlSym/...`, `winRandomness`, `winCurrentTimeInt64`, `sqlite3_os_init`.
  - Registers `win32`, `win32-longpath`, `win32-none`, `win32-longpath-none`.
- memdb:
  - `MemStore`, `MemFile`, global `memdb_g`.
  - `memdb_vfs`, `memdb_io_methods`.
  - APIs: `sqlite3_serialize`, `sqlite3_deserialize`, `sqlite3MemdbInit`.
  - Flags: `SQLITE_DESERIALIZE_*` (`READONLY`, `RESIZEABLE`, `FREEONCLOSE`).
- Bitvec:
  - `BITVEC_SZ`, `BITVEC_NBIT`, hash/subdivision logic.
  - `sqlite3BitvecSet/Test/Clear/Destroy`.
- pcache/pcache1:
  - `PCache`, `PgHdr`, dirty-list ops (`pcacheManageDirtyList`), spill path (`sqlite3PcacheFetchStress`).
  - Backend methods: `pcache1Fetch`, `pcache1Unpin`, `pcache1Rekey`, `pcache1Truncate`.
  - Global allocator state: `pcache1_g`, `SQLITE_CONFIG_PAGECACHE`.
- rowset:
  - `RowSet`, `RowSetEntry`, `sqlite3RowSetInsert/Test/Next`.
  - Batch-aware test semantics (`iBatch`).
- pager/wal:
  - WAL API contract in `wal.h` (`sqlite3Wal*` interface).
  - Pager states: `PAGER_OPEN` .. `PAGER_ERROR`.
  - Critical helpers: `pagerUnlockDb`, `pagerLockDb`, `writeJournalHdr`, `readJournalHdr`, `pager_end_transaction`, `pager_error`.

### Dependencies and integration role
- Heavy dependence on SQLite core abstractions:
  - `sqlite3_vfs`, `sqlite3_file`, `sqlite3_io_methods`, `Pager`, `PgHdr`, `sqlite3_pcache_methods2`.
- OS dependence:
  - Windows API wrappers in VFS (`GetFullPathName`, `LoadLibrary`, timing/random primitives).
- Layering:
  - `pager` uses `pcache` + `bitvec` + VFS + (optional) WAL.
  - `memdb` delegates non-file services (dlopen/random/sleep/time) to lower/original VFS via `ORIGVFS`.
  - `pcache` is middleware over pluggable `pcache2`; `pcache1` is default implementation.

### Risks / sharp edges
- Concurrency correctness:
  - `memdb_g` and shared `MemStore` rely on strict mutex rules; refcount/mutex ordering bugs would be severe.
- Journal/pager crash safety:
  - Subtle invariants around sync order, `NEED_SYNC`, sector/page alignment, hot-journal handling.
- Error-state handling:
  - `PAGER_ERROR` and `UNKNOWN_LOCK` logic is defensive but complex; regressions can cause corruption or lock confusion.
- Memory-pressure behavior:
  - `pcache1` recycling and mixed allocators (`SQLITE_CONFIG_PAGECACHE` vs heap) can be hard to reason about under OOM.
- Serialization/deserialization:
  - `sqlite3_deserialize` directly adopts buffer ownership/flags; misuse of `FREEONCLOSE` or size fields can leak/corrupt.

### Study notes
- Best reading order for this chunk:
  1. `pcache` + `pcache1` (page lifecycle and eviction),
  2. `bitvec` (journal/savepoint membership tracking),
  3. `pager` state machine + transaction/journal flow,
  4. `memdb` (special VFS path and serialize/deserialize),
  5. Windows VFS details for platform behavior.
- Key mental model: durability/correctness in SQLite is enforced by pager invariants; cache/bitvec/vfs modules exist mainly to uphold those invariants under concurrency, OOM, and crash recovery.
