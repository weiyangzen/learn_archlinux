## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `chunk-0705c8edb70c-00014-of-00037`)

### Purpose in this chunk
This segment is the core bridge between:
1. VDBE internals (`vdbeaux.c`): VM reset/finalize, record serialization/comparison, cursor/rowid helpers.
2. Public statement/value/bind APIs (`vdbeapi.c`): `sqlite3_step/reset/finalize`, `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_bind_*`, metadata accessors.
3. SQL tracing (`vdbetrace.c`): expanded SQL text with bound parameter rendering.
4. Start of VM execution engine (`vdbe.c`): opcode dispatch loop and early opcode handlers.

### Important symbols and configuration
- VM lifecycle/error flow:
  - `sqlite3VdbeReset`, `sqlite3VdbeFinalize`, `sqlite3VdbeTransferError`, `sqlite3VdbeDeleteAuxData`.
  - `sqlite3_finalize`, `sqlite3_reset`, internal `sqlite3Step` + outer `sqlite3_step` reprepare loop.
- Record encoding/decoding and compare:
  - `sqlite3SmallTypeSizes`, `sqlite3VdbeSerialTypeLen`, `sqlite3VdbeSerialGet`.
  - `sqlite3VdbeRecordUnpack`, `sqlite3VdbeRecordCompareWithSkip`, optimized `vdbeRecordCompareInt/String`, selector `sqlite3VdbeFindCompare`.
- Value/type comparison semantics:
  - `sqlite3MemCompare`, `sqlite3BlobCompare`, `sqlite3IntFloatCompare`.
  - NaN handling maps to NULL-like behavior in several paths.
- API surface in this chunk:
  - Value accessors: `sqlite3_value_*`.
  - Result setters: `sqlite3_result_*`.
  - Binding: `vdbeUnbind`, `bindText`, `sqlite3_bind_*`.
  - Column access/name metadata: `sqlite3_column_*`, `columnName`.
- Trace:
  - `sqlite3VdbeExpandSql` tokenizes SQL and substitutes bound values.
- Compile-time gates (heavily shape behavior):
  - `SQLITE_ENABLE_API_ARMOR`, `SQLITE_OMIT_TRACE`, `SQLITE_OMIT_UTF16`,
    `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_STMT_SCANSTATUS`,
    `SQLITE_OMIT_AUTORESET`, `SQLITE_ENABLE_NORMALIZE`, debug/profile/test flags.

### Dependencies
- B-tree/pager layer: `sqlite3Btree*`, payload reads, cursor restore/move checks.
- Memory/value subsystem: `Mem`, `sqlite3VdbeMem*`, `sqlite3Value*`, `sqlite3DbMalloc*`.
- Collation/comparison: `CollSeq`, `xCmp`, sort flags in `KeyInfo`.
- Connection/global state: mutex, error mask/code, WAL callbacks, trace/profile hooks.
- Opcode/program metadata: `VdbeOp`, `opcodes`, `KeyInfo`, `UnpackedRecord`.

### Integration role
This chunk is where SQLite’s bytecode VM behavior is exposed as stable C APIs. Internal execution state, register/memory representation, and on-disk record formats are translated into:
- app-visible step/finalize/reset behavior,
- bind/value/result interfaces,
- deterministic sorting/comparison outcomes,
- traceability (`expanded_sql`, profile/trace hooks).

### Risks and edge cases
- Memory ownership is subtle (`MEM_Ephem`, `MEM_Static`, destructors, auxdata cleanup); misuse can leak or dangle.
- Corruption handling is defensive but complex (header/serial bounds, rowid extraction checks).
- Numeric corner cases: int/real coercion, overflow fallback to float math, NaN semantics.
- Behavior changes via compile flags (`OMIT_AUTORESET`, API armor, UTF16/trace omission) can affect compatibility and diagnostics.
- Optimized compare fast paths rely on strict preconditions (`nAllField`, header-size assumptions).

### Study notes
- Read in this order for clarity: lifecycle (`Reset/Finalize/Step`) -> record codec/compare -> bind/value/result APIs -> trace expansion -> opcode loop entry.
- Track `Mem.flags` transitions carefully; most correctness/perf tradeoffs live there.
- For debugging behavior mismatches, compare fast-path record compare (`vdbeRecordCompareInt/String`) against generic `sqlite3VdbeRecordCompareWithSkip` logic.
