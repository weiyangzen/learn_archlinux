## Chunk Notes: `sqlite3-binding.c` (partial; spans `btree.c`, `backup.c`, `vdbemem.c`, `vdbeaux.c` regions)

### Purpose (in this chunk)
- Implements core SQLite internals across four layers:
1. B-tree integrity/state helpers (`sqlite3BtreeIntegrityCheck`, WAL checkpoint, schema/shared-cache helpers).
2. Online backup engine (`sqlite3_backup_*`, page-copy/update/restart logic).
3. VDBE `Mem` value model (type conversion, encoding, allocation, destructor/lifecycle).
4. VDBE program construction/runtime prep (`sqlite3VdbeAddOp*`, P4 management, finalize/reset/halt paths, commit/rollback glue).

### Important Symbols / Configuration
- **B-tree/integrity**
  - `sqlite3BtreeIntegrityCheck()`: page reference tracking, freelist/tree checks, auto-vacuum pointer-map checks.
  - `sqlite3BtreeSetVersion()`: header bytes 18/19 toggle rollback journal vs WAL mode.
  - Flags/macros: `SQLITE_OMIT_INTEGRITY_CHECK`, `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_CellSizeCk`.
- **Backup**
  - `struct sqlite3_backup` state (`iNext`, `nRemaining`, `isAttached`, `rc`, src/dest handles).
  - APIs: `sqlite3_backup_init/step/finish`, `sqlite3BackupUpdate`, `sqlite3BackupRestart`.
  - Constraints: source/destination must differ; destination must not be in-use; WAL + page-size mismatch rejected.
- **VDBE Mem**
  - Key routines: `sqlite3VdbeMemGrow`, `sqlite3VdbeMemMakeWriteable`, `sqlite3VdbeMemStringify`, `sqlite3VdbeMemCast`, `sqlite3VdbeMemSetStr`, `sqlite3ValueText`.
  - Numeric conversion helpers: `sqlite3VdbeIntValue`, `sqlite3VdbeRealValue`, `sqlite3IntFloatCompare`, `sqlite3RealToI64`.
  - Debug invariants: `sqlite3VdbeCheckMemInvariants`, shallow-copy tracking (`pScopyFrom`, `bScopy`).
- **VDBE aux/opcode pipeline**
  - Opcode emit/resize: `sqlite3VdbeAddOp3`, `growOpArray`, `resolveP2Values`.
  - Program metadata: explain support, scanstatus, label resolution, P4 ownership (`freeP4`, `sqlite3VdbeChangeP4`).
  - Runtime lifecycle: `sqlite3VdbeMakeReady`, `sqlite3VdbeHalt`, `sqlite3VdbeReset`, `sqlite3VdbeFinalize`.

### Dependencies
- Heavy coupling with:
  - **Pager/Btree** (`sqlite3Pager*`, `sqlite3Btree*`) for page IO, locks, transactions, file format metadata.
  - **VFS/OS layer** (`sqlite3Os*`) for file sizing/truncate/sync/delete (backup + multi-db commit super-journal path).
  - **Parser/Expr/VDBE** types (`Parse`, `Expr`, `Vdbe`, `Op`, `Mem`, `KeyInfo`).
  - **Virtual table hooks** (`sqlite3Vtab*`) during commit/savepoint handling.
  - **Compile-time feature flags** alter behavior significantly.

### Integration Role
- This chunk is a central “glue zone”:
1. Storage validation + transaction state handling (B-tree).
2. Cross-connection database copy correctness (backup subsystem).
3. Canonical SQL value representation and conversion semantics (VDBE `Mem`).
4. SQL bytecode assembly, ownership/lifetime, execution teardown, and transactional commit orchestration.

### Risks / Fragile Areas
- **Locking/order sensitivity**: multiple mutex domains (db mutex, BtShared mutex, pager locks); misuse can deadlock or return `SQLITE_BUSY/LOCKED`.
- **Error-state propagation**: many paths convert/normalize errors (`SQLITE_IOERR_NOMEM` -> `SQLITE_NOMEM_BKPT`, commit rollback escalation).
- **Memory ownership complexity**: `MEM_Dyn/Ephem/Static`, `xDel`, shallow copies, `P4_*` ownership rules; easy leak/UAF surface if modified incorrectly.
- **Encoding/cast edge cases**: UTF-16 handling, zero-termination, numeric/string dual-representation invariants.
- **Feature-flag divergence**: behavior differs under `SQLITE_OMIT_*`, `SQLITE_DEBUG`, `SQLITE_ENABLE_STAT4`, WAL/shared-cache options.

### Study Notes
- Track three core invariants while reading:
1. **Lock invariant**: many functions assume caller holds specific mutexes (`assert(sqlite3_mutex_held(...))`).
2. **Mem invariant**: flags must match backing storage and destructor semantics.
3. **Opcode invariant**: unresolved negative jump labels must be fixed in `resolveP2Values()` before execution.
- Good tracing path:
1. `sqlite3_backup_step()` (copy flow + transaction gates),
2. `sqlite3VdbeMemSetStr()` (value ownership rules),
3. `sqlite3VdbeHalt()` (final commit/rollback decision tree).
