## Chunk `chunk-0705c8edb70c-00018-of-00037` (`sqlite3.c`)

**Purpose in this chunk**
- Implements core schema-mutation and metadata plumbing across SQLite internals: `ALTER TABLE` helpers, `ANALYZE` statistics collection/loading, `ATTACH/DETACH`, authorizer hooks, and large parts of table/index build/drop logic.
- This is infrastructure code used by parser/codegen and VDBE execution, not user-facing SQL layer code.

**Major symbol groups and what they do**
- `rename*` / alter helpers:
  - `renameQuotefixFunc`, `renameTableTest`, `dropColumnFunc`, `sqlite3AlterDropColumn`, `sqlite3AlterFunctions`.
  - Parse DDL, walk AST, edit SQL text via token maps, validate post-rename parseability, and rewrite table rows for `DROP COLUMN`.
- `ANALYZE` pipeline:
  - `openStatTable`, `statInit/statPush/statGet`, `analyzeOneTable`, `analyzeDatabase`, `analyzeTable`, `sqlite3Analyze`.
  - Builds VDBE programs to scan indexes/tables, produce `sqlite_stat1` and optional `sqlite_stat4` samples.
  - `sqlite3AnalysisLoad`, `analysisLoader`, `decodeIntArray`, `loadStat4/loadStatTbl` load planner stats back into schema/index structures.
- `ATTACH/DETACH`:
  - `resolveAttachExpr`, `attachFunc`, `detachFunc`, `codeAttach`, `sqlite3Attach`, `sqlite3Detach`.
  - Manages `db->aDb[]`, opens/closes btrees, schema init, and error rollback paths.
- Authorization:
  - `sqlite3_set_authorizer`, `sqlite3AuthCheck`, `sqlite3AuthRead`, `sqlite3AuthReadCol`, auth context push/pop.
  - Central compile-time access control checks and expression rewriting on `SQLITE_IGNORE`.
- Build/schema core:
  - Table locks (`sqlite3TableLock`, `codeTableLocks`), finish codegen (`sqlite3FinishCoding`), nested parse (`sqlite3NestedParse`), object lookup (`sqlite3FindTable/Index`, `sqlite3LocateTable`), schema reset/collapse, create/drop table/index/FK helpers, WITHOUT ROWID conversion, generated column handling.

**Important configuration/compile-time gates**
- `SQLITE_OMIT_*` gates around major features:
  - `SQLITE_OMIT_ALTERTABLE`, `SQLITE_OMIT_ANALYZE`, `SQLITE_OMIT_ATTACH`, `SQLITE_OMIT_AUTHORIZATION`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_CHECK`.
- Statistics feature flags:
  - `SQLITE_ENABLE_STAT4` (and legacy comments for STAT2/STAT3 behavior).
- Behavior flags at runtime:
  - `SQLITE_LegacyAlter`, `SQLITE_WriteSchema`/`SQLITE_Defensive`, `SQLITE_DqsDML/DDL`, `SQLITE_AttachWrite`, `SQLITE_AttachCreate`.

**Dependencies and integration role**
- Tight coupling to parser structures (`Parse`, `Table`, `Index`, `Expr`, `Select`, `Trigger`) and schema containers (`Schema`, hash tables).
- Heavy VDBE opcode emission (`OP_OpenRead`, `OP_Count`, `OP_Insert`, `OP_LoadAnalysis`, `OP_Destroy`, `OP_TableLock`, etc.).
- Btree/pager integration for locking, open/close, schema cookies, and root-page updates.
- Query planner integration via `sqlite_stat1/sqlite_stat4` decode and population of `aiRowLogEst`, `aSample`, `aAvgEq`.
- Security integration via authorizer callbacks and defensive modes.

**Key risks / fragility points**
- SQL text rewriting for ALTER features is token-position based; malformed/corrupt schema SQL and edge quoting are high-risk paths.
- `DROP COLUMN` rewrites records row-by-row with affinity tweaks and PK/WITHOUT ROWID special cases; subtle regression risk.
- Stats sampling logic (`STAT4`) is complex and stateful (`StatAccum`); mistakes can silently skew planner quality.
- ATTACH/DETACH mutates `db->aDb[]` and schema state with many error branches; rollback correctness is critical.
- Authorizer bypass in internal routines (`db->xAuth = 0`) is intentional but security-sensitive if mis-scoped.
- Many OOM/corruption fallbacks (`SQLITE_CORRUPT_BKPT`, `sqlite3WritableSchema`) alter error behavior paths.

**Study notes**
- For ALTER flow, trace: `sqlite3AlterDropColumn` -> internal UDF `sqlite_drop_column` -> schema reload/test.
- For ANALYZE, follow: `sqlite3Analyze` -> `analyzeOneTable` -> `stat_*` UDF state machine -> `sqlite3AnalysisLoad`.
- For attachment lifecycle, study `attachFunc` success/failure cleanup and `sqlite3CollapseDatabaseArray`.
- For schema build/drop behavior, anchor on `sqlite3StartTable`, `sqlite3EndTable`, `sqlite3CreateIndex`, `sqlite3DropTable`, and WITHOUT ROWID conversion logic.
