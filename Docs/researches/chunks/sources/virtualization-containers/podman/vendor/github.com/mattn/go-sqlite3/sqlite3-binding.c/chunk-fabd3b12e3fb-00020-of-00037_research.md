### Chunk Scope (partial `sqlite3-binding.c` amalgamation)
This chunk is a **cross-file slice inside one amalgamated C source** and covers tails/starts of: `fkey.c`, `insert.c`, `legacy.c`, `loadext.c` (plus embedded `sqlite3ext.h`), and generated `pragma.h`.

### 1) `fkey.c` tail — FK enforcement, action trigger synthesis, cleanup
**Purpose**
- Generates VDBE code for foreign-key validation and actions (check parent/child existence, deferred counters, cascade/set-null/set-default/restrict behavior).
- Maintains FK trigger cache and FK metadata lifecycle.

**Important symbols / config**
- Core routines: `sqlite3FkCheck`, `sqlite3FkActions`, `sqlite3FkRequired`, `fkActionTrigger`, `sqlite3FkDropTable`, `sqlite3FkDelete`.
- Helper predicates: `fkChildIsModified`, `fkParentIsModified`, `isSetNullAction`.
- VDBE ops seen: `OP_FkCounter`, `OP_FkIfZero`, `OP_IsNull`, `OP_HaltConstraint`.
- Feature gates: `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_TRIGGER`, `SQLITE_DeferFKs`, `SQLITE_FkNoAction`.

**Dependencies / integration role**
- Tightly coupled with parser/codegen (`Parse`, `Expr`, `SrcList`, `WhereBegin/End`, trigger subsystem).
- Called in DML paths (insert/update/delete) and schema-drop flow.

**Risks**
- High semantic complexity around deferred/immediate counters and trigger interactions.
- Special-case behavior during `DROP TABLE` and missing parent tables can be subtle.
- Action-trigger caching must be invalidated on schema changes (`sqlite3FkClearTriggerCache`).

**Study notes**
- Trace `sqlite3FkCheck()` in both parent-side and child-side loops.
- Pay attention to self-referential FK handling and WITHOUT ROWID differences.

---

### 2) `insert.c` (large middle) — INSERT pipeline, constraints, UPSERT, xfer opt
**Purpose**
- Main INSERT code generator (`sqlite3Insert`) and supporting routines for table/index opening, affinity/type checks, generated columns, autoincrement, constraint checks, and completion.

**Important symbols / config**
- Entrypoint: `sqlite3Insert`.
- Key helpers:  
  - Open/cursor: `sqlite3OpenTable`, `sqlite3OpenTableAndIndices`  
  - Affinity/type: `sqlite3TableAffinity`, `sqlite3IndexAffinityStr`, `sqlite3TableAffinityStr`  
  - Generated cols: `sqlite3ComputeGeneratedColumns`  
  - Autoinc: `autoIncBegin`, `sqlite3AutoincrementBegin/End`, `autoIncStep`  
  - Constraint engine: `sqlite3GenerateConstraintChecks`, `sqlite3CompleteInsertion`  
  - Multi-row VALUES coroutine: `sqlite3MultiValues`, `sqlite3MultiValuesEnd`  
  - Fast path: `xferOptimization`, `xferCompatibleIndex`
- Conflict handling paths include `OE_*` modes plus UPSERT (`OE_Update`, `sqlite3UpsertDoUpdate`).
- Extensive compile-time gates: `SQLITE_OMIT_*`, `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_NULL_TRIM`, etc.

**Dependencies / integration role**
- Central hub tying parser AST (`Select`, `ExprList`, `Upsert`) to VDBE bytecode ops and storage engine cursors.
- Integrates with triggers, FK checks (`sqlite3FkCheck`), schema/metadata, and transaction semantics.

**Risks**
- Very high control-flow complexity (4 insert templates, many feature flags).
- Correctness sensitive around:
  - rowid/IPK generation and replacement,
  - uniqueness rechecks after REPLACE-trigger side effects,
  - generated columns + STRICT type checks,
  - coroutine/temp-table switching to avoid read/write self-conflicts.
- Performance-sensitive branches (xfer optimization, seek-result flags) can hide edge-case regressions.

**Study notes**
- Follow the staged pipeline: source row production → column mapping/defaults → triggers → rowid/gen cols → constraints → FK → final writes.
- For debugging behavior, inspect conflict-resolution branches in `sqlite3GenerateConstraintChecks()` first.

---

### 3) `legacy.c` — `sqlite3_exec` convenience API
**Purpose**
- Implements `sqlite3_exec`: prepare/step/finalize loop over possibly multiple SQL statements with optional callback.

**Important symbols**
- `sqlite3_exec`, callback flow (`xCallback`), `SQLITE_NullCallback` behavior.

**Dependencies / role**
- Uses prepare/step/finalize APIs; mutex-protected connection access; translates errors to `pzErrMsg`.

**Risks**
- Callback abort path (`SQLITE_ABORT`) and OOM handling need care.
- Not performance-optimized for repeated execution compared to prepared statements.

**Study notes**
- Good reference for canonical statement execution lifecycle and error unwinding.

---

### 4) `loadext.c` + embedded `sqlite3ext.h` — extension ABI and dynamic loading
**Purpose**
- Defines extension API thunk table (`sqlite3_api_routines`) and runtime extension loading/registration lifecycle.

**Important symbols / config**
- Loader APIs: `sqlite3_load_extension`, `sqlite3_enable_load_extension`, `sqlite3CloseExtensions`.
- Auto-extension APIs: `sqlite3_auto_extension`, `sqlite3_cancel_auto_extension`, `sqlite3_reset_auto_extension`, `sqlite3AutoLoadExtensions`.
- Static thunk table: `sqlite3Apis`.
- Security gate: `SQLITE_LoadExtension` flag must be enabled.
- Feature-based NULLing of APIs via `#ifdef SQLITE_OMIT_*`.

**Dependencies / role**
- Depends on VFS dynamic loader hooks (`sqlite3OsDlOpen/DlSym/DlClose`).
- Serves as ABI boundary for loadable extensions across SQLite versions.

**Risks**
- Security-sensitive: enabling extension loading broadens attack surface.
- ABI compatibility relies on append-only growth of `sqlite3_api_routines`.
- Entry-point name fallback logic is platform/path sensitive.

**Study notes**
- Review default entry-point resolution and authorization checks before using in embedded products.

---

### 5) `pragma.h` (generated table start) — pragma metadata registry
**Purpose**
- Generated lookup table for PRAGMA name/type/flags/column schemas (`aPragmaName`, `pragCName`, `PragTyp_*`, `PragFlg_*`).

**Important symbols**
- `PragmaName` entries encode behavior categories and parser/runtime flags.
- Comment indicates source of truth is generator script (`mkpragmatab.tcl`), not manual edits.

**Dependencies / role**
- Consumed by `pragma.c` dispatcher for fast pragma resolution and result-shape control.

**Risks**
- Manual edits to generated file are fragile and may be overwritten.
- Build-flag conditionals alter available pragmas; tests must match compile configuration.

**Study notes**
- Treat this as declarative metadata; implementation behavior lives in `pragma.c` switch logic.
