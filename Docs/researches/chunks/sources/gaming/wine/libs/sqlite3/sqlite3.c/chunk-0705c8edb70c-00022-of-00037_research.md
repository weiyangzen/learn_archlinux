### Chunk `chunk-0705c8edb70c-00022-of-00037` (`sqlite3.c`, partial)

This chunk spans the end of `select.c`, all of `table.c`, and the beginning of `trigger.c` inside the amalgamation.

### 1) `select.c` region: SELECT rewrite + codegen core

- **Purpose**
  - Implements major SELECT planning/codegen paths: compound SELECT merge (`multiSelectOrderBy`), subquery flattening (`flattenSubquery`), predicate push-down (`pushDownWhereTerms`), constant propagation (`propagateConstants`), wildcard expansion (`selectExpander`), aggregate codegen, and main `sqlite3Select()` orchestration.
  - Converts SQL tree forms into VDBE opcodes (`OP_InitCoroutine`, `OP_Yield`, `OP_Compare`, `OP_AggStep`, `OP_AggFinal`, etc.).

- **Important symbols**
  - Rewrite/substitution: `SubstContext`, `substExpr`, `substExprList`, `substSelect`.
  - Cursor/table rewrites: `renumberCursors`, `srclistRenumberCursors`, `recomputeColumnsUsed`.
  - Flatten/pushdown: `flattenSubquery`, `pushDownWhereTerms`, `pushDownWindowCheck`.
  - Constant propagation: `WhereConst`, `findConstInWhere`, `propagateConstantExprRewrite`.
  - Compound/order handling: `multiSelectOrderBy`, `convertCompoundSelectToSubquery`.
  - Main flow: `sqlite3SelectExpand`, `sqlite3SelectPrep`, `sqlite3Select`.
  - Aggregate helpers: `minMaxQuery`, `isSimpleCount`, `updateAccumulator`, `finalizeAggFunctions`.

- **Compile-time / optimizer controls visible**
  - Feature guards: `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_OMIT_COMPOUND_SELECT`, `SQLITE_OMIT_CTE`.
  - Optimizer switches checked in code: `SQLITE_QueryFlattener`, `SQLITE_PushDown`, `SQLITE_PropagateConst`, `SQLITE_OmitOrderBy`, `SQLITE_Coroutines`, `SQLITE_CountOfView`, `SQLITE_GroupByOrder`, `SQLITE_MinMaxOpt`, `SQLITE_BalancedMerge`.

- **Dependencies / integration role**
  - Heavy coupling to parser AST types (`Select`, `Expr`, `SrcList`, `ExprList`), walkers, collation/key metadata (`KeyInfo`, `CollSeq`), and WHERE planner (`sqlite3WhereBegin/End`, distinct/order feedback).
  - This is a central bridge from resolved AST to executable VM program and cost-sensitive plan shape.

- **Risks / fragile areas**
  - Semantic correctness around JOIN-side rules (LEFT/RIGHT/FULL), ON-clause movement, and flattening restrictions.
  - Affinity/collation-sensitive rewrites (constant propagation and compound comparisons).
  - Many memory-lifecycle edges (`sqlite3ExprDup/Delete`, cleanup hooks) with OOM branching.
  - Coroutine/materialization path selection can affect both correctness and performance.

- **Study notes**
  - Follow `sqlite3Select()` tagged milestones (`tag-select-0100` ... `1000`) as the backbone.
  - Track a single query shape through: expand → resolve → rewrite (flatten/pushdown/const-prop) → FROM subquery strategy (coroutine/materialize/reuse) → WHERE loop(s) → output path.
  - Pay close attention to comments listing explicit restrictions; they explain why transformations are gated.

---

### 2) `table.c` region: legacy `sqlite3_get_table()` wrapper API

- **Purpose**
  - Implements convenience API that buffers full query results in memory (`sqlite3_get_table`) and corresponding free routine (`sqlite3_free_table`).

- **Important symbols**
  - `TabResult` accumulator.
  - `sqlite3_get_table_cb` callback used by `sqlite3_exec`.
  - `sqlite3_get_table`, `sqlite3_free_table`.

- **Dependencies / integration role**
  - Built entirely on top of `sqlite3_exec` callback flow.
  - Stores column names as first row, then row data; uses an internal size sentinel at `azResult[0]`.

- **Risks**
  - Potentially large memory usage for large result sets.
  - Strict column-count consistency across callback invocations; mismatch is treated as error.

- **Study notes**
  - The allocation growth and sentinel layout explain why caller must use `sqlite3_free_table()` instead of generic `free()`.

---

### 3) `trigger.c` region (partial): trigger creation, storage, execution plumbing

- **Purpose**
  - Handles trigger object lifecycle and SQL-to-trigger-step construction: create (`sqlite3BeginTrigger`/`sqlite3FinishTrigger`), list, drop, and compile body steps into VDBE.

- **Important symbols**
  - Lifecycle: `sqlite3DeleteTriggerStep`, `sqlite3DeleteTrigger`, `sqlite3TriggerList`, `sqlite3DropTrigger`, `sqlite3DropTriggerPtr`.
  - Build steps: `sqlite3TriggerSelectStep`, `sqlite3TriggerInsertStep`, `sqlite3TriggerUpdateStep`, `sqlite3TriggerDeleteStep`, `triggerStepAllocate`.
  - Execution: `codeTriggerProgram`.
  - RETURNING-specific helpers in this chunk: `sqlite3ExpandReturning`, `sqlite3ProcessReturningSubqueries`, `codeReturningTrigger`.
  - Trigger applicability checks: `sqlite3TriggersExist`, `triggersReallyExist`, `checkColumnOverlap`.

- **Dependencies / integration role**
  - Integrates with schema hash tables, authorization checks, parser cleanup hooks, and DML codegen paths (`sqlite3Insert/Update/DeleteFrom/Select`).

- **Risks**
  - Cross-schema/TEMP trigger edge cases (including orphan trigger handling).
  - RETURNING correlation detection and expression rewrite correctness.
  - Trigger body duplication/copy semantics under rename/reparse/OOM paths.

- **Study notes**
  - Focus on separation of parse-time object build vs runtime VDBE emission.
  - The TEMP trigger prepend behavior in `sqlite3TriggerList` is key for visibility/precedence behavior.
