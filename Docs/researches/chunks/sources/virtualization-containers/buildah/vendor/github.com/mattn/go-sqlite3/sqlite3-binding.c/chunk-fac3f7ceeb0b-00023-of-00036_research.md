## Chunk Notes: `sqlite3-binding.c` (partial amalgamation slice)

### Scope in this chunk
This slice spans multiple embedded SQLite source regions inside the amalgamated file:
- tail of virtual-table UPDATE code (`update.c`),
- full UPSERT handling core (`upsert.c`),
- VACUUM command implementation (`vacuum.c`),
- virtual table framework internals (`vtab.c`),
- planner structs/flags (`whereInt.h`),
- major WHERE codegen paths (`wherecode.c`),
- beginning of WHERE expression analysis (`whereexpr.c`).

### Purpose and integration role
- This is core engine plumbing between parser/optimizer and VDBE bytecode generation.
- It defines how SQLite:
  - resolves/confirms UPSERT conflict targets,
  - executes VACUUM/VACUUM INTO safely,
  - registers/calls virtual table modules and transactions,
  - models WHERE planning state (`WhereLoop`, `WhereLevel`, `WhereTerm`, `WhereInfo`),
  - emits execution bytecode for index scans, IN-loops, OR-optimization, LEFT/RIGHT join handling, Bloom filter usage, and EQP text.

### Important symbols, flags, and configuration
- Compile-time gates:
  - `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_UPSERT`, `SQLITE_OMIT_VACUUM`, `SQLITE_OMIT_ATTACH`,
  - optional behavior/features: `SQLITE_ENABLE_API_ARMOR`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_OMIT_LIKE_OPTIMIZATION`.
- Key structs:
  - `Upsert`, `VtabCtx`, `Module`, `VTable`,
  - `WhereInfo`, `WhereLoop`, `WhereLevel`, `WhereTerm`, `WhereClause`.
- Key planner/loop flags:
  - `WO_*` operator masks, `TERM_*` term metadata, `WHERE_*` loop strategy flags.
- Key VM ops seen:
  - `OP_VUpdate`, `OP_VFilter`, `OP_VNext`, `OP_Seek*`, `OP_Idx*`, `OP_Filter/OP_FilterAdd`, `OP_Explain`, `OP_Vacuum`.

### Dependencies and coupling
- Heavy dependency on internal subsystems:
  - parser/name resolution (`Parse`, `Expr`, `SrcList`, `sqlite3ResolveExpr*`),
  - schema/index metadata (`Table`, `Index`, PK helpers),
  - VDBE builder (`sqlite3VdbeAddOp*`, `sqlite3ExprCode*`),
  - btree/pager layers (`sqlite3Btree*`, `sqlite3Pager*`) for VACUUM,
  - virtual table module callbacks (`xCreate/xConnect/xBestIndex/xFilter/xUpdate/xSync/...`).
- Strong cross-module invariants:
  - join semantics bits (`EP_OuterON`, join masks),
  - one-pass/ephemeral-table behavior,
  - term disablement rules to avoid wrong-result optimizations.

### Notable risks and correctness hotspots
- UPSERT:
  - conflict-target/index matching is strict; duplicate ON CONFLICT clauses can be silently marked `isDup`, which may hide logical redundancy.
- VACUUM:
  - temporarily toggles defensive/constraint-related DB flags; restoration paths are critical.
  - executes SQL reconstructed from `sqlite_schema` with filtering (`CRE`/`INS`) to reduce injection-from-corruption risk.
- Virtual tables:
  - lifecycle/refcount correctness (`sqlite3VtabLock/Unlock`, deferred disconnect list) is easy to break.
  - constructor contract enforcement (`sqlite3_declare_vtab` must run) is strict.
- WHERE codegen:
  - aggressive term disabling, transitive constraints, OR-flattening, LIKE range rewrites, and RIGHT/LEFT join deferrals are high-risk logic areas for subtle wrong-result bugs.
  - many optimizations are guarded by exact flags; changing one path can invalidate assumptions elsewhere.

### Study notes
- Read in this order for comprehension:
  1. `whereInt.h` data model and flags,
  2. `whereexpr.c` term classification/transforms,
  3. `wherecode.c` loop code emission by strategy.
- For virtual table behavior, track call chains:
  - module registration (`create_module*`) -> constructor (`xConnect/xCreate`) -> transaction hooks (`xBegin/xSync/xCommit/xRollback`) -> teardown.
- For UPSERT, focus on:
  - `sqlite3UpsertAnalyzeTarget()` (constraint/index matching),
  - `sqlite3UpsertDoUpdate()` (conflict-row lookup + UPDATE path).
