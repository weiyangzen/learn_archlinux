### `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (chunk `eb3477f85b53-00034-of-00037`)

**Purpose in this chunk**
- Bridges several FTS5 submodules inside the amalgamation: interfaces, generated MATCH parser, auxiliary ranking/snippet/highlight UDFs, config parsing, expression parse/eval engine, in-memory term hash, and start of low-level `%_data` index format docs/macros.
- This is core query+index plumbing for FTS5 behavior, not app-level Qt code.

**Important symbols and configuration**
- Parser/token layer: `FTS5_*` tokens, Lemon-generated `sqlite3Fts5Parser*`, `fts5yy_*` tables/macros, `fts5YYSTACKDEPTH=100`, `fts5YYNOERRORRECOVERY=1`.
- MATCH AST/eval: `Fts5Expr`, `Fts5ExprNode`, `Fts5ExprPhrase`, `Fts5ExprNearset`, `sqlite3Fts5ExprNew/First/Next/Eof/Rowid`, `sqlite3Fts5ExprPopulatePoslists`, `SQLITE_FTS5_MAX_EXPR_DEPTH`.
- Aux functions: `fts5HighlightFunction`, `fts5SnippetFunction`, `fts5Bm25Function`, `fts5GetLocaleFunction`, registered by `sqlite3Fts5AuxInit`.
- Scoring constants: BM25 `k1=1.2`, `b=0.75`; IDF floor at `1e-6`.
- Config defaults/options: `FTS5_DEFAULT_PAGE_SIZE`, `*_AUTOMERGE`, `*_USERMERGE`, `*_CRISISMERGE`, `FTS5_MAX_PAGE_SIZE`; directives like `prefix=`, `tokenize=`, `content=`, `detail=`, `columnsize=`, `locale=`, `tokendata=`, `contentless_delete`, `contentless_unindexed`.
- Pending-index hash: `Fts5Hash`, `Fts5HashEntry`, `sqlite3Fts5HashWrite/Query/Scan*`, plus poslist encode/decode helpers.

**Dependencies**
- Heavy SQLite core usage: `sqlite3_malloc64/realloc64/free`, `sqlite3_vmprintf/mprintf`, `sqlite3_prepare_v2`, `sqlite3_value_*`, `sqlite3_result_*`.
- FTS5 extension API callbacks: `xInst*`, `xTokenize_v2`, `xColumnText`, `xColumnLocale`, `xPhraseCount`, `xQueryPhrase`, `xSetAuxdata`.
- Internal FTS5 index/tokenizer/unicode helpers (`sqlite3Fts5Index*`, tokenizer v1/v2, unicode fold/category).

**Integration role**
- Converts SQL MATCH text into AST and executable iterators.
- Enforces table config semantics at create/load time.
- Provides user-visible FTS5 built-ins (`snippet`, `highlight`, `bm25`, locale getter).
- Buffers and merges token/doclist writes before flushing to `%_data`.
- Prepares data structure conventions used by subsequent low-level index read/write code.

**Risks and edge cases**
- Parser stack overflow possible on pathological expressions (explicit overflow error path).
- Many OOM-sensitive paths; correctness relies on consistent `rc` propagation.
- Behavior changes significantly by `detail` mode (`full/columns/none`), especially NEAR/phrase/column filtering support.
- Strict option validation; incompatible settings rejected (`contentless_delete` with non-contentless or `columnsize=0`).
- Poslist/doclist varint manipulation is corruption-sensitive; malformed data can trigger early EOF/corrupt handling.
- Snippet/highlight and phrase matching can be expensive on rows with many instances.

**Study notes**
- Read this chunk as merged sources from `fts5parse.y`, `fts5_aux.c`, `fts5_config.c`, `fts5_expr.c`, `fts5_hash.c`, and start of `fts5_index.c`.
- For behavior tracing, follow flow: tokenizer token -> Lemon parser reduce actions -> `Fts5ExprNode` tree -> `xNext` dispatch (`TERM/STRING/AND/OR/NOT`) -> poslist checks.
- For write path understanding, pair `sqlite3Fts5HashWrite()` format comments with `%_data` record format macros/comments near chunk end.
