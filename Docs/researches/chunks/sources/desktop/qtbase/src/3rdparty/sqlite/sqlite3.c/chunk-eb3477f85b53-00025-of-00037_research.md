## `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (chunk `eb3477f85b53-00025-of-00037`)

### Purpose
This chunk covers three major subsystems in SQLite’s amalgamation:
- The core `WHERE` planner/optimizer and loop codegen (`where.c` tail and main body).
- Window function rewrite and execution engine (`window.c` start and core runtime).
- Start of generated SQL parser (`parse.c` preamble + token definitions).

### Important symbols and configuration
- Virtual table planning:
  - `whereLoopAddVirtualOne()`, `whereLoopAddVirtual()`
  - `sqlite3_vtab_collation()`, `sqlite3_vtab_in()`, `sqlite3_vtab_rhs_value()`, `sqlite3_vtab_distinct()`
- Join/search path construction:
  - `whereLoopAddOr()`, `whereLoopAddAll()`, `wherePathSolver()`
  - `wherePathSatisfiesOrderBy()`, `wherePathMatchSubqueryOB()`
- Heuristics and tuning:
  - `whereSortingCost()`, `computeMxChoice()` (star-query heuristic), `whereInterstageHeuristic()`, `whereShortCut()`
  - `whereOmitNoopJoin()`, `whereCheckIfBloomFilterIsUseful()`, `whereReverseScanOrder()`
- Main planner/codegen entry points:
  - `sqlite3WhereBegin()`, `sqlite3WhereEnd()`
- Window subsystem:
  - Rewrite: `sqlite3WindowRewrite()`, `selectWindowRewriteEList()`
  - Runtime: `sqlite3WindowCodeInit()`, `sqlite3WindowCodeStep()`, `windowCodeOp()`, `windowAggStep()`, `windowAggFinal()`
  - Built-ins: `row_number`, `rank`, `dense_rank`, `percent_rank`, `cume_dist`, `ntile`, `first_value`, `last_value`, `nth_value`, `lead`, `lag`
- Compile-time/runtime feature flags in this chunk:
  - `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_ENABLE_STAT4`
  - `SQLITE_BloomFilter`, `SQLITE_StarQuery`, `SQLITE_OmitNoopJoin`, `SQLITE_DistinctOpt`, `SQLITE_OnePass`
  - `WHERETRACE_ENABLED` debug tracing paths

### Dependencies and integration role
- Strong coupling with parser/AST (`Expr`, `Select`, `Window`), schema/index metadata (`Table`, `Index`), and VDBE bytecode emission (`sqlite3VdbeAddOp*` family).
- `sqlite3WhereBegin()` orchestrates:
  - WHERE-term analysis
  - loop candidate generation
  - cost/path solving (often two-pass with ORDER BY awareness)
  - cursor/index open and opcode generation
- `sqlite3WhereEnd()` finalizes loop control flow and rewrites table-column opcodes to index-column opcodes when covering/index-only access is possible.
- Window rewrite transforms a SELECT into a subquery-driven form so window evaluation can run on correctly ordered partitions, then `sqlite3WindowCodeStep()` drives frame movement and function evaluation.

### Risks and tricky areas
- Virtual table contract correctness is strict. Bad `xBestIndex()` outputs (non-contiguous `argvIndex`, unusable constraints, malformed omit/use flags) trigger runtime planner errors.
- Heavy heuristic use (star-schema cost bump, interstage full-scan suppression, sort penalties) can cause plan regressions on edge workloads.
- ORDER BY satisfaction logic is subtle: collation/null-order/direction interactions, coroutine limitations, DISTINCT/GROUP BY variants.
- Window frame execution has many branchy frame-type paths (`ROWS/GROUPS/RANGE`, PRECEDING/FOLLOWING/UNBOUNDED, EXCLUDE modes), making off-by-one or boundary bugs easy.
- Some window functions force partition caching, increasing temp storage and memory pressure for large partitions.
- `parse.c` section is generated from `parse.y`; direct edits there are fragile.

### Study notes
- Read planner flow in this order: `whereLoopAddAll()` → `wherePathSolver()` (first pass) → `whereInterstageHeuristic()` → `wherePathSolver()` (ORDER BY-aware pass) → `sqlite3WhereBegin()/End()`.
- For virtual tables, trace constraint usability and `pbIn/pbRetryLimit` behavior around `LIMIT/OFFSET` and `IN`.
- For windows, pair rewrite (`sqlite3WindowRewrite`) with runtime (`sqlite3WindowCodeStep`) to understand why ephemeral cursors and multiple moving cursors (`start/current/end`) are required.
- Use `WHERETRACE` paths in this chunk as a map of intended planner decision points.
