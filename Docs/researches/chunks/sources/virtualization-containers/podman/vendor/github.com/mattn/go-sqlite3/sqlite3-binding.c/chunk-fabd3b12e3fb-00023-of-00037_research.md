## Chunk Notes: `sqlite3-binding.c` (trigger/update/upsert/vacuum/vtab/wherecode slice)

### Purpose in this chunk
This slice is core SQLite execution/compiler logic for:
- Trigger subprogram compilation and dispatch.
- `UPDATE` planning/codegen for rowid, WITHOUT ROWID, view, virtual table, `UPDATE ... FROM`, triggers, FK, generated columns, and one-pass optimizations.
- UPSERT target analysis and `DO UPDATE` execution path.
- `VACUUM`/`VACUUM INTO` orchestration.
- Virtual table module lifecycle (`create/connect/declare/config/transaction hooks`).
- WHERE planner internal structs/flags and early codegen helpers for scan/explain/range/in-loop handling.

### Important symbols and configuration
- Trigger pipeline:
  - `codeTriggerProgram`, `codeRowTrigger`, `getRowTrigger`, `sqlite3CodeRowTriggerDirect`, `sqlite3CodeRowTrigger`, `sqlite3TriggerColmask`.
  - RETURNING integration via `codeReturningTrigger` and subquery/expr resolution.
- UPDATE pipeline:
  - `sqlite3Update`, `updateFromSelect`, `updateVirtualTable`, `sqlite3ColumnDefault`.
  - Optimization helpers: `indexColumnIsBeingUpdated`, `indexWhereClauseMightChange`, `codeAllEqualityTerms`, `codeEqualityTerm`, `codeINTerm`.
- UPSERT:
  - `sqlite3UpsertAnalyzeTarget`, `sqlite3UpsertDoUpdate`, `sqlite3UpsertOfIndex`, `sqlite3UpsertNextIsIPK`.
- VACUUM:
  - `sqlite3Vacuum` (parse/codegen) and `sqlite3RunVacuum` (runtime implementation), helpers `execSql`, `execSqlF`.
- Virtual tables:
  - `sqlite3_create_module[_v2]`, `sqlite3VtabCallConnect/Create/Destroy`, `sqlite3_declare_vtab`, `sqlite3_vtab_config`, `sqlite3_vtab_on_conflict`.
  - Ref/lifetime controls: `sqlite3VtabLock/Unlock`, `vtabDisconnectAll`, `sqlite3VtabUnlockList`.
- Planner internals:
  - Structs `WhereInfo`, `WhereLoop`, `WhereLevel`, `WhereTerm`, `WhereClause`, `WhereMaskSet`.
  - Flags/macros like `WO_*`, `WHERE_*`, planner limits `SQLITE_QUERY_PLANNER_LIMIT(_INCR)`.
- Feature gates in this chunk:
  - `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_UPSERT`, `SQLITE_OMIT_VACUUM`, `SQLITE_OMIT_ATTACH`,
    `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_ENABLE_CURSOR_HINTS`,
    `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_ENABLE_EXPLAIN_COMMENTS`,
    `SQLITE_LIKE_DOESNT_MATCH_BLOBS`, `SQLITE_ENABLE_API_ARMOR`.

### Dependencies and integration role
- Heavy coupling to parser/AST (`Parse`, `Expr`, `ExprList`, `SrcList`, `Select`), VM builder (`Vdbe` opcodes), schema objects (`Table`, `Index`, `Trigger`, `Module`, `VTable`), btree/pager, FK/constraint subsystems.
- `sqlite3Update` is a central coordinator: it bridges name resolution, where-planning, trigger firing, FK checks/actions, constraint checks, index maintenance, and result counting.
- Trigger code is compiled once into `SubProgram` and reused via `OP_Program`, with recursion policy controlled by `SQLITE_RecTriggers`.
- Virtual table paths integrate both SQL planner (`WHERE_VIRTUALTABLE`) and runtime callbacks (`xFilter/xNext/xUpdate/xSync/...`), including transaction/savepoint propagation.
- WHERE codegen helpers in this slice show how loop terms become concrete VDBE seek/range/filter instructions and EQP/scanstatus metadata.

### Risks and sharp edges
- Correctness-sensitive optimization points:
  - Index-update pruning (`indexColumnIsBeingUpdated`, partial-index checks) must avoid false negatives.
  - One-pass update eligibility and cursor reuse can misbehave if constraints are underestimated.
  - Trigger column masks and BEFORE-trigger reload logic are subtle and easy to regress.
- Virtual table lifecycle/concurrency:
  - Refcount and deferred disconnect (`pDisconnect`) are mutex-sensitive.
  - `sqlite3_declare_vtab` misuse or incomplete declaration causes hard failures.
- VACUUM safety:
  - Temporary attach/copy flow manipulates global DB flags and schema state; errors must restore state exactly.
  - `VACUUM INTO` rejects pre-existing non-empty targets.
- UPSERT ambiguity:
  - Duplicate ON CONFLICT targets are tolerated (`isDup`) for compatibility, which can hide dead clauses.
- Amalgamation maintenance risk:
  - Many compile-time branches create behavior drift across builds; testing must match enabled macros.

### Study notes
- Trace update flow starting at `sqlite3Update` with these decision forks:
  - `IsVirtual`, `isView`, `nChangeFrom`, `pUpsert`, `eOnePass`, `chngKey`.
- For trigger behavior, follow `sqlite3CodeRowTrigger` → `sqlite3CodeRowTriggerDirect` → `OP_Program`.
- For UPSERT debugging, map conflict target resolution in `sqlite3UpsertAnalyzeTarget` before inspecting `sqlite3UpsertDoUpdate`.
- For vtab issues, inspect constructor path (`vtabCallConstructor`) and transaction hooks (`sqlite3VtabBegin/Sync/Commit/Rollback/Savepoint`).
- For planner/codegen understanding, pair `WhereLoop.wsFlags` meanings with `sqlite3WhereCodeOneLoopStart` branches (IPK, indexed range, virtual table, OR paths).
