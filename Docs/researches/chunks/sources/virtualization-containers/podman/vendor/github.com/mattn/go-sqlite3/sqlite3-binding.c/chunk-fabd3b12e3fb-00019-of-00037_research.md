## Chunk `chunk-fabd3b12e3fb-00019-of-00037` (`sqlite3-binding.c`, partial)

### Purpose
This chunk spans several SQLite amalgamation units and mainly covers SQL compilation/runtime plumbing for:
- Index creation/rebuild/drop and index metadata/statistics.
- Source-list (`FROM`) AST construction and lifecycle.
- Transaction/savepoint/schema-verification codegen.
- Collation/function lookup/registration internals.
- `DELETE` statement planning and VDBE code generation.
- Built-in scalar/aggregate/window SQL function implementations and registration.
- Beginning of foreign-key enforcement internals.

### Important symbols and configuration
- Index pipeline: `sqlite3CreateIndex`, `sqlite3RefillIndex`, `sqlite3DropIndex`, `sqlite3DefaultRowEst`, `sqlite3KeyInfoOfIndex`.
- Parse tree containers: `sqlite3SrcListAppend*`, `sqlite3SrcListDelete`, `sqlite3IdList*`, `sqlite3SrcItemAttachSubquery`.
- Transaction/codegen: `sqlite3BeginTransaction`, `sqlite3EndTransaction`, `sqlite3Savepoint`, `sqlite3BeginWriteOperation`, `sqlite3MultiWrite`, `sqlite3MayAbort`.
- Collation/function internals: `sqlite3FindCollSeq`, `sqlite3GetCollSeq`, `sqlite3LocateCollSeq`, `sqlite3FindFunction`, `matchQuality`.
- DELETE path: `sqlite3DeleteFrom`, `sqlite3GenerateRowDelete`, `sqlite3GenerateRowIndexDelete`, `sqlite3GenerateIndexKey`.
- Built-ins in `func.c`: string/numeric/meta/aggregate/window functions, plus registration in `sqlite3RegisterBuiltinFunctions`.
- FK start: `sqlite3FkLocateIndex`, `fkLookupParent`, helper expression builders.
- Key compile-time gates: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_CASE_SENSITIVE_LIKE`, `SQLITE_ENABLE_PERCENTILE`, `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_FOREIGN_KEY`.

### Dependencies
- Heavy use of VDBE opcode emission (`OP_*`) and parser state (`Parse`, `Expr`, `SrcList`, `Index`, `Table`).
- Depends on schema/hash/collation/function registries (`Schema`, `Hash`, `CollSeq`, `FuncDef`).
- Tied to B-tree/pager/vfs interfaces for temp DB and schema/file handling.
- Interacts with auth hooks, triggers, FK engine, and query planner (`WhereInfo`, one-pass delete).

### Integration role
This is core compiler/runtime glue: it converts SQL AST into bytecode, manages schema objects, resolves collations/functions, and enforces runtime semantics (constraints, triggers, delete behavior). It is central to correctness and performance across DDL, DML, and expression/function evaluation.

### Risks and edge cases
- High behavior variability from compile-time flags and `#ifdef` branches.
- Index/collation edge handling is strict; missing collation can mark index `bNoQuery`.
- DELETE one-pass/triggers/FK interactions are complex and easy regression points.
- LIKE/GLOB matcher has guarded pattern-length limits due to potential worst-case `N^2`.
- Deferred FK counter design is intentionally simple but has known diagnostic limitations.
- Multiple memory-allocation paths with OOM-sensitive cleanup logic.
- Chunk ends mid-`fkey.c` (`fkScanChildren`), so FK flow is incomplete in this view.

### Study notes
- Trace end-to-end flows:
  - `CREATE INDEX` -> `sqlite3CreateIndex` -> `sqlite3RefillIndex`.
  - `DELETE` -> `sqlite3DeleteFrom` -> `sqlite3GenerateRowDelete` -> index/FK/trigger actions.
  - function call resolution: `sqlite3FindFunction` + `matchQuality`.
- Track where `sqlite3MayAbort`/`sqlite3MultiWrite` are set; they control statement journaling safety.
- For feature work, always verify active compile options first; many functions are conditionally compiled.
