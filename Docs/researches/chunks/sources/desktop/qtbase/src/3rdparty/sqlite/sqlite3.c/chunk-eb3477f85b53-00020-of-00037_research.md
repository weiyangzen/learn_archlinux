## `sqlite3.c` chunk `eb3477f85b53-00020` (bytes 4,980,736–5,242,880)

**Purpose**
- This chunk covers core DML/constraint machinery in SQLite amalgamation: end of `fkey.c`, large parts of `insert.c`, all of `legacy.c`, major parts of `loadext.c` (plus embedded `sqlite3ext.h` API table), and start of generated `pragma.h`.
- Main theme: compile-time generation of VDBE bytecode for `INSERT`/FK/constraint behavior, plus runtime extension loading and legacy `sqlite3_exec()` API.

**Important symbols and configuration**
- Foreign key paths: `fkScanChildren`, `sqlite3FkCheck`, `sqlite3FkActions`, `sqlite3FkRequired`, `fkActionTrigger`, `sqlite3FkDropTable`, `sqlite3FkDelete`.
- Insert/constraint pipeline: `sqlite3Insert`, `sqlite3GenerateConstraintChecks`, `sqlite3CompleteInsertion`, `sqlite3OpenTableAndIndices`, `xferOptimization`.
- Generated columns + affinity/type enforcement: `sqlite3ComputeGeneratedColumns`, `sqlite3TableAffinity`, `sqlite3TableAffinityStr`, `sqlite3IndexAffinityStr`.
- Autoincrement tracking: `autoIncBegin`, `sqlite3AutoincrementBegin`, `autoIncStep`, `sqlite3AutoincrementEnd`.
- Multi-row VALUES coroutine path: `sqlite3MultiValues`, `sqlite3MultiValuesEnd`.
- Legacy API: `sqlite3_exec`.
- Extension API surface and loader: `struct sqlite3_api_routines`, `sqlite3LoadExtension`, `sqlite3_load_extension`, `sqlite3_enable_load_extension`, auto-extension registry functions.
- Compile-time gates heavily shape behavior: `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_GENERATED_COLUMNS`, `SQLITE_OMIT_AUTOINCREMENT`, `SQLITE_OMIT_LOAD_EXTENSION`, `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_NULL_TRIM`, `SQLITE_ENABLE_API_ARMOR`, `SQLITE_THREADSAFE`, `SQLITE_OS_*`.
- Generated PRAGMA metadata begins here (`PragTyp_*`, `PragFlg_*`, `aPragmaName[]`, `pragCName[]`), showing pragma dispatch is table-driven.

**Dependencies and interactions**
- Strong dependence on VDBE opcode layer (`OP_FkCounter`, `OP_FkIfZero`, `OP_MakeRecord`, `OP_IdxInsert`, `OP_Insert`, `OP_NoConflict`, etc.).
- Parser/planner structs (`Parse`, `Table`, `Index`, `FKey`, `Expr`, `Select`, `SrcList`, `Upsert`) are tightly coupled in codegen.
- FK enforcement integrates with trigger subsystem and conflict handlers; action triggers are synthesized/cached as `Trigger` objects.
- `xferOptimization` depends on deep schema equivalence checks (columns, defaults, affinity, collation, index compatibility, constraints).
- Extension loading depends on VFS dynamic loading hooks (`sqlite3OsDlOpen/Sym/Close/Error`) and DB connection flags for authorization.

**Integration role in SQLite flow**
- This chunk is on the hot path for `INSERT`/`UPDATE`/`DELETE` correctness, especially with FK constraints, generated columns, strict typing, UPSERT, and triggers.
- It bridges SQL semantics to low-level bytecode and determines when statement may abort, rollback, ignore row, replace conflicting row, or run cascades.
- It also exposes two key external integration points: legacy callback execution (`sqlite3_exec`) and loadable extension ABI (`sqlite3_api_routines` thunk table).

**Risks and tricky areas**
- Constraint ordering is intentionally nontrivial (ROWID, UNIQUE non-REPLACE, UNIQUE REPLACE; UPSERT ordering overrides); changes here are regression-prone.
- FK counter increments/decrements around deferred/immediate modes and trigger side effects are subtle; missing scans can desync counters.
- Generated column recomputation with NOT NULL `REPLACE` uses a second pass; easy area for silent semantic bugs.
- `xferOptimization` is performance-critical but guarded by many invariants; relaxing checks risks corruption/constraint bypass.
- Extension loading is security-sensitive; correctly gated by `SQLITE_LoadExtension` flags and entrypoint resolution logic.
- Amalgamation embeds generated tables (`pragma.h`, API routine list), so manual edits are brittle and likely overwritten upstream.

**Study notes**
- Follow call chains first: `sqlite3Insert` → `sqlite3GenerateConstraintChecks` → `sqlite3FkCheck` → `sqlite3CompleteInsertion`.
- For FK behavior, trace both directions: child-side checks (`fkLookupParent`) and parent-side scans/actions (`fkScanChildren`, `fkActionTrigger`).
- Build opcode intuition by mapping branches to emitted opcodes in each conflict mode (`ABORT/FAIL/IGNORE/REPLACE/UPDATE`).
- Treat `xferOptimization` as a separate subsystem; verify every compatibility predicate before reasoning about fast-path behavior.
- For extension ABI work, use `sqlite3_api_routines` append-only rule as a hard compatibility constraint.
