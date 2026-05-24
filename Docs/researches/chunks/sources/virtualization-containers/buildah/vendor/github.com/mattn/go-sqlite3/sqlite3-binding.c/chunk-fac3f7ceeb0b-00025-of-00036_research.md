## Chunk Notes: `sqlite3-binding.c` (amalgamated SQLite core, partial)

### 1) Query Planner + WHERE Codegen (`where.c` segment)
- **Purpose**: Finalize join/path selection and emit VDBE loop code for `WHERE` processing (`sqlite3WhereBegin()` / `sqlite3WhereEnd()`).
- **Important symbols/config**:
  - Planning heuristics: `whereInterstageHeuristic`, `whereShortCut`, `whereOmitNoopJoin`, `whereCheckIfBloomFilterIsUseful`.
  - Path/ordering/distinct handling: `wherePathSolver`, `wherePathSatisfiesOrderBy`, `WHERE_WANT_DISTINCT`, `WHERE_DISTINCTBY`, `WHERE_SORTBYGROUP`.
  - Codegen entry/exit: `sqlite3WhereBegin`, `sqlite3WhereEnd`.
  - Feature flags: `WHERETRACE_ENABLED`, `SQLITE_ENABLE_STAT4`, `SQLITE_BloomFilter`, `SQLITE_OmitNoopJoin`, `SQLITE_ReverseOrder`.
- **Dependencies**: `Parse`, `WhereInfo`, `WhereLoop`, `WhereLevel`, `SrcList`, `Expr/ExprList`, `Table/Index`, `Vdbe` op emitters (`OP_OpenRead`, `OP_OpenWrite`, `OP_Next`, `OP_Seek*`, etc.).
- **Integration role**: Core bridge from AST/planner metadata to executable VM loops for `SELECT`/`UPDATE`/`DELETE`, including one-pass decisions and join semantics (LEFT/RIGHT JOIN handling).
- **Risks**:
  - High semantic coupling: small changes can silently alter plan quality or correctness.
  - Bitmask-driven limits (`BMS`/join term limits, ORDER BY term limits).
  - Heuristic regressions (interstage disabling, noop-join omission, bloom filter enabling).
  - Opcode rewrite pass in `sqlite3WhereEnd()` is fragile if index-coverage assumptions are wrong.
- **Study notes**:
  - Trace data flow: `whereLoopAddAll` → `wherePathSolver` (1st pass) → optional interstage heuristic → `wherePathSolver` (ORDER BY-aware pass) → loop/code emission.
  - Focus on when flags mutate (`wsFlags`, `wctrlFlags`, `eDistinct`, `revMask`), especially around RIGHT JOIN and covering-index rewrites.

### 2) Window Functions + Rewrite Engine (`window.c` segment)
- **Purpose**: Rewrite window queries and generate VM logic for window frame execution.
- **Important symbols/config**:
  - Built-ins: `row_number`, `rank`, `dense_rank`, `percent_rank`, `cume_dist`, `ntile`, `lead`, `lag`, `first_value`, `last_value`, `nth_value`.
  - Registration: `sqlite3WindowFunctions` (`WINDOWFUNCALL`, `WINDOWFUNCNOOP`, `WINDOWFUNCX`).
  - Rewrite/normalization: `sqlite3WindowRewrite`, `sqlite3WindowUpdate`, `sqlite3WindowChain`, `sqlite3WindowCompare`.
  - Runtime codegen: `sqlite3WindowCodeInit`, `sqlite3WindowCodeStep`, helpers `windowAggStep`, `windowAggFinal`, `windowCodeOp`, `windowCodeRangeTest`.
  - Guard: `#ifndef SQLITE_OMIT_WINDOWFUNC`.
- **Dependencies**: `Select`, `Window`, `Expr/ExprList`, function metadata (`FuncDef`), `Vdbe` op stream, temporary ephemeral cursors/tables.
- **Integration role**: Converts SQL window syntax into a subquery + buffering plan, then computes per-row window results via aggregate API or inline VM logic.
- **Risks**:
  - Very stateful frame/cursor choreography (`start/current/end`), prone to off-by-one and peer-boundary bugs.
  - Memory/perf sensitivity for partition buffering and EXCLUDE modes.
  - Frame coercion/validation paths can change SQL-visible behavior (intentional but subtle).
- **Study notes**:
  - Start from top comment (“SELECT REWRITING”) and map to `sqlite3WindowRewrite`.
  - Then follow `sqlite3WindowCodeInit` → `sqlite3WindowCodeStep` control paths for `ROWS`/`GROUPS`/`RANGE` and `<expr> PRECEDING/FOLLOWING` variants.

### 3) Parser Engine (generated `parse.c` segment, beginning)
- **Purpose**: Lemon-generated LR parser tables and parser runtime scaffolding for SQL syntax.
- **Important symbols/config**:
  - Parser helpers: `parserSyntaxError`, `disableLookaside`, `parserDoubleLinkSelect`, `tokenExpr`.
  - Generated constants/tables: token IDs (`TK_*`), `yy_action`, `yy_lookahead`, `yy_shift_ofst`, `yy_reduce_ofst`, `yy_default`, fallback map `yyFallback`.
  - Compile controls: `YYNOERRORRECOVERY`, `YYSTACKDEPTH`, `YYFALLBACK`, `sqlite3Parser_ENGINEALWAYSONSTACK`.
- **Dependencies**: tokenizer token stream, Lemon parser runtime, parse-time AST builders (`Expr`, `Select`, `Window`, etc.).
- **Integration role**: Front door from SQL text to AST; downstream planner/codegen behavior depends on parse-tree shape built here.
- **Risks**:
  - This is generated code; manual edits are brittle and should be done in `parse.y`.
  - Table corruption or token-ID drift causes catastrophic parse failures.
- **Study notes**:
  - Treat this section as generated artifact; inspect grammar intent in `parse.y` when behavior questions arise.
  - Use token/fallback tables to debug keyword-vs-identifier edge cases.
