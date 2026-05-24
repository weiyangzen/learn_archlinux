## Chunk Scope (`sqlite3-binding.c`, bytes 7,602,176–7,864,320)
This chunk spans the end of FTS3 write/update logic, all of `fts3_snippet.c`, all of `fts3_unicode.c`, all of `fts3_unicode2.c`, and the beginning/middle of `json.c` (stops mid-`jsonEachBestIndex`).

## 1) Tail of FTS3 write path (`fts3_write.c` end)
**Purpose**
- Finalizes FTS3 row update/insert/delete flow, including conflict handling, token/docsize bookkeeping, and optimize transaction wrapper.

**Important symbols/config**
- `fts3SpecialInsert`, `fts3InsertData`, `fts3DeleteByRowid`, `fts3InsertTerms`, `fts3InsertDocsize`, `fts3UpdateDocTotals`.
- Conflict path keyed by `sqlite3_vtab_on_conflict(...)==SQLITE_REPLACE`.
- `sqlite3Fts3Optimize()` wraps `fts3DoOptimize()` in `SAVEPOINT fts3`/`RELEASE`/rollback.

**Dependencies**
- SQLite vtab APIs (`sqlite3_value_*`, `sqlite3_exec`, conflict mode).
- FTS3 segment/docsize internals and pending-term machinery.

**Integration role**
- This is the write-side consistency gate for FTS3/FTS4 virtual tables before snippet/matchinfo consumers read index state.

**Risks**
- Subtle constraint branches (`REPLACE` vs non-`REPLACE`) can produce corruption/mismatch errors if assumptions break.
- Manual size-delta arrays (`aSzDel/aSzIns`) and multi-step mutation require careful error unwinding.

**Study notes**
- Trace `nArg`-based operation modes (DELETE/INSERT/UPDATE) and rowid replacement path first; this explains many downstream invariants.

---

## 2) `fts3_snippet.c`
**Purpose**
- Implements FTS3 user-facing ranking/introspection helpers: `snippet()`, `offsets()`, and `matchinfo()` (plus caching and phrase iteration helpers).

**Important symbols/config**
- Matchinfo format flags: `p`, `c`, `n`, `a`, `l`, `s`, `x`, `y`, `b`; default `"pcx"`.
- Core structs: `MatchInfo`, `MatchinfoBuffer`, `SnippetIter`, `SnippetPhrase`, `SnippetFragment`, `TermOffset`.
- Key entrypoints: `sqlite3Fts3Snippet`, `sqlite3Fts3Offsets`, `sqlite3Fts3Matchinfo`.
- Phrase traversal: `sqlite3Fts3ExprIterate()` skips RHS of `NOT`.
- Snippet scoring: +1 per hit, +1000 for first uncovered phrase in candidate window.

**Dependencies**
- Depends on FTS3 expression tree/evaluator (`sqlite3Fts3EvalPhrasePoslist`, `sqlite3Fts3EvalPhraseStats`, deferred-token handling).
- Depends on tokenizer module (`xNext`, `xClose`) for positional extraction and snippet text reconstruction.
- Uses SQLite statement APIs to fetch column text/blob/docsize rows.

**Integration role**
- Bridges low-level postings/doclists to SQL-visible diagnostics and excerpts; critical for relevance tooling and app-side ranking logic.

**Risks**
- Bitmask limits: phrase/highlight masks use `u64`; >64 phrase behavior is moduloed (`i%64`) in some paths.
- Corruption sensitivity: many `FTS_CORRUPT_VTAB` checks when varints/column lists are malformed.
- Buffer ownership is complex (`MatchinfoBuffer` dual-slot + fallback malloc); misuse can leak/free incorrectly.
- `offsets()` restarts incremental phrase queries (`bIncr`) to avoid stale poslist pointers—easy regression area.

**Study notes**
- Read in this order: `sqlite3Fts3ExprIterate` → `fts3ExprLoadDoclists` → `fts3GetMatchinfo`/`fts3MatchinfoValues`.
- For snippet quality behavior, focus on `fts3BestSnippet` + `fts3SnippetShift` + `fts3SnippetText`.

---

## 3) `fts3_unicode.c`
**Purpose**
- Implements configurable Unicode tokenizer for FTS3/FTS4 (`unicode` tokenizer).

**Important symbols/config**
- Tokenizer structs: `unicode_tokenizer`, `unicode_cursor`.
- Config args in `unicodeCreate()`:
  - `remove_diacritics=0|1|2`
  - `tokenchars=...`
  - `separators=...`
- Character classification override via sorted exception table + binary search (`unicodeIsException`).
- Token emission via `unicodeNext()` using UTF-8 decode/fold/diacritic logic.

**Dependencies**
- Uses `sqlite3FtsUnicodeIsalnum`, `sqlite3FtsUnicodeIsdiacritic`, `sqlite3FtsUnicodeFold` (implemented in `fts3_unicode2.c`).
- Integrates through `sqlite3_tokenizer_module` interface.

**Integration role**
- Provides language-normalized token stream feeding FTS index build/query evaluation.

**Risks**
- Option parsing is strict; unknown tokenizer args return `SQLITE_ERROR`.
- Exception insertion is O(n) per new codepoint due to sorted-array inserts.
- UTF-8 boundary handling correctness is critical; malformed sequences fold to replacement behavior.

**Study notes**
- `remove_diacritics=2` preserves “complex” mappings that `=1` may simplify; verify expected search behavior per language.

---

## 4) `fts3_unicode2.c` (machine-generated)
**Purpose**
- Supplies Unicode data-driven primitives for FTS tokenization:
  - alnum classification
  - diacritic detection/removal
  - case folding

**Important symbols/config**
- `sqlite3FtsUnicodeIsalnum(int c)` with packed range tables + binary search.
- `sqlite3FtsUnicodeIsdiacritic(int c)` mask-based check for combining marks.
- `sqlite3FtsUnicodeFold(int c, int eRemoveDiacritic)` with large fold tables and `remove_diacritic()` helper.
- Guarded by `SQLITE_DISABLE_FTS3_UNICODE` and FTS3/FTS4 compile flags.

**Dependencies**
- Consumed directly by `fts3_unicode.c`.

**Integration role**
- Centralizes Unicode normalization policy used at tokenization time.

**Risks**
- Machine-generated table correctness/versioning is foundational; manual edits are explicitly forbidden.
- Behavior differences from modern Unicode versions are possible depending on table vintage.

**Study notes**
- Treat as generated data+algorithms; validate via tokenizer tests, not manual patching.

---

## 5) `json.c` (partial)
**Purpose**
- Core SQLite JSON subsystem (text JSON + JSON5 acceptance + JSONB binary format), including parsing, rendering, mutation, validation, path lookup, aggregates, and `json_each/json_tree` virtual table logic.

**Important symbols/config**
- JSONB type tags: `JSONB_NULL..JSONB_OBJECT`.
- Parser/storage structs: `JsonParse`, `JsonString`, `JsonCache`.
- Feature/behavior flags:
  - function flags `JSON_JSON`, `JSON_SQL`, `JSON_ABPATH`, `JSON_ISSET`, `JSON_AINS`, `JSON_BLOB`
  - edit ops `JEDIT_DEL/REPL/INS/SET/AINS`
  - depth cap `JSON_MAX_DEPTH` (default 1000)
- Major routines in chunk:
  - Text↔JSONB: `jsonTranslateTextToBlob`, `jsonTranslateBlobToText`, pretty variant.
  - Validation: `jsonArgIsJsonb`, `jsonbValidityCheck`, `jsonValidFunc`, `jsonErrorFunc`.
  - Path/edit engine: `jsonLookupStep`, `jsonBlobEdit`, `jsonInsertIntoBlob`.
  - Merge patch: `jsonMergePatch` (RFC-7396 behavior).
  - SQL funcs: `json_quote`, `json_array`, `json_object`, `json_extract`, `json_set/insert/replace/remove`, `json_type`, `json_pretty`, aggregates.
  - VT start: `json_each`/`json_tree` cursor/connect/column traversal and path tracking.

**Dependencies**
- Heavy SQLite core API use (`sqlite3_value_*`, result APIs, auxdata cache, virtual table interfaces, RCStr memory helpers).
- UTF-8 helpers and numeric conversion utilities from SQLite core.

**Integration role**
- This is the execution engine behind SQLite JSON SQL functions and JSON virtual tables; JSONB provides internal performance-oriented representation.

**Risks**
- Complex mutable-blob editing (`jsonBlobEdit` + payload-size patching) is high-risk for off-by-one/corruption regressions.
- Path semantics are nuanced (abbreviated paths, array negative index via `#-N`, quoted keys, JSON5 escape handling).
- Mixed strict/superficial validation modes can surprise callers if flags are misused.
- Recursive operations rely on depth counters to prevent stack blowups.

**Study notes**
- For correctness understanding, follow lifecycle: `jsonParseFuncArg` → (cache hit or parse) → lookup/edit → `jsonReturnParse`.
- The chunk ends mid-`jsonEachBestIndex`; finish that function in next chunk before drawing conclusions about planner constraints.
