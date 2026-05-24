## Chunk Notes: `sqlite3-binding.c` (bytes `786432-1048576`)

### Purpose
This chunk is mostly **SQLite internal interface surface** from the amalgamation: it stitches together parts of `pager.h`, `btree.h`, `vdbe.h` (including generated `opcodes.h`), `pcache.h`, `mutex.h`, and a large span of `sqliteInt.h` core structs/prototypes.  
It defines contracts and compile-time behavior more than runtime logic.

### Important symbols/configuration
- **Pager/BTREE boundary**
  - Pager query/manipulation APIs (`sqlite3Pager*`) and WAL hooks.
  - B-tree public-internal API (`sqlite3Btree*`) for transactions, cursors, metadata, vacuum/checkpoint, and table/index operations.
  - Flag families: `BTREE_*`, cursor hints (`BTREE_BULKLOAD`, `BTREE_SEEK_EQ`, `BTREE_FORDELETE`), delete/insert flags (`BTREE_SAVEPOSITION`, etc.).

- **VDBE VM contract**
  - Core VM instruction shape: `VdbeOp`, `SubProgram`, `SubrtnSig`.
  - `P4_*` typing and ownership semantics.
  - Generated opcode map (`OP_*`) plus opcode property bits (`OPFLG_*`), and `SQLITE_MX_JUMP_OPCODE`.
  - VDBE construction/edit APIs (`sqlite3VdbeAddOp*`, label resolution, explain, coverage helpers).

- **Page cache layer**
  - `PgHdr` and `PCache` interface.
  - Dirty/clean/write-sync flagging (`PGHDR_*`) and cache lifecycle APIs (`sqlite3Pcache*`).

- **Threading/mutex selection**
  - Compile-time mutex backend selection:
    - `SQLITE_MUTEX_OMIT`, `SQLITE_MUTEX_NOOP`, `SQLITE_MUTEX_PTHREADS`, `SQLITE_MUTEX_W32`.
  - Macro no-op substitution when mutexes are omitted.

- **Core engine state (`sqliteInt.h`)**
  - Main objects: `sqlite3`, `Db`, `Schema`, `Table`, `Index`, `Column`, `Expr`, `Select`, `Parse`, `Trigger`, `Window`, `With/Cte`.
  - Huge flag ecosystems:
    - Connection/runtime flags (`SQLITE_*` high/low bits),
    - optimizer toggles (`SQLITE_QueryFlattener`, `SQLITE_Stat4`, etc.),
    - parse/AST flags (`EP_*`, `NC_*`, `SF_*`),
    - opcode P5 flags (`OPFLAG_*`) with explicit equivalence constraints.

- **Compile defaults/features**
  - Defaults: `SQLITE_DEFAULT_SYNCHRONOUS`, `SQLITE_DEFAULT_WAL_SYNCHRONOUS`, autovacuum defaults.
  - Feature guards heavily used: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_THREADSAFE`, `SQLITE_DEBUG`, etc.

### Dependencies
- Strong layering:
  - **Parser/AST (`Parse`, `Expr`, `Select`) → VDBE codegen (`sqlite3Vdbe*`) → B-tree (`sqlite3Btree*`) → Pager/PCache/VFS**.
- Many structures cross-reference each other (`Expr`↔`Table`/`AggInfo`, `Index`↔`Table`, `sqlite3`↔`Db`↔`Btree`↔`Schema`).
- Requires generated artifacts (`opcodes.h`) consistency with VM implementation.

### Integration role
- This chunk acts as the **internal schema of the engine**: it defines type layouts, flags, and function contracts that all SQLite subsystems in the amalgamation must obey.
- In vendored context (Skopeo dependency), this is foundational for any SQLite behavior used by Go bindings via cgo.

### Risks
- **Flag-coupling fragility**: many “must-equal” bit constraints; mismatch can silently break planner/VM behavior.
- **Build-option combinatorics**: heavy `#ifdef` branching changes ABI/behavior; easy to misconfigure.
- **Struct-layout sensitivity**: internal code assumes exact field layout and reduced/full Expr representations.
- **Opcode contract drift**: `opcodes.h` must match VM implementation and property tables.
- **Partial-view caveat**: this chunk ends mid-prototype list (`sqlite3ErrStr(i...`), so full declarations continue outside this view.

### Study notes
- Best learning path for this chunk:
  1. Trace one SQL statement lifecycle: `Parse`/`Expr`/`Select` → `sqlite3VdbeAddOp*` → `OP_*` execution.
  2. Map cursor ops (`OpenRead/Seek/Idx*`) to `sqlite3Btree*` APIs and flags.
  3. Track durability/locking defaults (`synchronous`, WAL, mutex mode) under different compile flags.
  4. Keep a quick-reference table of major flag families (`EP_*`, `NC_*`, `SF_*`, `OPFLAG_*`, `BTREE_*`).
