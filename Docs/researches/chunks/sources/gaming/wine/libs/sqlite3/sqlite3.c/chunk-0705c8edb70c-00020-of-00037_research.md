## Chunk Notes — `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes 4,980,736–5,242,880)

### Scope and purpose
This chunk spans multiple amalgamated SQLite units:
- Tail of FK engine logic (`fkey.c`)
- Large core of INSERT compilation/execution (`insert.c`)
- Legacy API wrapper (`legacy.c`, `sqlite3_exec`)
- Extension loading API/runtime thunk table (`loadext.c` + embedded `sqlite3ext.h`)
- Start of PRAGMA registry/dispatch tables (`pragma.c` + generated `pragma.h`)

It is mostly about **SQL statement compilation to VDBE bytecode**, plus **extension ABI surface** and **pragma metadata**.

### Important symbols and configuration points
- FK processing:
  - `sqlite3FkOldmask`, `sqlite3FkRequired`, `fkActionTrigger`, `sqlite3FkActions`, `sqlite3FkDelete`
  - Uses deferred/immediate behavior flags: `SQLITE_ForeignKeys`, `SQLITE_DeferFKs`, `SQLITE_FkNoAction`
- INSERT pipeline:
  - `sqlite3Insert`, `sqlite3GenerateConstraintChecks`, `sqlite3CompleteInsertion`, `sqlite3OpenTableAndIndices`
  - Helpers: `sqlite3TableAffinity`, `sqlite3ComputeGeneratedColumns`, `autoIncBegin/Step/End`, `sqlite3MultiValues`, `xferOptimization`
  - Heavy use of conflict modes: `OE_Abort`, `OE_Ignore`, `OE_Replace`, `OE_Update`
- Runtime API compatibility:
  - `sqlite3_exec` (prepare/step/finalize loop with callback)
- Extension system:
  - `sqlite3_api_routines` function-pointer table (ABI contract for loadable extensions)
  - `sqlite3_load_extension`, `sqlite3_enable_load_extension`, auto-extension list (`sqlite3_auto_extension`, `sqlite3AutoLoadExtensions`)
- PRAGMA bootstrap:
  - Generated pragma table (`aPragmaName[]`) and types/flags (`PragTyp_*`, `PragFlg_*`)
  - Parsers: `getSafetyLevel`, `sqlite3GetBoolean`, `getLockingMode`, `getAutoVacuum`, `getTempStore`

### Dependencies and integration role
- Depends deeply on:
  - VDBE opcode generator (`sqlite3VdbeAddOp*`, `OP_*` opcodes)
  - Schema objects (`Table`, `Index`, `FKey`, `Trigger`, `Expr`)
  - Parse context (`Parse`) and planner/trigger subsystems
- Integration role:
  - Central bridge from parsed SQL AST to executable bytecode for insert/update/FK enforcement.
  - Enforces SQL semantics (constraints, triggers, UPSERT, generated columns, strict typing).
  - Exposes stable extension ABI and dynamic loading controls.
  - Registers pragma metadata used by pragma lookup/dispatch logic.

### Risks and tricky behavior
- FK + trigger interactions are subtle:
  - Constraint counters are still scanned even for CASCADE/SET NULL paths to keep counters correct when nested triggers fire.
- Constraint resolution ordering is critical:
  - UPSERT and `REPLACE` logic deliberately reorders checks; wrong order can change semantics or break PostgreSQL-compat behavior noted in comments.
- Generated columns:
  - Two-pass dependency resolution with `COLFLAG_NOTAVAIL`; loop detection emits error.
- `REPLACE` with triggers/FKs:
  - May require uniqueness recheck after delete-side effects; this path is easy to regress.
- Extension loading:
  - Disabled by default; security-sensitive (`SQLITE_LoadExtension` gate, entrypoint probing rules).
  - ABI compatibility relies on strict append-only `sqlite3_api_routines` layout.
- Transfer optimization (`INSERT INTO t1 SELECT * FROM t2`):
  - Aggressive but gated by many schema-equivalence checks; relaxing checks risks corruption/constraint bypass.

### Study notes
- Best primary reading path for INSERT behavior:
  1. `sqlite3Insert`
  2. `sqlite3GenerateConstraintChecks`
  3. `sqlite3CompleteInsertion`
  4. `xferOptimization`
- For FK behavior, follow:
  - `sqlite3FkRequired` → `sqlite3FkCheck` call sites in insert/update paths → `fkActionTrigger` generation.
- For extension ABI work:
  - Treat `sqlite3_api_routines` ordering as immutable except append-only additions.
- For pragma changes:
  - `pragma.h` is generated; edits belong in generator script (`mkpragmatab.tcl`), not table by hand.
