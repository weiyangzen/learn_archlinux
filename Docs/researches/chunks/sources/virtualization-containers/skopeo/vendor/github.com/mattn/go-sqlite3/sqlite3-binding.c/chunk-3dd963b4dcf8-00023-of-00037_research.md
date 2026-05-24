## Chunk Research Notes (`sqlite3-binding.c`, partial)

### Scope
This chunk spans multiple amalgamated SQLite modules inside one C file: tail of `trigger.c`, most of `update.c`, all of `upsert.c`, most of `vacuum.c`, large parts of `vtab.c`, and start of `wherecode.c` plus embedded `whereInt.h`.

### Trigger codegen (`trigger.c` tail)
- **Purpose:** Build and cache trigger subprograms (`SubProgram`) and emit `OP_Program` calls for row triggers, including RETURNING-trigger support.
- **Key symbols:** `codeTriggerProgram`, `codeRowTrigger`, `getRowTrigger`, `sqlite3CodeRowTrigger`, `sqlite3TriggerColmask`, `codeReturningTrigger`.
- **Dependencies:** VDBE opcode builders (`sqlite3VdbeAddOp*`), name resolution (`sqlite3ResolveExprNames`), expression duplication/deletion, parser state (`Parse`, `NameContext`), trigger metadata (`Trigger`, `TriggerPrg`).
- **Integration role:** Central dispatch between DML operations and trigger VM subprogram execution; also computes old/new column masks for optimization in UPDATE/DELETE paths.
- **Risks:** Recursive trigger behavior depends on `SQLITE_RecTriggers`; subtle error transfer between sub-parse and top parse; RETURNING path tightly coupled to register/cursor allocations.

### UPDATE engine (`update.c`)
- **Purpose:** Full UPDATE compilation pipeline for rowid tables, WITHOUT ROWID tables, views, UPDATE-FROM, triggers, FK checks, constraint handling, and virtual tables.
- **Key symbols:** `sqlite3Update`, `updateFromSelect`, `sqlite3ColumnDefault`, `indexColumnIsBeingUpdated`, `indexWhereClauseMightChange`, `updateVirtualTable`.
- **Dependencies:** WHERE planner (`sqlite3WhereBegin/End`), trigger APIs, FK APIs, index maintenance (`sqlite3GenerateRowIndexDelete`, `sqlite3CompleteInsertion`), generated column computation, VDBE opcode emission.
- **Config flags affecting behavior:**  
  `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_ENABLE_PREUPDATE_HOOK`.
- **Integration role:** Core DML path; coordinates planner output, row materialization, trigger invocation order (BEFORE/AFTER), FK validation/actions, and row-change accounting.
- **Risks:**  
  - Complex one-pass vs two-pass logic can regress correctness/perf if cursor assumptions break.  
  - BEFORE triggers can mutate/delete current row; reload logic is subtle.  
  - UPDATE-FROM and view paths rely on ephemeral tables and column offsets, easy to break in refactors.  
  - Index-update optimization (`aToOpen`, `aXRef`) must avoid false negatives to prevent corruption.

### UPSERT support (`upsert.c`)
- **Purpose:** Manage `Upsert` objects, match conflict targets to unique constraints/indexes, and route DO UPDATE execution.
- **Key symbols:** `sqlite3UpsertAnalyzeTarget`, `sqlite3UpsertOfIndex`, `sqlite3UpsertDoUpdate`, `sqlite3UpsertNextIsIPK`.
- **Dependencies:** expression compare/resolve, index metadata (including partial/expression indexes), `sqlite3Update` reuse for DO UPDATE path.
- **Integration role:** Bridges INSERT conflict detection with UPDATE machinery, including cursor realignment to conflicting row.
- **Risks:** Duplicate ON CONFLICT clauses are intentionally tolerated (`isDup`) for compatibility; conflict-target matching with collations/expressions is fragile and correctness-critical.

### VACUUM (`vacuum.c`)
- **Purpose:** Implement `VACUUM` / `VACUUM INTO` by attaching temp DB, copying schema/data, copying metadata, and replacing/committing.
- **Key symbols:** `sqlite3Vacuum`, `sqlite3RunVacuum`, helpers `execSql`, `execSqlF`.
- **Dependencies:** B-tree/pager layer (`sqlite3Btree*`, pager flags), SQL execution recursion, schema reset, transaction control.
- **Security/behavior controls:** Restricts recursively executed SQL from schema rows to `CREATE*`/`INSERT*` prefixes to mitigate schema-corruption attack vectors.
- **Integration role:** Storage maintenance path interacting with low-level pager and schema internals rather than planner.
- **Risks:** High I/O and temp-space demands; many state saves/restores (`db->flags`, trace, openFlags) must remain balanced; error paths must detach/cleanup safely.

### Virtual table framework (`vtab.c`)
- **Purpose:** Module registration/lifecycle, vtable construction (`xCreate`/`xConnect`), schema declaration (`sqlite3_declare_vtab`), transaction hooks (`xBegin/xSync/xCommit/xRollback`), savepoints, and function overloading.
- **Key symbols:** `sqlite3VtabCreateModule`, `vtabCallConstructor`, `sqlite3VtabCallConnect/Create/Destroy`, `sqlite3_vtab_config`, `sqlite3VtabBegin`, `sqlite3VtabSavepoint`, `sqlite3VtabOverloadFunction`.
- **Dependencies:** module hash (`db->aModule`), parser APIs, schema/table structs, mutex discipline, reference counting (`sqlite3VtabLock/Unlock`).
- **Integration role:** Main extension boundary for virtual tables and associated planner/runtime callbacks.
- **Risks:** Refcount and disconnect-defer semantics are subtle; misuse of `sqlite3_declare_vtab` context can corrupt state; transaction callback ordering (`aVTrans`) is correctness-sensitive.

### WHERE internals and codegen (`whereInt.h` + `wherecode.c` start)
- **Purpose:** Defines core planner/codegen structs and flags (`WhereInfo`, `WhereLoop`, `WhereTerm`, etc.) and starts loop-code generation helpers.
- **Key symbols/macros:** `WO_*`, `WHERE_*`, `WhereLevel`, `WhereLoop`, `sqlite3WhereCodeOneLoopStart`, `codeEqualityTerm`, `codeAllEqualityTerms`, `codeDeferredSeek`, `codeCursorHint`.
- **Dependencies:** VDBE opcodes, expression analyzer, index metadata, virtual table loop metadata.
- **Integration role:** Central representation for join planning and WHERE loop bytecode generation, used by SELECT/UPDATE/DELETE.
- **Risks:** Bitmask/table-count constraints (`Bitmask` width) limit join complexity; many micro-optimizations (IN early-out, seek-scan, LIKE range fixups, bloom filters, deferred seek) are easy to destabilize.

### Study notes
- Trace full UPDATE execution by following: `sqlite3Update` -> trigger masks (`sqlite3TriggerColmask`) -> constraint/FK checks -> trigger calls.
- For virtual table behavior, map lifecycle: module registration -> constructor context (`VtabCtx`) -> transaction callbacks via `aVTrans`.
- For planner internals, start with `WhereLoop.wsFlags` and `WhereLevel` fields; most codegen branches key off these flags.
- This chunk ends mid-`wherecode.c` OR-optimization commentary, so loop-finalization details are incomplete here.
