## CHUNK `chunk-0705c8edb70c-00025-of-00037` (`sources/gaming/wine/libs/sqlite3/sqlite3.c`)

### Purpose
This chunk is the core of SQLite’s query planning/execution pipeline (`where.c` tail), then transitions into window-function machinery (`window.c`), and begins generated parser code (`parse.c`).  
It covers:
- Building candidate access loops and join paths.
- Choosing plans with ORDER BY/DISTINCT/RIGHT JOIN constraints.
- Emitting VDBE bytecode for scans, joins, one-pass ops, and loop teardown.
- Rewriting/executing window-function SELECTs.
- Parser infrastructure/constants bootstrap.

### Important symbols and configuration
- Virtual table planning APIs:
  - `sqlite3_vtab_collation`, `sqlite3_vtab_in`, `sqlite3_vtab_rhs_value`, `sqlite3_vtab_distinct`
  - `whereLoopAddVirtual`, `whereLoopAddVirtualOne`
- OR/join loop building:
  - `whereLoopAddOr`, `whereLoopAddAll`
- ORDER BY satisfaction/costing:
  - `wherePathMatchSubqueryOB`, `wherePathSatisfiesOrderBy`, `whereSortingCost`
- Path search and heuristics:
  - `wherePathSolver`, `computeMxChoice` (star-query heuristic), `whereInterstageHeuristic`, `whereLoopIsNoBetter`
- Planning fast path:
  - `whereShortCut` (single-table, unique/rowid equality shortcut)
- Join/runtime optimizations:
  - `whereOmitNoopJoin`, `whereCheckIfBloomFilterIsUseful`, `whereReverseScanOrder`
- Planner entry/exit:
  - `sqlite3WhereBegin`, `sqlite3WhereEnd`
- Window framework:
  - registration: `sqlite3WindowFunctions`
  - rewrite: `sqlite3WindowRewrite`
  - execution: `sqlite3WindowCodeInit`, `sqlite3WindowCodeStep`, helpers (`windowAggStep`, `windowCodeOp`, `windowFullScan`)
- Compile-time flags heavily shape behavior:
  - `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_STAT4`, `SQLITE_BloomFilter`, `SQLITE_StarQuery`, `SQLITE_OmitNoopJoin`, `SQLITE_OrderBySubq`, `SQLITE_WindowFunc`, `WHERETRACE_ENABLED`, `SQLITE_AMALGAMATION`
- Hard limits/bitmask assumptions:
  - ORDER/GROUP optimization capped by `BMS` (notably 63-term handling).

### Dependencies and coupling
- Deep coupling with internal planner/expression/VDBE internals:
  - `WhereInfo`, `WhereLoop`, `WhereTerm`, `Expr`, `ExprList`, `SrcItem`, `Index`, `Table`, `Parse`, `Vdbe`.
- Relies on virtual table contracts (`xBestIndex`) and hidden planner metadata (`HiddenIndexInfo`).
- Window code depends on SELECT rewrite and coroutine/subquery execution model from `select.c`.
- Parser section is Lemon-generated and depends on tokenizer/parser runtime macros.

### Integration role
- This is the central “bridge” from SQL semantics to executable bytecode:
  - planner constructs candidate loops and selects best path;
  - `sqlite3WhereBegin/End` emit and then patch bytecode for chosen access methods;
  - window layer rewrites SELECT shape, then computes frame/function results row-by-row with ephemeral cursors;
  - parser scaffolding at end prepares grammar engine structures.

### Risks and sensitive areas
- Heuristic regressions:
  - star-query cost inflation (`computeMxChoice`) and interstage pruning can improve or hurt atypical workloads.
- High flag-interaction complexity:
  - RIGHT/LEFT/CROSS join ordering constraints, DISTINCT/ORDER BY elimination, one-pass DELETE/UPDATE, OR optimization.
- Correctness sensitivity in ORDER BY matching:
  - collation/null-order/direction checks are strict and easy to break with subtle changes.
- Memory/error-path fragility:
  - many allocation branches and late cleanup; OOM handling must stay consistent.
- Window execution complexity:
  - frame-type variants (`ROWS/GROUPS/RANGE`, PRECEDING/FOLLOWING, EXCLUDE) have many divergent VM paths.

### Study notes
- Follow this call chain first: `sqlite3WhereBegin` → `whereLoopAddAll` → `wherePathSolver` → `sqlite3WhereCodeOneLoopStart` → `sqlite3WhereEnd`.
- For ORDER BY behavior, focus on:
  - `wherePathSatisfiesOrderBy` and `wherePathMatchSubqueryOB`.
- For window functions, trace:
  - `sqlite3WindowRewrite` (query shape changes) then `sqlite3WindowCodeStep` (runtime frame processing).
- Treat this chunk as performance-critical and invariant-heavy; many “TUNING” comments encode planner intent.
