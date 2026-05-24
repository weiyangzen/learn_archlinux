### `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `chunk-fabd3b12e3fb-00036-of-00037`)

**Purpose**
- This chunk covers the core of SQLite FTS5 runtime glue inside the amalgamated `sqlite3-binding.c`.
- It includes debug/decode helpers (`fts5_decode`, `fts5_rowid`, `fts5_structure`), main virtual table methods (query planning, filtering, cursor movement, update/transaction hooks), extension API plumbing, storage-layer CRUD/integrity logic, and built-in tokenizer implementations (`unicode61`, `ascii`, `porter`, `trigram`).
- It also includes large generated Unicode fold/category/diacritic tables used by tokenization.

**Important symbols and configuration**
- Debug/test-only decode path: `fts5DecodeFunction`, `fts5DecodeDoclist`, `fts5DecodeRowidList`, `fts5struct*` vtab methods, gated by `SQLITE_TEST || SQLITE_FTS5_DEBUG`.
- Vtab/query planning: `fts5BestIndexMethod`, `fts5FilterMethod`, `fts5NextMethod`, `fts5ColumnMethod`, `fts5UpdateMethod`.
- Cursor/query state: `Fts5Cursor`, `FTS5_PLAN_*`, `FTS5_BI_*`, `FTS5CSR_*`, plus reseek logic via `fts5TripCursors`/`fts5CursorReseek`.
- Global extension registry: `Fts5Global`, `Fts5Auxiliary`, `Fts5TokenizerModule`, `fts5CreateAux`, `fts5CreateTokenizer(_v2)`, `fts5FindTokenizer(_v2)`.
- Locale-aware behavior: `fts5_locale()`, `sqlite3Fts5IsLocaleValue`, `sqlite3Fts5DecodeLocaleValue`, random header `aLocaleHdr`, subtype `FTS5_INSTTOKEN_SUBTYPE`.
- Storage/shadow tables: `Fts5Storage`, statement cache `aStmt[]`, operations for `%_content`, `%_docsize`, `%_config`, `%_data`, `%_idx`, totals/averages handling.
- Tokenizer configs:
  - `unicode61`: `remove_diacritics`, `categories`, `tokenchars`, `separators`.
  - `trigram`: `case_sensitive`, `remove_diacritics`, and pattern optimization mode (`LIKE`/`GLOB`).
  - `porter`: wrapper over another tokenizer (default `unicode61`).

**Dependencies**
- Heavy use of SQLite C API (`sqlite3_create_module_v2`, `sqlite3_prepare_v3`, `sqlite3_create_function`, `sqlite3_vtab_config`, statement stepping/binding/reset/finalize).
- Tight coupling to internal FTS5 subsystems exposed in this amalgamation: `sqlite3Fts5Index*`, `sqlite3Fts5Expr*`, `sqlite3Fts5Storage*`, `sqlite3Fts5Unicode*`.
- Compile-time behavior changes via `SQLITE_CORE`, `SQLITE_AMALGAMATION`, `SQLITE_DEBUG`, `SQLITE_FTS5_ENABLE_TEST_MI`, debug/test macros.

**Integration role**
- This is the central adapter between SQL-level FTS5 virtual table operations and low-level inverted-index/storage/tokenization machinery.
- It defines both runtime query behavior and extension surfaces (custom ranking, auxiliary functions, custom tokenizers), so most FTS5 user-visible behavior flows through code in this chunk.

**Risks and sharp edges**
- Many manual varint/blob decoders with corruption checks; malformed data handling is security/robustness critical.
- Cursor/state flags and reseek behavior are subtle; write operations can invalidate active readers.
- Contentless/contentless-delete/update semantics are complex and easy to regress.
- Locale-tagged blob protocol is strict; mismatch can produce `SQLITE_MISMATCH` or wrong tokenization.
- Generated Unicode tables are large and brittle; accidental edits are high-risk.

**Study notes**
- For read path comprehension, trace: `xBestIndex` -> `xFilter` -> `fts5CursorFirst/fts5SorterNext` -> `xColumn/xRowid/xNext`.
- For write path, trace: `xUpdate` -> storage delete/insert helpers -> index/docsize/totals sync.
- Use debug helpers (`fts5_decode`, `fts5_structure`, `fts5_rowid`) to inspect on-disk FTS structures during troubleshooting.
- This is an amalgamated file segment crossing multiple original FTS5 source units; symbol grouping is more reliable than file-local proximity.
