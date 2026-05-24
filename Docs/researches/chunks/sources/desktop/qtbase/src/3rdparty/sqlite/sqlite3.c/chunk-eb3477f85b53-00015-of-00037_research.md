## CHUNK Notes — `sqlite3.c` (VDBE core + start of incrblob/sorter)
Source: [sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c)

### Purpose
This chunk is the heart of SQLite VM execution (`sqlite3VdbeExec`) across many opcodes: row decoding/encoding, cursor movement, transaction/savepoint control, schema and pager operations, virtual-table dispatch, sorter/ephemeral structures, rowset/filter ops, and aggregate/function execution. It also includes error-exit paths (`abort_due_to_error`) and begins `vdbeblob.c`/`vdbesort.c`.

### Important symbols and behavior
- `OP_Column`: decodes record headers and values with caching (`aType[]`, `aOffset[]`, `nHdrParsed`), supports pseudo-cursors, deferred moveto, overflow-page fetch, and short-cuts for `length()/typeof()` flags.
- `OP_TypeCheck` / `OP_Affinity` / `OP_MakeRecord`: strict typing and record serialization logic (serial types, varint header, null-trim behavior, `MEM_IntReal` handling).
- Seek/scan family: `OP_Seek*`, `OP_Found/NotFound/NoConflict/IfNoHope`, `OP_Idx*`, `OP_DeferredSeek/FinishSeek` manage index/table positioning and IN-early-out optimizations (`seekHit`).
- Data mutation: `OP_Insert`, `OP_Delete`, `OP_IdxInsert`, `OP_IdxDelete`, `OP_RowCell` connect VM registers to btree payload APIs and update/preupdate hooks.
- Cursor lifecycle: `OpenRead/OpenWrite/ReopenIdx/OpenEphemeral/OpenDup/OpenPseudo/SorterOpen/Close/NullRow/Rewind/Next/Prev`.
- Transaction and schema control: `OP_Savepoint`, `OP_AutoCommit`, `OP_Transaction`, `ReadCookie/SetCookie`, `ParseSchema`, `Drop*`, `Destroy/Clear`.
- Function/aggregate runtime: `OP_AggStep/AggFinal/AggValue`, `OP_Function/PureFunc`, subtype ops.
- Error handling funnel: `too_big`, `no_mem`, `abort_due_to_interrupt`, `abort_due_to_error` normalize rc and perform halt/reset side effects.

### Configuration and compile-time gates
Heavy feature gating via:
- `SQLITE_ENABLE_NULL_TRIM`, `SQLITE_ENABLE_COLUMN_USED_MASK`, `SQLITE_ENABLE_CURSOR_HINTS`
- `SQLITE_OMIT_*` families: `VIRTUALTABLE`, `TRIGGER`, `FOREIGN_KEY`, `WAL`, `PRAGMA`, `AUTOVACUUM`, `INCRBLOB`, `INTEGRITY_CHECK`, etc.
- Debug/test code paths: `SQLITE_DEBUG`, `SQLITE_TEST`, `VDBE_PROFILE`, `SQLITE_ENABLE_STMT_SCANSTATUS`.

### Dependencies
- Btree/pager/storage layer: `sqlite3Btree*`, `sqlite3Pager*`, WAL/checkpoint hooks.
- VM runtime structures: `Vdbe`, `VdbeCursor`, `Mem`, `UnpackedRecord`, `Table`, `Index`, `KeyInfo`.
- Extension surfaces: virtual table module callbacks (`xFilter/xNext/xColumn/xUpdate/...`), update hooks, preupdate hooks, trace/progress callbacks.

### Integration role
This is the execution junction where planner-emitted bytecode becomes storage operations and SQL semantics. It enforces runtime typing, transaction boundaries, schema coherency, cursor semantics, and extension callback contracts.

### Risks and edge cases
- Corrupt-record tolerance in `OP_Column` includes historical overread acceptance paths (`aOffset[0]==0`), intentionally permissive but subtle.
- Many invariants are `assert()`-only; release builds rely on generator/runtime discipline.
- Cursor state coupling (`deferredMoveto`, `seekResult`, `cacheStatus`) is fragile under incorrect opcode sequencing.
- Hook paths can alter behavior; incrblob write preupdate path has explicit TODO/commented semantic compromise.
- Schema-change/autocommit transitions can invalidate statements mid-execution (`SQLITE_SCHEMA`, expiry logic).

### Study notes
- Follow these flows first:
  1. `OP_Column` decode/cache/overflow path.
  2. `OP_MakeRecord` serial type and header-size computation.
  3. Seek opcodes + `Idx*` comparisons + `seekHit` optimization.
  4. Mutation ops (`Insert/Delete/IdxInsert/IdxDelete`) with hooks.
  5. Unified error-exit handling.
- `vdbeblob.c` start shows incremental BLOB implemented via a tiny internal VDBE program (`TableLock/OpenRead/NotExists/Column/ResultRow/Halt`) and row reseek (`blobSeekToRow`).
- `vdbesort.c` intro documents sorter architecture: PMA spill/merge, optional worker-thread pipeline, and core structs (`VdbeSorter`, `SortSubtask`, `MergeEngine`, `PmaReader`).
