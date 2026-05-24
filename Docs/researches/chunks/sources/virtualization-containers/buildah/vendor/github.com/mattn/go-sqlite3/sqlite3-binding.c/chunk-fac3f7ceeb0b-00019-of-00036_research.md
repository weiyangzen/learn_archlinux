## Chunk `chunk-fac3f7ceeb0b-00019-of-00036` (sqlite3 amalgamation: `build.c`→`callback.c`→`delete.c`→`func.c`→`fkey.c`→`insert.c`)

### Purpose
This chunk covers core SQLite internals for:
- CTE/`WITH` object lifecycle management.
- Collation/function lookup and registration.
- Schema cleanup/init.
- `DELETE` statement VDBE code generation (including views, triggers, FK, one-pass and truncate paths).
- Built-in scalar/aggregate/window SQL functions and their registration.
- Foreign-key enforcement and FK action-trigger synthesis.
- Early `INSERT` helpers (table opening, affinity/type checks, generated columns, autoincrement, multi-VALUES coroutine strategy).

### Important symbols and configuration
- CTE/WITH: `sqlite3CteNew`, `sqlite3WithAdd`, `sqlite3WithDelete`.
- Collations/functions: `sqlite3FindCollSeq`, `sqlite3GetCollSeq`, `sqlite3LocateCollSeq`, `sqlite3FindFunction`, `matchQuality`.
- Schema lifecycle: `sqlite3SchemaClear`, `sqlite3SchemaGet`.
- DELETE pipeline: `sqlite3DeleteFrom`, `sqlite3GenerateRowDelete`, `sqlite3GenerateRowIndexDelete`, `sqlite3GenerateIndexKey`, `sqlite3LimitWhere`, `sqlite3MaterializeView`.
- Built-ins: `minmaxFunc`, `patternCompare`, `likeFunc`, `groupConcat*`, `sum/avg/total`, percentile family (`percentStep`, `percentCompute`), `sqlite3RegisterBuiltinFunctions`.
- FK engine: `sqlite3FkLocateIndex`, `sqlite3FkCheck`, `fkLookupParent`, `fkScanChildren`, `fkActionTrigger`, `sqlite3FkActions`, `sqlite3FkRequired`.
- INSERT helpers: `sqlite3OpenTable`, `sqlite3TableAffinity`, `sqlite3ComputeGeneratedColumns`, `autoIncBegin/Step/End`, `sqlite3MultiValues`.
- Compile-time gates heavily shape behavior: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_CASE_SENSITIVE_LIKE`, `SQLITE_SOUNDEX`, `SQLITE_ENABLE_PERCENTILE`, `SQLITE_ENABLE_MATH_FUNCTIONS`, `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_AUTOINCREMENT`.

### Dependencies
- Parser/codegen structures: `Parse`, `Expr`, `ExprList`, `Select`, `Table`, `Index`, `FKey`, `Trigger`, `SrcList`.
- VDBE interfaces/opcodes (`OP_Delete`, `OP_FkCounter`, `OP_Affinity`, `OP_TypeCheck`, `OP_Open*`, `OP_RowSet*`, `OP_VUpdate`, etc.).
- Schema/hash/btree subsystems (`sqlite3Hash*`, `sqlite3Btree*`, `Schema`).
- Runtime value/memory/encoding APIs (`sqlite3_value_*`, `sqlite3_result_*`, UTF helpers, allocators).

### Integration role
This is central glue between SQL parsing and execution:
- Converts high-level SQL semantics into low-level VDBE opcode programs.
- Enforces semantic constraints (collation presence, read-only restrictions, FK correctness, trigger behavior).
- Provides built-in SQL function runtime implementations.
- Initializes per-connection/global registries that query planning and execution depend on.

### Risks and edge cases
- Missing collation can permanently deactivate an index (`bNoQuery`) until schema reload.
- `DELETE` paths are correctness-sensitive with one-pass optimization, triggers, deferred seeks, views, virtual tables, and FK interaction.
- `patternCompare()` is documented worst-case `N^2`; LIKE/GLOB pattern length limits mitigate abuse.
- FK deferred-counter model is simple but noted to have diagnostic limitations and pre-existing-violation caveats.
- Generated column evaluation has dependency-loop detection; cyclic definitions surface runtime parse errors.
- Feature matrix complexity: behavior changes significantly across compile flags.

### Study notes
- For control-flow understanding, trace `sqlite3DeleteFrom` end-to-end first, then `sqlite3GenerateRowDelete` + FK hooks.
- For constraint behavior, follow `sqlite3FkCheck` + `fkLookupParent`/`fkScanChildren` and action trigger generation.
- For function subsystem, map `sqlite3RegisterBuiltinFunctions` entries back to implementations in this chunk.
- For typing/affinity, compare strict (`OP_TypeCheck`) vs legacy (`OP_Affinity`) paths in `sqlite3TableAffinity`.
