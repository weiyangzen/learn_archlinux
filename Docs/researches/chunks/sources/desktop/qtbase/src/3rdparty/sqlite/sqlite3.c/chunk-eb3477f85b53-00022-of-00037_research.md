## Chunk Notes: `sqlite3.c` (bytes `5505024-5767168`)

### Purpose in this chunk
This slice covers core `SELECT` planning/codegen internals (`select.c` tail), then starts `table.c` (`sqlite3_get_table`) and `trigger.c` setup/management code. The dominant theme is query rewriting + VM bytecode generation for correctness/performance.

### Important symbols and logic
- `generateOutputSubroutine(...)`
  - Emits VDBE output paths for coroutine-fed rows (`SRT_*` targets).
  - Handles duplicate suppression (`regPrev` + `KeyInfo`), `OFFSET`, `LIMIT`, and destination-specific opcodes (`ResultRow`, `Insert`, `IdxInsert`, `Yield`, etc.).
- `multiSelectByMerge(...)`
  - Implements merge-based execution for compound selects with `ORDER BY`.
  - Builds two coroutines (left/right arms) and control subroutines (`outA/outB`, `EofA/EofB`, `AltB/AeqB/AgtB`).
  - Uses `OP_Compare` + permutation/keyinfo for merge decisions and duplicate elimination for non-`UNION ALL`.
- Subquery flattening and expression substitution:
  - `SubstContext`, `substExpr*`, `flattenSubquery(...)`.
  - Enforces many semantic restrictions (joins, LIMIT/OFFSET, DISTINCT, window funcs, recursive CTE, UNION ALL-only cases, affinity compatibility, RIGHT/FULL join safety).
  - Handles outer-join nullability via `TK_IF_NULL_ROW` wrapping.
- Cursor/column rewrites:
  - `recomputeColumnsUsed*`, `srclistRenumberCursors`, `renumberCursors*`.
  - Keeps cursor IDs and column-usage masks consistent after rewrites/flattening.
- Predicate/constant optimizations:
  - `WhereConst` + `propagateConstants(...)` for `COLUMN=CONSTANT` propagation with affinity/collation safeguards.
  - `pushDownWhereTerms(...)` duplicates eligible outer WHERE terms into subqueries under strict safety rules.
  - `disableUnusedSubqueryResultColumns(...)` NULLs dead subquery output columns.
- `SELECT` expansion/prep/codegen pipeline:
  - `selectExpander`, `sqlite3SelectExpand`, `sqlite3SelectPrep`, `sqlite3Select`.
  - Includes star expansion, CTE resolution, ORDER BY pruning, EXISTS→JOIN rewrite, join-strength reduction, DISTINCT/GROUP rewrites, aggregate/min-max/count fast paths, coroutine/materialization decisions.
- Aggregate machinery:
  - `analyzeAggFuncArgs`, `assignAggregateRegisters`, `resetAccumulator`, `updateAccumulator`, `finalizeAggFunctions`.
  - Supports DISTINCT aggregates and ORDER BY aggregates via ephemeral B-trees.
- Additional file starts:
  - `table.c`: `sqlite3_get_table`, `sqlite3_free_table`, callback collector `sqlite3_get_table_cb`.
  - `trigger.c`: trigger creation/deletion/listing and trigger-step builders (`sqlite3BeginTrigger`, `sqlite3FinishTrigger`, `sqlite3Trigger*Step`, `sqlite3DropTrigger*`, etc.).

### Key configuration / compile-time gates
Frequent behavior gating via:
- `SQLITE_OMIT_COMPOUND_SELECT`, `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_CTE`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_GET_TABLE`.
- Feature/optimizer toggles: `SQLITE_BalancedMerge`, `SQLITE_QueryFlattener`, `SQLITE_PushDown`, `SQLITE_PropagateConst`, `SQLITE_CountOfView`, `SQLITE_Coroutines`, `SQLITE_GroupByOrder`, `SQLITE_MinMaxOpt`, `SQLITE_OmitOrderBy`, etc.
- Optional behaviors: `SQLITE_ALLOW_ROWID_IN_VIEW`, debug/trace macros (`TREETRACE_ENABLED`, `SQLITE_DEBUG`).

### Dependencies and integration role
- Heavy dependency on VDBE opcode emission (`sqlite3VdbeAddOp*`, `OP_*`) and planner APIs (`sqlite3WhereBegin/End`).
- Deep AST walking/rewrite integration (`Walker`, `Expr`, `Select`, `SrcList`, `ExprList`).
- Tied to auth/schema/cleanup systems (`sqlite3AuthCheck`, parser cleanup hooks).
- This chunk is central to how SQL text becomes executable bytecode with semantic-preserving optimizations.

### Risks and sensitive areas
- High semantic risk around join rewrites (LEFT/RIGHT/FULL), ON-clause movement, and flattening restrictions.
- Affinity/collation-sensitive transforms (constant propagation, compound merge ordering).
- Recursive CTE and cursor renumbering correctness is subtle.
- Memory ownership is complex (dup/free/cleanup queues); OOM paths are pervasive and must remain balanced.
- `sqlite3_get_table` API uses large in-memory accumulation and strict shape consistency across callback rows.

### Study notes
- Follow `sqlite3Select()` tags (`tag-select-0100` ... `1000`) as the control map.
- For compound queries, trace `multiSelectByMerge()` + `generateOutputSubroutine()` together with emitted `OP_Yield/OP_Gosub/OP_Compare`.
- For flattening/pushdown, read restrictions first, then corresponding guard code blocks.
- Cross-check affinity/collation safety comments; they explain why some “obvious” rewrites are intentionally avoided.
