## Chunk `chunk-eb3477f85b53-00013-of-00037` Notes (`sqlite3.c` partial)

### Purpose in this chunk
This slice covers four tightly coupled SQLite subsystems inside the amalgamation:
- End of **btree.c**: table/page clearing, drop-table/autovacuum root-page relocation, metadata read/write, integrity checking, shared-cache/lock helpers, incremental blob write path.
- Large part of **backup.c**: implementation of `sqlite3_backup_*` API, page-copy loop, journaling/page-size constraints, restart/update hooks, and VACUUM-style file copy helper.
- Large part of **vdbemem.c**: `Mem` value lifecycle (ownership, encoding, numeric/text conversion, copy/move, limits, extraction from btree payload, literal-to-value conversion).
- Start of **vdbeaux.c**: VDBE program construction/patching/finalization helpers, opcode array growth, P4 memory management, explain/listing support, transaction halt/commit/rollback orchestration.

### Important symbols and configuration switches
- Storage/integrity core:
  - `sqlite3BtreeClearTable`, `btreeDropTable`, `sqlite3BtreeDropTable`
  - `sqlite3BtreeGetMeta`, `sqlite3BtreeUpdateMeta`, `sqlite3BtreeCount`
  - `sqlite3BtreeIntegrityCheck`, `checkTreePage`, `checkList`, `checkPtrmap`
- Backup core:
  - `struct sqlite3_backup`, `sqlite3_backup_init/step/finish`
  - `backupOnePage`, `attachBackupObject`, `sqlite3BackupUpdate`, `sqlite3BackupRestart`
- VDBE value core:
  - `sqlite3VdbeMemGrow`, `sqlite3VdbeMemMakeWriteable`, `sqlite3VdbeMemSetStr`, `sqlite3ValueText`
  - `sqlite3VdbeMemNumerify`, `sqlite3VdbeMemCast`, `sqlite3VdbeIntValue`, `sqlite3VdbeRealValue`
- VDBE assembly/lifecycle:
  - `sqlite3VdbeAddOp*`, `sqlite3VdbeChangeP*`, `resolveP2Values`, `sqlite3VdbeMakeReady`
  - `sqlite3VdbeHalt`, `sqlite3VdbeReset`, `vdbeCommit`, `sqlite3VdbeCloseStatement`
- Compile-time feature gates heavily affect behavior:
  - `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_INTEGRITY_CHECK`, `SQLITE_OMIT_WAL`
  - `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_OMIT_INCRBLOB`, `SQLITE_OMIT_UTF16`
  - `SQLITE_ENABLE_STAT4`, `SQLITE_ENABLE_EXPLAIN_COMMENTS`, `SQLITE_DEBUG`

### Dependencies and integration role
- Depends on pager/btree/OS/VFS primitives: page fetch/write/truncate/sync, journal/WAL mode, pointer-map, transaction phases.
- Bridges parser/planner/runtime:
  - `vdbemem.c` converts SQL literals/expr outputs into runtime `Mem` values.
  - `vdbeaux.c` builds opcode programs and manages execution-state transitions.
- Backup logic integrates pager callbacks with mutex discipline to keep destination consistent during source changes.
- Integrity checking integrates page-format invariants with autovacuum pointer-map validation.

### Risks and fragile areas
- Locking/mutex ordering in backup (`src db mutex` then btree, plus destination mutex) is correctness-critical.
- Autovacuum root-page relocation and pointer-map checks are corruption-sensitive if metadata updates fail mid-flow.
- `Mem` ownership flags (`MEM_Dyn`, `MEM_Ephem`, `MEM_Static`, `MEM_Zero`) are easy to misuse; wrong transitions can leak, double-free, or alias invalid memory.
- Numeric/string dual-representation logic can cause subtle comparison/index consistency bugs if invariants are broken.
- Halt/commit path (`sqlite3VdbeHalt`) mixes FK checks, statement savepoints, and multi-db commit; error-path regressions can affect atomicity.

### Study notes
- Trace one end-to-end path: `sqlite3_backup_step()` → `backupOnePage()` → commit/truncate branch.
- For corruption analysis, read `checkTreePage()` together with `btreeInitPage()`/`btreeComputeFreeSpace()` assumptions.
- For runtime type bugs, map every `Mem.flags` transition through `sqlite3VdbeMemSetStr`, `sqlite3VdbeMemNumerify`, `sqlite3ValueText`.
- For transaction semantics, follow `sqlite3VdbeHalt()` decision branches for `OE_Fail/OE_Abort`, special IO/NOMEM errors, and statement vs full rollback.
