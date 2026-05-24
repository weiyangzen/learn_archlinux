## Chunk Notes: `sqlite3-binding.c` (bytes `786432-1048576`)

### Purpose
This chunk is a large **interface/configuration slab** from SQLite’s amalgamation: it stitches together `btree.h`, `vdbe.h` (including generated `opcodes.h`), `pcache.h`, `mutex.h`, and major `sqliteInt.h` core structs/prototypes. It defines internal contracts more than executable logic.

### Important symbols and configuration
- Storage layers:
  - `sqlite3Pager*` (tail), `sqlite3Btree*`, `sqlite3Pcache*` APIs.
  - Page/header flags like `PGHDR_*`, btree modes like `BTREE_AUTOVACUUM_*`.
- VM layer:
  - `VdbeOp`, `SubProgram`, `SubrtnSig`, `P4_*` tag system, `OP_*` opcode enum, `OPFLG_*` bit properties.
- Core engine objects:
  - `sqlite3`, `Db`, `Schema`, `Table`, `Index`, `Expr`, `Select`, `Parse`, `NameContext`, `Window`, `Trigger`, `Upsert`, `With/Cte`.
- Compile-time feature gates:
  - `SQLITE_OMIT_WAL`, `SQLITE_THREADSAFE`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_OMIT_VIRTUALTABLE`, etc.
- Critical invariant comments:
  - Multiple constants must match across subsystems (example: `BTREE_*` vs `PAGER_*`, `OPFLAG_*` vs btree/function flags).

### Dependencies and integration role
- This chunk is the **cross-module ABI spine** inside the amalgamated C file.
- Parser/codegen (`Parse`, `Expr`, `Select`) depends on VDBE opcodes and btree/pager services.
- Runtime execution uses VDBE + btree/pager/pcache; schema and metadata structs bridge parse-time and execution-time.
- Vendored in `go-sqlite3`, so Go runtime behavior inherits these compile-time choices.

### Risks
- High risk of silent regressions if editing constants/macros with documented equality constraints.
- Feature-flag combinations can drastically change behavior and available APIs.
- `SQLITE_MUTEX_OMIT` / no-op mutex paths are dangerous if thread assumptions are wrong.
- Amalgamation edits are hard to review; duplicate declarations and macro fallbacks can hide mistakes.

### Study notes
- Read in dependency order: `pager/pcache` → `btree` → `vdbe/opcodes` → `sqliteInt` parse/runtime structs.
- Track compile flags used by this vendored build first; many code paths are conditional.
- For behavior tracing, map SQL feature → `Parse/Expr/Select` fields → emitted `OP_*` bytecode → `Btree/Pager` calls.
