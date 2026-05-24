## Chunk Notes: `sqlite3-binding.c` (bytes 6291456–6553600)

### Purpose in this chunk
This segment is the tail of SQLite `where.c`, start/middle of `window.c`, and start of generated `parse.c` inside the amalgamated `sqlite3-binding.c`. It covers:
- Query planner loop construction/selection (`WHERE` core).
- Window-function rewrite and runtime VM code generation.
- Parser scaffolding/constants initialization.

### Important symbols and configuration
- Virtual table planning:
  - `whereLoopAddVirtualOne`, `whereLoopAddVirtual`, `sqlite3_vtab_collation`, `sqlite3_vtab_in`, `sqlite3_vtab_rhs_value`, `sqlite3_vtab_distinct`.
  - `HiddenIndexInfo` sidecar is assumed adjacent to `sqlite3_index_info` (strict memory-layout contract).
- Loop enumeration and costing:
  - `whereLoopAddOr`, `whereLoopAddAll`, `wherePathSatisfiesOrderBy`, `whereSortingCost`, `wherePathSolver`.
  - Heuristics: `computeMxChoice` (star-schema tuning), `whereInterstageHeuristic`, `whereShortCut`.
- Join/order optimizations:
  - `whereOmitNoopJoin`, `whereCheckIfBloomFilterIsUseful`, `whereReverseScanOrder`.
- Main planner/codegen entrypoints:
  - `sqlite3WhereBegin`, `sqlite3WhereEnd`.
- Feature flags/macros affecting behavior:
  - `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_STAT4`, `SQLITE_StarQuery`, `SQLITE_BloomFilter`, `SQLITE_OmitNoopJoin`, `SQLITE_OrderByIdxJoin`, `SQLITE_OrderBySubq`, `SQLITE_ReverseOrder`, `SQLITE_OnePass`, `WHERETRACE_ENABLED`, plus window-related `SQLITE_OMIT_WINDOWFUNC`.
- Window subsystem:
  - Built-ins: `row_number`, `rank`, `dense_rank`, `percent_rank`, `cume_dist`, `ntile`, `lead`, `lag`, `first_value`, `last_value`, `nth_value`.
  - Rewrite/codegen: `sqlite3WindowRewrite`, `sqlite3WindowUpdate`, `sqlite3WindowCodeInit`, `sqlite3WindowCodeStep`.
- Parser section start:
  - Lemon-generated parser setup (`YYNOERRORRECOVERY`, token enum `TK_*`, parser stack helpers).

### Dependencies
- Strong coupling to internal SQLite subsystems:
  - AST/expr model (`Expr`, `ExprList`, walkers).
  - Planner structs (`WhereInfo`, `WhereLoop`, `WhereTerm`, `WhereClause`).
  - VDBE bytecode emission (`sqlite3VdbeAddOp*`, labels, op rewrites).
  - Catalog/index metadata (`Table`, `Index`, collations, stats).
- Virtual table API contracts (`xBestIndex`) are validated defensively and can surface malfunction errors.

### Integration role
- This is core planner/runtime glue:
  - Chooses access paths, join order, sort strategy, distinct strategy, and emits low-level VM loops.
  - Bridges SQL window semantics into executable subquery rewrite + frame-processing bytecode.
  - Starts parser implementation block that feeds later planning stages.

### Risks and sharp edges
- Virtual table plugin correctness is critical:
  - Bad `xBestIndex` outputs (non-contiguous `argvIndex`, invalid term refs, wrong omit usage) cause hard planner errors.
- Heuristic sensitivity:
  - Star-query and interstage heuristics can change plan shape significantly; regressions are possible across data distributions.
- ORDER BY/GROUP BY correctness complexity:
  - Many flag combinations (`DISTINCTBY`, `ORDERBY_LIMIT`, `BIGNULL`, reverse scan mask) increase edge-case risk.
- Window runtime cost:
  - Some frames/functions force partition buffering and extra ephemeral cursors, raising memory and CPU cost.
- Amalgamation maintainability:
  - `parse.c` is generated; direct edits are unsafe and should target `parse.y`.

### Study notes
- Best reading flow for this chunk:
  1. `sqlite3WhereBegin`/`sqlite3WhereEnd` lifecycle.
  2. `whereLoopAddAll` → `wherePathSolver` path search/cost model.
  3. Virtual-table branch (`whereLoopAddVirtual*`) and `xBestIndex` contract checks.
  4. Window rewrite (`sqlite3WindowRewrite`) before execution (`sqlite3WindowCodeStep`).
- For debugging plans, focus on `WHERETRACE` paths and where `wsFlags`/`wctrlFlags` are set and consumed.
