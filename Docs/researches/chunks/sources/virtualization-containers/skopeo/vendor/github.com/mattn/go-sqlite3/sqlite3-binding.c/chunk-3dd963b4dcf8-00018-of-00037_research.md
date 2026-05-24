## CHUNK `chunk-3dd963b4dcf8-00018-of-00037` (partial of `sqlite3-binding.c`)

### Scope in this chunk
This byte range spans the tail of `alter.c`, then major parts of `analyze.c`, `attach.c`, `auth.c`, and early/mid `build.c` inside the SQLite amalgamation.

### Purpose
This slice implements core schema-changing and metadata workflows:

- `ALTER TABLE` rewrite/validation internals (rename, drop column/constraint, set/add constraints).
- `ANALYZE` statistics collection (`sqlite_stat1`, optionally `sqlite_stat4`) and loading into planner structures.
- `ATTACH`/`DETACH` database management.
- Authorization hook plumbing (`sqlite3_set_authorizer` and compile-time checks during parse).
- Parser/build-time schema object creation/drop/fix-up and VDBE finalization.

### Important symbols and configuration knobs
- ALTER internals:
  - `renameQuotefixFunc`, `renameTableTest`, `dropColumnFunc`
  - `sqlite3AlterDropColumn`, `sqlite3AlterDropConstraint`, `sqlite3AlterSetNotNull`, `sqlite3AlterAddConstraint`
  - token surgery helpers: `getConstraintToken`, `getConstraint`, `quotedCompare`, `skipCreateTable`
  - internal functions registered by `sqlite3AlterFunctions()`: `sqlite_drop_column`, `sqlite_drop_constraint`, `sqlite_add_constraint`, etc.
- ANALYZE internals:
  - `openStatTable`, `analyzeOneTable`, `analyzeDatabase`, `sqlite3Analyze`
  - accumulator pipeline: `stat_init` / `stat_push` / `stat_get` (`StatAccum`, `StatSample`)
  - load path: `decodeIntArray`, `analysisLoader`, `sqlite3AnalysisLoad`, `loadStat4`
- ATTACH/DETACH:
  - `attachFunc`, `detachFunc`, `codeAttach`, `sqlite3Attach`, `sqlite3Detach`
- Authorization:
  - `sqlite3_set_authorizer`, `sqlite3AuthReadCol`, `sqlite3AuthRead`, `sqlite3AuthCheck`, auth context push/pop
- Build/parser plumbing:
  - table/index lookup: `sqlite3FindTable`, `sqlite3LocateTable`, `sqlite3FindIndex`
  - DDL assembly: `sqlite3StartTable`, `sqlite3AddColumn`, `sqlite3AddPrimaryKey`, `sqlite3EndTable`, `sqlite3DropTable`
  - without-rowid conversion: `convertToWithoutRowidTable`
  - statement finalization: `sqlite3FinishCoding`, `sqlite3NestedParse`

Compile-time gates seen here include `SQLITE_ALTER_TABLE`, `SQLITE_ENABLE_STAT4`, `SQLITE_OMIT_*` feature strips, `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_COSTMULT`, `SQLITE_ENABLE_GENERATED_COLUMNS`, `SQLITE_OMIT_AUTHORIZATION`, etc.

### Dependencies and integration role
- Heavy coupling to parser/AST (`Parse`, `Expr`, `Select`, `Trigger`, `SrcList`), schema structs (`Table`, `Index`, `Schema`), and VDBE opcode generation.
- ALTER logic uses internal SQL UDFs + `sqlite3NestedParse()` to rewrite `sqlite_schema` text, then reload/retest schema.
- ANALYZE writes and later reads `sqlite_stat*`; planner estimates (`aiRowLogEst`, STAT4 samples) are updated from these tables.
- ATTACH/DETACH integrates VFS/Btree open/close, schema re-init, and statement expiration.
- Authorization hooks are consulted during parse/compile paths (unless explicitly suppressed for internal operations).

### Risks / sharp edges
- SQL text surgery (`dropConstraintFunc`, `dropColumnFunc`) is tokenizer-driven and sensitive to malformed/corrupt DDL text.
- Multiple paths intentionally disable auth callbacks (`db->xAuth = 0`) for internal parsing/rewrites; this is necessary but security-sensitive.
- `writable_schema` mode can suppress hard failures and return original SQL, potentially masking schema issues.
- STAT4 sampling/allocation paths are memory-intensive and complex; mistakes affect planner quality and stability.
- Many routines rely on schema mutex/Btree lock invariants; misuse can cause subtle corruption/race bugs.

### Study notes
- Follow ALTER execution chain: parser entry (`sqlite3Alter*`) -> internal UDF rewrite -> `renameReloadSchema`/`renameTestSchema`.
- For planner behavior, trace `stat_push` accumulation and `stat_get` outputs into `sqlite_stat1/stat4`.
- For connection state changes, trace `codeAttach` -> `attachFunc`/`detachFunc` and subsequent schema reset/reload paths.
- `build.c` in this range is foundational: most higher-level DDL features eventually pass through these helpers.
