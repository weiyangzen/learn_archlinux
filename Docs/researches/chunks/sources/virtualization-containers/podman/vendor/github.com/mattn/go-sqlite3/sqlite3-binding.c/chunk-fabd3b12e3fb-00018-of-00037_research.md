## Chunk Notes — `sqlite3-binding.c` (bytes 4456448–4718592)

This chunk spans the end of SQLite `alter.c`, then large portions of `analyze.c`, `attach.c`, `auth.c`, and early `build.c` inside the amalgamation.

### 1) ALTER TABLE internals (end of `alter.c`)
- **Purpose:** Implements schema-text rewriting and runtime data migration for `ALTER TABLE` operations (`DROP COLUMN`, drop/add constraints, set/drop `NOT NULL`, quote-fix, post-rename validation).
- **Important symbols:**
  - Rename/validation UDFs: `renameQuotefixFunc`, `renameTableTest`
  - SQL text tokenizers/editors: `getConstraintToken`, `getConstraint`, `quotedCompare`, `skipCreateTable`
  - Constraint/column SQL UDFs: `dropColumnFunc`, `dropConstraintFunc`, `addConstraintFunc`, `findConstraintFunc`, `failConstraintFunc`
  - Parse/codegen entrypoints: `sqlite3AlterDropColumn`, `sqlite3AlterDropConstraint`, `sqlite3AlterSetNotNull`, `sqlite3AlterAddConstraint`
  - Registration: `sqlite3AlterFunctions`
- **Configuration gates:** `SQLITE_ALTER_TABLE`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_AUTHORIZATION`, `SQLITE_OMIT_GENERATED_COLUMNS`.
- **Dependencies:** Parse/walker machinery (`Parse`, `Walker`, `renameParseSql`), `sqlite_schema` SQL rewrites via `sqlite3NestedParse`, VDBE op emission, schema reload (`renameReloadSchema`), auth hook toggling.
- **Integration role:** These functions are internal UDF-assisted building blocks used by parser/codegen paths to transform DDL text and keep schema+data consistent after ALTER operations.
- **Risks:** Token-offset string surgery is sensitive to malformed/corrupt SQL text; behavior diverges with `writable_schema`; constraint-drop only supports specific constraint classes; row rewrite path for drop-column is complex and regression-prone.

### 2) ANALYZE/statistics pipeline (`analyze.c`)
- **Purpose:** Collects and loads planner stats (`sqlite_stat1`, optionally `sqlite_stat4`) for index/table cardinality and histogram guidance.
- **Important symbols:**
  - Table prep: `openStatTable`
  - State structs: `StatAccum`, `StatSample`
  - UDF trio: `statInit`, `statPush`, `statGet` (+ `callStatGet`)
  - Codegen: `analyzeOneTable`, `analyzeDatabase`, `analyzeTable`, `sqlite3Analyze`
  - Stat parsing/loading: `decodeIntArray`, `analysisLoader`, `loadStatTbl`, `loadStat4`, `sqlite3AnalysisLoad`
- **Configuration gates:** `SQLITE_OMIT_ANALYZE`, `SQLITE_ENABLE_STAT4`, `SQLITE_STAT4_SAMPLES`, `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_COSTMULT`.
- **Dependencies:** VDBE program generation (`OP_OpenRead`, `OP_Count`, `OP_Insert`, `OP_LoadAnalysis`), index metadata (`Index.aiRowLogEst`, samples), schema hash iteration, internal SQL execution.
- **Integration role:** Bridges runtime sampling and planner metadata hydration; affects query plan quality globally after `ANALYZE` or analysis reload.
- **Risks:** STAT4 adds memory/CPU overhead and complex sample selection logic; stale/corrupt stat rows can skew plans; sampling-limit path (`nAnalysisLimit`) trades precision for speed.

### 3) ATTACH/DETACH and schema-fixing (`attach.c` portion)
- **Purpose:** Implements `ATTACH`/`DETACH` execution and schema reference-fixing for DDL objects (views/triggers/indexes) so cross-db references are controlled.
- **Important symbols:**
  - Execution UDFs: `attachFunc`, `detachFunc`
  - Parser bridge: `codeAttach`, `sqlite3Attach`, `sqlite3Detach`
  - Fixer walkers: `fixExprCb`, `fixSelectCb`, `sqlite3FixInit`, `sqlite3FixSrcList`, `sqlite3FixSelect`, `sqlite3FixExpr`, `sqlite3FixTriggerStep`
- **Configuration gates:** `SQLITE_OMIT_ATTACH`, `SQLITE_OMIT_AUTHORIZATION`, `SQLITE_OMIT_TRIGGER`.
- **Dependencies:** Btree/VFS open/close, schema re-init, auth callbacks, trigger hash updates on detach.
- **Integration role:** Maintains connection-level database array and enforces semantic correctness for object definitions scoped to a schema.
- **Risks:** Attach/detach interacts with transaction state, schema resets, and lock state; failure paths must unwind `db->aDb[]` cleanly.

### 4) Authorization hooks (`auth.c` portion)
- **Purpose:** Provides compile-time permission checks via `sqlite3_set_authorizer` and helper checks during parse/resolution.
- **Important symbols:** `sqlite3_set_authorizer`, `sqlite3AuthReadCol`, `sqlite3AuthRead`, `sqlite3AuthCheck`, `sqlite3AuthContextPush/Pop`.
- **Configuration gate:** `SQLITE_OMIT_AUTHORIZATION`.
- **Integration role:** Central policy gate used broadly by parser and DDL/DML codegen.
- **Risks:** Incorrect callback return handling can deny valid operations or mask reads (`SQLITE_IGNORE` mutates expressions to `TK_NULL`).

### 5) Core schema/build helpers (start of `build.c` in this chunk)
- **Purpose:** Foundational DDL infrastructure: table locks, parse finalization, schema lookups/reset, table/index lifecycle, CREATE TABLE/VIEW plumbing, WITHOUT ROWID transforms, DROP TABLE path.
- **Important symbols (high-impact in this slice):**
  - Finalization/code orchestration: `sqlite3FinishCoding`, `sqlite3NestedParse`
  - Schema lookup/reset: `sqlite3FindTable`, `sqlite3LocateTable`, `sqlite3FindIndex`, `sqlite3ResetAllSchemasOfConnection`
  - Table creation path: `sqlite3StartTable`, `sqlite3AddColumn`, `sqlite3AddPrimaryKey`, `sqlite3EndTable`, `convertToWithoutRowidTable`
  - Drop path: `sqlite3CodeDropTable`, `sqlite3DropTable`, `destroyTable`
- **Integration role:** This is the central glue that most parser reductions feed into.
- **Risks:** High coupling to parser state (`Parse` registers/opcodes/tokens); many branches gated by compile-time flags and special parse modes.

## Study Notes
1. For ALTER behavior, trace: parser entrypoint (`sqlite3Alter*`) -> internal UDF SQL rewrite -> `renameReloadSchema` -> validation pass.  
2. For ANALYZE, focus on `stat_init/push/get` lifecycle and where `STAT_GET_*` values are consumed in VDBE loops.  
3. For schema safety, pay attention to places temporarily disabling auth (`db->xAuth = 0`) and restoring it on all exits.  
4. In this amalgamated file, logical module boundaries (`alter.c`, `analyze.c`, etc.) are critical for navigation; treat each as its original source unit.
