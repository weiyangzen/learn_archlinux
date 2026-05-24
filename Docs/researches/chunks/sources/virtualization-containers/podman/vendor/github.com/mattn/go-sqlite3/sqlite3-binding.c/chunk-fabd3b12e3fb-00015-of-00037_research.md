## `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `00015/00037`)

### Purpose
This chunk is the core of SQLite’s VDBE execution engine plus the start of incremental BLOB and sorter subsystems (amalgamated into `sqlite3-binding.c`). It covers:
- Record decode/encode (`OP_Column`, `OP_MakeRecord`)
- Type/affinity enforcement (`OP_TypeCheck`, `OP_Affinity`)
- Cursor lifecycle and navigation (`Open*`, `Seek*`, `Found/NotFound`, `Next/Prev`, `Rowid/RowData`)
- DML/DDL bytecode (`Insert/Delete/Idx*`, `CreateBtree`, `Destroy/Clear`)
- Transaction/schema/meta operations (`Savepoint`, `AutoCommit`, `Transaction`, `ReadCookie/SetCookie`, `ParseSchema`)
- Trigger/aggregate/function execution (`Program`, `AggStep/AggFinal`, `Function/PureFunc`)
- Virtual table opcodes (`VOpen/VFilter/VColumn/VUpdate/...`)
- VM error exit path (`abort_due_to_error`, `vdbe_return`)
- Incremental blob API implementation (`sqlite3_blob_open/read/write/reopen`)
- Sorter architecture scaffolding (`VdbeSorter`, PMA readers/writers, merge model)

### Important symbols and configuration
- Key runtime structs: `VdbeCursor`, `Mem`, `Table`, `Column`, `BtCursor`, `Incrblob`, `VdbeSorter`, `MergeEngine`, `PmaReader`, `SortSubtask`.
- Critical opcode families:
  - Data format: `OP_Column`, `OP_MakeRecord`
  - Seek/match: `OP_Seek*`, `OP_Idx*`, `OP_Found`, `OP_NotFound`, `OP_IfNoHope`
  - Writes: `OP_Insert`, `OP_Delete`, `OP_IdxInsert`, `OP_IdxDelete`
  - Transactional: `OP_Savepoint`, `OP_AutoCommit`, `OP_Transaction`
  - VTAB: `OP_VFilter`, `OP_VColumn`, `OP_VUpdate`
- Compile-time feature gates heavily shape behavior:
  - `SQLITE_ENABLE_NULL_TRIM`, `SQLITE_OMIT_*` families
  - `SQLITE_ENABLE_PREUPDATE_HOOK`
  - `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_WAL`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_FOREIGN_KEY`
  - `SQLITE_ENABLE_CURSOR_HINTS`, debug/test conditionals
- Important constants/flags:
  - `OPFLAG_*` (e.g., `SEEKEQ`, `USESEEKRESULT`, `NOCHNG`, `PREFORMAT`, `SAVEPOSITION`)
  - Cursor/cache state markers (`deferredMoveto`, `cacheStatus`, `nullRow`, `seekResult`)

### Dependencies and integration role
- Deep dependency on btree/pager/vfs layers (`sqlite3Btree*`, `sqlite3Pager*`, `sqlite3Os*`).
- Depends on schema/parser machinery (`sqlite3InitOne`, `sqlite3LocateTable`, `sqlite3VdbeCreate`).
- Integrates with hooks/callback surfaces (`xUpdateCallback`, preupdate, vtab module methods).
- Blob API (`vdbeblob.c`) reuses VDBE bytecode execution for safe row targeting/locking instead of duplicating btree logic.
- Sorter module (`vdbesort.c`) provides scalable ORDER BY / CREATE INDEX external merge sort with optional worker-thread parallelism.

### Risks and sharp edges
- Very stateful cursor/cache logic; correctness depends on invariants like `deferredMoveto`, `seekOp`, `cacheStatus`.
- Corruption-handling paths intentionally tolerate some malformed record-header cases for legacy compatibility.
- Many behavior branches are compile-time gated; distro build options can materially change semantics/perf.
- Error unwinding is centralized but complex; hook/trigger/vtab callbacks can introduce subtle re-entrancy and failure modes.
- Blob write safety constraints (indexed/FK/generated/virtual/table-without-rowid restrictions) are critical to avoid integrity violations.

### Study notes
- Read this chunk by opcode families, not linearly.
- Track `Mem.flags` transitions (`MEM_Int`, `MEM_Real`, `MEM_IntReal`, `MEM_Null`, `MEM_Zero`) to understand type behavior.
- Follow one end-to-end path: `OP_MakeRecord` -> `OP_Insert` -> `OP_Seek*`/`OP_Column`.
- For blob internals, focus on `blobSeekToRow()` + generated mini-VDBE program (`TableLock/OpenRead/NotExists/Column/ResultRow`).
- For sorting, keep mental model of PMA spill/merge and `MergeEngine` tournament-tree comparisons.
