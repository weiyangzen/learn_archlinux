## Chunk `chunk-0705c8edb70c-00023-of-00037` research notes (`sqlite3.c`, partial)

This chunk spans the end of trigger codegen plus major portions of `update.c`, `upsert.c`, `vacuum.c`, `vtab.c`, and the start of `wherecode.c`/embedded `whereInt.h`.

### 1) Trigger subprogram generation (`trigger.c` tail)
- **Purpose**: Build/caches per-trigger VDBE subprograms (`TriggerPrg`) and emit `OP_Program` calls for row triggers.
- **Important symbols/config**:
  - `codeRowTrigger()`, `getRowTrigger()`, `sqlite3CodeRowTriggerDirect()`, `sqlite3CodeRowTrigger()`, `sqlite3TriggerColmask()`
  - `transferParseError()` propagates sub-parse failures.
  - Gated by `!SQLITE_OMIT_TRIGGER`.
- **Dependencies**: `Parse`, `Vdbe`, `SubProgram`, name resolution (`sqlite3ResolveExprNames`), trigger step codegen, column-mask tracking (`oldmask/newmask`).
- **Integration role**: Core bridge from parsed trigger metadata to executable VM subprograms, reused across DML and FK-trigger-like paths.
- **Risks**:
  - Recursive-trigger behavior depends on `SQLITE_RecTriggers` and `P5` of `OP_Program`.
  - Trigger `WHEN`/column-mask correctness directly affects both semantics and UPDATE/DELETE load optimization.
- **Study notes**: Track `pTop->pTriggerPrg` cache lifecycle and how `aColmask` feeds later column-loading decisions.

### 2) UPDATE execution (`update.c`)
- **Purpose**: End-to-end UPDATE compilation for rowid/without-rowid tables, views, triggers, FK, generated columns, UPDATE-FROM, UPSERT-path updates, and virtual tables.
- **Important symbols/config**:
  - Main: `sqlite3Update()`
  - Helpers: `sqlite3ColumnDefault()`, `indexColumnIsBeingUpdated()`, `indexWhereClauseMightChange()`, `updateFromSelect()`, `updateVirtualTable()`
  - Macros: `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_ENABLE_PREUPDATE_HOOK`.
- **Dependencies**: WHERE planner (`sqlite3WhereBegin/End`, one-pass modes), trigger engine, FK engine, index/keyinfo APIs, VDBE opcodes (`OpenEphemeral`, `NotFound`, `Delete`, `FinishSeek`, etc.).
- **Integration role**: Central DML orchestrator; coordinates constraints, index maintenance, hook behavior, trigger firing order, FK checks/actions.
- **Risks**:
  - False-negative in “index affected?” logic can corrupt index (explicitly noted in comments).
  - BEFORE-trigger reload semantics are subtle; row may be deleted/changed mid-update.
  - One-pass vs two-pass correctness depends on constraints (subqueries, replace paths, key changes).
- **Study notes**: Follow register layout (`regOldRowid/regNewRowid/regOld/regNew`) and branching on `HasRowid`, `nChangeFrom`, `pUpsert`, `eOnePass`.

### 3) UPSERT handling (`upsert.c`)
- **Purpose**: Own `Upsert` object lifecycle, conflict-target analysis, and DO UPDATE lowering to `sqlite3Update()`.
- **Important symbols/config**:
  - `sqlite3UpsertNew/Dup/Delete`, `sqlite3UpsertAnalyzeTarget()`, `sqlite3UpsertOfIndex()`, `sqlite3UpsertDoUpdate()`, `sqlite3UpsertNextIsIPK()`
  - Gated by `!SQLITE_OMIT_UPSERT`.
- **Dependencies**: Index metadata (unique/partial/expression indexes), expression compare/resolution, INSERT runtime cursor state (`iDataCur/iIdxCur`), VDBE seek ops.
- **Integration role**: Resolves ON CONFLICT target -> specific unique/IPK constraint and dispatches the matching DO UPDATE plan.
- **Risks**:
  - Duplicate ON CONFLICT clauses are silently marked `isDup` (back-compat behavior), potentially surprising.
  - Correctness hinges on conflict-target/index-expression equivalence and collation matching.
- **Study notes**: Inspect how IPK conflict path differs from secondary-index conflict and how `excluded.*` real-affinity is normalized before UPDATE.

### 4) VACUUM implementation (`vacuum.c`)
- **Purpose**: Implements parser opcode emission (`sqlite3Vacuum`) and runtime `OP_Vacuum` (`sqlite3RunVacuum`) including `VACUUM INTO`.
- **Important symbols/config**:
  - `execSql()/execSqlF()` recursive SQL executor with CREATE/INSERT guard.
  - `sqlite3RunVacuum()` does attach-copy-schema-copy-data-copy-meta-commit-detach flow.
  - Gated by `!SQLITE_OMIT_VACUUM && !SQLITE_OMIT_ATTACH`.
- **Dependencies**: Btree/pager APIs, schema SQL replay, transaction state, flags/modes (`WAL`, safety/journal/pager flags), attached DB management.
- **Integration role**: Database compaction/rewrite pathway with strict state transitions and metadata preservation.
- **Risks**:
  - Heavy disk/temp usage and multi-phase writes.
  - Security-sensitive schema SQL replay; guarded by CREATE/INSERT prefix checks.
  - State restoration is delicate (`db->flags`, `mDbFlags`, `autoCommit`, schema reset).
- **Study notes**: Follow saved/restored DB state fields and `aCopy[]` metadata semantics (schema cookie bump, encoding/version preservation).

### 5) Virtual table core support (`vtab.c`)
- **Purpose**: Module registration, vtab constructor/destructor wiring, transaction/savepoint hooks, parser support for `CREATE VIRTUAL TABLE`, and runtime helper APIs.
- **Important symbols/config**:
  - Module lifecycle: `sqlite3_create_module[_v2]`, `sqlite3_drop_modules`, `sqlite3VtabCreateModule`, `sqlite3VtabModuleUnref`
  - Object lifecycle: `sqlite3VtabLock/Unlock`, `sqlite3VtabDisconnect/Clear/UnlockList`, `vtabCallConstructor()`
  - Parser APIs: `sqlite3VtabBeginParse/FinishParse`, `sqlite3_declare_vtab`, argument accumulators
  - Txn/savepoint: `sqlite3VtabBegin/Sync/Commit/Rollback/Savepoint`
  - Misc: overload (`sqlite3VtabOverloadFunction`), eponymous init/clear, `sqlite3_vtab_config`, `sqlite3_vtab_on_conflict`
  - Gated by `!SQLITE_OMIT_VIRTUALTABLE`.
- **Dependencies**: Hash table of modules, schema/table objects, parser sub-parse for declare, VDBE ops (`OP_VCreate`, etc.), mutex and shared-cache invariants.
- **Integration role**: Entire extension boundary between SQLite core planner/executor and external vtab module implementations.
- **Risks**:
  - Refcount/disconnect ordering bugs can leak or use-after-free.
  - Constructor recursion/misuse guarded but still high-complexity.
  - Security posture affected by `SQLITE_VTAB_INNOCUOUS`/`DIRECTONLY` risk flags and defensive-mode interactions.
- **Study notes**: Map `VtabCtx` scope rules (`declare_vtab/config` only during xCreate/xConnect) and transaction array `db->aVTrans` behavior.

### 6) WHERE planner internals + codegen entry (`whereInt.h` + `wherecode.c` start)
- **Purpose**: Defines planner/core structs and flags (`WhereInfo`, `WhereLoop`, `WhereTerm`, etc.) and begins loop codegen/explain helpers.
- **Important symbols/config**:
  - Data model: `WhereLevel`, `WhereLoop`, `WherePath`, `WhereClause`, `WhereTerm`, `WhereMaskSet`
  - Operator/plan flags: `WO_*`, `WHERE_*`
  - Explain helpers: `sqlite3WhereExplainOneScan()`, `sqlite3WhereAddExplainText()`, bloom explain
  - Codegen helpers: `disableTerm()`, `codeEqualityTerm()`, `codeAllEqualityTerms()`, `codeDeferredSeek()`, `filterPullDown()`, `sqlite3WhereCodeOneLoopStart()` (partial in chunk).
  - Macros: `SQLITE_OMIT_EXPLAIN`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_LIKE_DOESNT_MATCH_BLOBS`.
- **Dependencies**: VDBE opcode layer, expression walker/normalizer, index metadata, join semantics (LEFT/RIGHT), virtual table planning interfaces.
- **Integration role**: This is the planner-to-bytecode boundary for WHERE loops; determines scan/search strategy realization and many runtime optimizations.
- **Risks**:
  - Term-disabling and outer-join provenance (`EP_OuterON`) are correctness-critical.
  - IN/skip-scan/range-affinity/bloom/filter interactions are dense and easy to regress.
  - Cursor-hint rewriting must not alter semantics (especially LEFT JOIN and non-deterministic/subquery terms).
- **Study notes**: Trace one path through `sqlite3WhereCodeOneLoopStart()` for each major case (virtual table, rowid equality/range, indexed range, multi-OR) and compare generated opcodes.
