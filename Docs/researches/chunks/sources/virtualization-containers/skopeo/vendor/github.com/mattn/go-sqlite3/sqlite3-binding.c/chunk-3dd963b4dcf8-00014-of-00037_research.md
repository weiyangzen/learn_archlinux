## CHUNK Research Notes: `sqlite3-binding.c` (partial: `vdbeaux.c` -> `vdbeapi.c` -> `vdbetrace.c` -> start of `vdbe.c`)

**Purpose**
- This chunk covers the core VDBE runtime plumbing: record serialization/deserialization, key comparison, cursor/index helpers, statement lifecycle APIs (`step/reset/finalize`), host parameter binding/result APIs, SQL trace expansion, and the beginning of the opcode interpreter loop.
- It is the bridge between SQLite’s public statement/value APIs and low-level bytecode execution.

**Important symbols/configuration**
- Record/serialization: `sqlite3VdbeSerialGet`, `sqlite3VdbeSerialTypeLen`, `sqlite3SmallTypeSizes`, `serialGet`, `serialGet7`.
- Key compare/unpack: `sqlite3VdbeAllocUnpackedRecord`, `sqlite3VdbeRecordUnpack`, `sqlite3VdbeRecordCompareWithSkip`, `vdbeRecordCompareInt`, `vdbeRecordCompareString`, `sqlite3VdbeFindCompare`.
- Cursor/index helpers: `sqlite3VdbeIdxRowid`, `sqlite3VdbeIdxKeyCompare`, `sqlite3VdbeFindIndexKey`.
- Statement lifecycle/API core: `sqlite3_finalize`, `sqlite3_reset`, `sqlite3_step`, `sqlite3Step`, `vdbeUnbind`, `bindText`, many `sqlite3_bind_*`, `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_column_*`.
- Hooks/specials: `sqlite3VdbePreUpdateHook`, `sqlite3NotPureFunc`, `sqlite3VtabImportErrmsg`, scanstatus APIs, `sqlite3VdbeExpandSql`.
- Compile-time feature gates heavily shape behavior: `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_API_ARMOR`, `SQLITE_OMIT_TRACE`, `SQLITE_ENABLE_NORMALIZE`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_OMIT_UTF16`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_OMIT_FLOATING_POINT`.

**Dependencies**
- B-tree/pager/WAL internals: `sqlite3Btree*`, `sqlite3PagerWalCallback`.
- Memory/value subsystem: `Mem`, `sqlite3VdbeMem*`, `sqlite3Value*`.
- Collation and comparison: `CollSeq`, `sqlite3MemCompare`.
- Connection state + mutex discipline: `sqlite3`, `sqlite3_mutex_enter/leave`.
- Opcode metadata/executor scaffolding: `Op`, `Vdbe`, `sqlite3OpcodeProperty`.

**Integration role**
- `sqlite3_step()` -> `sqlite3Step()` -> `sqlite3VdbeExec()` is the main execution pipeline.
- Bind/result/value/column APIs are thin wrappers around `Mem` operations and VDBE state.
- Record compare helpers are central to index seeks and ordering correctness/performance.
- SQL expansion/trace code integrates debugging/observability without changing execution semantics.

**Risks and sensitive areas**
- Memory ownership is subtle: auxdata destructors, `MEM_Ephem`/`MEM_Static`/`MEM_Dyn`, `xDel` callback contracts.
- Corruption handling relies on strict bounds checks and some deliberate near-overread assumptions (with padding) in hot paths.
- Numeric semantics are nuanced: `MEM_Int` vs `MEM_Real` vs `MEM_IntReal`, NaN treated as NULL in key places.
- Fast-path compare routines depend on structural assumptions (header varint size, field limits); regressions here can silently corrupt ordering behavior.
- Many APIs require strict mutex/state preconditions; misuse paths intentionally return `SQLITE_MISUSE`.

**Study notes**
- Follow control flow in order: `sqlite3_step` -> reprepare loop -> `sqlite3VdbeExec`.
- Learn SQLite record serial-type table first; it unlocks unpack/compare code.
- Compare generic vs optimized compare routines to understand performance tradeoffs.
- Track feature-macro branches before changing behavior; this code is highly configuration-dependent.
- Chunk ends mid-`OP_Column`; remaining opcode semantics are in subsequent chunk(s).
