## CHUNK `sqlite3.c` (bytes 6029312–6291456) — WHERE planner/codegen core

### Purpose
This chunk spans the tail of `wherecode.c`, all of `whereexpr.c` start/middle, and the start of `where.c`. It implements SQLite WHERE-clause planning + VDBE codegen for:
- multi-index `OR` execution,
- outer join (especially RIGHT JOIN) handling,
- term analysis/rewrite into indexable virtual terms,
- loop enumeration/costing (indexes, auto-index, bloom filter, skip-scan, STAT4).

### Important symbols and configuration
- OR-loop codegen: `sqlite3WhereBegin`, `sqlite3WhereEnd`, `OP_RowSetTest`, `OP_OpenEphemeral`, `OP_Gosub`, `OP_Return`, `WHERE_MULTI_OR`, `WHERE_DUPLICATES_OK`.
- RIGHT JOIN path: `sqlite3WhereRightJoinLoop`, `WhereRightJoin`, `OP_Filter`, `OP_Found`, `OP_NullRow`.
- Term analysis core: `exprAnalyze`, `exprAnalyzeOrTerm`, `whereClauseInsert`, `whereCombineDisjuncts`, `whereNthSubterm`.
- Pattern/operator analysis: `isLikeOrGlob`, `sqlite3ExprIsLikeOperator`, `isAuxiliaryVtabOperator`.
- Usage/dependency tracking: `sqlite3WhereExprUsage*`, `exprSelectUsage`, `sqlite3WhereGetMask`.
- Planner/cost core: `whereLoopInsert`, `whereLoopFindLesser`, `whereLoopAddBtree`, `whereLoopAddBtreeIndex`, `whereRangeScanEst`, `whereLoopOutputAdjust`.
- Virtual-table planner plumbing: `allocateIndexInfo`, `vtabBestIndex`, `HiddenIndexInfo`.
- Compile-time feature gates heavily used:
  - `SQLITE_OMIT_OR_OPTIMIZATION`
  - `SQLITE_OMIT_LIKE_OPTIMIZATION`
  - `SQLITE_OMIT_VIRTUALTABLE`
  - `SQLITE_OMIT_AUTOMATIC_INDEX`
  - `SQLITE_ENABLE_STAT4`
  - `SQLITE_ENABLE_STMT_SCANSTATUS`

### Dependencies
- Tight coupling to SQLite AST/planner structs: `Expr`, `WhereTerm`, `WhereClause`, `WhereLoop`, `WhereInfo`, `Index`, `SrcList`, `Table`.
- VDBE opcode layer for emitted bytecode (`sqlite3VdbeAddOp*`, `OP_*`).
- Collation/affinity and expression-compare helpers (`sqlite3ExprCompare*`, `sqlite3IndexAffinityOk`, collseq APIs).
- Virtual table module callbacks (`xBestIndex`, `xFindFunction`).

### Integration role
This is the optimizer “decision + lowering” center:
1. Analyze WHERE expressions into canonical/indexable terms (including virtual child terms).
2. Build alternative loop candidates with estimated costs.
3. Pick/maintain best loops.
4. Emit executable VDBE loops with correctness guards for OR de-duplication and outer-join semantics.
5. Provide metadata paths for scanstatus and vtab planning.

### Risks / subtle points
- Many correctness-sensitive rewrites are guarded by historical bug tags (vector slices, subquery pushdown in OR branches, join-origin flags).
- OR optimization has distinct rowid vs WITHOUT ROWID duplicate-elimination paths; mismatch risks duplicate or missed rows.
- RIGHT/LEFT join term timing is delicate (`EP_OuterON`/`EP_InnerON`, deferred WHERE checks).
- Heuristic costing (`nOut`, truth probabilities, LIKE pattern heuristics, skip-scan thresholds) can cause plan regressions if touched.
- Virtual-term insertion reallocates `WhereClause` storage; stale `WhereTerm*` pointers are unsafe after insert.

### Study notes
- Read flow in this order: `exprAnalyze` → `exprAnalyzeOrTerm` → `whereScanInit/Next` → `whereLoopAddBtree(Index)` → OR/RIGHT JOIN codegen paths.
- Track `wtFlags`, `eOperator`, `prereqAll/prereqRight`, and `wsFlags`; these fields drive both legality and cost.
- For debugging plans, focus on `WHERETRACE` callsites and `sqlite3WhereTermPrint/sqlite3WhereLoopPrint` outputs.
