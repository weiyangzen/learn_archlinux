## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `0705c8edb70c-00034-of-00037`)

### Purpose
This chunk spans core FTS5 internals:  
- Lemon-generated query parser tables/driver for FTS5 `MATCH` syntax.  
- Built-in FTS5 auxiliary SQL functions (`highlight`, `snippet`, `bm25`, `fts5_get_locale`).  
- Generic FTS5 buffer/poslist/string utilities.  
- FTS5 table/config parser (`CREATE VIRTUAL TABLE ... USING fts5(...)` options and runtime config loading).  
- Expression compile + execution engine (token/phrase/NEAR/AND/OR/NOT trees, iterator logic).  
- In-memory term→doclist hash accumulator used before flushing to `%_data`.  
- Start of low-level `%_data` index storage/read-write layer (segment/page/structure format).

### Important symbols and configuration
- Parser core: `fts5yy_*` tables and engine (`fts5yy_find_shift_action`, `fts5yy_reduce`, `sqlite3Fts5Parser`), grammar rules for `expr`, `nearset`, `phrase`, `colset`, `star_opt`.
- Parse actions call semantic builders:  
  `sqlite3Fts5ParseNode`, `sqlite3Fts5ParseTerm`, `sqlite3Fts5ParseNearset`, `sqlite3Fts5ParseSetColset`, `sqlite3Fts5ParseSetDistance`, `sqlite3Fts5ParseSetCaret`.
- Aux UDFs:
  - `fts5HighlightFunction` + tokenizer callback `fts5HighlightCb`.
  - `fts5SnippetFunction` + sentence detection/scoring (`fts5SentenceFinderCb`, `fts5SnippetScore`).
  - `fts5Bm25Function` + cached query stats (`fts5Bm25GetData` / `xGetAuxdata`).
  - `fts5GetLocaleFunction`.
- Config and options:
  - Defaults: `FTS5_DEFAULT_PAGE_SIZE`, `FTS5_DEFAULT_AUTOMERGE`, `FTS5_DEFAULT_USERMERGE`, `FTS5_DEFAULT_CRISISMERGE`, `FTS5_DEFAULT_HASHSIZE`, `FTS5_DEFAULT_DELETE_AUTOMERGE`.
  - Special directives parsed: `prefix`, `tokenize`, `content`, `contentless_delete`, `contentless_unindexed`, `content_rowid`, `columnsize`, `locale`, `detail`, `tokendata`.
  - Runtime `%_config` keys: `pgsz`, `hashsize`, `automerge`, `usermerge`, `crisismerge`, `deletemerge`, `rank`, `secure-delete`, `insttoken`.
- Expression engine types:
  - `Fts5Expr`, `Fts5ExprNode`, `Fts5ExprPhrase`, `Fts5ExprTerm`, `Fts5ExprNearset`.
  - Node execution methods: `fts5ExprNodeNext_TERM/STRING/AND/OR/NOT`.
  - Position-list infrastructure: `Fts5PoslistReader`, `Fts5LookaheadReader`, `Fts5PoslistWriter`.
- Hash/index layer:
  - `Fts5Hash` / `Fts5HashEntry` for pending postings.
  - Index-format constants and rowid encodings: `FTS5_SEGMENT_ROWID`, `FTS5_DLIDX_ROWID`, `FTS5_TOMBSTONE_ROWID`, `FTS5_STRUCTURE_V2`.
  - Core index structs begin here: `Fts5Index`, `Fts5SegIter`, `Fts5Iter`, `Fts5Structure*`.

### Dependencies
- SQLite core APIs: memory (`sqlite3_malloc64`, `sqlite3_realloc64`, `sqlite3_free`), SQL UDF/result APIs, blob I/O, prepared statements.
- FTS5 extension API (`Fts5ExtensionApi`): `xInst*`, `xPhraseCount`, `xQueryPhrase`, `xColumnText/Size/Locale`, `xTokenize_v2`, `xCreateFunction`, `xGetAuxdata/xSetAuxdata`.
- Internal FTS5 index/tokenizer hooks: `sqlite3Fts5IndexQuery`, iterator APIs, tokenizer loader/config.
- `math.h` (`log`) for BM25 IDF.

### Integration role
- This is the glue between SQL-facing FTS5 features and storage internals:
  - Parses user `MATCH` expressions into executable trees.
  - Executes expression iterators against index segments and position lists.
  - Provides end-user ranking/snippet/highlighting/locale functions.
  - Parses table options and runtime config, enforcing feature constraints.
  - Buffers writes in-memory (hash) before segment flush to `%_data`.
  - Defines/starts the on-disk structure and rowid mapping used by merge/read paths.

### Risks and edge cases
- Parser/error paths are macro-heavy and compile-option sensitive (`fts5YYNOERRORRECOVERY`, growable stack, fallback/wildcard symbols).
- Subtle memory ownership across parse reductions/destructors (`ParseNodeFree`, `PhraseFree`, colset transfer/clone).
- Mode-dependent behavior (`detail=full/columns/none`, `tokendata`, `contentless_delete`) can silently change semantics and supported query forms.
- Scoring/snippet heuristics are non-trivial; sentence splitting is simplistic (`.`/`:` + whitespace), locale/tokenizer differences may surprise users.
- Hash/doclist encoding is tightly packed varint logic; corruption detection must remain strict to avoid malformed reads.
- Structure format compatibility (legacy vs `FTS5_STRUCTURE_V2`) is critical for opening existing tables.

### Study notes
- Read in this order for comprehension:
  1. Grammar/rules (`fts5yyRuleName`) and reduce actions.
  2. `sqlite3Fts5ExprNew` → node constructors → `xNext` methods.
  3. Aux functions (`highlight`, `snippet`, `bm25`) and how they consume expression/instance APIs.
  4. Config parse/load (`sqlite3Fts5ConfigParse`, `sqlite3Fts5ConfigLoad`).
  5. `Fts5HashWrite` and doclist encoding comments before low-level index code.
- Keep `detail` mode in mind while reading expression logic; many branches are explicitly optimized/restricted by it.
