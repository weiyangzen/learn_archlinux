## Chunk Notes: `sqlite3.c` (amalgamated excerpt)

### 1) `trigger.c` tail (RETURNING + row-trigger program generation)
- **Purpose:** Builds VDBE subprograms for row triggers, including special handling for `RETURNING`.
- **Key symbols:** `codeReturningTrigger()`, `codeTriggerProgram()`, `codeRowTrigger()`, `getRowTrigger()`, `sqlite3CodeRowTrigger()`, `sqlite3TriggerColmask()`.
- **Important behavior:**
  - `RETURNING` trigger code materializes result rows into an internal cursor (`iRetCur`) using `OP_MakeRecord` + `OP_Insert`.
  - Trigger-step conflict policy inheritance: statement-level `OR ...` overrides trigger-step `orconf`.
  - Trigger subprograms are cached (`TriggerPrg`) per `(Trigger*, orconf)`.
  - Column-usage masks (`oldmask/newmask`) are computed for load-avoidance optimizations.
- **Dependencies:** `Parse`, `Vdbe`, `Trigger/TriggerStep`, name resolution, expression duplication/deletion, VDBE opcodes (`OP_Program`, `OP_Halt`, etc.).
- **Risks:** recursion/`SQLITE_RecTriggers` behavior, subtle mismatch handling for `RETURNING` triggers during UPSERT UPDATE path, and error transfer between sub-parses.

---

### 2) `update.c` (core UPDATE compilation, including `UPDATE ... FROM`)
- **Purpose:** Full codegen path for `UPDATE` on ordinary tables, views, and virtual tables.
- **Key symbols:** `sqlite3Update()`, `updateFromSelect()`, `updateVirtualTable()`, `sqlite3ColumnDefault()`, `indexColumnIsBeingUpdated()`, `indexWhereClauseMightChange()`.
- **Important behavior:**
  - Builds `aXRef` mapping of table columns to SET expressions; detects rowid/PK changes.
  - Handles generated columns, trigger masks (`sqlite3TriggerColmask()`), FK checks/actions, and constraint checks.
  - Chooses one-pass vs two-pass update strategy; may spool keys/rows into ephemeral tables.
  - `UPDATE ... FROM` path uses `updateFromSelect()` to precompute target row identity + new expressions.
  - Virtual table updates may use one-pass VUpdate or ephemeral staging table.
- **Dependencies:** where planner (`sqlite3WhereBegin/End`), trigger subsystem, FK subsystem, index metadata, VDBE opcodes for seek/delete/insert/update.
- **Risks:** high complexity around one-pass eligibility, BEFORE-trigger reload semantics, REPLACE side effects, and rowid/PK mutation correctness.

---

### 3) `upsert.c` (UPSERT object lifecycle + DO UPDATE execution)
- **Purpose:** Manages `Upsert` AST objects and resolves ON CONFLICT targets to concrete unique constraints.
- **Key symbols:** `sqlite3UpsertNew/Delete/Dup()`, `sqlite3UpsertAnalyzeTarget()`, `sqlite3UpsertOfIndex()`, `sqlite3UpsertDoUpdate()`.
- **Important behavior:**
  - Conflict-target analysis matches ON CONFLICT columns/expressions (+ partial-index WHERE) to unique indexes or rowid.
  - Supports chained/multi-clause ON CONFLICT with duplicate-clause detection (`isDup`).
  - DO UPDATE path seeks conflicting row then reuses `sqlite3Update()` with `OE_Abort`.
- **Dependencies:** expression comparison/resolution, index metadata (including expression indexes), UPDATE code path.
- **Risks:** target matching is strict and expression-sensitive; duplicate ON CONFLICT clauses may be silently marked redundant for compatibility.

---

### 4) `vacuum.c` (VACUUM/VACUUM INTO runtime)
- **Purpose:** Implements `VACUUM` command by building a temporary attached DB, copying schema/data, then replacing/copying back.
- **Key symbols:** `sqlite3Vacuum()`, `sqlite3RunVacuum()`, helpers `execSql()`/`execSqlF()`.
- **Important behavior:**
  - Guards against running inside transaction or with other active statements.
  - Temporarily changes DB flags (schema writable, checks/FK behavior, attach permissions).
  - Mirrors schema/data with controlled SQL execution (sub-SQL restricted to `CREATE`/`INSERT` prefixes).
  - Preserves selected meta values and increments schema cookie.
- **Dependencies:** pager/btree APIs, attach/detach flows, schema reset, transaction state.
- **Risks:** file/lock/journal mode edge cases (`WAL`, `VACUUM INTO` existing file), and correctness depends on careful flag/state restoration.

---

### 5) `vtab.c` (virtual table framework plumbing)
- **Purpose:** Module registration, virtual table connect/create/destroy lifecycle, transaction callbacks, and API glue.
- **Key symbols:** `sqlite3_create_module(_v2)`, `sqlite3_drop_modules()`, `sqlite3_declare_vtab()`, `sqlite3_vtab_config()`, `sqlite3VtabBegin/Commit/Rollback/Savepoint()`, `sqlite3VtabOverloadFunction()`, `sqlite3VtabMakeWritable()`.
- **Important behavior:**
  - Refcounted `Module` and `VTable` objects with deferred disconnect lists.
  - Constructor path (`vtabCallConstructor`) enforces declare-schema contract and processes `hidden` columns.
  - Supports eponymous virtual tables when `xCreate==xConnect` or connect-only.
  - Transaction hooks are coordinated through `db->aVTrans`.
- **Dependencies:** parser table-building paths, module callbacks (`xCreate/xConnect/xUpdate/...`), mutex/schema locks.
- **Risks:** lifecycle/refcount correctness, concurrency/lock discipline, and misuse handling for public APIs.

---

### 6) `whereInt.h` + `wherecode.c` excerpt (planner structures + loop codegen helpers)
- **Purpose:** Internal planner data model (`WhereInfo`, `WhereLoop`, `WhereTerm`, etc.) and WHERE-loop VDBE generation utilities.
- **Key symbols/macros:** `WhereLevel`, `WhereLoop`, `WhereTerm`, `WO_*`, `WHERE_*` flags, `sqlite3WhereCodeOneLoopStart()`, `codeEqualityTerm()`, `codeAllEqualityTerms()`, `codeINTerm()`, explain helpers.
- **Important behavior in excerpt:**
  - Builds EXPLAIN text for scans/searches and bloom filters.
  - Disables redundant WHERE terms safely (`disableTerm()`), with JOIN-sensitive protections.
  - Handles IN-loop machinery, range bounds, affinity application, skip-scan, deferred seek, partial-index implication marking, bloom-filter pull-down.
- **Dependencies:** planner output from `where.c`, expression analysis/resolution, VDBE opcode layer, optional features (`EXPLAIN`, scanstatus, cursor hints).
- **Risks:** correctness-sensitive interaction of term disabling, outer-join semantics, transitive constraints, and index-range boundary logic.

---

## Integration Role (overall chunk)
- This chunk is core **SQL-to-VDBE compilation and execution plumbing** for DML/maintenance/virtual-table/planner paths.
- It sits between parser/AST structures and low-level VM opcodes, with many compile-time feature gates affecting behavior and code shape.

## Study Notes
- Read next with: `where.c` (planner search), `vdbe.c`/opcode docs (runtime meaning of generated ops), `insert.c`/`delete.c` (symmetry with update/upsert/trigger flows), and FK/trigger docs for edge-case semantics.
- Track compile-time options in this area: `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_OMIT_VACUUM`, `SQLITE_RecTriggers`.
