## Chunk Notes: `sqlite3-binding.c` (bytes `7602176-7864320`)

This chunk is a **mid-file slice of SQLite amalgamation code** embedded in `go-sqlite3`, spanning the end of FTS3 write-path logic, full FTS3 snippet/unicode modules, and a large opening portion of `json.c` (including JSONB internals).

### 1) FTS3 write-path tail (`fts3_write.c` ending)
- **Purpose**: Finalizes FTS3 row update/insert/delete handling, conflict behavior, pending term updates, docsize/totals maintenance, and optimize transaction wrapper.
- **Important symbols**:
  - `fts3SpecialInsert`, `fts3InsertData`, `fts3DeleteByRowid`, `fts3InsertTerms`, `fts3InsertDocsize`, `fts3UpdateDocTotals`
  - `sqlite3Fts3Optimize()` wraps `fts3DoOptimize()` in `SAVEPOINT/RELEASE/ROLLBACK TO`.
- **Dependencies**: SQLite vtab conflict mode (`sqlite3_vtab_on_conflict`), rowid/docid semantics, FTS segment lifecycle (`sqlite3Fts3SegmentsClose`).
- **Integration role**: Core mutation path for FTS3/FTS4 indexed data consistency.
- **Risk points**:
  - Subtle conflict-mode branching (`REPLACE` vs insert-then-constraint).
  - Corruption signaling (`FTS_CORRUPT_VTAB`) on impossible states.
  - Memory/error-path density (`aSzDel`/`aSzIns`, many `goto update_out` exits).

### 2) `fts3_snippet.c`
- **Purpose**: Implements FTS3 result formatting and scoring helpers: `snippet()`, `offsets()`, `matchinfo()`.
- **Important symbols/config**:
  - Matchinfo format chars: `p,c,n,a,l,s,x,y,b` and default `"pcx"`.
  - `MatchinfoBuffer` two-slot caching + fallback allocation.
  - Snippet selection: `fts3BestSnippet`, `fts3SnippetDetails`, `fts3SnippetText`, `fts3SnippetShift`.
  - Offset extraction: `sqlite3Fts3Offsets`, `TermOffset` iterators.
- **Dependencies**:
  - FTS expression traversal (`sqlite3Fts3ExprIterate`), phrase poslists/doclists, tokenizer module callbacks (`xNext`, `xClose`), varint position encoding.
- **Integration role**: User-visible FTS SQL functions for ranking diagnostics and highlighted excerpts.
- **Risk points**:
  - Bitmasking uses `u64` and `i%64` phrase mapping; many-phrase queries can alias bits.
  - Heavy reliance on poslist integrity; corruption returns `FTS_CORRUPT_VTAB`.
  - Tokenizer behavior assumptions (notably snippet-mode `xNext` argument convention is explicitly undocumented).

### 3) `fts3_unicode.c`
- **Purpose**: Unicode tokenizer implementation for FTS3/FTS4.
- **Important symbols/config**:
  - Build flags: `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_ENABLE_FTS3`.
  - Options parsed by `unicodeCreate()`:
    - `remove_diacritics=0|1|2`
    - `tokenchars=...`
    - `separators=...`
  - Core methods: `unicodeOpen`, `unicodeNext`, `unicodeClose`, module export `sqlite3Fts3UnicodeTokenizer`.
- **Dependencies**: `sqlite3FtsUnicodeIsalnum`, `sqlite3FtsUnicodeIsdiacritic`, `sqlite3FtsUnicodeFold` (from `fts3_unicode2.c`), tokenizer ABI.
- **Integration role**: Language-aware token boundaries and normalization used during indexing/querying.
- **Risk points**:
  - Exception list maintenance and binary search correctness directly affect tokenization determinism.
  - UTF-8 decode/fold paths are performance critical and error-sensitive.

### 4) `fts3_unicode2.c` (generated tables/code)
- **Purpose**: Generated Unicode classification + case-fold/diacritic-removal logic.
- **Important symbols**:
  - `sqlite3FtsUnicodeIsalnum`, `sqlite3FtsUnicodeIsdiacritic`, `sqlite3FtsUnicodeFold`, `remove_diacritic`.
- **Dependencies**: static range tables, binary searches.
- **Integration role**: Shared low-level Unicode semantics for tokenizer normalization.
- **Risk points**:
  - Large table-driven logic is hard to audit manually; correctness depends on generation pipeline and Unicode data versioning.

### 5) `json.c` (large partial)
- **Purpose**: Core SQLite JSON subsystem, including **JSON text + JSON5 + JSONB** parsing, rendering, mutation, validation, SQL funcs, aggregates, and `json_each/json_tree` vtab support.
- **Important symbols/config**:
  - Feature gate: `SQLITE_OMIT_JSON`.
  - JSONB element tags `JSONB_*` and payload/header encoding logic.
  - Depth control: `JSON_MAX_DEPTH` / `SQLITE_JSON_MAX_DEPTH`.
  - Compatibility flags/macros: `SQLITE_BUG_COMPATIBLE_20250510`, `SQLITE_LEGACY_JSON_VALID`.
  - Cache + ownership: `JsonCache`, RCStr usage, auxdata key `JSON_CACHE_ID`.
  - Core parsers/transformers:
    - `jsonTranslateTextToBlob`, `jsonConvertTextToBlob`
    - `jsonTranslateBlobToText`, pretty variant
    - `jsonbValidityCheck`, `jsonLookupStep`, edit helpers.
- **Dependencies**:
  - SQLite value APIs, auxdata cache, virtual table interfaces, DB allocators, UTF-8 helpers.
- **Integration role**:
  - Powers `json_*` scalar/aggregate/window functions and JSON virtual tables.
  - Central path engine for `json_set/insert/replace/remove`, `json_extract`, `json_valid`, `json_patch`, etc.
- **Risk points**:
  - Highly stateful edits (`delta`, in-place blob surgery, payload-size patching).
  - Extensive malformed-input edge handling; partial JSONB validation modes can trade safety for speed.
  - Deep recursion/large payload cases rely on careful bounds/depth checks.
  - Chunk ends mid-`jsonEachBestIndex`, so planner behavior analysis here is incomplete.

## Study Notes
- Follow call chains from public SQL entrypoints (`sqlite3Fts3Snippet`, `sqlite3Fts3Matchinfo`, `jsonExtractFunc`, `jsonSetFunc`) to internal blob/path helpers.
- For JSON, map three phases: **parse to JSONB → lookup/edit → emit text/blob**.
- For FTS snippets, trace phrase-poslist iteration + scoring (`+1000 first uncovered phrase`, `+1 repeat`) to understand fragment choice behavior.
