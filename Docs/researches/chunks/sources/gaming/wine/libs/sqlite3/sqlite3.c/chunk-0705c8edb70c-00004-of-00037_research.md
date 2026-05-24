### CHUNK: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes `786432-1048576`)

**Purpose**
- This chunk is a dense internal interface block from SQLite amalgamation, spanning multiple embedded headers (`btree.h`, `vdbe.h`, `opcodes.h`, `pcache.h`, `mutex.h`) plus large parts of `sqliteInt.h`.
- It defines core engine contracts: B-Tree cursor APIs, VDBE instruction model/opcodes, page-cache and mutex abstractions, schema/catalog structs, parse tree AST types, planner/codegen flags, and broad internal function prototypes.

**Important symbols and configuration**
- B-Tree hint and cursor flags: `BTREE_BULKLOAD`, `BTREE_SEEK_EQ`, `BTREE_WRCSR`, `BTREE_FORDELETE`, plus insert/delete flags like `BTREE_SAVEPOSITION`, `BTREE_APPEND`.
- `BtreePayload` unifies insert payload for table/index btrees.
- VDBE core types: `VdbeOp`, `SubProgram`, `SubrtnSig`, `VdbeOpList`; `P4_*` typing tags control union interpretation and memory ownership.
- Generated opcode table (`OP_*`) and opcode property flags (`OPFLG_*`), including `SQLITE_MX_JUMP_OPCODE`.
- Page cache interface and page state: `PgHdr`, `PGHDR_*`, `sqlite3Pcache*` APIs.
- Mutex backend selection macros: `SQLITE_MUTEX_OMIT/NOOP/PTHREADS/W32` and no-op fallback macros.
- Global/internal structs with many flags: `sqlite3`, `Db`, `Schema`, `Lookaside`, `FuncDef`, `Table`, `Index`, `Expr`, `Select`, `Parse`, `Window`, `Trigger`, `Upsert`, `NameContext`, `Walker`, `Sqlite3Config`.
- Heavy compile-time feature gates: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_THREADSAFE`, `SQLITE_MAX_*`.

**Dependencies**
- Tight coupling across pager/btree/vdbe/parser/planner subsystems via shared structs and bit-level flag contracts.
- Many “value constraints” comments indicate required bit-equality between unrelated subsystems (e.g., `OPFLAG_*` vs `BTREE_*`, `SQLITE_FUNC_*` vs parser/select flags).
- Generated artifacts dependency: opcode constants must match `mkopcodeh.tcl` output and `vdbe.c` expectations.

**Integration role**
- Acts as the internal ABI spine of SQLite: parser builds `Expr/Select/Parse`, planner annotates flags, codegen emits `VdbeOp` using `OP_*`, execution drives btree/pager through cursor and pcache APIs.
- Centralizes compile-time configuration behavior, enabling the same source to target minimal/single-threaded to full-featured builds.

**Risks**
- Bitflag aliasing hazards: changing one constant can silently break optimizer/VDBE/btree assumptions.
- Union field misuse risks (`Expr`, `SrcItem`, `VdbeOp.p4`) if guard flags are wrong.
- Conditional compilation complexity can create feature-interaction bugs or dead code paths.
- Memory-lifetime sensitivity in parse tree and schema objects; many pointers are borrowed/shared/refcounted.
- Large struct layout sensitivity; reduced/truncated `Expr` forms (`EP_Reduced`, `EP_TokenOnly`) are easy to misuse.

**Study notes**
- Read this chunk as interfaces/contracts, not behavior; implementations are elsewhere (`vdbe.c`, `btree.c`, `where*.c`, parser files).
- Track the documented invariants (“Value constraints (enforced via assert())”); they are key to safe refactors.
- Start with flow: `Parse/Expr/Select` → VDBE emission (`sqlite3VdbeAddOp*`) → opcode execution (`OP_*`) → btree/pager/pcache calls.
- For feature work, first identify relevant `SQLITE_ENABLE_*`/`SQLITE_OMIT_*` guards to avoid cross-build regressions.
