## Chunk `chunk-fac3f7ceeb0b-00017-of-00036` (`sqlite3-binding.c`, bytes 4194304-4456448)

### Purpose
This chunk covers three major internals in the SQLite amalgamation:
1. Tail of `expr.c`: expression planning/codegen (especially `IN`, subqueries, boolean logic, constants, register allocation, aggregate analysis helpers).
2. Beginning of `alter.c`: implementation of `ALTER TABLE` (`RENAME TABLE/COLUMN`, `ADD COLUMN`, `DROP COLUMN`) via schema SQL rewriting and validation.
3. Beginning of `analyze.c`: setup for `ANALYZE` statistics collection (`sqlite_stat1/4`) and sampling state machine.

### Important symbols and configuration
- Expression / IN-path:
  - `sqlite3FindInIndex`, `sqlite3CodeRhsOfIN`, `sqlite3ExprCodeIN`, `sqlite3CodeSubselect`.
  - Reuse markers/signatures: `EP_Subrtn`, `SubrtnSig`, `findCompatibleInRhsSubrtn`.
  - IN execution opcodes: `OP_OpenEphemeral`, `OP_Found`/`OP_NotFound`, `OP_Filter` (Bloom path), `OP_SeekRowid`.
- Expression codegen core:
  - `sqlite3ExprCodeTarget`, `sqlite3ExprCodeTemp`, `sqlite3ExprCodeRunJustOnce`, `sqlite3ExprIfTrue/False`.
  - Register/temp utilities: `sqlite3GetTempReg/Range`, `sqlite3ReleaseTempReg/Range`, `sqlite3ClearTempRegCache`.
- Optimizer reasoning helpers:
  - `sqlite3ExprCompare`, `sqlite3ExprImpliesExpr`, `sqlite3ExprImpliesNonNullRow`, `sqlite3ExprCoveredByIndex`.
- Aggregate analysis:
  - `analyzeAggregate`, `findOrCreateAggInfoColumn`, `sqlite3ExprAnalyzeAggregates`.
- ALTER TABLE:
  - Table guards: `isAlterableTable`, `isRealTable`.
  - Schema rewrite/validation: `renameTestSchema`, `renameFixQuotes`, `renameReloadSchema`.
  - Rename token tracking: `RenameToken`, `sqlite3RenameTokenMap/Remap`, `renameEditSql`, walkers.
  - Internal SQL functions: `sqlite_rename_column`, `sqlite_rename_table`, `sqlite_rename_test`, `sqlite_drop_column`, `sqlite_rename_quotefix`.
- ANALYZE bootstrap:
  - `openStatTable`, `StatAccum`, `StatSample`, `stat_init`, `stat_push`, `stat_get` (start).
- Compile-time gates heavily shape behavior:
  - `SQLITE_OMIT_SUBQUERY`, `SQLITE_ENABLE_BLOOMFILTER`, `SQLITE_OMIT_GENERATED_COLUMNS`,
    `SQLITE_OMIT_ALTERTABLE`, `SQLITE_ENABLE_STAT4`, `SQLITE_OMIT_AUTHORIZATION`, etc.

### Dependencies and integration role
- Tight coupling to VDBE bytecode layer (`sqlite3VdbeAddOp*`, opcodes), parser state (`Parse`), schema objects (`Table`, `Index`, `Expr`, `Select`), and name resolution/walker infrastructure.
- `expr.c` code directly feeds planner/runtime behavior; correctness here impacts SQL semantics and query performance.
- `alter.c` depends on parsing/re-parsing existing DDL text and internal UDFs invoked via `sqlite3NestedParse`; this is central to schema migration safety.
- `analyze.c` integrates with planner statistics (`sqlite_stat1/4`) that drive cost estimation and index selection.

### Risks / fragile areas
- Many branches depend on subtle NULL tri-state semantics (`IN`, `IS`, `NOT IN`, vector comparisons); regressions can silently change query answers.
- Reuse of IN/subquery subroutines (`EP_Subrtn`, signature matching) can misbehave if affinity/collation/signature fields drift.
- ALTER TABLE works by SQL text surgery + reparse; token mapping and quoting edge cases are high-risk for schema corruption bugs.
- Generated columns and expression-index substitution include loop-prevention flags (`COLFLAG_BUSY`) and subtype protections; easy to break with refactors.
- Register reuse/cache and constant factoring are performance-critical and correctness-sensitive in subroutine contexts.
- ANALYZE sample logic (STAT4) is heuristic and stateful; off-by-one or sampling-order bugs skew planner decisions.

### Study notes
- Read this chunk alongside upstream docs:
  - `in-operator.md` (referenced in comments) for IN algorithm steps.
  - SQLite ALTER TABLE documentation for expected user-visible guarantees.
  - STAT4 format/planner notes to map `StatAccum` fields to `sqlite_stat4` output.
- For comprehension, trace one path end-to-end:
  1. `x IN (...)` parse node -> `sqlite3FindInIndex` -> `sqlite3ExprCodeIN` opcodes.
  2. `ALTER TABLE ... RENAME COLUMN` -> `renameColumnFunc` token collection -> `renameEditSql`.
- Keep compile flags in view while reading; several functions are partially compiled depending on build options in this vendored `go-sqlite3` context.
