## Chunk `chunk-3dd963b4dcf8-00034-of-00037` (partial `sqlite3-binding.c`)

### Purpose
This chunk is a dense cross-section of SQLite FTS5 internals in the amalgamated C file. It spans:
- Public/internal FTS5 module interfaces (`storage`, `expr`, `aux`, `tokenizer`, `vocab`, unicode helpers).
- Lemon-generated MATCH parser (`fts5parse.y` output): token defs, parse tables, stack machine, reduce actions.
- Built-in FTS5 auxiliary functions: `highlight()`, `snippet()`, `bm25()`, `fts5_get_locale()`.
- Core utility code (buffer growth, varint/poslist encode/decode, termset dedupe).
- FTS5 config parsing for `CREATE VIRTUAL TABLE ... USING fts5(...)` and `%_config` runtime settings.
- FTS5 expression AST parsing/evaluation (AND/OR/NOT/NEAR, column filters, tokenizer integration, phrase iteration).
- In-memory posting hash-table implementation used before segment flush.
- Start of `%_data` on-disk index format docs and `Fts5Index`/structure types.

### Important symbols/configuration
- Parser/token layer:
  - Token constants: `FTS5_AND`, `FTS5_OR`, `FTS5_NOT`, `FTS5_STRING`, `FTS5_STAR`, etc.
  - Lemon machine constants: `fts5YYNSTATE`, `fts5YYNRULE`, stack depth (`fts5YYSTACKDEPTH` default 100), no recovery via `fts5YYNOERRORRECOVERY`.
- Aux registration:
  - `sqlite3Fts5AuxInit()` registers `snippet`, `highlight`, `bm25`, `fts5_get_locale`.
- Ranking/snippet internals:
  - `Fts5Bm25Data`, IDF floor clamp (`idf<=0 => 1e-6`), `k1=1.2`, `b=0.75`.
  - `CInstIter`, `HighlightContext`, sentence-based snippet scoring (`fts5SentenceFinderCb`).
- Config/defaults:
  - Page/merge defaults: `FTS5_DEFAULT_PAGE_SIZE`, `FTS5_DEFAULT_AUTOMERGE`, `FTS5_DEFAULT_USERMERGE`, `FTS5_DEFAULT_CRISISMERGE`, `FTS5_DEFAULT_HASHSIZE`.
  - Option parsing: `prefix`, `tokenize`, `content`, `contentless_delete`, `contentless_unindexed`, `columnsize`, `locale`, `detail`, `tokendata`, runtime keys like `pgsz`, `automerge`, `rank`, `secure-delete`, `insttoken`.
- Expression engine:
  - Core types: `Fts5Expr`, `Fts5ExprNode`, `Fts5ExprPhrase`, `Fts5ExprNearset`, `Fts5ExprTerm`.
  - Execution methods: `sqlite3Fts5ExprFirst/Next/Eof/Rowid`, node-specific next/test routines.
  - Detail-mode gates (`detail=none/columns/full`) enforce phrase/NEAR/column-query limits.
- Hash/index layer:
  - `Fts5Hash`, `Fts5HashEntry`, posting accumulation via `sqlite3Fts5HashWrite`.
  - Rowid encoding macros for `%_data`: `FTS5_SEGMENT_ROWID`, `FTS5_DLIDX_ROWID`, `FTS5_TOMBSTONE_ROWID`.
  - Structure record version marker `FTS5_STRUCTURE_V2` for contentless-delete format.

### Dependencies
- Heavy use of SQLite core APIs: `sqlite3_malloc64/realloc64/free`, `sqlite3_mprintf/vmprintf`, `sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_prepare_v2/step/finalize`.
- FTS extension API callbacks: `xInst`, `xInstCount`, `xPhraseCount`, `xColumnText`, `xColumnLocale`, `xTokenize_v2`, `xColumnSize`, `xRowCount`, `xColumnTotalSize`, `xQueryPhrase`, `xCreateFunction`, auxdata getters/setters.
- Tight coupling with other FTS5 internals referenced here but implemented elsewhere in amalgamation (`fts5_storage`, `fts5_index`, tokenizer loaders, unicode category/fold helpers).

### Integration role
This chunk is the control center that turns user MATCH text into executable query plans and supports result presentation/ranking:
1. Parse MATCH syntax into AST (`Fts5Expr*`).
2. Execute iterators over index postings with boolean/near semantics.
3. Materialize phrase positions for highlighting/snippets.
4. Compute ranking (`bm25`) and expose locale metadata.
5. Parse/create table configuration and runtime config values.
6. Stage token/posting writes in hash form before segment flush to `%_data`.

### Risks / maintenance hotspots
- Memory ownership is intricate (many manual alloc/free paths across parser, AST, synonyms, poslists, hash entries).
- Generated parser section should not be hand-edited; grammar changes must flow from `fts5parse.y`.
- Fixed parser stack depth can trigger overflow on pathological expressions.
- Behavior varies strongly by `detail=` mode; unsupported constructs return parse/runtime errors.
- Tokenizer/version bifurcation (`pApi1` vs `pApi2`, locale-aware tokenization) increases compatibility complexity.
- Posting/poslist varint math and rowid deltas are corruption-sensitive.
- Hash entry growth/resize paths and merged sorted scans are performance-critical under heavy indexing.

### Study notes
- Best entry points to read first:
  - `sqlite3Fts5ExprNew()` (parse pipeline),
  - `sqlite3Fts5ExprFirst()/Next()` (execution),
  - `sqlite3Fts5AuxInit()` + `fts5SnippetFunction()/fts5HighlightFunction()/fts5Bm25Function()`,
  - `sqlite3Fts5ConfigParse()` and `sqlite3Fts5ConfigLoad()`,
  - `sqlite3Fts5HashWrite()` for write-path accumulation.
- This is an amalgamated span; code originates from multiple logical files (`fts5_expr.c`, `fts5_aux.c`, `fts5_config.c`, `fts5_hash.c`, `fts5_index.c`, and generated parser code).
