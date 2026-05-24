## Chunk Notes: `sqlite3-binding.c` (wherecode/whereexpr/where sections)

### Purpose
This chunk covers core SQLite query-planner internals for `WHERE` processing:
- Code generation for complex scan loops (notably `OR` and `RIGHT/LEFT JOIN` paths).
- Expression/term analysis that rewrites `WHERE` terms into optimizer-friendly virtual terms.
- Index loop construction and cost estimation (btree, auto-index, skip-scan, STAT4-guided range/equality estimates).
- Virtual-table constraint packaging for `xBestIndex`.

### Important symbols and configuration
- Loop/codegen entry points and helpers:
  - `sqlite3WhereRightJoinLoop()`, OR-subclause loop code, duplicate elimination via `RowSet`/ephemeral PK index.
- Term analysis and rewrites:
  - `exprAnalyze()`, `exprAnalyzeOrTerm()`, `whereClauseInsert()`, `whereCombineDisjuncts()`.
  - Rewrites include `BETWEEN` expansion, OR→IN transformation, vector comparison slicing, LIKE range constraints, transitive equality terms.
- Planner scanning/matching:
  - `whereScanInit()/whereScanNext()`, `sqlite3WhereFindTerm()`, equivalence propagation via `WO_EQUIV`.
- Costing/plan construction:
  - `whereLoopAddBtree()`, `whereLoopAddBtreeIndex()`, `whereRangeScanEst()`, `whereLoopOutputAdjust()`.
  - Auto-index builder: `constructAutomaticIndex()`.
- Virtual table integration:
  - `allocateIndexInfo()`, `vtabBestIndex()`, `freeIndexInfo()`.
- Key flags/macros visible in this chunk:
  - Feature gates: `SQLITE_OMIT_OR_OPTIMIZATION`, `SQLITE_OMIT_LIKE_OPTIMIZATION`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_STAT4`, `SQLITE_ENABLE_STMT_SCANSTATUS`.
  - Term/loop flags: `TERM_*`, `WO_*`, `WHERE_*`, join flags `JT_*`, expr flags `EP_*`.

### Dependencies and integration role
- Depends on parser/AST (`Expr`, `ExprList`, `Select`), schema objects (`Table`, `Index`), and VDBE bytecode emission APIs.
- This is the bridge between SQL semantic constraints and executable scan strategy:
  - Analyzes predicates.
  - Chooses/constructs loops and indexes.
  - Emits bytecode and planner metadata (`EXPLAIN`, scanstatus).
- Integrated tightly with collation/affinity logic and virtual table API contracts (`sqlite3_index_info`, `xBestIndex`).

### Risks and correctness-sensitive areas
- High risk of semantic regressions around:
  - Outer join constraint timing/eligibility (`EP_OuterON`/`EP_InnerON`, `JT_RIGHT/JT_LEFT/JT_LTORJ`).
  - OR optimizations with duplicate suppression (rowid vs WITHOUT ROWID PK handling).
  - Expression rewrites that must preserve NULL/collation/affinity behavior.
  - LIKE optimization edge cases (wildcards, UTF handling, numeric-looking prefixes, bound parameters).
- Performance-risk areas:
  - Heuristic constants in cost model (`nOut`, skip-scan thresholds, LIKE pattern penalties).
  - Auto-index and Bloom-filter decisions can strongly affect runtime behavior.

### Study notes
- Read in this order for clarity:
  1. `exprAnalyze()` + helper rewrites (term normalization).
  2. `whereScan*` and `sqlite3WhereFindTerm()` (constraint discovery).
  3. `whereLoopAddBtree*` + range/equality estimators (plan generation/scoring).
  4. `constructAutomaticIndex()` and virtual table path (`allocateIndexInfo()`/`vtabBestIndex()`).
- Pay attention to comments with ticket/forum tags; they document historical bug boundaries and why specific guards exist.
