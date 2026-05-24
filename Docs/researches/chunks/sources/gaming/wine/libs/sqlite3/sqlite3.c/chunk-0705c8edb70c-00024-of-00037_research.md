## Chunk `chunk-0705c8edb70c-00024-of-00037` — `sources/gaming/wine/libs/sqlite3/sqlite3.c`

### Purpose
This chunk covers core SQLite WHERE-planner internals across amalgamated `wherecode.c`, `whereexpr.c`, and early `where.c`: it transforms WHERE expressions into planner terms, derives virtual constraints, chooses/indexes loop strategies, and emits VDBE bytecode for execution (including OR plans, outer joins, virtual tables, auto-index, and cost estimation).

### Important symbols and configuration
- OR-loop codegen and dedup:
  - `sqlite3WhereBegin()` recursion for `MULTI-INDEX OR`
  - Row dedup via `OP_RowSetTest` / `OP_Found` + temp PK records
  - Covering-index candidate tracking (`pCov`) across OR branches
- Outer/right join handling:
  - `sqlite3WhereRightJoinLoop()`
  - deferred WHERE checks for outer joins (`tag-20220513a`)
  - right-join match tracking using `iMatch` + Bloom-like filter registers
- Term analysis pipeline:
  - `whereClauseInsert()`, `exprAnalyze()`, `exprAnalyzeOrTerm()`
  - `allowedOp()`, `operatorMask()`, `exprCommute()`
  - virtual term generation: BETWEEN expansion, OR→IN rewrite, vector-slice terms, LIKE range terms, vtab AUX terms
- LIKE/GLOB optimization:
  - `isLikeOrGlob()` with wildcard/prefix checks, affinity/collation safety checks
- Virtual table constraint plumbing:
  - `isAuxiliaryVtabOperator()`
  - `allocateIndexInfo()`, `vtabBestIndex()`, `freeIndexInfo()`
- Planner/cost internals:
  - `whereScanInit()/whereScanNext()` term scanning with transitive equivalence
  - `whereLoopInsert()`, subset cost adjustment, skip-scan logic
  - `whereRangeScanEst()`, STAT4 helpers (`whereKeyStats`, `whereEqualScanEst`, `whereInScanEst`)
- Build flags and feature gates heavily shape behavior:
  - `SQLITE_OMIT_OR_OPTIMIZATION`, `SQLITE_OMIT_LIKE_OPTIMIZATION`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_AUTOMATIC_INDEX`
  - `SQLITE_ENABLE_STAT4`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `WHERETRACE_ENABLED`

### Dependencies
- Core structs/modules: `Parse`, `Expr`, `WhereClause`, `WhereTerm`, `WhereLoop`, `WhereInfo`, `SrcList`, `Index`, `Table`, `Vdbe`
- VDBE opcode layer for execution plans (`OP_Gosub`, `OP_Return`, `OP_FilterAdd`, `OP_IdxInsert`, etc.)
- Virtual table API (`sqlite3_index_info`, `xBestIndex`)
- Stats/collation/affinity helpers (`sqlite_stat1/stat4`, collseq resolution, affinity compatibility checks)

### Integration role
This is the planner’s bridge between SQL semantics and executable loops:
- `whereexpr` phase annotates and expands predicates into indexable/searchable terms.
- `where` phase enumerates loop candidates and costs (btree, vtab, auto-index, skip-scan).
- `wherecode` phase emits actual bytecode loops, join-control flow, dedup, and deferred checks.

### Risks and correctness sensitivities
- Outer join predicate placement is fragile; mis-tagging `EP_OuterON/EP_InnerON` can change query semantics.
- OR pushdown has explicit safety exclusions (vector slices, subqueries) to avoid wrong-code paths.
- Vector comparison decomposition (`TERM_SLICE`, `WO_ROWVAL`) requires careful child/parent term bookkeeping.
- Virtual table `xBestIndex` contract validation is strict; malformed `argvIndex/omit` responses trigger planner errors.
- Cost heuristics (auto-index, skip-scan, range selectivity) are approximate; plan quality can vary with stats quality.

### Study notes
- Read flow in this order: `exprAnalyze*` → `whereScan*`/`sqlite3WhereFindTerm` → `whereLoopAddBtree*` → OR/right-join codegen.
- Track term flags closely (`TERM_VIRTUAL`, `TERM_CODED`, `TERM_SLICE`, `TERM_COPIED`, `TERM_VARSELECT`)—many branches depend on them.
- Watch historical bug tags/comments in-place; they explain why certain “obvious” rewrites are intentionally disabled.
