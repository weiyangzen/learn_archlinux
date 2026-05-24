## CHUNK `chunk-0705c8edb70c-00036-of-00037` (from `sources/gaming/wine/libs/sqlite3/sqlite3.c`)

### Purpose
This chunk is the core of SQLite FTS5 runtime plumbing:
- FTS5 virtual table lifecycle and query execution (`xCreate/xConnect/xBestIndex/xFilter/xNext/xColumn/xUpdate/...`).
- Cursor management, rank/special query handling, and extension API wiring.
- FTS5 storage layer internals for content/docsize/config shadow tables and index synchronization.
- Built-in tokenizer stack (`unicode61`, `ascii`, `trigram`, `porter`) plus Unicode folding/category/diacritic helpers.
- Start of `fts5vocab` virtual table module.

### Important symbols and configuration
- Core structs: `Fts5Global`, `Fts5FullTable`, `Fts5Cursor`, `Fts5Storage`, `Fts5TokenizerModule`, `Fts5Auxiliary`.
- Cursor/query plan constants: `FTS5_PLAN_MATCH`, `FTS5_PLAN_SORTED_MATCH`, `FTS5_PLAN_SCAN`, `FTS5_PLAN_ROWID`, `FTS5_PLAN_SPECIAL`.
- Planner flags passed via `idxNum`/`idxStr`: `FTS5_BI_*` plus encoded constraint chars (`M`, `L`, `G`, `=`, `<`, `>`, `r`).
- Cursor state flags: `FTS5CSR_REQUIRE_CONTENT`, `..._DOCSIZE`, `..._INST`, `..._RESEEK`, `..._POSLIST`, `FTS5CSR_EOF`.
- Table modes/behavior gates used throughout:
  - `eContent`: `FTS5_CONTENT_NORMAL`, `NONE`, `UNINDEXED`.
  - `bColumnsize`, `bLocale`, `bContentlessDelete`, `bTokendata`, `bPrefixInsttoken`.
  - detail modes: `FTS5_DETAIL_FULL`, `COLUMNS`, `NONE`.
- SQL helpers/functions registered: `fts5()`, `fts5_source_id()`, `fts5_locale()`, `fts5_insttoken()`.

### Dependencies
- Heavy dependency on internal FTS5 subsystems:
  - Index API (`sqlite3Fts5Index*`)
  - Expression engine (`sqlite3Fts5Expr*`)
  - Storage API (`sqlite3Fts5Storage*`)
  - Config/tokenization helpers (`sqlite3Fts5Config*`, `sqlite3Fts5Tokenize`, Unicode utilities)
- Uses SQLite VTab/SQL APIs (`sqlite3_module`, `sqlite3_index_info`, `sqlite3_prepare_v3`, `sqlite3_vtab_config`, conflict handling, subtype APIs).

### Integration role
- Acts as the bridge between SQLite’s vtable engine and FTS5 internals.
- Converts SQL constraints/order-by into FTS execution plans in `fts5BestIndexMethod` and executes them in `fts5FilterMethod`.
- Keeps consistency between shadow tables (`_content`, `_docsize`, `_config`) and inverted index during insert/update/delete/rebuild/merge/optimize.
- Exposes extension hooks:
  - Auxiliary functions via `xFindFunction`/`fts5ApiCallback`.
  - Tokenizers via `xCreateTokenizer(_v2)` and `xFindTokenizer(_v2)` with v1/v2 wrappers.
- Implements transaction/savepoint behavior expected by SQLite (`xSync` does real flush, `xCommit` mostly bookkeeping, rollback paths discard pending state).

### Risks and edge cases
- Very stateful cursor lifecycle; errors in flag transitions (`REQUIRE_*`, `EOF`, reseek) can cause stale reads or incorrect iteration.
- Contentless/contentless_delete behavior is nuanced; update/delete legality depends on unindexed-column and rowid rules.
- Locale handling uses blob-wrapped values (`fts5_locale()`); incorrect decode/reset sequencing can leak wrong tokenizer locale into subsequent tokenization.
- Integrity/corruption handling is explicit but complex; many paths return `FTS5_CORRUPT` based on cross-checks between index/content/docsize/totals.
- Statement reuse and saved-row behavior (`pSavedRow`) is subtle, especially for `sqlite3_value_nochange()` in UPDATE paths.
- Notable code smell to verify: in `fts5BestIndexMethod` pattern branch, `idxStr += strlen(&idxStr[iIdxStr]);` appears suspicious vs expected index increment logic.

### Study notes
- Read in this order for comprehension:
  1. `fts5BestIndexMethod` + `fts5FilterMethod` + `fts5NextMethod` (query planning/execution).
  2. `fts5UpdateMethod` + `sqlite3Fts5Storage*` insert/delete/rebuild/sync (write path).
  3. `sFts5Api` and `fts5Api*` helpers (extension API contract).
  4. Tokenizer registration and implementations (`unicode61`/`ascii`/`trigram`/`porter`).
- Key conceptual split:
  - `Fts5Cursor` = per-query state.
  - `Fts5Storage` = shadow table I/O and totals.
  - `Fts5Index` = inverted index engine.
- This chunk also includes generated Unicode/Porter tables and varint routines; treat those as data/utility infrastructure supporting tokenizer and index encoding paths.
