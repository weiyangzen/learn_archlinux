## Chunk Notes — `sqlite3.c` (FTS3 + Unicode Tokenizer + JSON/JSONB segment)

**Purpose**
- This chunk spans multiple amalgamated SQLite subsystems: end of FTS3 write/update, most of `fts3_snippet.c`, `fts3_unicode.c`, generated Unicode tables (`fts3_unicode2.c`), and the opening/major core of `json.c`.
- It implements ranking/snippet/matchinfo/offset introspection for FTS3/FTS4, Unicode tokenization behavior, and JSON/JSONB parsing, validation, editing, and SQL function plumbing.

**Important symbols / configuration**
- FTS3 matchinfo flags: `FTS3_MATCHINFO_*` (`p,c,n,a,l,s,x,y,b`) and default `"pcx"`.
- Snippet internals: `SnippetIter`, `SnippetPhrase`, `SnippetFragment`, plus scoring in `fts3BestSnippet()` and extraction in `fts3SnippetText()`.
- Matchinfo buffer cache: `MatchinfoBuffer`, `fts3MIBufferNew/Alloc/Free`, `sqlite3Fts3MIBufferFree`.
- FTS SQL function entry points: `sqlite3Fts3Snippet`, `sqlite3Fts3Offsets`, `sqlite3Fts3Matchinfo`, `sqlite3Fts3Optimize`.
- Unicode tokenizer types: `unicode_tokenizer`, `unicode_cursor`; lifecycle via `unicodeCreate/Open/Next/Close/Destroy`; registration via `sqlite3Fts3UnicodeTokenizer`.
- Compile-time gates: `SQLITE_ENABLE_FTS3`, `SQLITE_ENABLE_FTS4`, `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_AMALGAMATION`.
- JSONB type tags: `JSONB_*` (null/boolean/int/float/text variants/array/object) and JSON function behavior flags (`JSON_JSON`, `JSON_SQL`, `JSON_BLOB`, edit flags).
- JSON depth limit: `JSON_MAX_DEPTH` (default 1000, override via `SQLITE_JSON_MAX_DEPTH`).
- Compatibility/behavior toggles: `SQLITE_BUG_COMPATIBLE_20250510`, `SQLITE_LEGACY_JSON_VALID`.

**Dependencies**
- Heavy dependence on SQLite core APIs (`sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_exec`, `sqlite3_stmt`, auxdata cache, allocators).
- FTS code depends on tokenizer module callbacks (`xNext`, `xClose`) and expression/doclist evaluators (`sqlite3Fts3ExprIterate`, `sqlite3Fts3EvalPhrasePoslist`, stats loaders).
- JSON code depends on SQLite string/RCStr utilities, dynamic memory helpers, UTF-8 readers, and virtual table interfaces (`json_each` / `json_tree` cursor types appear in this chunk).

**Integration role**
- FTS path:
  - `update` flow handles insert/update/delete with conflict behavior, docsize/stat updates, and segment cleanup.
  - `snippet()/offsets()/matchinfo()` expose query introspection to SQL users and rely on phrase doclists and tokenizer offsets.
  - Unicode tokenizer plugs into FTS tokenizer framework and controls case-folding/diacritic rules.
- JSON path:
  - Accepts text JSON (including JSON5 extensions) and binary JSONB.
  - Converts text<->JSONB, validates, resolves paths, edits in-place (`set/insert/replace/remove/patch`), and returns text or blob depending on function mode.
  - Implements scalar (`json_extract`, `json_set`, `json_type`, `json_valid`, etc.), aggregate (`json_group_array/object`), and virtual-table traversal foundations.

**Key risks / edge cases visible in this chunk**
- Phrase/highlight masks use `u64`; phrase indexing uses `(i%64)`, so >64 phrases can alias mask bits in snippet coverage logic.
- Complex ownership/refcount patterns (`MatchinfoBuffer`, `JsonParse` cache/RCStr refs) are correctness-critical and easy to leak or double-free if altered.
- JSON path editing mutates binary blobs with size-header rewrites; subtle offset/delta bugs can corrupt payload layout.
- Error tolerance differs by mode: JSONB superficial validation vs strict validation can accept malformed deeper structures unless strict path is requested.
- Unicode tokenizer exception lists are dynamically maintained and binary-searched; malformed options or duplicate-heavy configs can affect behavior/perf.
- FTS snippet code relies on tokenizer-cursor behavior, including a noted undocumented convention (`DUMMY1` init semantics), creating integration fragility for custom tokenizers.
- Recursion/depth protections exist (`JSON_MAX_DEPTH`) but many recursive operations (merge-patch, lookup, rendering) remain high-value fuzz targets.

**Study notes**
- Good call-chain anchors:
  - FTS: `sqlite3Fts3Snippet` -> `fts3BestSnippet` -> `fts3SnippetFindPositions`/`fts3SnippetText`.
  - Matchinfo: `sqlite3Fts3Matchinfo` -> `fts3GetMatchinfo` -> `fts3MatchinfoValues`.
  - JSON parse/edit: `jsonParseFuncArg` -> `jsonConvertTextToBlob` / `jsonArgIsJsonb` -> `jsonLookupStep` / `jsonMergePatch` -> `jsonReturnParse`.
- This chunk ends mid-`jsonEachBestIndex`, so vtable planning/constraint strategy logic is incomplete in the provided view.
