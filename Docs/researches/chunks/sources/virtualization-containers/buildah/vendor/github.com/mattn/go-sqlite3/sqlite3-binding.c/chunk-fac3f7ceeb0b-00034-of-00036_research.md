## Chunk Notes: `sqlite3-binding.c` (FTS5 internals, bytes `8650752-8912896`)

### Purpose
This chunk implements core FTS5 runtime internals in SQLite’s amalgamated C source:
- Poslist/buffer utilities for encoding/decoding token positions.
- FTS5 table option/config parsing (`CREATE VIRTUAL TABLE ... USING fts5(...)` directives).
- MATCH expression parsing, AST construction, and iterator execution (`AND`/`OR`/`NOT`/phrase/`NEAR`/synonyms/column filters).
- In-memory term hash table (`term -> doclist`) used before flushing segments.
- Low-level index data structures and `%_data`/`%_idx` access, including segment/doclist-index/tombstone mechanics.

### Important Symbols / Configuration
- Defaults and limits:
  - `FTS5_DEFAULT_PAGE_SIZE`, `FTS5_DEFAULT_AUTOMERGE`, `FTS5_DEFAULT_USERMERGE`, `FTS5_DEFAULT_CRISISMERGE`, `FTS5_MAX_PAGE_SIZE`.
  - `FTS5_DEFAULT_DELETE_AUTOMERGE`.
- Config parse path:
  - `sqlite3Fts5ConfigParse()`, `fts5ConfigParseSpecial()`, `sqlite3Fts5ConfigSetValue()`, `sqlite3Fts5ConfigLoad()`.
  - Handles options like `prefix`, `tokenize`, `content`, `contentless_delete`, `contentless_unindexed`, `columnsize`, `locale`, `detail`, `tokendata`, runtime keys like `pgsz`, `automerge`, `rank`, `secure-delete`, `insttoken`.
- Expression engine:
  - Types: `Fts5Expr`, `Fts5ExprNode`, `Fts5ExprPhrase`, `Fts5ExprTerm`, `Fts5ExprNearset`.
  - Parser entry: `sqlite3Fts5ExprNew()` using lemon-generated parser.
  - Node executors: `fts5ExprNodeNext_*`, `fts5ExprNodeTest_*`.
- Pending index hash:
  - `Fts5Hash`, `Fts5HashEntry`, `sqlite3Fts5HashWrite()`, `sqlite3Fts5HashQuery()`, scan/sort helpers.
- On-disk/index format and addressing:
  - Structure row IDs/macros: `FTS5_STRUCTURE_ROWID`, `FTS5_SEGMENT_ROWID`, `FTS5_DLIDX_ROWID`, `FTS5_TOMBSTONE_ROWID`.
  - Structure format marker: `FTS5_STRUCTURE_V2` (used for `contentless_delete=1` support metadata).
- Iterators/storage I/O:
  - `Fts5SegIter`, `Fts5Iter`, `Fts5DlidxIter`, `fts5DataRead()`, `fts5LeafSeek()`, `fts5SegIterNext*()`, `fts5MultiIterNext()`.

### Dependencies
- Heavy SQLite core API usage:
  - Memory: `sqlite3_malloc64`, `sqlite3_free`, `sqlite3_realloc64`.
  - SQL exec: prepared statements (`sqlite3_prepare_v2/v3`, bind/step/reset/finalize).
  - Blob I/O: `sqlite3_blob_open/reopen/read/close`.
  - UDF/tokenization APIs, varint helpers, string compare helpers.
- Depends on other FTS5 components/types and generated parser interfaces (from `fts5Int.h`, `fts5parse.y` output).

### Integration Role
- Sits at the center of FTS5 query and index lifecycle:
  1. Parse table config/options.
  2. Parse/compile MATCH expressions.
  3. Run expression iterators over segment iterators.
  4. Build/merge poslists and enforce `detail`/`colset` semantics.
  5. Buffer writes in hash table, then map to `%_data`/`%_idx` physical storage layout.

### Risks / Fragile Areas
- Varint/page-boundary parsing is complex; corruption checks are frequent and critical.
- Many mode branches (`detail=full|columns|none`, contentless flags, reverse iteration) increase edge-case surface.
- Ownership/lifetime is subtle (shared/temporary poslists, synonym buffers, refcounted structure/tombstone arrays).
- Reverse and dlidx-assisted seek logic is intricate and easy to regress.
- Some operations are intentionally simple but potentially expensive (`colset` linear scans, repeated merges).

### Study Notes
- Good trace order:
  1. `sqlite3Fts5ConfigParse()` / `sqlite3Fts5ConfigLoad()`
  2. `sqlite3Fts5ExprNew()` and `fts5ExprNodeFirst()/Next()`
  3. `sqlite3Fts5HashWrite()` and hash scan/query paths
  4. `fts5StructureDecode()/Write()` + rowid macros
  5. `fts5SegIterSeekInit()` and `fts5MultiIterNext()`
- Pay attention to `detail!=full` behavior changes (phrase/NEAR limitations and poslist semantics).
- The long format comments in this chunk are authoritative for `%_data` record layout and should be treated as primary spec while reading adjacent code.
