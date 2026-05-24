## Chunk Notes: `sqlite3-binding.c` (chunk-fac3f7ceeb0b-00036-of-00036)

### Purpose
This final chunk contains the tail of SQLite’s amalgamated FTS5 implementation plus the `sqlite_stmt` virtual table extension and source-id footer. It covers:
- FTS5 extension API surface used by auxiliary/rank functions.
- FTS5 storage lifecycle (content/docsize/config shadow tables, delete/rebuild/integrity/sync).
- Built-in FTS5 tokenizers (`unicode61`, `ascii`, `trigram`, `porter`) and tokenizer registration/bridging v1↔v2.
- Unicode folding/diacritic/category tables and varint encode/decode utilities.
- `fts5vocab` virtual table module (`row`, `col`, `instance` views of index terms).
- `sqlite_stmt` eponymous virtual table exposing prepared statement stats.

### Important symbols and configuration
- FTS5 API dispatch:
  - `sFts5Api` function table, `fts5Api*` helpers (`InstCount`, `Inst`, `QueryPhrase`, `ColumnSize`, `ColumnLocale`, auxdata getters/setters).
- Cursor/materialization flags:
  - `FTS5CSR_REQUIRE_INST`, `FTS5CSR_REQUIRE_DOCSIZE`, `FTS5CSR_REQUIRE_POSLIST`.
- Detail modes affecting behavior:
  - `FTS5_DETAIL_FULL`, `FTS5_DETAIL_COLUMNS`, `FTS5_DETAIL_NONE`.
- Content modes and shadow-table behavior:
  - `FTS5_CONTENT_NORMAL`, `FTS5_CONTENT_EXTERNAL`, `FTS5_CONTENT_UNINDEXED`, `FTS5_CONTENT_NONE`.
  - Optional features: `bColumnsize`, `bLocale`, `bContentlessDelete`.
- Tokenizer plumbing:
  - `fts5CreateTokenizer`, `fts5CreateTokenizer_v2`, `fts5FindTokenizer*`, `fts5VtoVCreate`.
  - Built-ins registered in `sqlite3Fts5TokenizerInit`.
- Vtab module wiring:
  - FTS5 module `fts5Mod` in `fts5Init`.
  - Vocab module in `sqlite3Fts5VocabInit`.
  - Statement module in `sqlite3StmtVtabInit`.
- Compile-time gates:
  - `SQLITE_CORE`, `SQLITE_ENABLE_FTS5`, `SQLITE_ENABLE_STMTVTAB`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_AMALGAMATION`.

### Dependencies and internal coupling
- Heavy coupling to internal FTS5 subsystems:
  - Expression engine (`sqlite3Fts5Expr*`), index (`sqlite3Fts5Index*`), storage/config/tokenizer utilities.
- Uses SQLite VM/runtime APIs extensively:
  - `sqlite3_prepare_v3`, `sqlite3_step/reset/finalize`, `sqlite3_create_module_v2`, `sqlite3_create_function`, `sqlite3_stmt_status`, etc.
- Generated tables for Unicode/category/folding and Porter steps are embedded static data/code.

### Integration role
- Acts as the runtime boundary between SQL-visible features and internal FTS5/index logic:
  - Exposes SQL functions (`fts5`, `fts5_source_id`, `fts5_locale`, `fts5_insttoken`).
  - Routes auxiliary function invocation from SQL into `Fts5ExtensionApi`.
  - Keeps index and shadow tables consistent across insert/update/delete/savepoint/rollback.
  - Enables metadata/introspection via `fts5vocab` and `sqlite_stmt`.

### Risks and edge cases
- Corruption-sensitive paths:
  - Many paths return `FTS5_CORRUPT` when position lists, docsize blobs, or counts mismatch.
- Memory pressure:
  - Dynamic realloc growth for instance arrays/token buffers; frequent malloc/free in tokenization and vtab scans.
- Locale and nochange update semantics:
  - Correctness depends on `pSavedRow` and locale-encoded value handling during updates.
- Behavior changes by detail/content mode:
  - Counting, vocab offsets/columns, and integrity checks differ significantly by `eDetail` and `eContent`.
- Large generated tables:
  - Hard to audit manually; bugs here can affect Unicode tokenization/folding globally.

### Study notes
- Read this chunk as three layers:
  1. FTS5 runtime API + storage maintenance.
  2. Tokenizer implementations + Unicode/varint primitives.
  3. Vtab adapters (`fts5vocab`, `sqlite_stmt`).
- For debugging ranking/token issues, focus first on:
  - `fts5ApiInst*`, `fts5ApiPhrase*`, tokenizer `xTokenize` callbacks, and `fts5Storage*` docsize/totals updates.
- For integrity mismatches, trace:
  - `sqlite3Fts5StorageIntegrity` → checksum/token walk → index integrity check.
- This is a generated/vendor amalgamation segment; safest changes are usually via upstream SQLite source generation rather than direct local edits.
