## Chunk `chunk-fabd3b12e3fb-00011-of-00037` Research Notes

### Scope and Purpose
This chunk is a large cross-section of SQLite internals inside the amalgamated `sqlite3-binding.c`, covering:

1. Late `wal.c` (WAL recovery finalization, open/close, read/write/checkpoint paths, snapshots, lock modes).
2. Embedded `btreeInt.h` type/layout definitions.
3. `btmutex.c` shared-cache mutex orchestration.
4. Early `btree.c` page/cell parsing, free-space management, pointer-map and open/lock plumbing.

It shows how SQLite preserves consistency under WAL concurrency, then transitions into B-Tree page format and cache/mutex mechanics.

### Important Symbols and Configuration
Key WAL symbols/functions in this chunk:
- WAL lifecycle: `sqlite3WalOpen`, `sqlite3WalClose`, `sqlite3WalLimit`, `sqlite3WalFile`.
- Read path: `walIndexReadHdr`, `walTryBeginRead`, `walBeginReadTransaction`, `sqlite3WalBeginReadTransaction`, `sqlite3WalEndReadTransaction`, `walFindFrame`, `sqlite3WalReadFrame`.
- Write path: `sqlite3WalBeginWriteTransaction`, `sqlite3WalEndWriteTransaction`, `walFrames`, `sqlite3WalFrames`, `walRestartLog`, `walRewriteChecksums`.
- Checkpoint path: `walCheckpoint`, `sqlite3WalCheckpoint`, `walIteratorInit/Next`, `walMergesort`.
- Snapshot path (`SQLITE_ENABLE_SNAPSHOT`): `sqlite3WalSnapshotGet/Open/Check/Unlock`, `sqlite3WalSnapshotRecover`.
- Error/recovery helpers: `walHandleException` (`SQLITE_USE_SEH`), `walBusyLock`, `WAL_RETRY`, `WAL_RETRY_PROTOCOL_LIMIT`.

Important compile-time switches seen:
- `SQLITE_ENABLE_SETLK_TIMEOUT` (blocking lock timeout support).
- `SQLITE_USE_SEH` (structured exception handling on invalid SHM mappings).
- `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_ENABLE_ZIPVFS`.
- `SQLITE_OMIT_WAL` guard around WAL subsystem.
- In btree area: `SQLITE_THREADSAFE`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_DEBUG`.

B-Tree/format symbols introduced:
- Structures: `MemPage`, `Btree`, `BtShared`, `BtCursor`, `CellInfo`, `IntegrityCk`.
- Page flags/layout: `PTF_*`, `get2byte/get4byte`, `findCell`, `PTRMAP_*`.
- Shared-cache locks: `READ_LOCK`, `WRITE_LOCK`, `BTS_*`.
- Page/cell ops: `btreeInitPage`, `btreeComputeFreeSpace`, `defragmentPage`, `allocateSpace`, `freeSpace`, `cellSize*`, `btreeParseCell*`.

### Dependencies and Coupling
- Heavy dependency on VFS/pager layer (`sqlite3Os*`, `sqlite3Pager*`, `sqlite3OsFileControl*`, SHM map/unmap/locks).
- Uses atomic read/write and memory barriers for WAL header and read-mark visibility.
- WAL lock protocol couples WRITER/CKPT/RECOVER/READ lock bytes to shared-memory layout assertions.
- B-Tree layer depends on pager pages/extras and mutex ownership discipline (`db->mutex`, `BtShared->mutex`).

### Integration Role
- WAL section is the durability/concurrency engine between pager and disk: controls frame append, checksum chains, restart/truncate, checkpoint backfill, and snapshot isolation.
- Shared-cache mutex section (`btmutex.c`) enforces deadlock-safe lock ordering across multiple Btrees in one connection.
- B-Tree section maps raw pages into structured nodes/cells, tracks free space/overflow, and validates on-disk invariants before higher-level cursor/VM logic.

### Risks and Failure Modes
- Concurrency sensitivity: WAL header dirty reads, lock races, retry loops (`WAL_RETRY`), and protocol-failure fallback (`SQLITE_PROTOCOL`).
- SHM reliability edge case: read-only/unreliable SHM falls back to heap-memory index; correctness depends on salt/checksum/frame checks.
- Data-corruption boundaries: many explicit `SQLITE_CORRUPT_*` exits for invalid offsets, freeblock chains, cell bounds, pointer-map anomalies.
- Write-path subtlety: frame overwrite requires checksum rewrite (`walRewriteChecksums`); mistakes here break WAL recovery.
- Checkpoint correctness depends on read-mark negotiation and `nBackfill`/`nBackfillAttempted` semantics.

### Study Notes
- This chunk is core for understanding SQLite WAL snapshot isolation and checkpoint safety under contention.
- For deeper study, follow call chains around `walIndexRecover`, `walIndexAppend`, and later btree balancing/insert/delete functions (chunk ends mid-`allocateTempSpace` comment).
- Assertions in this code are documentation: many encode file-format compatibility and lock-byte ABI contracts.
