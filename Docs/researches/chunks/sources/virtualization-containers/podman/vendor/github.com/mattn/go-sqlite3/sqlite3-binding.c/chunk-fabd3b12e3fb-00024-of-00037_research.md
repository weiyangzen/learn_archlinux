## CHUNK Notes: `sqlite3-binding.c` (wherecode/whereexpr/where.c slice)

**Purpose**
This chunk covers a core path of SQLite query planning/execution for `WHERE` processing:
- Finishing loop codegen for OR-optimized scans and outer joins (`wherecode.c` tail).
- Expression-term analysis and rewriting into index-usable forms (`whereexpr.c`).
- Core planner loop/cost machinery and index/virtual-table integration (`where.c` start/middle).

**Important symbols and behavior**
- OR-loop codegen: duplicate elimination via `RowSet` (`OP_RowSetTest`) or ephemeral PK index for `WITHOUT ROWID` tables (`OP_OpenEphemeral`, `OP_Found`, `OP_IdxInsert`), then `OP_Gosub` into shared loop body.
- `sqlite3WhereRightJoinLoop()`: builds unmatched-row pass for RIGHT JOIN using match index + bloom-like filter (`OP_Filter`/`OP_FilterAdd`) and nulling prior loop cursors.
- Term construction/analysis:
  - `whereClauseInsert()`, `exprAnalyze()`, `exprAnalyzeOrTerm()`, `whereCombineDisjuncts()`.
  - Rewrites include OR→IN conversion, BETWEEN decomposition, vector-comparison slicing, LIKE range constraints, NOT NULL virtual constraints.
  - Tracks dependencies with `prereqAll/prereqRight`, term lineage with parent/child flags (`TERM_VIRTUAL`, `TERM_DYNAMIC`, `TERM_COPIED`, etc.).
- Planner internals:
  - `whereScanInit()/whereScanNext()` term scanner with transitive equivalence (`WO_EQUIV`).
  - Loop management and dominance pruning: `whereLoopInsert()`, `whereLoopFindLesser()`, `whereLoopAdjustCost()`.
  - B-tree path enumeration: `whereLoopAddBtree()`, `whereLoopAddBtreeIndex()`, range/equality estimates.
  - Automatic index construction: `constructAutomaticIndex()` with optional bloom filter setup.
  - Virtual-table prep structures: `HiddenIndexInfo`, `allocateIndexInfo()`, `vtabBestIndex()`.

**Configuration/compile-time switches seen**
`SQLITE_OMIT_OR_OPTIMIZATION`, `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_LIKE_OPTIMIZATION`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_AUTOMATIC_INDEX`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_ENABLE_STAT4`, `SQLITE_ENABLE_COSTMULT`, `WHERETRACE_ENABLED`, bloom/skip-scan/transitive optimizations.

**Dependencies**
Heavy coupling to parser/planner/VDBE internals:
`Parse`, `Expr`, `WhereClause`, `WhereTerm`, `WhereLoop`, `WhereInfo`, `Index`, `SrcList`, VDBE op emitters, collation/affinity helpers, and vtab module callbacks (`xBestIndex`, `xFindFunction`).

**Integration role**
This is the optimizer’s transformation and loop-selection engine between SQL AST and executable bytecode:
1. Normalize/split/analyze terms.
2. Generate candidate loops (table/index/auto-index/vtab).
3. Cost and prune plans.
4. Emit VDBE control flow for chosen loop strategy, including join semantics and duplicate handling.

**Risks and sharp edges**
- Join correctness is fragile (LEFT/RIGHT/ON-term timing, `EP_OuterON/EP_InnerON`, deferred WHERE checks).
- Rewrites rely on strict affinity/collation checks; mistakes can change semantics.
- Memory ownership is intricate (`TERM_DYNAMIC` and nested OR/AND info cleanup).
- Heuristic costing (LIKE pattern length, skip-scan thresholds, auto-index penalties) can cause plan instability/regressions.
- Vector and subquery-related exclusions (notably push-down restrictions) indicate prior correctness bugs.

**Study notes**
- Trace `exprAnalyze()` term lifecycle end-to-end; most later planner behavior depends on its flags/fields.
- Follow one OR query path from `exprAnalyzeOrTerm()` to OR loop bytecode emission to understand duplicate suppression.
- Compare rowid vs `WITHOUT ROWID` handling in OR and RIGHT JOIN paths.
- For performance work, inspect `whereLoopAddBtreeIndex()` + `whereLoopOutputAdjust()` + STAT4 branches together (cost model is distributed).
