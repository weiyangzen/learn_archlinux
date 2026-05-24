## Chunk `chunk-fac3f7ceeb0b-00024-of-00036` (`sqlite3-binding.c`)

### Purpose
This chunk spans the end of SQLite `whereexpr.c` and early/mid `where.c` logic inside the amalgamation. It covers:
- WHERE-term analysis and rewrite (`exprAnalyze`) to derive indexable constraints and virtual terms.
- Expression/table-usage masking (`sqlite3WhereExprUsage*`) for dependency tracking.
- Conversion of parsed WHERE terms into candidate access paths (`WhereLoop`) for b-tree tables and virtual tables.
- Cost/selectivity estimation (including `STAT4`) and path pruning/selection in the planner.

### Important symbols and configuration
- Core analyzers: `exprSelectUsage`, `exprMightBeIndexed*`, `exprAnalyze`, `sqlite3WhereExprAnalyze`.
- WHERE-clause structures: `WhereClause`, `WhereTerm`, `WhereMaskSet`.
- Loop/path planner: `whereLoopAddBtree*`, `whereLoopAddVirtual*`, `whereLoopAddOr`, `wherePathSolver`.
- Cost helpers: `whereRangeScanEst`, `whereEqualScanEst`, `whereInScanEst`, `whereSortingCost`.
- Virtual table bridge: `allocateIndexInfo`, `vtabBestIndex`, `sqlite3_vtab_collation`, `sqlite3_vtab_in`, `sqlite3_vtab_rhs_value`.
- Compile-time/feature gates seen here:
  - `SQLITE_OMIT_*` (BETWEEN/LIKE/OR/VIRTUALTABLE/AUTOMATIC_INDEX/WINDOWFUNC)
  - `SQLITE_ENABLE_STAT4`
  - `SQLITE_ENABLE_STMT_SCANSTATUS`
  - `SQLITE_BloomFilter`, `SQLITE_BloomPulldown`, `SQLITE_SkipScan`, `SQLITE_StarQuery`, `SQLITE_OrderByIdxJoin`
  - tracing/debug blocks (`WHERETRACE_ENABLED`, `SQLITE_DEBUG`).

### Dependencies and integration role
- Integrates parser AST (`Expr`, `Select`, `ExprList`) with planner internals (`WhereInfo`, `WhereLoop`, `WherePath`).
- Emits metadata that later drives VDBE codegen (`OP_OpenAutoindex`, `OP_FilterAdd`, `OP_IdxInsert`, `OP_Copy` rewrites, etc.).
- Enforces join semantics correctness (LEFT/RIGHT join ON-term restrictions) while still extracting optimizable predicates.
- Connects core planner with virtual table API (`xBestIndex`) including LIMIT/OFFSET/order propagation.

### Risks and sensitive areas
- Correctness risk around outer-join constraints (`EP_OuterON`/`EP_InnerON`) and term commutation/virtualization.
- Heuristic-heavy costing (auto-index, skip-scan, bloom filter, star-query adjustments) can regress plan quality on edge workloads.
- Virtual table planning contract is brittle: malformed `xBestIndex` outputs trigger planner errors; IN/LIMIT interactions require retries.
- Memory-lifecycle complexity (`TERM_DYNAMIC`, `whereLoopXfer`, `freeIndexInfo`, parser cleanup callbacks) is easy to break in refactors.
- Behavior diverges significantly by compile-time flags, complicating reproducibility across builds.

### Study notes
- Read flow in this order: `exprAnalyze` → `sqlite3WhereExprAnalyze` → `whereLoopAddBtree/Virtual/Or` → `wherePathSolver`.
- Track invariants in comments/tags (e.g., `tag-20220128a`, `tag-20230504-1`, join compatibility notes) because many rewrites depend on them.
- For performance investigations, focus first on `whereRangeScanEst`/`STAT4` paths and `whereLoopInsert` pruning decisions.
- For vtab issues, inspect `allocateIndexInfo` term mapping and `whereLoopAddVirtualOne` constraint usability/omit handling.
