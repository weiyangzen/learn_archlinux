## Chunk `chunk-3dd963b4dcf8-00013-of-00037` Notes  
Source: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (partial)

### Purpose
This chunk spans several major SQLite subsystems inside the amalgamation file:

1. **B-tree management/integrity** (tail of `btree.c`)
2. **Online backup API** (`backup.c`)
3. **VDBE value container/memory semantics** (`vdbemem.c`)
4. **VDBE program construction/lifecycle utilities** (start of `vdbeaux.c`)

Together, this code covers low-level page/tree mutation, consistency checking, online copy semantics, runtime value representation, and VM opcode assembly/execution state transitions.

### Important Symbols and Configuration
- B-tree/table ops:
  - `sqlite3BtreeClearTable`, `btreeDropTable`, `sqlite3BtreeDropTable`
  - `sqlite3BtreeGetMeta`, `sqlite3BtreeUpdateMeta`, `sqlite3BtreeCount`
- Integrity-check path (`#ifndef SQLITE_OMIT_INTEGRITY_CHECK`):
  - `checkRef`, `checkPtrmap`, `checkList`, `checkTreePage`, `sqlite3BtreeIntegrityCheck`
  - helper heap: `btreeHeapInsert`, `btreeHeapPull`
- Backup API:
  - `sqlite3_backup_init/step/finish`, `backupOnePage`, `backupUpdate`, `sqlite3BackupRestart`
- VDBE Mem/value handling:
  - conversion/allocation: `sqlite3VdbeMemGrow`, `sqlite3VdbeMemStringify`, `sqlite3VdbeMemSetStr`, `sqlite3VdbeMemFromBtree`, `sqlite3ValueText`, `sqlite3ValueFromExpr`
  - numeric coercion: `sqlite3VdbeIntValue`, `sqlite3VdbeRealValue`, `sqlite3VdbeMemNumerify`, `sqlite3VdbeMemCast`
- VDBE assembly/lifecycle:
  - opcode builders: `sqlite3VdbeAddOp*`, `sqlite3VdbeChangeP*`, `sqlite3VdbeChangeP4`
  - finalize/resolve flow: `resolveP2Values`, `sqlite3VdbeMakeReady`, `sqlite3VdbeHalt`, `sqlite3VdbeReset`
- Key compile-time gates visible in this chunk:
  - `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_INTEGRITY_CHECK`, `SQLITE_OMIT_WAL`
  - `SQLITE_OMIT_INCRBLOB`, `SQLITE_ENABLE_STAT4`, `SQLITE_DEBUG`
  - `SQLITE_ENABLE_EXPLAIN_COMMENTS`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_ENABLE_CURSOR_HINTS`

### Dependencies and Interactions
- Strong coupling with **pager layer** (`sqlite3Pager*`) for page IO, journaling, checkpointing, data-version, and backup copy logic.
- Shared-cache/locking interactions via `querySharedCacheTableLock`, `setSharedCacheTableLock`, transaction state checks.
- Backup flow depends on both source/destination `Btree`, journal mode, page-size compatibility, and pending-byte page handling.
- VDBE value code bridges parser/expression layer and runtime values (`Expr` -> `sqlite3_value`), including STAT4-specific extraction paths.

### Integration Role (in this repo context)
This vendored SQLite core powers `go-sqlite3` behavior under CGO. Changes here affect:
- correctness of table drops/autovacuum movement,
- integrity-check outcomes,
- backup reliability under concurrency and mixed page sizes,
- SQL value coercion semantics,
- prepared statement bytecode generation/execution and transaction finalization.

### Risks / Fragility Areas
- **Page-size and WAL constraints** in backup (`SQLITE_READONLY` paths) are subtle.
- **Autovacuum root-page relocation** (`btreeDropTable`) can corrupt metadata if invariants break.
- **Integrity-check recursion/coverage** is complex; false positives/negatives possible if page-init assumptions change.
- **Mem flag invariants** (`MEM_*`) are delicate; incorrect transitions can cause leaks/UAF/type confusion.
- **Opcode P2 resolution and P4 ownership** are lifecycle-critical; wrong ownership or unresolved labels can crash or misexecute.

### Study Notes
- Trace transaction boundaries first: B-tree write asserts, pager writes, commit/rollback in `sqlite3VdbeHalt`.
- For backup behavior, follow `sqlite3_backup_step` branches by:
  1. lock state,
  2. page-size/journal mode,
  3. completion path (`SQLITE_DONE`) commit sequence.
- For value semantics, map `Mem.flags` transitions during:
  - string/blob adoption (`xDel` modes),
  - numeric conversion (`Numerify`/`Cast`),
  - ownership changes (`MEM_Dyn`/`MEM_Ephem`/`MEM_Static`).
- For bytecode correctness, inspect `resolveP2Values` + `sqlite3VdbeMakeReady` + `sqlite3VdbeRewind` as one pipeline.
