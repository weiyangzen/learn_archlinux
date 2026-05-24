## Chunk 18 Research Notes (`sqlite3.c`, bytes 4,456,448–4,718,592)

### Scope and Purpose
This chunk covers the tail of `alter.c`, most of `analyze.c`, and the beginning of `attach.c`, `auth.c`, and `build.c` inside the SQLite amalgamation.  
It implements:
- ALTER TABLE rewrite/validation helpers (rename, drop column/constraint, add/set constraints).
- ANALYZE statistics collection and loading (`sqlite_stat1`/`sqlite_stat4`) for query planning.
- ATTACH/DETACH execution plumbing.
- Authorization callback enforcement.
- Core schema/build infrastructure (table lookup, schema reset, CREATE TABLE flow, finish coding).

### Important Symbols and Configuration
- Compile-time gates:
- `SQLITE_ALTER_TABLE`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_AUTHORIZATION`
- `SQLITE_OMIT_ANALYZE`, `SQLITE_ENABLE_STAT4`, `SQLITE_ENABLE_PREUPDATE_HOOK`
- `SQLITE_OMIT_ATTACH`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_VIEW`
- `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_OMIT_GENERATED_COLUMNS`
- Key ALTER UDFs registered by `sqlite3AlterFunctions()`:
- `sqlite_rename_column`, `sqlite_rename_table`, `sqlite_rename_test`
- `sqlite_drop_column`, `sqlite_rename_quotefix`
- `sqlite_drop_constraint`, `sqlite_add_constraint`, `sqlite_find_constraint`, `sqlite_fail`
- ANALYZE internals:
- `openStatTable()`, `analyzeOneTable()`, `analyzeDatabase()`, `analyzeTable()`, `sqlite3Analyze()`
- `StatAccum` + `stat_init` / `stat_push` / `stat_get`
- `sqlite3AnalysisLoad()`, `analysisLoader()`, `loadStat4()`
- ATTACH/DETACH:
- `attachFunc()`, `detachFunc()`, `codeAttach()`, `sqlite3Attach()`, `sqlite3Detach()`
- Auth:
- `sqlite3_set_authorizer()`, `sqlite3AuthCheck()`, `sqlite3AuthRead()`, `sqlite3AuthReadCol()`
- Build/schema core:
- `sqlite3FinishCoding()`, `sqlite3NestedParse()`, `sqlite3FindTable()`, `sqlite3LocateTable()`, `sqlite3StartTable()`, `sqlite3EndTable()`

### Dependencies and Interactions
- Heavy use of parser and AST walkers (`Parse`, `Walker`, `Expr`, `Select`, `Trigger`).
- DDL rewrites happen by editing SQL text in `sqlite_schema` via nested SQL (`sqlite3NestedParse`) plus schema reload (`renameReloadSchema`).
- VDBE bytecode generation is central (`OP_OpenRead`, `OP_Count`, `OP_Insert`, `OP_LoadAnalysis`, etc.).
- ANALYZE depends on btree scans and optional STAT4 sampling; planner-facing structures updated in `Index`/`Table` fields (`aiRowLogEst`, `aSample`, flags like `bUnordered`).
- ATTACH/DETACH and auth integrate with connection-level state (`db->aDb[]`, schema hashes, `db->xAuth`, `pAuthArg`).

### Integration Role in SQLite
- This code is foundational to schema evolution safety:
- ALTER operations are translated into deterministic schema-text rewrites and then validated/reloaded.
- It feeds the optimizer:
- ANALYZE populates planner estimates and histograms; loader hydrates them at runtime.
- It enforces security and multi-db behavior:
- Authorizer callbacks gate read/write/DDL actions.
- ATTACH/DETACH mutate connection database slots and schema state safely.

### Risks and Edge Cases
- SQL-text surgery risk:
- Constraint/column drop logic tokenizes raw CREATE TABLE text; malformed or exotic DDL may produce `SQLITE_CORRUPT`/parse failures.
- `writable_schema` mode weakens strict error behavior (some paths return original SQL instead of hard failure).
- ALTER DROP COLUMN protections are explicit but narrow:
- Prevents dropping PK/UNIQUE columns and last remaining column; row rewrite path is complex and sensitive for WITHOUT ROWID/virtual columns.
- STAT4 memory complexity:
- Sample allocation/copy/free paths are intricate; OOM paths are carefully handled but high-risk for regressions.
- ATTACH/DETACH state changes:
- Must avoid active transaction/backup conflicts; schema reset/collapse logic is delicate.

### Study Notes
- Trace ALTER flow from public parser entry to internal UDF rewrite:
- `sqlite3AlterDropColumn()` -> `sqlite_drop_column()` SQL function -> schema reload/test.
- For ANALYZE, follow lifecycle:
- `stat_init` allocates `StatAccum`, repeated `stat_push` updates counts/samples, `stat_get` materializes stat rows.
- For planner impact, focus on:
- `decodeIntArray()` flags (`unordered`, `noskipscan`, optional `costmult`) and `sqlite3AnalysisLoad()`.
- For correctness/security review, inspect:
- auth bypass points (`db->xAuth` temporarily zeroed in some internal rewrite helpers),
- ATTACH error rollback paths,
- schema reset and table/index hash updates in `build.c`.
