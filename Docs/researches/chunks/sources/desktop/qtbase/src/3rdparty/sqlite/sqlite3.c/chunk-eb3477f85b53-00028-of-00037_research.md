## CHUNK Notes — `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (FTS3/FTS4 core slice)

### Purpose
This chunk covers a large, central portion of SQLite FTS3/FTS4 internals inside the amalgamation:
- FTS query/tree types and cross-module interfaces (`fts3Int` declarations).
- Core virtual table implementation (`fts3.c`): table init, query planning, cursor lifecycle, filtering, row retrieval, transactional hooks, auxiliary SQL functions.
- Doclist/poslist encoding and merge algorithms (OR/phrase/NEAR).
- Segment b-tree navigation and term lookup.
- Deferred-token and incremental-doclist evaluation strategy.
- Start of `fts3_aux.c` (the `fts4aux` stats virtual table).
- Start of `fts3_expr.c` (MATCH expression parser).

### Important Symbols / Configuration
- Query node types and precedence: `FTSQUERY_NEAR/NOT/AND/OR/PHRASE`.
- Virtual table entrypoints: `fts3Module` with `xCreate/xConnect/xBestIndex/xFilter/xNext/...`.
- Planner strategy flags: `FTS3_FULLSCAN_SEARCH`, `FTS3_DOCID_SEARCH`, `FTS3_FULLTEXT_SEARCH + col`, plus langid/docid-range bits.
- Segment scan machinery: `Fts3MultiSegReader`, `Fts3SegFilter`, `sqlite3Fts3SegReader*()`.
- Varint/doclist primitives: `sqlite3Fts3PutVarint/GetVarint*`, `fts3PoslistMerge`, `fts3DoclistOrMerge`, `fts3DoclistPhraseMerge`.
- Deferred/incremental eval: `sqlite3Fts3DeferToken`, `fts3EvalSelectDeferred`, `fts3EvalIncrPhraseNext`.
- Compile-time switches:
  - `SQLITE_ENABLE_FTS3`, `SQLITE_CORE`
  - `SQLITE_DISABLE_FTS4_DEFERRED`
  - `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_ENABLE_ICU`
  - `SQLITE_ENABLE_FTS3_PARENTHESIS` and test toggle `sqlite3_fts3_enable_parentheses`
  - `SQLITE_DEBUG`, `SQLITE_TEST`

### Dependencies
- SQLite core APIs: vtab API, prepare/step/reset/finalize, `sqlite3_overload_function`, module registration, memory allocators.
- FTS tokenizer interface (`sqlite3_tokenizer_module`), built-in tokenizer registrations (`simple`, `porter`, `unicode61`, optional `icu`).
- Internal FTS modules referenced via prototypes (`fts3_write.c`, `fts3_snippet.c`, `fts3_tokenizer.c`, `fts3_expr.c`, `fts3_aux.c`, etc.).
- Shadow tables: `%_content`, `%_segments`, `%_segdir`, optional `%_docsize`, `%_stat`.

### Integration Role
- This is the operational heart of FTS3/FTS4 in the SQLite amalgamation shipped with Qt.
- It bridges SQL-level MATCH/snippet/offsets/matchinfo/optimize calls to low-level index structures and tokenizer behavior.
- It also exposes `fts4aux`, a diagnostic/stats virtual table over term/doc/occurrence counts.

### Risks / Fragility Areas
- High complexity in doclist/poslist delta encoding/merging: corruption or edge-case bugs can silently affect match correctness.
- Heavy manual memory/state management (many transient buffers/cursors/statements) increases leak/use-after-free regression risk.
- Planner correctness depends on subtle constraint handling (`MATCH` usability, `docid` bounds, `langid`).
- Deferred-token heuristics trade CPU/IO; misestimation can hurt performance or complicate correctness paths.
- `content=...` mode has special behavior (e.g., deferred optimization disabled), easy to mis-handle in downstream changes.
- Parser has dual syntax modes (legacy vs parenthesis-enabled), so behavior can diverge by build/test flags.

### Study Notes
- Good top-down read path:
  1. `fts3FilterMethod()` → strategy selection
  2. `fts3EvalStart()` / `fts3EvalNext()` → query execution
  3. `fts3EvalNextRow()` / deferred+NEAR checks
  4. `fts3TermSelect()` + seg-reader path for term/doclist retrieval
- For correctness work, focus on:
  - `fts3PoslistPhraseMerge`, `fts3PoslistNearMerge`, `fts3DoclistOrMerge`
  - reverse/forward doclist iteration (`sqlite3Fts3DoclistPrev/Next`)
  - corruption guards (`FTS_CORRUPT_VTAB` paths).
- For parser behavior, inspect `fts3_expr.c` around `getNextNode()` and precedence handling; syntax mode switch is central.
