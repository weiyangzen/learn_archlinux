## Chunk Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes 2883584–3145728)

### Purpose
This chunk covers core SQLite **B-tree engine internals** for:
- opening/closing shared B-tree handles and pager setup,
- transaction begin/commit/rollback state transitions,
- page-size/autovacuum/secure-delete configuration,
- cursor lifecycle and navigation (`first/last/next/prev/moveto`),
- payload/overflow page access,
- free-list allocation/recycling,
- cell insert/delete/update mechanics,
- page balancing (`balance_quick`, `balance_nonroot`, `balance_deeper`).

It is the critical storage-layer logic between SQL execution and pager/file I/O.

### Important symbols and configuration knobs
- Core structs: `Btree`, `BtShared`, `BtCursor`, `MemPage`, `CellInfo`, `CellArray`.
- Open/init/lock path: `sqlite3BtreeOpen` flow (in this chunk tail), `lockBtree`, `newDatabase`.
- Shared-cache management: `removeFromSharingList`, `pBt->nRef`, global `sqlite3SharedCacheList`.
- Temp workspace: `allocateTempSpace` / `freeTempSpace`, `pBt->pTmpSpace`.
- Transaction control:  
  `btreeBeginTrans`, `sqlite3BtreeBeginTrans`, `sqlite3BtreeCommitPhaseOne/Two`, `sqlite3BtreeRollback`, `sqlite3BtreeSavepoint`.
- Cursor APIs:  
  `sqlite3BtreeCursor`, `sqlite3BtreeCloseCursor`, `sqlite3BtreeTableMoveto`, `sqlite3BtreeIndexMoveto`, `sqlite3BtreeNext/Previous`, payload getters.
- Payload/overflow: `accessPayload`, `getOverflowPage`, overflow cache `BTCF_ValidOvfl`.
- Free-list/page movement: `allocateBtreePage`, `freePage2`, `relocatePage`.
- Balancing pipeline: `balance()`, `balance_nonroot()`, `balance_deeper()`, optional `balance_quick()` (`#ifndef SQLITE_OMIT_QUICKBALANCE`).
- Compile-time flags heavily alter behavior:
  - `SQLITE_OMIT_SHARED_CACHE`
  - `SQLITE_OMIT_AUTOVACUUM`
  - `SQLITE_OMIT_WAL`
  - `SQLITE_SECURE_DELETE` / `SQLITE_FAST_SECURE_DELETE`
  - `SQLITE_DEFAULT_AUTOVACUUM`
  - `SQLITE_ENABLE_SETLK_TIMEOUT`
  - `SQLITE_DIRECT_OVERFLOW_READ`
  - `SQLITE_MAX_MMAP_SIZE`

### Dependencies
- Strong coupling to pager/OS/VFS layer:
  - `sqlite3Pager*` (locks, page fetch/write, savepoints, commit/rollback, mmap, wal).
  - `sqlite3Os*` (direct file read, file-control hints).
- Uses schema/DB-handle state (`sqlite3`, `Db`, mutexes, busy handler).
- Autovacuum pointer-map helpers (`ptrmapPut/Get`, `PTRMAP_*`).
- Record compare path via VDBE (`sqlite3VdbeFindCompare`, `sqlite3VdbeRecordCompare`).

### Integration role
- Implements most of SQLite’s **physical table/index mutation and navigation** semantics.
- Enforces on-disk format invariants (header bytes, page size power-of-two bounds, payload fraction constants).
- Mediates concurrency and correctness across shared-cache users.
- Serves as foundation for higher SQL operations (`INSERT/DELETE/UPDATE`, scans, savepoints, blobs).

### Risks and tricky areas
- Very stateful cursor invariants (`eState`, `curFlags`, `iPage/ix`, overflow cache validity).
- Numerous corruption guards; malformed pages can route to `SQLITE_CORRUPT_*`.
- Pointer-map/autovacuum relocation paths are subtle; wrong updates can orphan pages.
- Balance/edit/rebuild logic is complex; off-by-one/index mixups can corrupt trees.
- Secure-delete and WAL/locking modes change write patterns and failure surfaces.
- In-place overwrite optimizations depend on exact size/layout checks.
- This chunk ends mid-`sqlite3BtreeDelete` logic, so delete+rebalance completion is outside visible range.

### Study notes
- Read as pipelines:
  1. Open/init (`pager` + header parse)  
  2. Transaction state machine  
  3. Cursor move/search (`moveto`, then `next/prev`)  
  4. Mutation path (`fillInCell` → `insertCell`/`dropCell` → `balance`)  
  5. Free-list/autovacuum interactions.
- Track key flags during tracing: `BTS_*`, `BTCF_*`, `TRANS_*`.
- For debugging, focus first on:
  - `allocateBtreePage`/`freePage2`,
  - `accessPayload` overflow walking,
  - `balance_nonroot` cell redistribution math (`cntOld/cntNew/szNew`).
