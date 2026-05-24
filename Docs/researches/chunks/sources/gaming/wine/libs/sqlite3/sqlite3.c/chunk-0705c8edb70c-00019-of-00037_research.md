## CHUNK Notes — `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes 4,718,592–4,980,736)

### Purpose
This chunk covers core compiler/runtime plumbing across multiple amalgamated SQLite units:
- Tail of index creation and index dropping logic.
- Generic parser container utilities (`IdList`, `SrcList`, subquery attach/detach).
- Transaction/savepoint/schema-verification codegen helpers.
- Collation and SQL-function lookup/registration internals.
- `DELETE` statement code generation (including one-pass paths, triggers, FK hooks, truncate optimization).
- Large portion of built-in scalar/aggregate/window SQL function implementations and registration.
- Beginning of foreign-key enforcement engine (`fkey.c`), including FK index resolution and parent/child scan logic.

### Important symbols and configuration gates
- Index/DDL: `sqlite3DefaultRowEst`, `sqlite3DropIndex`, `sqlite3KeyInfoOfIndex`, `sqlite3Reindex`.
- Parser structures: `sqlite3SrcList*`, `sqlite3IdList*`, `sqlite3SrcItemAttachSubquery`.
- Txn/schema: `sqlite3BeginTransaction`, `sqlite3EndTransaction`, `sqlite3Savepoint`, `sqlite3BeginWriteOperation`, `sqlite3CodeVerifySchema`.
- Collation/function resolution: `sqlite3FindCollSeq`, `sqlite3GetCollSeq`, `sqlite3LocateCollSeq`, `sqlite3FindFunction`, `matchQuality`.
- DELETE codegen: `sqlite3DeleteFrom`, `sqlite3GenerateRowDelete`, `sqlite3GenerateRowIndexDelete`, `sqlite3GenerateIndexKey`.
- Built-ins (`func.c`): text/blob/math/pattern funcs, aggregates (`sum/avg/count/min/max/group_concat`), optional percentile family.
- FK engine start: `sqlite3FkLocateIndex`, `fkLookupParent`, `fkScanChildren`, `sqlite3FkCheck`.

Compile-time/runtime gates seen:
- `SQLITE_OMIT_*` (`REINDEX`, `CTE`, `VIEW`, `TRIGGER`, `FOREIGN_KEY`, `WINDOWFUNC`, `FLOATING_POINT`, `LOAD_EXTENSION`, `COMPILEOPTION_DIAGS`).
- Feature toggles: `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_ENABLE_MATH_FUNCTIONS`, `SQLITE_ENABLE_PERCENTILE`, `SQLITE_CASE_SENSITIVE_LIKE`, `SQLITE_ENABLE_UNKNOWN_SQL_FUNCTION`, `SQLITE_DEBUG`.

### Dependencies and integration role
- Heavy dependence on parser/codegen structs (`Parse`, `Expr`, `ExprList`, `SrcList`, `Table`, `Index`, `FKey`) and VDBE opcode emission APIs.
- Integrates schema hash tables (`tblHash`, `idxHash`, `fkeyHash`) with runtime planning/execution objects (`KeyInfo`, collations, function defs).
- Forms a central bridge:
  - SQL text -> AST mutation helpers -> VDBE bytecode.
  - Schema metadata -> planner/runtime collation+function resolution.
  - DML generation -> trigger/FK/authorization/transaction subsystems.

### Risks and tricky areas
- Memory ownership is subtle (many transfer points with `goto` exits, conditional frees, `P4_DYNAMIC` lifetimes).
- Missing collation handling can mark indexes `bNoQuery` (intentional but easy to misread as transient failure).
- DELETE one-pass vs two-pass logic is correctness-sensitive with triggers/FKs/virtual tables.
- `patternCompare()` has recursive/worst-case behavior; guarded by LIKE pattern length limits.
- Aggregate numeric behavior mixes integer fast-path with compensated floating summation; overflow/precision edges are deliberate.
- FK deferred-counter design is explicitly noted as limited (poor diagnostics; pre-existing violations caveat).
- Chunk ends mid-function (`sqlite3FkCheck`), so final error-handling branches are incomplete in this view.

### Study notes
- Read with an “AST-to-VDBE pipeline” lens: helper constructors -> resolver -> `sqlite3VdbeAddOp*`.
- Track key invariants: index column/collation mapping, cursor assignment, FK parent-index matching rules.
- For behavior changes, verify compile-time flags first; many code paths are feature-conditional.
- For bug-hunting, prioritize boundary points: OOM exits, schema reload/rename paths, trigger+FK interactions in delete/update flows.
