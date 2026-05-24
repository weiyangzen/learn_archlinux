## Chunk Notes — `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (bytes `3145728-3407872`)

### Purpose (in this chunk)
This segment spans multiple SQLite amalgamated units:
- tail of **`btree.c`** (table drop/clear, meta access, integrity check, checkpoint, shared-cache/incrblob helpers),
- most of **`backup.c`** (online backup engine),
- large portion of **`vdbemem.c`** (VDBE `Mem` value lifecycle/conversion/memory ownership),
- beginning of **`vdbeaux.c`** (VDBE program/opcode construction and cleanup scaffolding).

It is core engine infrastructure for storage correctness, backup consistency, runtime value typing, and bytecode generation/execution lifecycle.

### Important symbols and configuration
- B-tree/datafile ops:
  - `sqlite3BtreeClearTable`, `btreeDropTable`, `sqlite3BtreeDropTable`
  - `sqlite3BtreeGetMeta`, `sqlite3BtreeUpdateMeta`, `sqlite3BtreeCount`
  - `sqlite3BtreeCheckpoint`, `sqlite3BtreeSetVersion`, `sqlite3BtreeLockTable`
- Integrity check path (`#ifndef SQLITE_OMIT_INTEGRITY_CHECK`):
  - `checkRef`, `checkPtrmap`, `checkList`, `checkTreePage`, `sqlite3BtreeIntegrityCheck`
  - min-heap helpers `btreeHeapInsert`/`btreeHeapPull` used for page coverage/overlap verification
- Backup API:
  - `sqlite3_backup_init/step/finish/remaining/pagecount`
  - internals: `backupOnePage`, `attachBackupObject`, `backupUpdate`, `sqlite3BackupRestart`
- VDBE value system (`Mem`):
  - allocation/mutability: `sqlite3VdbeMemGrow`, `sqlite3VdbeMemMakeWriteable`, `sqlite3VdbeMemSetStr`, `sqlite3VdbeMemSetText`
  - type conversion: `sqlite3VdbeMemNumerify`, `sqlite3VdbeMemCast`, `sqlite3VdbeIntValue`, `sqlite3VdbeRealValue`
  - ownership/release: `sqlite3VdbeMemRelease`, `vdbeMemClearExternAndSetNull`
- VDBE program assembly (`vdbeaux.c` start):
  - `sqlite3VdbeCreate`, `sqlite3VdbeAddOp*`, `sqlite3VdbeChangeP*`, `sqlite3VdbeMakeReady`, `sqlite3VdbeHalt`, `sqlite3VdbeReset`
- Key compile-time gates in this chunk:
  - `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_INTEGRITY_CHECK`, `SQLITE_OMIT_WAL`
  - `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_OMIT_INCRBLOB`
  - `SQLITE_ENABLE_STAT4`, `SQLITE_DEBUG`, `SQLITE_ENABLE_EXPLAIN_COMMENTS`

### Dependencies and coupling
- Heavy coupling to pager/B-tree internals: `Pager`, `BtShared`, page headers, ptrmap, freelist metadata.
- Uses DB mutex and shared-cache lock machinery (`sqlite3BtreeEnter/Leave`, table lock queries).
- Backup path depends on pager I/O and journal/WAL mode constraints.
- VDBE value code depends on tokenizer/expression/value conversion helpers (`sqlite3AtoF`, `sqlite3Atoi64`, affinity and encoding helpers).
- VDBE aux code depends on opcode tables/properties (`sqlite3OpcodeProperty`, jump resolution conventions).

### Integration role
In `go-sqlite3` vendoring, this chunk is fundamental engine behavior, not adapter glue:
- Ensures storage structure consistency checks and metadata correctness.
- Implements robust online backup semantics under concurrent changes.
- Enforces VM value semantics (type affinity, encoding, destructor ownership).
- Builds and finalizes SQL bytecode programs and transactional halt/commit/rollback behavior.

### Risks and sharp edges
- Many paths are correctness-critical and stateful; wrong edits can corrupt DB pages or transaction semantics.
- Backup logic is sensitive to page-size mismatch, WAL/journal modes, pending-byte page handling.
- `Mem` ownership flags (`MEM_Dyn/Ephem/Static`) are easy to misuse; leaks/UAF risk if invariants break.
- Integrity-check and autovacuum branches are compile-time dependent; behavior differs across build flags.
- Label/jump resolution and opcode metadata in `vdbeaux.c` relies on opcode property contracts.

### Study notes
- Treat this as four subsystems in one chunk: `btree` integrity, `backup`, `vdbemem`, `vdbeaux`.
- For review/debug, follow call chains:
  1. Backup flow: `backup_init -> backup_step -> backupOnePage -> backup_finish`
  2. Value coercion flow: `sqlite3VdbeMemSetStr/SetText -> affinity/cast -> sqlite3ValueText`
  3. VM lifecycle: `sqlite3VdbeCreate -> AddOp* -> MakeReady -> Halt/Reset`
- Pay attention to macro-guarded code paths when comparing behavior across builds.
