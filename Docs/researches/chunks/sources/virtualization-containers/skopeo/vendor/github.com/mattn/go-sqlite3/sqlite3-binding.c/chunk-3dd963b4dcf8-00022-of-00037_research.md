### Chunk Notes: `sqlite3-binding.c` (select/table/trigger segment)
Source: [sqlite3-binding.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c)

**Purpose in this chunk**
- Implements core `SELECT` codegen and optimizer passes (`select.c` portion), then begins legacy result API helpers (`table.c`) and trigger lifecycle logic (`trigger.c`).
- This is a high-centrality compiler/runtime path: AST rewrite, semantic safety checks, VDBE opcode emission, and trigger object creation/deletion.

**Important symbols and configuration**
- Core select/codegen entry points: `sqlite3Select()`, `sqlite3SelectPrep()`, `selectExpander()`, `flattenSubquery()`, `pushDownWhereTerms()`, `propagateConstants()`, `multiSelectByMerge()`, `generateOutputSubroutine()`.
- Aggregate pipeline: `analyzeAggFuncArgs()`, `assignAggregateRegisters()`, `resetAccumulator()`, `updateAccumulator()`, `finalizeAggFunctions()`, `minMaxQuery()`, `isSimpleCount()`.
- Rewrite/normalization helpers: `substExpr*()` (`SubstContext`), `renumberCursors*()`, `recomputeColumnsUsed()`, `havingToWhere()`, `existsToJoin()`, `countOfViewOptimization()`.
- CTE resolution stack: `searchWith()`, `sqlite3WithPush()`, `resolveFromTermToCte()`, `sqlite3SelectPopWith()`.
- Compile-time feature gates heavily shape behavior: `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_CTE`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_OMIT_COMPOUND_SELECT`, `SQLITE_ENABLE_NULL_TRIM`, `SQLITE_ALLOW_ROWID_IN_VIEW`, `SQLITE_OMIT_GET_TABLE`, `SQLITE_OMIT_TRIGGER`.
- Runtime optimization gates: `OptimizationEnabled/Disabled(...)` flags such as `SQLITE_QueryFlattener`, `SQLITE_PushDown`, `SQLITE_Coroutines`, `SQLITE_BalancedMerge`, `SQLITE_CountOfView`, `SQLITE_PropagateConst`.

**Dependencies and integration role**
- Tight coupling to VDBE bytecode layer (`sqlite3VdbeAddOp*`, `OP_*`, coroutine ops, sorter ops, aggregate ops).
- Depends on planner APIs (`sqlite3WhereBegin/End`, distinct/ordering metadata).
- Uses parser/schema/auth layers (`Parse`, `Table`, `SrcList`, `Select`, `Expr`, `sqlite3AuthCheck`, schema hashes).
- Trigger code integrates DDL parsing, schema catalog writes (`sqlite_schema`), and runtime trigger lists (including TEMP schema and RETURNING trigger handling).
- `sqlite3_get_table()` wraps `sqlite3_exec()` with callback-based full materialization into a `char**` table.

**Risks / correctness-sensitive areas**
- Subquery flattening and predicate pushdown have many restrictions; relaxing wrong conditions risks semantic bugs (especially LEFT/RIGHT/FULL joins, recursive CTEs, window partitions).
- Cursor renumbering/substitution logic is fragile; incorrect mapping can misbind columns or ON-clause references.
- Aggregate optimizations (min/max, distinct, ORDER BY aggregates) rely on nuanced affinity/collation behavior.
- `sqlite3_get_table()` is memory-heavy and copies entire result sets; potential OOM/perf issues on large queries.
- Trigger creation/drop paths must keep schema hashes, auth checks, and cleanup in sync; TEMP/orphan trigger behavior is explicitly guarded.
- Chunk ends mid-function (`codeReturningTrigger`), so RETURNING codegen flow is partial in this view.

**Study notes**
- The `tag-select-xxxx` comments in `sqlite3Select()` are the best roadmap for tracing end-to-end compilation stages.
- For understanding query rewrite safety, focus on restriction blocks in `flattenSubquery()` and `pushDownWhereTerms()`.
- For runtime behavior, follow emitted opcode patterns in `generateOutputSubroutine()`, `multiSelectByMerge()`, and aggregate routines.
