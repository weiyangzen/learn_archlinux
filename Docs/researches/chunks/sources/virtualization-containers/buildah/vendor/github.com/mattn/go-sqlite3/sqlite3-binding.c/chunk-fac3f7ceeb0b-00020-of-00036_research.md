## Chunk Notes: `sqlite3-binding.c` (partial amalgamation: `insert.c` -> `legacy.c` -> `loadext.c` -> `pragma.c`)

### Purpose
This chunk covers SQLite’s DML write path and several public/control surfaces:
- Core `INSERT` codegen (`sqlite3Insert`) and constraint/index enforcement (`sqlite3GenerateConstraintChecks`, `sqlite3CompleteInsertion`).
- Table/index cursor setup (`sqlite3OpenTableAndIndices`) and bulk-copy fast path (`xferOptimization`).
- Legacy convenience API execution loop (`sqlite3_exec`).
- Dynamic extension loading infrastructure (`sqlite3_api_routines`, `sqlite3LoadExtension`, auto-extension registry).
- PRAGMA dispatch metadata (`pragma.h` table) and substantial PRAGMA execution logic (`sqlite3Pragma` and helpers).

### Important symbols / configuration
- Insert/constraints:
  - `sqlite3Insert`, `sqlite3GenerateConstraintChecks`, `sqlite3CompleteInsertion`.
  - Conflict actions: `OE_Rollback/Abort/Fail/Ignore/Replace/Update`.
  - UPSERT handling via `Upsert`, `sqlite3UpsertAnalyzeTarget`, `sqlite3UpsertDoUpdate`.
  - Rowid/PK paths: `HasRowid`, `WITHOUT ROWID`, `sqlite3PrimaryKeyIndex`.
  - Generated/hidden columns: `COLFLAG_*`, `TF_HasGenerated`, `sqlite3ComputeGeneratedColumns`.
- Transfer optimization:
  - `xferOptimization`, `xferCompatibleIndex`.
  - Strict schema/affinity/collation/default/check/index-compat checks before raw btree transfer.
- Extension system:
  - `struct sqlite3_api_routines` ABI table (append-only compatibility contract).
  - `sqlite3LoadExtension`, `sqlite3_enable_load_extension`, `sqlite3_auto_extension`.
- PRAGMA:
  - Generated pragma registry: `PragmaName aPragmaName[]`, `PragTyp_*`, `PragFlg_*`.
  - Helpers: `getSafetyLevel`, `sqlite3GetBoolean`, `pragmaLocate`, `setPragmaResultColumnNames`, `sqlite3JournalModename`.

Compile-time gates are pervasive: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_OS_*`, `SQLITE_THREADSAFE`, `SQLITE_ENABLE_PREUPDATE_HOOK`, etc.

### Dependencies and call relationships
- Heavy reliance on VDBE opcode generation (`sqlite3VdbeAddOp*`, labels/jumps, register allocation).
- Interacts with parser/schema/auth layers (`Parse`, `Table`, `Index`, `sqlite3AuthCheck`, `sqlite3ReadSchema`).
- Uses btree/pager/vfs subsystems (`sqlite3Btree*`, `sqlite3Pager*`, `sqlite3_file_control`, `sqlite3OsDl*`).
- Trigger/FK/check logic crosses modules (`sqlite3CodeRowTrigger`, `sqlite3FkCheck`, `sqlite3ExprReferencesUpdatedColumn`).

### Integration role in SQLite
- This is central write-path machinery: it translates SQL INSERT/UPSERT semantics into low-level bytecode with correctness guarantees for constraints, triggers, and FK behavior.
- It also exposes key API-level control planes:
  - `sqlite3_exec` for simple client execution.
  - Extension loading for runtime feature expansion.
  - PRAGMA runtime configuration/introspection that touches pager, schema, and connection flags.

### Risks / complexity hotspots
- Constraint ordering and conflict-policy interaction are subtle (especially UPSERT + REPLACE + triggers + FK).
- `bIdListInOrder` optimization explicitly warns false positives can corrupt DB; correctness depends on strict mapping logic.
- REPLACE-trigger recheck path copies conflict-check opcodes and is easy to regress.
- `xferOptimization` has many semantic guardrails; relaxing one can silently violate constraints/collations/default semantics.
- Extension loading is security-sensitive; guarded by `SQLITE_LoadExtension` flag, but misuse can enable arbitrary code loading.
- PRAGMA handlers mutate global/connection state (temp/data directories, safety flags, writable schema); transactional/state coupling is non-trivial.

### Study notes
- Read in call-chain order: `sqlite3Insert` -> `sqlite3GenerateConstraintChecks` -> `sqlite3CompleteInsertion`.
- Track register conventions (`regRowid`, `regData`, `aRegIdx`) while reading VDBE generation.
- For UPSERT behavior, focus on index iteration ordering and `OE_Update` branches.
- Treat `pragma.h` as generated source-of-truth for supported pragmas and result schemas.
- Chunk ends mid-`PRAGMA integrity_check` type-validation logic, so final validation branches continue beyond this excerpt.
