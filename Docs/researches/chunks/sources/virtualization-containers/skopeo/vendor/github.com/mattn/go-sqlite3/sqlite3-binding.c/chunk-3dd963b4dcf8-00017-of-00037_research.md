## Chunk Research Notes (`sqlite3-binding.c`, bytes 4,194,304–4,456,448)

### Scope
This chunk spans the end of SQLite `expr.c` logic and the beginning of `alter.c` (within the amalgamated `sqlite3-binding.c`). It includes core expression analysis/codegen paths and early ALTER TABLE rename/add-column machinery.

### Purpose
- Implements expression-tree normalization, constness analysis, and semantic checks.
- Generates VDBE bytecode for scalar/vector expressions, comparisons, `IN`, subqueries, CASE, functions, aggregates, and boolean branching.
- Optimizes `IN (...)` by reusing existing indexes/tables or materializing ephemeral RHS tables.
- Provides planner-facing implication/nonnull/coverage checks used for join and predicate optimizations.
- Starts ALTER TABLE support: table/column rename and add-column rewrite/validation pipeline.

### Important Symbols and Configuration
- Key expression/codegen functions: `sqlite3ExprCodeTarget`, `sqlite3ExprIfTrue`, `sqlite3ExprIfFalse`, `sqlite3ExprCodeIN`, `sqlite3FindInIndex`, `sqlite3CodeRhsOfIN`, `sqlite3CodeSubselect`, `sqlite3ExprCompare`, `sqlite3ExprImpliesExpr`.
- Aggregate analysis path: `analyzeAggregate`, `findOrCreateAggInfoColumn`, `sqlite3ExprAnalyzeAggregates`.
- Register allocator utilities: `sqlite3GetTempReg`, `sqlite3ReleaseTempReg`, `sqlite3GetTempRange`, `sqlite3ClearTempRegCache`.
- ALTER entry points shown: `sqlite3AlterRenameTable`, `sqlite3AlterBeginAddColumn`, `sqlite3AlterFinishAddColumn`, `sqlite3AlterRenameColumn`, plus rename-token mapping helpers.
- Feature gates heavily shape behavior: `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_OMIT_ALTERTABLE`, `SQLITE_OMIT_VIRTUALTABLE`.

### Dependencies and Integration Role
- Tight coupling with parser/planner/codegen structs: `Parse`, `Expr`, `ExprList`, `Walker`, `Select`, `SrcList`, `Table`, `Index`, `AggInfo`, `Vdbe`.
- Emits VM ops (`OP_*`) and relies on expression flags (`EP_*`) and join flags (`JT_*`) for correctness.
- ALTER flow uses nested SQL rewrites (`sqlite3NestedParse`) and schema reload/verification routines to keep catalog text and parsed schema consistent.

### Risks and Hotspots
- Correctness-critical conservative analysis: implication/constness/nonnull checks must avoid false positives.
- `IN` optimization path is complex (affinity/collation/vector order/null semantics); subtle regressions can change query results.
- Subroutine/materialization reuse for RHS and subselects is stateful (`EP_Subrtn`, signatures, registers).
- Rename-token remapping and SQL text surgery are fragile; parse/token mismatch can corrupt schema SQL.
- Temporary register cache discipline is essential around subroutines to avoid register aliasing bugs.

### Study Notes
- Best trace for `IN`: `sqlite3ExprCodeIN` → `sqlite3FindInIndex` → `sqlite3CodeRhsOfIN`.
- Best trace for boolean codegen: `sqlite3ExprCodeTarget` with `sqlite3ExprIfTrue/False`.
- Best trace for ALTER rename: parse SQL into AST, collect rename tokens via walkers, rewrite SQL text, reload schema, re-validate.
- This chunk ends mid-`renameTableFunc`; full rename-table rewrite logic continues in the next chunk.
