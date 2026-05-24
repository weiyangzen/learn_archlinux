## Chunk Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes 3145728–3407872)

This chunk spans parts of amalgamated `btree.c`, `backup.c`, `vdbemem.c`, and `vdbeaux.c` (ends mid-`sqlite3VdbeHalt`).

### 1) B-Tree core (`btree.c` tail)
- **Purpose**
  - Table lifecycle and structural maintenance: create/drop/clear b-tree tables, meta-page reads/writes, row counting, integrity checking, shared-cache/table locks, incrblob writes, WAL version fields.
- **Important symbols/config**
  - Table ops: `btreeCreateTable`, `clearDatabasePage`, `sqlite3BtreeClearTable`, `btreeDropTable`.
  - Metadata: `sqlite3BtreeGetMeta`, `sqlite3BtreeUpdateMeta`.
  - Integrity: `checkRef`, `checkList`, `checkTreePage`, `sqlite3BtreeIntegrityCheck`.
  - Compile-time branches: `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_INTEGRITY_CHECK`, `SQLITE_OMIT_WAL`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_OMIT_INCRBLOB`.
- **Dependencies**
  - Pager/page APIs (`sqlite3PagerWrite/Get/Unref/...`), ptrmap/autovacuum helpers, cursor state machinery, shared-cache lock APIs.
- **Integration role**
  - This is the low-level storage contract under schema/vdbe layers: physical page ownership, root-page allocation rules, and corruption detection.
- **Risks**
  - Autovacuum root-page relocation is complex and lock-sensitive.
  - Recursive page clearing/drop paths can amplify corruption fallout.
  - Integrity checks are expensive and path-sensitive; partial checks intentionally skip global coverage checks.
- **Study notes**
  - Track invariants around `pCur->eState`, `saveAllCursors()`, and ptrmap consistency.
  - The free-space/coverage heap logic in `checkTreePage()` is central to page-corruption diagnosis.

### 2) Online backup engine (`backup.c` begin)
- **Purpose**
  - Implements `sqlite3_backup_*` API for incremental, restartable page-copy backup between connections.
- **Important symbols/config**
  - State object: `struct sqlite3_backup`.
  - Entry points: `sqlite3_backup_init`, `sqlite3_backup_step`, `sqlite3_backup_finish`, `sqlite3_backup_remaining`, `sqlite3_backup_pagecount`.
  - Helpers: `backupOnePage`, `attachBackupObject`, `backupUpdate`, `sqlite3BackupRestart`, `sqlite3BtreeCopyFile`.
- **Dependencies**
  - Btree txn/page-size APIs + pager journaling/sync/commit phases + VFS truncate/write.
- **Integration role**
  - Bridges pager-level page movement with SQL API semantics (busy/locked behavior, schema bumping, WAL constraints).
- **Risks**
  - Page-size mismatch logic is delicate (especially WAL/memdb restrictions and pending-byte handling).
  - Mid-backup source mutations require callback-driven page recopy/restart correctness.
  - Destination handle concurrency is user-sensitive; misuse can deadlock/malfunction.
- **Study notes**
  - Read `sqlite3_backup_step()` as a state machine: lock/open txns → copy loop → finalize/truncate/sync/commit → attach for incremental updates.

### 3) VDBE value memory subsystem (`vdbemem.c` begin/mid)
- **Purpose**
  - `Mem` value representation, ownership, encoding conversion, numeric/text casting, blob handling, and extraction from btree payloads/expressions.
- **Important symbols/config**
  - Memory primitives: `sqlite3VdbeMemGrow`, `sqlite3VdbeMemMakeWriteable`, `sqlite3VdbeMemRelease`, `sqlite3VdbeMemSetStr`.
  - Conversions: `sqlite3VdbeChangeEncoding`, `sqlite3VdbeMemStringify/Numerify/Cast`, `sqlite3VdbeIntValue/RealValue`.
  - Expr→value: `valueFromExpr`, `sqlite3ValueFromExpr`, STAT4-specific paths.
  - Flags/invariants: `MEM_*` bitmask discipline.
  - Compile flags: `SQLITE_OMIT_UTF16`, `SQLITE_ENABLE_STAT4`, `SQLITE_OMIT_INCRBLOB`, `SQLITE_DEBUG`.
- **Dependencies**
  - Allocator wrappers, tokenizer/expression tree types, numeric parsers, btree payload fetch APIs.
- **Integration role**
  - Core value ABI for opcode execution and SQL type semantics (including affinity and text encoding).
- **Risks**
  - Ownership bugs are easy: `MEM_Dyn/MEM_Ephem/MEM_Static`, `xDel`, `zMalloc` must stay consistent.
  - Encoding/termination edge cases affect correctness and indexing behavior.
- **Study notes**
  - Prioritize understanding flag transitions after `SetStr`, `MakeWriteable`, and cast/numerify paths.

### 4) VDBE assembly/execution plumbing (`vdbeaux.c` begin/mid)
- **Purpose**
  - VM construction, opcode array growth, label resolution, P4 lifecycle, explain formatting, runtime preparation, cursor/frame cleanup, transaction commit/rollback at halt.
- **Important symbols/config**
  - Builder APIs: `sqlite3VdbeAddOp*`, `sqlite3VdbeChangeP*`, `sqlite3VdbeMakeLabel/ResolveLabel`.
  - Finalization: `resolveP2Values`, `sqlite3VdbeMakeReady`, `sqlite3VdbeRewind`.
  - Resource cleanup: `vdbeFreeOpArray`, `closeAllCursors`, `sqlite3VdbeFrameDelete`.
  - Halt/txn logic: `sqlite3VdbeHalt` (chunk cuts off mid-function).
  - Compile flags: `SQLITE_ENABLE_EXPLAIN_COMMENTS`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_DEBUG`, `SQLITE_OMIT_SHARED_CACHE`.
- **Dependencies**
  - Parser state, opcode metadata tables, btree/pager transaction hooks, vtab hooks, FK enforcement.
- **Integration role**
  - This is the glue between compiled SQL plan and storage engine execution, including correctness-critical transaction outcomes.
- **Risks**
  - Label/P2 resolution and P4 ownership are classic sources of subtle VM corruption/leaks.
  - Halt path mixes statement, savepoint, autocommit, FK, and error-class policy; regression-prone.
- **Study notes**
  - Follow `sqlite3VdbeMakeReady()` memory packing and `sqlite3VdbeHalt()` decision tree together—they define runtime safety envelope.
