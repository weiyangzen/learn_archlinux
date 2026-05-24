## CHUNK Notes — `sqlite3.c` (expr.c tail + alter.c begin)

### Scope in this chunk
This chunk covers the end of SQLite’s expression subsystem (`expr.c`) and the start of ALTER TABLE logic (`alter.c`) inside the amalgamation file.

### Purpose
- **`expr.c` portion**: core expression analysis + VDBE code generation for SQL expressions (constants, booleans, `IN`, subqueries, function calls, aggregates, register allocation).
- **`alter.c` portion**: schema-rewrite machinery for `ALTER TABLE` (rename table/column, add column), including SQL text rewriting and token remapping.

### Important symbols / configuration
- Expression list and vector handling:
  - `sqlite3ExprListAppend*`, `sqlite3ExprListAppendVector`, `sqlite3ExprListSetName/Span/SortOrder`, `sqlite3ExprListDelete`.
- Constant-ness / safety walkers:
  - `exprNodeIsConstant`, `exprIsConst`, `sqlite3ExprIsConstant*`, `sqlite3ExprIsSingleTableConstraint`, `sqlite3ExprIsConstantOrGroupBy`.
- `IN` operator pipeline:
  - `sqlite3FindInIndex`, `sqlite3CodeRhsOfIN`, `sqlite3ExprCodeIN`, `exprINAffinity`, `sqlite3ExprCheckIN`.
  - Reuse support via `EP_Subrtn` + `findCompatibleInRhsSubrtn`.
- Main expression codegen:
  - `sqlite3ExprCodeTarget`, `sqlite3ExprCode`, `sqlite3ExprCodeTemp`, `sqlite3ExprIfTrue/False`, `exprCodeBetween`, `exprCodeInlineFunction`.
- Optimization/implication helpers:
  - `sqlite3ExprCompare`, `sqlite3ExprListCompare`, `sqlite3ExprImpliesExpr`, `sqlite3ExprImpliesNonNullRow`, `sqlite3ExprCoveredByIndex`.
- Aggregate analysis:
  - `analyzeAggregate`, `sqlite3ExprAnalyzeAggregates`, `findOrCreateAggInfoColumn`.
- Register management:
  - `sqlite3GetTempReg/Range`, `sqlite3ReleaseTempReg/Range`, `sqlite3ClearTempRegCache`.
- ALTER TABLE entry points:
  - `sqlite3AlterRenameTable`, `sqlite3AlterBeginAddColumn`, `sqlite3AlterFinishAddColumn`, `sqlite3AlterRenameColumn`.
- Rename/token infrastructure:
  - `RenameToken`, `sqlite3RenameTokenMap/Remap`, `renameParseSql`, `renameEditSql`, `renameColumnFunc`, `renameTableFunc`.

Compile-time/feature guards visible:
- `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_FLOATING_POINT`, `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_OMIT_ALTERTABLE`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_ENABLE_COLUMN_USED_MASK`, `SQLITE_ENABLE_SORTER_REFERENCES`.

### Dependencies and integration role
- Tight coupling with parser/planner/codegen internals: `Parse`, `Expr`, `ExprList`, `Select`, `Walker`, `AggInfo`, `SrcList`, `Table`, `Index`, `Vdbe`.
- Heavily emits VDBE opcodes (`OP_Found`, `OP_NotFound`, `OP_Once`, `OP_BeginSubrtn`, `OP_Return`, `OP_Column`, etc.).
- ALTER logic rewrites `sqlite_schema`/`sqlite_temp_schema` via nested SQL and then reloads schema (`renameReloadSchema`, `renameTestSchema`).

### Risks / correctness sensitivities
- Many optimizations explicitly allow **false negatives** but not **false positives** (constant checks, implication checks, nullability, single-table constraints). Wrong positive => wrong query result.
- `IN` optimization is complex (affinity/collation/vector mapping/null tri-valued logic, RHS materialization reuse, Bloom filter path).
- Subroutine reuse relies on signatures (`SubrtnSig`); mismatch bugs could cause stale/wrong RHS reuse.
- ALTER rewrite is token-based + reparse-based; quoting/collation/schema-edge cases are fragile.
- Heavy OOM/error-path branching (`mallocFailed`, `pParse->nErr`) requires careful propagation.

### Study notes
- Read this chunk alongside SQLite’s `in-operator.md` to map the numbered algorithm steps to `sqlite3ExprCodeIN`.
- Track Walker `eCode` modes (1..5) to understand constant classifications.
- Follow `sqlite3ExprCodeTarget` switch as the central dispatch for expression opcode generation.
- For ALTER flows, trace: parse original SQL → collect rename tokens → rewrite SQL text → schema reload + validation.
