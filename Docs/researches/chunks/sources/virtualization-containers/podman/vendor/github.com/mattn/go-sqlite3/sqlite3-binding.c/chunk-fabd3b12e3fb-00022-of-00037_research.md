## Source Chunk Notes: [`sqlite3-binding.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c)

### Purpose
This chunk is a core optimizer/codegen slice from SQLite’s `select.c` (plus start of `table.c` and `trigger.c`), implementing:
- SELECT result routing and compound-SELECT merge execution.
- Subquery flattening, predicate push-down, constant propagation, cursor renumbering, and wildcard expansion.
- Aggregate planning/codegen (`GROUP BY`, `DISTINCT`, `min/max`, `count(*)` fast-path).
- FROM-term subquery execution strategy (coroutine/materialize/reuse CTE/view).
- Legacy API wrapper (`sqlite3_get_table`) and trigger creation/deletion plumbing.

### Important symbols and configuration
- Output/codegen: `generateOutputSubroutine()`, `multiSelectByMerge()`, `sqlite3Select()`.
- Flatten/substitution: `SubstContext`, `substExpr*()`, `flattenSubquery()`, `renumberCursors()`.
- Predicate/constant optimizations: `pushDownWhereTerms()`, `propagateConstants()`, `disableUnusedSubqueryResultColumns()`.
- Aggregate pipeline: `minMaxQuery()`, `isSimpleCount()`, `assignAggregateRegisters()`, `resetAccumulator()`, `updateAccumulator()`, `finalizeAggFunctions()`.
- SELECT prep/expansion: `selectExpander()`, `sqlite3SelectExpand()`, `sqlite3SelectPrep()`.
- CTE resolution/materialization control: `searchWith()`, `resolveFromTermToCte()`, `sqlite3WithPush()`.
- Compile-time gates heavily shape behavior: `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_CTE`, `SQLITE_OMIT_COMPOUND_SELECT`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_ALLOW_ROWID_IN_VIEW`, `SQLITE_ENABLE_NULL_TRIM`, debug/trace flags.

### Dependencies and integration role
- Deeply coupled with VDBE op emission (`OP_*` instructions), expression walkers, `where.c` planner outputs, and parser cleanup/lifetime management.
- This is the planner-to-bytecode bridge for SELECT: rewrites AST, chooses execution strategy, then emits low-level VM program.
- `table.c` and `trigger.c` portions provide compatibility API plumbing and DDL/runtime trigger integration used by higher SQL layers.

### Risks / correctness hotspots
- JOIN semantics safety: flattening and ON-clause movement have many restrictions; wrong bypass risks semantic regressions (especially LEFT/RIGHT/FULL joins).
- Affinity/collation correctness: constant propagation and compound merge rely on precise collation/affinity handling.
- Memory/lifetime complexity: many dup/free/deferred-cleanup paths; OOM/error branches are non-trivial.
- CTE recursion/materialization: misuse can cause circular-reference or duplicate-use behavior bugs.
- Aggregate + DISTINCT/ORDER BY/window interactions are highly stateful and easy to regress.

### Study notes
- Follow `tag-select-0100`..`1000` milestones inside `sqlite3Select()` to understand control flow.
- Read in this order: `sqlite3SelectPrep()` → FROM-clause optimizations (`flattenSubquery`, push-down, coroutine/materialize) → aggregate path (`updateAccumulator`/`finalizeAggFunctions`).
- Treat comments above flattening/push-down as normative rules; they encode historical bug fixes and edge-case constraints.
