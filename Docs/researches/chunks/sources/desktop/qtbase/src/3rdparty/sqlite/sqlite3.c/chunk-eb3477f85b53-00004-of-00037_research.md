## Chunk `chunk-eb3477f85b53-00004-of-00037` (`sqlite3.c`, partial)

### Purpose
This chunk is a large **interface/definition slab** from SQLite’s amalgamation, not executable logic. It stitches together major internal headers (`btree.h`, `vdbe.h`, `pcache.h`, `mutex.h`, and large parts of `sqliteInt.h`) that define cross-module contracts, feature flags, core structs, and opcode metadata.

### Important symbols and configuration
- **Pager/Btree boundary**
  - `sqlite3Pager*` and `sqlite3Btree*` APIs define DB file access, transactions, savepoints, checkpoints, metadata, cursor ops, and insert/delete flags (`BTREE_*`, `BTREE_HINT_*`).
  - Compile-time gates: `SQLITE_OMIT_WAL`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_OMIT_SHARED_CACHE`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_MAX_MMAP_SIZE`.
- **VDBE interface**
  - Core VM structs: `Vdbe`, `VdbeOp`, `SubProgram`, `SubrtnSig`.
  - Opcode table (`OP_*`) and opcode property bits (`OPFLG_*`) plus `SQLITE_MX_JUMP_OPCODE`.
  - P4 payload type system (`P4_*`) is central to operand ownership/lifetime semantics.
- **Page cache subsystem**
  - `PgHdr`, `PCache`, and dirty/write/sync state flags (`PGHDR_*`).
  - Cache lifecycle and pressure/spill APIs (`sqlite3Pcache*`).
- **Threading/mutex model**
  - Mutex backend selection via macros (`SQLITE_MUTEX_OMIT/NOOP/PTHREADS/W32`) based on `SQLITE_THREADSAFE` and OS macros.
- **Core engine structs (from `sqliteInt.h`)**
  - Connection/global state: `sqlite3`, `Sqlite3Config`.
  - Schema/catalog: `Db`, `Schema`, `Table`, `Index`, `Column`, `CollSeq`, `FKey`.
  - Parser/planner/AST: `Parse`, `Expr`, `ExprList`, `SrcList`, `Select`, `NameContext`, `Walker`, `Upsert`, `Window`.
  - Function registry and behavior flags: `FuncDef`, `FuncDestructor`, `SQLITE_FUNC_*`.
  - Many invariant/compatibility comments tie flags across modules (e.g., `OPFLAG_*` ↔ `BTREE_*`, planner flags).

### Dependencies and integration role
- This chunk defines the **type/flag/prototype contract** linking:
  - SQL parser/codegen (`Parse`, `Expr`, `Select`)
  - VDBE bytecode generation/execution (`VdbeOp`, `OP_*`)
  - Storage engine (`Btree`, `Pager`, `PCache`)
  - Global/runtime config (`sqlite3`, mutex/malloc/pcache providers)
- Heavy use of compile-time feature switches means final behavior/shape depends on build options.

### Risks and maintenance concerns
- **Flag coupling risk**: many “must match” constraints across subsystems; changing one constant can silently break assumptions.
- **Conditional compilation complexity**: different builds expose different fields/APIs; easy to introduce dead or untested paths.
- **Ownership/lifetime pitfalls**: unions and pointer-bearing fields (`p4`, AST unions, schema links) are correctness-sensitive.
- **Large struct fragility**: `sqlite3`, `Parse`, `Expr` are dense and performance-tuned; field-order/size assumptions are explicit.
- **Duplication noise in amalgamation**: repeated declarations (e.g., `sqlite3BtreeCheckpoint`) can obscure true edit points.

### Study notes
1. Read in dependency order: `pcache/pager -> btree -> vdbe -> parse/sqliteInt`.
2. Track compile-time gates first (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_THREADSAFE`) before reasoning about codepaths.
3. Use the comments labeled “Value constraints (enforced via assert())” as a checklist when auditing changes.
4. Treat this chunk as **contracts + invariants**; implementation behavior lives in corresponding `.c` sections outside this slice.
