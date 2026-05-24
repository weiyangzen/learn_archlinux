## `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `00036/00037`)

### Purpose in this chunk
This chunk contains most of SQLite FTS5’s runtime plumbing in the amalgamation build:
- Debug/introspection helpers (`fts5_decode`, `fts5_rowid`, `fts5_structure` vtab) for inspecting on-disk FTS5 records.
- Core FTS5 virtual table lifecycle/query/update paths (`xCreate/xConnect/xBestIndex/xFilter/xNext/xColumn/xUpdate/...`).
- FTS5 extension API surface used by ranking/aux functions (`Fts5ExtensionApi` callbacks).
- FTS5 storage layer (`Fts5Storage`) handling shadow tables (`_content`, `_docsize`, `_config`) and index sync.
- Built-in tokenizer registration and implementations (`unicode61`, `ascii`, `trigram`, `porter`) plus Unicode fold/category tables.

### Important symbols and configuration
- Debug-only gates: `#if defined(SQLITE_TEST) || defined(SQLITE_FTS5_DEBUG)` wrap `fts5_decode`, `fts5_rowid`, `fts5_structure`.
- Global/runtime structs:
  - `Fts5Global`, `Fts5FullTable`, `Fts5Cursor`, `Fts5Storage`, `Fts5TokenizerModule`, `Fts5Auxiliary`.
- Query planning flags:
  - `FTS5_BI_*` (`MATCH`, rowid bounds, ORDER BY rank/rowid/desc).
  - Plan enums `FTS5_PLAN_*` (`MATCH`, `SORTED_MATCH`, `SCAN`, `ROWID`, `SPECIAL`).
- Cursor state flags: `FTS5CSR_*` (`EOF`, `REQUIRE_CONTENT`, `REQUIRE_DOCSIZE`, `REQUIRE_POSLIST`, etc.).
- Content modes heavily branch behavior:
  - `FTS5_CONTENT_NORMAL`, `FTS5_CONTENT_NONE`, `FTS5_CONTENT_UNINDEXED`.
- Locale-enabled text path:
  - `fts5_locale()` marker format (`aLocaleHdr`), `sqlite3Fts5IsLocaleValue()`, locale-aware tokenize/read paths.
- Tokenizer config behavior:
  - `unicode61` options (`categories`, `tokenchars`, `separators`, `remove_diacritics`).
  - `trigram` options (`case_sensitive`, `remove_diacritics`) and LIKE/GLOB pattern support mapping.
- Version/source reporting:
  - `fts5_source_id()` literal reports build source id timestamp/hash (`2026-04-09 ...` in this chunk).

### Dependencies and integration role
- Heavy internal coupling to FTS5 subsystems:
  - `sqlite3Fts5Index*`, `sqlite3Fts5Expr*`, `sqlite3Fts5Config*`, `sqlite3Fts5Storage*`, `sqlite3Fts5Tokenize`.
- Uses SQLite core vtab/function APIs:
  - `sqlite3_module`, `sqlite3_create_module_v2`, `sqlite3_create_function`, `sqlite3_prepare_v3`, `sqlite3_vtab_config`.
- Acts as the integration hub between:
  - SQL planner constraints -> FTS expression/index iterators.
  - Row storage/shadow tables -> tokenizer/index writer.
  - User auxiliary/rank/tokenizer extensions -> cursor execution context.

### Risks and edge cases visible here
- Complexity risk: many stateful branches across content modes, detail modes, locale modes, and query plans.
- Corruption-handling paths are explicit (`FTS5_CORRUPT`) and widespread; malformed blobs can trip many decode/integrity guards.
- Cursor reseek/trip logic (`FTS5CSR_REQUIRE_RESEEK`) is correctness-critical under concurrent writes in same connection.
- Locale wrapper data relies on binary header matching; misuse of plain text vs wrapped blob can produce `SQLITE_MISMATCH`.
- Potential code smell in shown `fts5BestIndexMethod` LIKE/GLOB branch:
  - `idxStr += strlen(&idxStr[iIdxStr]);`
  - This pointer adjustment looks inconsistent with surrounding `iIdxStr` accounting and is worth re-checking in upstream source/context.

### Study notes
- For behavior tracing, follow this call chain first:
  - `fts5BestIndexMethod()` -> `fts5FilterMethod()` -> (`fts5CursorFirst` / `fts5CursorFirstSorted`) -> `fts5NextMethod()` -> `fts5ColumnMethod()`.
- For write-path understanding:
  - `fts5UpdateMethod()` -> `sqlite3Fts5Storage(ContentInsert/IndexInsert/Delete)` -> `sqlite3Fts5IndexBeginWrite/Write/Sync`.
- For extension development:
  - Anchor on `sFts5Api` methods (`xInst`, `xPhraseFirst`, `xColumnText`, `xTokenize_v2`) and cursor auxdata lifecycle (`fts5ApiSetAuxdata/GetAuxdata`).
- For tokenizer behavior validation:
  - Compare `unicode61` vs `trigram` pattern support and locale interactions; `porter` is a wrapper tokenizer over a base tokenizer (default `unicode61`).
