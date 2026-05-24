## Chunk Notes: `sqlite3-binding.c` (partial amalgamation: `select.c` → `table.c` → `trigger.c` → `update.c`)

### Purpose
This chunk is a core planner/codegen region for `SELECT`, plus adjacent utility/API modules:
- Late-stage `SELECT` rewrites and optimizer passes (constant propagation, push-down, aggregate/min-max/count shortcuts, EXISTS-to-JOIN, coroutine/materialization decisions).
- Full `sqlite3Select()` pipeline orchestration (prep, rewrite, WHERE planning, aggregate codegen, sort/distinct handling, VDBE emission).
- Legacy result API wrappers (`sqlite3_get_table`/`sqlite3_free_table`).
- Trigger construction, validation, storage, and row-trigger bytecode generation.
- Beginning of `UPDATE` planning/codegen (column mapping, trigger/FK/index impact analysis).

### Important Symbols / Configuration
- Optimizer transforms:
  - `propagateConstants()`, `propagateConstantExprRewrite*()`
  - `pushDownWhereTerms()`, `pushDownWindowCheck()`
  - `disableUnusedSubqueryResultColumns()`
  - `countOfViewOptimization()`, `existsToJoin()`, `havingToWhere()`
- Select expansion/prep:
  - `convertCompoundSelectToSubquery()`, `selectExpander()`, `sqlite3SelectExpand()`, `sqlite3SelectPrep()`
  - CTE resolution: `searchWith()`, `resolveFromTermToCte()`, `sqlite3WithPush()`
- Aggregate path:
  - `minMaxQuery()`, `isSimpleCount()`
  - `analyzeAggFuncArgs()`, `updateAccumulator()`, `finalizeAggFunctions()`
- Trigger path:
  - `sqlite3BeginTrigger()`, `sqlite3FinishTrigger()`, `sqlite3CodeRowTrigger*()`, `getRowTrigger()`
- Update path:
  - `sqlite3Update()` setup, `updateFromSelect()`, index-change detectors
- Compile-time gates heavily shape behavior:
  - `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_OMIT_CTE`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_GET_TABLE`, `SQLITE_OMIT_VIRTUALTABLE`
  - `SQLITE_ALLOW_ROWID_IN_VIEW`, `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`
- Runtime optimizer toggles via `OptimizationEnabled/Disabled(...)` and `SQLITE_*` flags (e.g., `SQLITE_PropagateConst`, `SQLITE_PushDown`, `SQLITE_CountOfView`, `SQLITE_Coroutines`).

### Dependencies and Integration Role
- Deeply coupled to parser/analyzer structures: `Parse`, `Select`, `Expr`, `SrcList`, `AggInfo`, `Trigger`, `Table`, `Index`.
- Emits VM ops through VDBE APIs (`sqlite3VdbeAddOp*`) and delegates planning to `sqlite3WhereBegin/End`.
- This region is the bridge between SQL AST and executable bytecode:
  - Rewrites AST for legality/performance.
  - Preserves semantic edge-cases (affinity/collation/join-side correctness).
  - Chooses execution strategy (flatten, materialize, coroutine, one-pass/multi-pass loops).

### Risks / Correctness Hotspots
- Affinity/collation-sensitive rewrites:
  - Constant propagation avoids unsafe substitutions (`EP_FixedCol`, blob/text affinity guards).
  - Compound `ORDER BY ... COLLATE` rewrite prevents merge-sort collation mismatch bugs.
- Join semantics:
  - ON-clause right-reference checks (`sqlite3SelectCheckOnClauses`) guard invalid cross-side references.
  - Push-down has many explicit restrictions to prevent LEFT/RIGHT/FULL join regressions.
- Window and recursive CTE constraints:
  - Push-down blocked for unsafe window-partition or recursive contexts.
- Trigger side-effects:
  - BEFORE triggers may mutate/delete target row; update path explicitly re-reads and rechecks.
- Optimization safety:
  - `count(*)` and count-of-view shortcuts are conservative; false positives would be correctness-critical.

### Study Notes
- Read order that matches execution lifecycle:
  1. `sqlite3SelectPrep()` path (`sqlite3SelectExpand`, name/type resolution).
  2. `sqlite3Select()` milestone comments (`tag-select-0100` ... `1000`) as roadmap.
  3. Aggregate helpers (`minMaxQuery`, accumulator/reset/finalize).
  4. Subquery strategy (`pushDownWhereTerms`, coroutine/materialize decisions).
  5. Trigger compile/execute path, then `sqlite3Update()` interactions.
- Key invariant to track: many rewrites annotate expressions (`EP_*`, `SF_*`) instead of textual substitution; codegen later interprets those flags for semantic correctness.
