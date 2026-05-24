## CHUNK: `sqlite3-binding.c` (bytes `786432-1048576`)

### Purpose
This chunk is a large **internal interface layer** of SQLite’s amalgamation: it stitches together declarations from `btree.h`, `vdbe.h`, `opcodes.h`, `pcache.h`, `mutex.h`, and major portions of `sqliteInt.h`. It defines core VM instruction formats, parser/planner/execution structs, flags, and internal function prototypes.

### Important symbols / configuration
- **Btree/shared-cache mutex gates**
  - `sqlite3BtreeEnter/Leave*`, `sqlite3BtreeSharable()`, with no-op macros when `SQLITE_OMIT_SHARED_CACHE` or non-threadsafe builds apply.
- **VDBE core**
  - `VdbeOp`, `SubProgram`, `VdbeOpList`, `P4_*` type tags, `OP_*` opcode enum (`OP_Savepoint` ... `OP_Abortable`), opcode property flags (`OPFLG_*`), `SQLITE_MX_JUMP_OPCODE`.
  - VDBE compile helpers/prototypes like `sqlite3VdbeAddOp*`, patching/changing ops, explain/coverage/scanstatus hooks.
- **Page cache API**
  - `PgHdr`, `PCache`, dirty/write/sync flags (`PGHDR_*`), cache lifecycle and fetch/release/memory pressure interfaces.
- **Mutex backend selection**
  - Compile-time switch between `SQLITE_MUTEX_OMIT`, `SQLITE_MUTEX_PTHREADS`, `SQLITE_MUTEX_W32`, `SQLITE_MUTEX_NOOP`.
- **Core engine state structs**
  - `sqlite3`, `Db`, `Schema`, `Lookaside`, `FuncDef`, `Table`, `Column`, `Index`, `Expr`, `ExprList`, `SrcList`, `Select`, `Parse`, `Window`, `Trigger`, `FKey`, `KeyInfo`, `UnpackedRecord`, `Upsert`, `With/Cte`, etc.
- **Large flag surfaces**
  - Connection flags (`SQLITE_*` bitmasks), schema/table/column flags (`DB_*`, `TF_*`, `COLFLAG_*`), expression flags (`EP_*`), planner toggles (`SQLITE_QueryFlattener`, `SQLITE_SeekScan`, etc.), opcode `P5` flags (`OPFLAG_*`).

### Dependencies
- Tight coupling across SQLite subsystems: parser, name resolver, query planner, VDBE codegen, btree/pager/pcache, virtual tables, trigger/FK engine, window functions, memory allocators, mutex backends.
- Heavy compile-time feature gating via macros (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_THREADSAFE`), which changes available fields/APIs and replaces many routines with no-op macros.

### Integration role (in this repo/vendor tree)
- In `buildah/vendor/github.com/mattn/go-sqlite3`, this chunk provides the internal contract that the rest of amalgamated SQLite C code relies on.
- It is not app-level API surface; it governs how SQL text becomes parse trees, plans, VDBE bytecode, and pager/btree operations inside the embedded SQLite engine used by Go bindings.

### Risks
- **Macro-configuration fragility**: behavior and even struct layouts/fields vary by compile flags; wrong flag combinations can silently alter semantics.
- **Bit-flag invariants**: many comments specify required bit equivalences across modules; accidental changes can break planner/VDBE assumptions.
- **Memory-layout optimizations**: reduced `Expr` forms (`EP_Reduced`, `EP_TokenOnly`) and union field gating are performance-critical but error-prone if misused.
- **Threading mode mismatches**: mutex no-op modes can hide race issues if used outside intended single-threaded/shared-cache assumptions.
- **Opcode contract sensitivity**: `OP_*` numbers/properties must match generated/consumed logic; drift causes hard-to-debug VM issues.

### Study notes
- Read this as a **map of internal contracts**, not executable logic.
- Track by subsystem:
  1. VDBE instruction model (`VdbeOp`, `P4_*`, `OP_*`).
  2. Parse/planner IR (`Expr`, `Select`, `SrcList`, `NameContext`, `Parse`).
  3. Storage/runtime layer (`Btree`, `PCache`, pager flags).
- Pay attention to comments labeled “Value constraints (enforced via assert())”; they document cross-file invariants critical to correctness.
