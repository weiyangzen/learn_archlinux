## Chunk Notes: `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (bytes 7077888–7340032)

### Purpose in this chunk
- Implements major parts of SQLite FTS3/FTS4 internals inside the amalgamated `sqlite3-binding.c`.
- Covers:
  - End of `fts3Int.h` internal declarations and feature flags.
  - Core `fts3.c` virtual table lifecycle, query planning/execution, doclist/poslist merge logic, deferred-token evaluation, and matchinfo/snippet/offsets hooks.
  - Full `fts3_aux.c` (`fts4aux`) virtual table for term statistics.
  - Beginning of `fts3_expr.c` parser for MATCH syntax.

### Important symbols and configuration
- Query/operator enums: `FTSQUERY_NEAR`, `FTSQUERY_NOT`, `FTSQUERY_AND`, `FTSQUERY_OR`, `FTSQUERY_PHRASE`.
- Segment scan controls:
  - Cursor sentinels: `FTS3_SEGCURSOR_PENDING`, `FTS3_SEGCURSOR_ALL`.
  - Filter flags: `FTS3_SEGMENT_REQUIRE_POS`, `...IGNORE_EMPTY`, `...COLUMN_FILTER`, `...PREFIX`, `...SCAN`, `...FIRST`.
- Core structs:
  - `Fts3MultiSegReader`, `Fts3SegFilter`, `TermSelect`, `TokenDoclist`, `Fts3TokenAndCost`.
  - `Fts3auxTable`, `Fts3auxCursor` (for `fts4aux`).
- Build/runtime feature gates:
  - `SQLITE_ENABLE_FTS3`, `SQLITE_DISABLE_FTS4_DEFERRED`, `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_ENABLE_ICU`, `SQLITE_ENABLE_FTS3_PARENTHESIS`.
  - Test/debug toggles like `sqlite3_fts3_may_be_corrupt`.
- Virtual table methods wired in `fts3Module` (xCreate/xConnect/xBestIndex/xFilter/xNext/xColumn/xUpdate/xSync/xIntegrity, etc.).

### Key dependencies in this chunk
- SQLite core APIs: vtab, statement prep/step/reset/finalize, error reporting, tokenizer interfaces, module registration.
- Internal FTS helpers declared earlier: segdir/segment readers, deferred-token cache, expression parse/free, snippet/matchinfo utilities, integrity checker.
- Tokenizer modules loaded in init: `simple`, `porter`, optional `unicode61`, optional `icu`.
- `fts4aux` depends on FTS segment iterators (`sqlite3Fts3SegReader*`) rather than content table scans.

### Integration role
- This chunk is the operational heart of FTS3/FTS4 query execution:
  - Parses MATCH expressions into expression trees.
  - Chooses query strategy (`docid`, fulltext MATCH, or fullscan) in `fts3BestIndexMethod`.
  - Executes row iteration via doclist/poslist merges and deferred token checks.
  - Exposes overloaded SQL functions (`snippet`, `offsets`, `matchinfo`, `optimize`).
- Also provides diagnostics/introspection path through `fts4aux` term statistics vtab.
- Registers both `fts3` and `fts4` modules plus tokenizer table hooks in `sqlite3Fts3Init`.

### Risks and tricky areas
- Heavy pointer arithmetic and varint decoding (`GetVarint*`, reverse scans) are corruption-sensitive.
- In-place position-list mutation (`fts3EvalNearTrim`, zero-padding) can be fragile if invariants break.
- Mixed ascending/descending doclist handling (`DOCID_CMP`, delta encoding) is subtle.
- Deferred-token optimization has complex control flow and multiple fallback paths; correctness depends on precise state sync.
- Lifecycle/resource management is non-trivial (cached seek stmt reuse, seg-reader ownership, cleanup on partial failure).
- Parser behavior differs significantly with parentheses mode enabled/disabled.

### Study notes
- Best reading order for this chunk:
  1. Vtab entry points (`fts3Module`, `fts3FilterMethod`, `fts3NextMethod`).
  2. Expression execution pipeline (`fts3EvalStart` → `fts3EvalNextRow` → `sqlite3Fts3EvalTestDeferred`).
  3. Doclist/poslist primitives (`fts3DoclistOrMerge`, `fts3PoslistPhraseMerge`, `fts3PoslistNearMerge`).
  4. `fts4aux` scan/stat aggregation logic.
  5. `fts3_expr.c` parser differences between legacy and parenthesized syntax.
- When debugging MATCH behavior, inspect both parse tree shape (`FTSQUERY_*`) and whether tokens were deferred/incremental (`pSegcsr`, `bIncr`, `bDeferred`).
