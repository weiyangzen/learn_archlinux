## Chunk Research Notes (`sqlite3.c`, partial amalgamation slice)

### 1) `vdbesort.c` (tail): external sorter, PMA I/O, merge tree, threading
- **Purpose**: Implements VDBE sorter lifecycle for `ORDER BY`, `DISTINCT`, index creation paths, including in-memory sort, PMA spill files, multi-way merge, and optional worker-thread parallelism.
- **Important symbols/config**
  - Reader/writer path: `vdbePmaReadVarint`, `vdbePmaReaderSeek/Next/Init`, `vdbePmaWriterInit/WriteBlob/WriteVarint/Finish`.
  - Sort/compare path: `vdbeSorterCompare*` (`Text`, `Int`, generic), `vdbeSorterSort`, `vdbeSorterMerge`.
  - Threading: `vdbeSorterCreateThread`, `vdbeSorterJoinThread`, `vdbeSorterJoinAll`, `vdbeSorterFlushPMA`.
  - Merge engine/incremental merge: `vdbeMergeEngineNew/Init/Step`, `vdbeIncrMergerNew`, `vdbeIncrPopulate`, `vdbeIncrSwap`.
  - Public cursor API: `sqlite3VdbeSorterInit/Write/Rewind/Next/Rowkey/Compare/Reset/Close`.
  - Compile-time/runtime controls: `SQLITE_MAX_WORKER_THREADS`, `SQLITE_MAX_MMAP_SIZE`, `db->nMaxSorterMmap`, `SQLITE_LIMIT_WORKER_THREADS`, `sqlite3GlobalConfig.szPma`.
- **Dependencies**
  - VFS/file APIs (`sqlite3OsRead/Write/Fetch/Unfetch/OpenMalloc`), varint/record codecs (`sqlite3GetVarint`, `sqlite3VdbeRecordUnpack/Compare`), thread APIs (`sqlite3ThreadCreate/Join`), btree page size.
- **Integration role**
  - Bridges execution engine tuple production (`SorterWrite`) to sorted consumption (`SorterRewind/Next`) with fallback from memory-only to PMA-backed external merge.
- **Risks**
  - Complex ownership/state transitions between main thread and worker tasks; correctness depends on strict join/swap ordering.
  - PMA boundaries/varint lengths are fragile under corruption or partial I/O.
  - Optimized comparator fast paths assume strict key layout invariants.
- **Study notes**
  - Follow flow: `Init -> Write -> FlushPMA -> Rewind -> SetupMerge -> Next`.
  - Track `pSorter->bUsePMA`, `bUseThreads`, `nPMA`, `iEof`, `mxPmaSize` as core state.

---

### 2) `vdbevtab.c`: bytecode/tables_used virtual tables
- **Purpose**: Optional introspection virtual tables `bytecode()` and `tables_used()` over a prepared statement’s VDBE program.
- **Important symbols/config**
  - VT module methods: `bytecodevtabConnect/Open/Filter/Next/Column/BestIndex/...`.
  - Registration: `sqlite3VdbeBytecodeVtabInit`.
  - Gating macros: `SQLITE_ENABLE_BYTECODE_VTAB`, `!SQLITE_OMIT_VIRTUALTABLE`, optional `SQLITE_ENABLE_STMT_SCANSTATUS`.
- **Dependencies**
  - VDBE internals (`sqlite3VdbeNextOpcode`, `sqlite3OpcodeName`, `sqlite3VdbeDisplayP4`), schema hash tables for table/index lookup.
- **Integration role**
  - Diagnostic tooling surface for explainability/profiling, not query execution semantics.
- **Risks**
  - Uses statement pointer input path (`stmt-pointer`) and dynamically prepared SQL path; lifetime/finalization correctness is critical.
  - `tables_used` name resolution scans schema hash tables each row; potential overhead on large schemas.
- **Study notes**
  - `xBestIndex` enforces required hidden `stmt` constraint; `idxNum` toggles subprogram visibility.

---

### 3) `memjournal.c`: in-memory rollback journal with spill-to-disk
- **Purpose**: `sqlite3_file` implementation buffering journal writes in chunked memory, optionally spilling to real VFS file.
- **Important symbols/config**
  - Core structs: `MemJournal`, `FileChunk`, `FilePoint`.
  - I/O methods: `memjrnlRead/Write/Truncate/Close/FileSize/Sync`.
  - Spill transition: `memjrnlCreateFile`.
  - Public API: `sqlite3JournalOpen`, `sqlite3MemJournalOpen`, `sqlite3JournalCreate`, `sqlite3JournalIsInMemory`, `sqlite3JournalSize`.
  - Config behavior via `nSpill` (`0` always file, `<0` always memory, `>0` memory then spill).
- **Dependencies**
  - Underlying VFS operations (`sqlite3OsOpen/Write/Close`), SQLite allocators.
- **Integration role**
  - Transaction/journal subsystem optimization to reduce temp file churn for small journals.
- **Risks**
  - Cursor math (`readpoint`/`endpoint`, chunk offsets) is sensitive; bugs can cause short-read/corruption behavior.
  - Spill transition must preserve rollback safety on write failure (copy-restore path handles this).
- **Study notes**
  - Validate append-only assumptions and atomic-write exception paths around first 28 bytes.

---

### 4) `walker.c`: generic AST traversal utilities
- **Purpose**: Central tree-walk engine for `Expr`, `ExprList`, `Select`, window clauses, and FROM-subqueries.
- **Important symbols/config**
  - Core walkers: `sqlite3WalkExprNN`, `sqlite3WalkExprList`, `sqlite3WalkSelectExpr`, `sqlite3WalkSelectFrom`, `sqlite3WalkSelect`.
  - Callback protocol uses `WRC_Continue/Prune/Abort`.
  - Window support under `!SQLITE_OMIT_WINDOWFUNC`.
- **Dependencies**
  - Parser tree structures (`Expr`, `Select`, `SrcList`, `Window`), callback function pointers in `Walker`.
- **Integration role**
  - Shared traversal substrate used heavily by resolver, semantic checks, rewrites.
- **Risks**
  - Callback misuse can silently skip required branches; pruning semantics must be respected.
- **Study notes**
  - Understand traversal order (preorder on expr nodes) and compound-select iteration via `pPrior`.

---

### 5) `resolve.c`: name resolution + semantic validity checks
- **Purpose**: Resolves identifiers/functions/aliases across scopes; enforces context rules (aggregates, windows, generated columns, partial indexes, etc.).
- **Important symbols/config**
  - Core resolver: `lookupName`, `resolveExprStep`, `resolveSelectStep`.
  - Entry points: `sqlite3ResolveExprNames`, `sqlite3ResolveExprListNames`, `sqlite3ResolveSelectNames`, `sqlite3ResolveSelfReference`.
  - Alias/order/group handling: `resolveAlias`, `resolveOrderGroupBy`, `resolveCompoundOrderBy`.
  - Behavior flags: `NameContext.ncFlags` (`NC_AllowAgg`, `NC_GenCol`, `NC_IdxExpr`, `NC_IsCheck`, `NC_UEList`, etc.).
  - Special cases: trigger `old/new`, UPSERT `excluded`, rowid logic, double-quoted string fallback.
- **Dependencies**
  - Walker framework, schema/catalog structures, function registry/auth hooks, expression comparison utilities.
- **Integration role**
  - Converts parsed syntax trees into semantically bound IR (`TK_COLUMN`, `TK_AGG_FUNCTION`, etc.) before planning/codegen.
- **Risks**
  - High-complexity ambiguity paths (`USING`, FULL/RIGHT JOIN coalesce synthesis).
  - Legacy DQS behavior can mask typos by converting unknown identifiers to string literals.
- **Study notes**
  - Track `nRef` propagation and correlation detection in nested contexts; many planner decisions depend on it.

---

### 6) `expr.c` (beginning): expression typing/collation/vector ops/duplication
- **Purpose**: Expression utility and codegen support: affinity/type inference, collation resolution, vector comparison codegen, expression creation/deletion/duplication.
- **Important symbols/config**
  - Affinity/collation/type: `sqlite3ExprAffinity`, `sqlite3ExprDataType`, `sqlite3ExprCollSeq`, `sqlite3BinaryCompareCollSeq`.
  - Comparison codegen: `codeCompare`, `codeVectorCompare`, `sqlite3IndexAffinityOk`.
  - Constructors/lifecycle: `sqlite3ExprAlloc`, `sqlite3ExprInt32`, `sqlite3PExpr`, `sqlite3ExprDelete`.
  - Copying/compression: `sqlite3ExprDup`, `sqlite3ExprListDup`, `sqlite3SelectDup`, reduced-expression sizing helpers.
  - Depth checks gated by `SQLITE_MAX_EXPR_DEPTH`.
- **Dependencies**
  - VDBE op emission, parser limits, tokenizer/token utilities, select/src/id duplication, window/select helpers.
- **Integration role**
  - Foundation layer used by parser, resolver, optimizer, and VDBE codegen for almost all expression handling.
- **Risks**
  - Ownership/aliasing in dup/delete paths (`TK_SELECT_COLUMN` shared pointers) is subtle.
  - Reduced-expression representation depends on strict flag invariants (`EP_Reduced`, `EP_TokenOnly`, `EP_Static`).
- **Study notes**
  - Good audit targets: expression duplication semantics, vector compare null behavior, collation precedence rules.
