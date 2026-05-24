## `sqlite3-binding.c` (chunk `3dd963b4dcf8-00025-of-00037`) — Research Notes

### Purpose in this chunk
This chunk covers the core of SQLite query planning and execution setup (`where.c`), then transitions into window-function rewrite/execution (`window.c`), and finally begins generated parser code (`parse.c` token definitions). It is the planner/executor “decision center” plus window runtime machinery.

### Important symbols and configuration
- `whereLoopAddVirtualOne()`, `whereLoopAddVirtual()`: drives virtual table planning via `xBestIndex`, validates constraint mappings, handles `IN`, `LIMIT/OFFSET`, and plan retry behavior.
- `sqlite3_vtab_collation()`, `sqlite3_vtab_in()`, `sqlite3_vtab_rhs_value()`, `sqlite3_vtab_distinct()`: virtual table helper APIs exposed to `xBestIndex`.
- `whereLoopAddOr()`, `whereLoopAddAll()`: OR optimization and per-table loop generation with join-order constraints.
- `wherePathSatisfiesOrderBy()`, `whereSortingCost()`, `wherePathSolver()`: ORDER BY satisfaction analysis, sort costing, and path search with bounded candidate count.
- `computeMxChoice()`: solver-width heuristic; includes star-schema detection and scan-cost adjustment.
- `whereInterstageHeuristic()`: between first/second solver pass, suppresses risky full scans when trying to satisfy ORDER BY.
- `whereShortCut()`: fast path for simple single-table equality lookups.
- `sqlite3WhereBegin()/sqlite3WhereEnd()`: main codegen entry/exit for WHERE loops, cursor opens, one-pass decisions, right-join handling, opcode rewriting to covering indexes.
- Window subsystem: `sqlite3WindowRewrite()`, `sqlite3WindowCodeInit()`, `sqlite3WindowCodeStep()`, plus built-in functions (`row_number`, `rank`, `dense_rank`, `percent_rank`, `cume_dist`, `ntile`, `lead/lag`, `first/last/nth_value`).
- Compile-time/feature gates seen here: `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_STAT4`, `SQLITE_OmitNoopJoin`, `SQLITE_BloomFilter`, `SQLITE_StarQuery`, `SQLITE_OrderBySubq`, `SQLITE_ReverseOrder`, `SQLITE_OnePass`, `SQLITE_IndexedExpr`, `SQLITE_OMIT_WINDOWFUNC`.

### Dependencies
- Heavy internal coupling to planner structs: `WhereInfo`, `WhereLoop`, `WhereClause`, `WhereTerm`, `WherePath`.
- Depends on VDBE opcode layer (`OP_OpenRead`, `OP_AggStep`, `OP_Gosub`, `OP_Next`, `OP_Seek*`, etc.) for generated execution.
- Virtual table path depends on extension-provided `xBestIndex` correctness; planner enforces safety checks and raises “xBestIndex malfunction” on invalid mappings.
- Window path depends on prior SELECT rewrite producing subquery/co-routine shape and ephemeral cursors.

### Integration role
- This code selects join order, access paths, sort strategy, and index usage, then emits VM programs to execute them.
- It bridges declarative SQL semantics to low-level cursor and opcode plans.
- Window code rewrites SELECTs and injects a partition/frame engine using temp tables and aggregate/window callbacks, integrated with `select.c` and `where.c`.

### Risks and edge cases
- High algorithmic complexity; small heuristic changes can cause major plan regressions.
- `xBestIndex` contract violations are caught, but extension quality directly impacts correctness/performance.
- ORDER BY/GROUP BY satisfaction logic is subtle (collations, NULL ordering, reverse scans, co-routines, DISTINCT interactions).
- Star-query and interstage heuristics are intentionally opinionated; can trade planner optimality for stability.
- Window frame code has many frame-shape branches (`ROWS/GROUPS/RANGE`, PRECEDING/FOLLOWING/UNBOUNDED, EXCLUDE modes), making boundary bugs possible.
- Chunk ends mid `parse.c` token table (`TK_QNUMBER...`), so parser section is only partial context.

### Study notes
- Read `wherePathSolver()` together with `wherePathSatisfiesOrderBy()` to understand two-pass planning.
- For virtual tables, trace `allocateIndexInfo` → `whereLoopAddVirtualOne` → `xBestIndex` usage validation.
- For windows, start from `sqlite3WindowRewrite()` comment block, then follow `sqlite3WindowCodeInit()` and `sqlite3WindowCodeStep()` pseudo-code to map frame semantics to VM loops.
- Keep macro gates in mind; behavior changes significantly with build options.
