## Chunk Notes (`sqlite3.c`, bytes 4194304-4456448)

### Scope and purpose
This chunk is the core of SQLite expression handling and code generation (`expr.c` tail), then transitions into ALTER TABLE rename/add-column machinery (`alter.c` start).

It covers:
- Expression list construction/destruction.
- Constant-ness analysis via `Walker`.
- `IN`/subquery planning and VDBE opcode generation.
- General expression-to-VDBE compilation (`sqlite3ExprCodeTarget`, `sqlite3ExprIfTrue/False`).
- Register allocation helpers.
- Expression comparison/implication utilities for optimizer safety.
- Aggregate expression analysis (`AggInfo` population).
- Beginning of ALTER TABLE rename/add-column implementation, including schema SQL rewrite/token remap infrastructure.

### Important symbols and configuration gates
- Expression list APIs: `sqlite3ExprListAppend*`, `sqlite3ExprListAppendVector`, `sqlite3ExprListSetSortOrder`, `sqlite3ExprListDelete`.
- Constant analysis: `exprNodeIsConstant`, `exprIsConst`, `sqlite3ExprIsConstant*`, `exprNodeIsConstantFunction`.
- IN/subquery pipeline: `sqlite3FindInIndex`, `sqlite3CodeRhsOfIN`, `sqlite3ExprCodeIN`, `sqlite3CodeSubselect`, `sqlite3ExprCheckIN`.
- Boolean/codegen path: `sqlite3ExprCodeTarget`, `exprCodeTargetAndOr`, `exprCodeBetween`, `sqlite3ExprIfTrue`, `sqlite3ExprIfFalse`.
- Optimization helpers: `sqlite3ExprCompare`, `sqlite3ExprImpliesExpr`, `sqlite3ExprImpliesNonNullRow`, `sqlite3ExprCoveredByIndex`.
- Aggregate wiring: `analyzeAggregate`, `findOrCreateAggInfoColumn`, `sqlite3ExprAnalyzeAggregates`.
- Register lifecycle: `sqlite3GetTempReg/Range`, `sqlite3ReleaseTempReg/Range`, `sqlite3ClearTempRegCache`.
- ALTER TABLE path: `sqlite3AlterRenameTable`, `sqlite3AlterBeginAddColumn`, `sqlite3AlterFinishAddColumn`, `sqlite3AlterRenameColumn`, plus rename-token utilities.

Compile-time feature gates seen heavily:
- `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_FLOATING_POINT`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_ENABLE_OFFSET_SQL_FUNC`, `SQLITE_OMIT_GENERATED_COLUMNS`.
- `SQLITE_OMIT_ALTERTABLE`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_AUTHORIZATION`, `SQLITE_OMIT_TRIGGER`.

### Dependencies and interactions
- Tight coupling with parser and semantic structs: `Parse`, `Expr`, `ExprList`, `Select`, `SrcList`, `Table`, `Index`, `AggInfo`, `Walker`.
- Heavy VDBE integration: emits opcodes like `OP_Column`, `OP_Found`, `OP_NotFound`, `OP_Once`, `OP_BeginSubrtn`, `OP_Return`, `OP_Affinity`, `OP_IsNull`, `OP_SeekRowid`.
- Optimizer-facing decisions depend on conservative logic; many comments explicitly distinguish “false positive dangerous / false negative acceptable”.
- ALTER TABLE rename flow relies on internal SQL functions (`sqlite_rename_*`) and re-parsing of schema SQL (`renameParseSql`), then token mapping/remapping (`RenameToken`) to rewrite identifiers safely.

### Integration role in the engine
- This chunk is on the critical path from AST to executable bytecode.
- It implements correctness-sensitive SQL 3-valued logic (TRUE/FALSE/NULL), especially for `IN`, comparison operators, short-circuit `AND/OR`, and subqueries.
- It enables performance features:
  - Constant factoring (`sqlite3ExprCodeRunJustOnce`).
  - Reuse of RHS `IN` materialization via subroutine signatures.
  - Index-only expression reads (`sqlite3IndexedExprLookup`, partial-index substitutions).
  - Join simplification predicates (`sqlite3ExprImpliesNonNullRow`).
- ALTER TABLE section integrates DDL changes by rewriting `sqlite_schema` SQL text and reloading/revalidating schema.

### Key risks and tricky areas
- Null-semantics correctness in `IN` and comparisons is delicate; `destIfFalse` vs `destIfNull` branching must stay exact.
- Optimization proofs (`ExprCompare`, implies/non-null checks) are intentionally conservative; accidental false positives can yield wrong query results.
- Subroutine reuse for `IN` RHS (`findCompatibleInRhsSubrtn`) depends on signature fidelity (`selId`, affinity string).
- Generated column handling includes loop prevention (`COLFLAG_BUSY`); recursion bugs here can surface as “generated column loop”.
- Rename-token system uses parse-tree pointer identity; lifecycle/remap correctness is critical during AST transforms.
- ALTER TABLE operations mutate schema SQL text and then reparse/validate; errors can appear late and are surfaced via nested parse helpers.

### Study notes
- For `IN` behavior, follow the explicit “Step 1..7” comments in `sqlite3ExprCodeIN`; they mirror SQLite’s in-operator design notes.
- To understand constant folding/factoring, trace `sqlite3ExprCodeTemp` → `sqlite3ExprIsConstantNotJoin` → `sqlite3ExprCodeRunJustOnce`.
- For aggregate resolution, track how `analyzeAggregate` rewrites `TK_COLUMN`/`TK_AGG_FUNCTION` into `AggInfo` references.
- ALTER rename/add-column flow is easiest to read as: parse target object → rewrite `sqlite_schema` SQL with helper functions → reload schema → verify constraints/schema parseability.
