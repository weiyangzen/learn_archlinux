## Chunk Notes: `sqlite3-binding.c` (chunk `fac3f7ceeb0b-00014-of-00036`)

### Purpose
This chunk covers core VDBE internals in SQLite’s amalgamation: record/key comparison, index-key decoding, statement lifecycle APIs (`step/reset/finalize`), value/binding/result APIs, pre-update hooks, SQL trace expansion, and the beginning of the opcode execution engine (`sqlite3VdbeExec`) including many fundamental opcodes.

### Important symbols and configuration
- Key comparison path:
  - `sqlite3VdbeRecordCompareWithSkip`, `sqlite3VdbeRecordCompare`
  - Fast paths: `vdbeRecordCompareInt`, `vdbeRecordCompareString`
  - Selector: `sqlite3VdbeFindCompare`
- Index helpers:
  - `sqlite3VdbeIdxRowid`, `sqlite3VdbeIdxKeyCompare`
- Statement lifecycle and execution:
  - `sqlite3_finalize`, `sqlite3_reset`, `sqlite3_step`, internal `sqlite3Step`
  - WAL callback bridge: `doWalCallbacks`
- Value/result/bind API surface:
  - `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_bind_*`
  - Shared bind helper: `vdbeUnbind`, `bindText`
- Pre-update hook support (`SQLITE_ENABLE_PREUPDATE_HOOK`):
  - `sqlite3VdbePreUpdateHook`, `sqlite3_preupdate_old/new/count/depth/blobwrite`
- Trace SQL expansion (`SQLITE_OMIT_TRACE` gated):
  - `sqlite3VdbeExpandSql`, `findNextHostParameter`
- Execution engine bootstrap and opcode bodies (`vdbe.c`):
  - Helpers like `applyAffinity`, `computeNumericType`, `allocateCursor`, `vdbeColumnFromOverflow`
  - Opcode implementations shown: control flow, arithmetic, comparisons, row/column materialization, transaction/savepoint setup.
- Heavy compile-time branching: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_THREADSAFE`, `SQLITE_ENABLE_API_ARMOR`, etc.

### Dependencies
- Core structs/types: `Vdbe`, `Mem`, `UnpackedRecord`, `KeyInfo`, `VdbeCursor`, `BtCursor`, `Table`, `Column`.
- Subsystems: B-tree/pager/WAL (`sqlite3Btree*`, `sqlite3PagerWalCallback`), mutex/thread safety, collation, serial-type encoding/decoding, VM register machine.
- Error propagation patterns rely on `sqlite3ApiExit`, per-handle error state, and `MEM_*` flag discipline.

### Integration role
This is the execution and API backbone beneath Go’s `mattn/go-sqlite3` binding: C entrypoints exposed via cgo eventually route through these routines for parameter binding, stepping statements, retrieving columns, transaction control, and trace/profiling behavior.

### Risks and sharp edges
- Corruption-sensitive parsing paths (header/serial-type bounds) are complex and easy to regress.
- Subtle sort/null ordering semantics (`KEYINFO_ORDER_DESC`, `KEYINFO_ORDER_BIGNULL`, NaN behavior).
- Memory ownership is delicate (`MEM_Ephem/Dyn/Static`, destructor callbacks, shallow vs deep copy).
- Mutex/state correctness around `step/reset/finalize` and busy/expired statements is critical.
- Behavior changes significantly by compile flags; bugs can hide in rarely built code paths.
- Chunk ends mid-`OP_Transaction` logic, so final schema-change branch handling is only partially visible here.

### Study notes
- Follow end-to-end path: `sqlite3_step` → `sqlite3Step` → `sqlite3VdbeExec`.
- Learn record format coupling: `OP_MakeRecord` (encode) vs `OP_Column` / compare routines (decode/compare).
- Track `Mem.flags` transitions; most correctness/perf decisions hinge on them.
- Use this chunk as the “API + VM core” reference point before digging into later opcode cases and full transaction/schema error recovery flow.
