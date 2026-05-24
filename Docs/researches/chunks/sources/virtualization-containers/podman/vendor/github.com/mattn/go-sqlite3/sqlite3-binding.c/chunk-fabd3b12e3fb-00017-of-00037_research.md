## Chunk `chunk-fabd3b12e3fb-00017-of-00037` (`sqlite3-binding.c`, partial)

### Purpose
This chunk is the tail of SQLite `expr.c` plus the start of `alter.c` inside the amalgamation.  
It implements:

1. Expression analysis and codegen (constants, `IN`, subqueries, boolean jumps, register/temp management, aggregate analysis, expression comparison/implication checks).
2. `ALTER TABLE` rename/add-column internals, including SQL text rewrite/token remap machinery.

### Important symbols/configuration

- Expression list/vector handling:
  - `sqlite3ExprListAppendVector`, `sqlite3ExprListSetSortOrder`, `sqlite3ExprListSetName`, `sqlite3ExprListDelete`, `sqlite3ExprListFlags`.
- Constant/boolean simplification and checks:
  - `sqlite3ExprIdToTrueFalse`, `sqlite3ExprTruthValue`, `sqlite3ExprSimplifiedAndOr`,
    `sqlite3ExprIsConstant*`, `sqlite3ExprCanBeNull`, `sqlite3ExprNeedsNoAffinityChange`.
- `IN` operator planning/codegen:
  - `sqlite3FindInIndex`, `sqlite3CodeRhsOfIN`, `sqlite3ExprCodeIN`, `exprINAffinity`, `sqlite3ExprCheckIN`.
- Subquery codegen:
  - `sqlite3CodeSubselect`, `findCompatibleInRhsSubrtn`.
- Core expression code paths:
  - `sqlite3ExprCodeTarget`, `sqlite3ExprIfTrue`, `sqlite3ExprIfFalse`,
    `sqlite3ExprCodeTemp`, `sqlite3ExprCodeExprList`, `sqlite3ExprCodeRunJustOnce`.
- Expression equivalence/inference:
  - `sqlite3ExprCompare`, `sqlite3ExprListCompare`, `sqlite3ExprImpliesExpr`,
    `sqlite3ExprImpliesNonNullRow`, `sqlite3ExprCoveredByIndex`, `sqlite3ReferencesSrcList`.
- Aggregate plumbing:
  - `sqlite3ExprAnalyzeAggregates`, `findOrCreateAggInfoColumn`, `analyzeAggregate`.
- Temp register allocator:
  - `sqlite3GetTempReg`, `sqlite3ReleaseTempReg`, `sqlite3GetTempRange`, `sqlite3ClearTempRegCache`.
- `ALTER TABLE` entry points:
  - `sqlite3AlterRenameTable`, `sqlite3AlterFinishAddColumn`, `sqlite3AlterBeginAddColumn`,
    `sqlite3AlterRenameColumn`.
- Rename rewrite/token mapping:
  - `sqlite3RenameTokenMap`, `sqlite3RenameTokenRemap`, `renameParseSql`, `renameEditSql`,
    `renameColumnFunc`, `renameTableFunc` (partial in chunk).

Compile-time gates visible here:
- `SQLITE_OMIT_SUBQUERY`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_OMIT_FLOATING_POINT`,
  `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_OMIT_ALTERTABLE`, `SQLITE_OMIT_VIEW`,
  `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_AUTHORIZATION`, `SQLITE_OMIT_FOREIGN_KEY`,
  `SQLITE_ENABLE_UNKNOWN_SQL_FUNCTION`, `SQLITE_ENABLE_OFFSET_SQL_FUNC`, `SQLITE_DEBUG`.

### Dependencies
- Strong coupling to parser/AST (`Parse`, `Expr`, `ExprList`, `Select`, `SrcList`, `Walker`).
- VDBE bytecode layer (`Vdbe`, `sqlite3VdbeAddOp*`, opcodes like `OP_Found`, `OP_Once`, `OP_Return`).
- Schema/catalog and DDL internals (`Table`, `Index`, `Column`, `FKey`, `Trigger`, `sqlite_schema` updates).
- Function registry/collation (`FuncDef`, `sqlite3FindFunction`, collation resolution).
- Memory/error discipline via `db->mallocFailed`, parse error propagation.

### Integration role
- This is central glue between SQL semantics and executable bytecode.
- Query planning/codegen uses these routines to:
  - decide const-ness and valid rewrites,
  - optimize `IN` via index reuse/ephemeral tables/subroutines,
  - preserve SQL 3-valued logic (`TRUE/FALSE/NULL`) in jumps.
- DDL rename/add-column flows use these routines to:
  - parse existing schema SQL,
  - map parse nodes back to original tokens,
  - rewrite SQL text safely,
  - reload/validate schema after mutation.

### Risks
- Correctness-sensitive heuristics: many functions explicitly prefer false negatives over false positives; wrong positive can change query results.
- `IN`/NULL behavior is intricate; subtle branch errors can mis-handle UNKNOWN vs FALSE.
- Subroutine reuse (`EP_Subrtn`, signatures) is complex; signature mismatch risks wrong RHS reuse.
- Token remap relies on pointer identity/lifetime in parse trees; fragile if parse object ownership changes.
- ALTER rewrite operates on stored SQL text; malformed legacy SQL or edge quoting can produce migration failures.

### Study notes
1. Trace `TK_IN` end-to-end: `sqlite3ExprCodeIN` -> `sqlite3FindInIndex` -> `sqlite3CodeRhsOfIN`.
2. Compare boolean code paths: `sqlite3ExprCodeTarget` vs `sqlite3ExprIfTrue/IfFalse`.
3. Follow constant factoring lifecycle: `sqlite3ExprIsConstantNotJoin` -> `sqlite3ExprCodeRunJustOnce` -> `pConstExpr`.
4. For ALTER RENAME, follow parse/rewrite pipeline: `renameParseSql` -> walker token collection -> `renameEditSql` -> schema reload/test.
