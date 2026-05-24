## CHUNK Notes — `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (9175040–9437184)

**Purpose**
- This chunk covers major FTS5 internals inside the SQLite amalgamation: debug decoding helpers, virtual table query planning/execution, update/transaction handling, extension API plumbing, storage-layer SQL/consistency logic, tokenizer implementations (`ascii`, `unicode61`, `porter`, `trigram`), and generated Unicode fold/category tables.
- It is effectively a merged view of logic normally split across `fts5_main.c`, `fts5_storage.c`, `fts5_tokenize.c`, and Unicode helper code.

**Important symbols/configuration**
- Debug/test-only decode surface (`SQLITE_TEST` / `SQLITE_FTS5_DEBUG`): `fts5_decode`, `fts5_decode_none`, `fts5_rowid`, and table-valued `fts5_structure`.
- Vtab core: `fts5BestIndexMethod`, `fts5FilterMethod`, `fts5NextMethod`, `fts5ColumnMethod`, `fts5UpdateMethod`, plus savepoint/sync/rollback methods.
- Query-plan flags and cursor state: `FTS5_BI_*`, `FTS5_PLAN_*`, `FTS5CSR_*`, `CsrFlag*`.
- Global/runtime objects: `Fts5Global`, `Fts5FullTable`, `Fts5Cursor`, `Fts5Storage`, `Fts5TokenizerModule`, `Fts5Auxiliary`.
- Configuration-sensitive behavior appears throughout: `eDetail` (`FULL/COLUMNS/NONE`), content mode (`NORMAL/NONE/UNINDEXED/EXTERNAL`), `bColumnsize`, `bLocale`, `bContentlessDelete`, `bTokendata`, prefix settings, tokenizer pattern capability.
- Registered SQL functions include `fts5`, `fts5_source_id`, `fts5_locale`, `fts5_insttoken`.

**Dependencies**
- Heavy use of SQLite vtab/function APIs (`sqlite3_create_module_v2`, `sqlite3_create_function`, `sqlite3_index_info`, `sqlite3_stmt` lifecycle).
- Internal FTS subsystems are tightly coupled: expression engine (`sqlite3Fts5Expr*`), index layer (`sqlite3Fts5Index*`), storage layer (`sqlite3Fts5Storage*`), config parser/loader, tokenizer API v1/v2 shims.
- Generated Unicode data and fold/diacritic routines are required by `unicode61` and features layered on top (`porter`, trigram case/diacritic options).

**Integration role**
- This code is the bridge between SQL-facing FTS5 behavior and lower-level inverted-index/storage mechanics.
- Read path: planner (`xBestIndex`) encodes constraints into `idxStr`/`idxNum`, executor (`xFilter`/`xNext`) drives match/scan/sort plans, column access resolves rank/content/auxiliary APIs.
- Write path: `xUpdate` handles INSERT/UPDATE/DELETE plus “special INSERT directives” (`optimize`, `merge`, `rebuild`, `delete-all`, etc.), coordinating index/content/docsize/config consistency.
- Extension surface: registers auxiliary functions and tokenizers, supports per-cursor API callbacks, locale-tagged values, and rank customization.

**Risks / fragile areas**
- Very stateful cursor lifecycle (`REQUIRE_CONTENT`, `REQUIRE_DOCSIZE`, `REQUIRE_RESEEK`, `REQUIRE_POSLIST`) with many plan-dependent branches.
- Corruption handling is defensive but complex; many paths convert malformed states to `FTS5_CORRUPT`, so edge-case regressions are easy to introduce.
- `xBestIndex`/`xFilter` string-encoding contract (`idxStr`) is compact but brittle and hard to audit.
- Contentless/contentless-delete/external-content modes create many conditional write/read paths; update semantics are easy to break.
- Locale tagging (`fts5_locale`) depends on blob header contracts and careful locale reset/restore around tokenization.
- `ORDER BY rank` path creates a secondary query through sorter machinery and can be expensive.

**Study notes**
- Best learning order for this chunk: `fts5BestIndexMethod` → `fts5FilterMethod` → `fts5NextMethod`/`fts5ColumnMethod` for read flow, then `fts5UpdateMethod` + `sqlite3Fts5Storage*` for write flow.
- Track compile-time guards first (`SQLITE_TEST`, `SQLITE_DEBUG`, `SQLITE_CORE`) to separate production paths from diagnostics.
- Tokenizer stack is layered: base tokenizers (`ascii`/`unicode61`/`trigram`) then wrapper/adaptor (`porter`, v1/v2 bridge), then pattern capability detection (`sqlite3Fts5TokenizerPattern`).
