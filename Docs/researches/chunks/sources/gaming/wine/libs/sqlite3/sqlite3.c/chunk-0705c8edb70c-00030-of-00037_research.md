## Chunk `chunk-0705c8edb70c-00030-of-00037` (`sqlite3.c`, partial)

### Purpose
This chunk implements three major SQLite subsystems embedded in the amalgamation:

- FTS3 result helpers: `snippet()`, `offsets()`, `matchinfo()`
- FTS3 Unicode tokenizer (`unicode`) and generated Unicode tables/folding logic
- Core JSON/JSONB engine (parse, validate, edit, extract, pretty-print, aggregate, and `json_each/json_tree` virtual table plumbing)

### Important symbols and configuration

- FTS3 snippet/matchinfo:
  - Core structs: `SnippetPhrase`, `SnippetFragment`, `MatchInfo`, `MatchinfoBuffer`, `StrBuffer`, `TermOffset`, `TermOffsetCtx`
  - Key flows: `fts3BestSnippet()`, `fts3SnippetText()`, `sqlite3Fts3Snippet()`, `sqlite3Fts3Offsets()`, `fts3GetMatchinfo()`, `fts3MatchinfoValues()`
  - Matchinfo directives handled include `NPHRASE`, `NCOL`, `NDOC`, `AVGLENGTH`, `LENGTH`, `LCS`, `HITS`, `LHITS`, `LHITS_BM`

- FTS3 unicode tokenizer:
  - Tokenizer API hooks: `unicodeCreate/Open/Next/Close/Destroy`, exported by `sqlite3Fts3UnicodeTokenizer()`
  - Behavior controls: `remove_diacritics=0|1|2`, `tokenchars=...`, `separators=...`
  - Unicode helpers: `sqlite3FtsUnicodeIsalnum()`, `sqlite3FtsUnicodeIsdiacritic()`, `sqlite3FtsUnicodeFold()`
  - Compile gates: `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_ENABLE_FTS3`, `SQLITE_ENABLE_FTS4`

- JSON/JSONB core:
  - JSONB type tags: `JSONB_NULL..JSONB_OBJECT`
  - Main state objects: `JsonParse`, `JsonString`, `JsonCache`, `JsonEachCursor`
  - Core transforms: text->JSONB (`jsonTranslateTextToBlob()`), JSONB->text (`jsonTranslateBlobToText()`), validation (`jsonbValidityCheck()`), path lookup/edit (`jsonLookupStep()`, `jsonBlobEdit()`)
  - SQL functions in this span: `json_extract`, `json_set/insert/replace/remove`, `json_patch`, `json_type`, `json_valid`, `json_error_position`, `json_pretty`, aggregate builders, plus jsonb variants
  - Compile gates/options: `SQLITE_OMIT_JSON`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_JSON_MAX_DEPTH`, `SQLITE_BUG_COMPATIBLE_20250510`, `SQLITE_LEGACY_JSON_VALID`

### Dependencies and integration role

- Tight coupling to SQLite internals:
  - memory APIs (`sqlite3_malloc64`, `sqlite3DbMalloc*`, RCStr helpers),
  - SQL function APIs (`sqlite3_result_*`, `sqlite3_value_*`, auxdata cache),
  - VTab APIs (for `json_each/json_tree`),
  - FTS3 expression/doclist/tokenizer APIs.
- Integration points:
  - FTS3 helpers are row-level presentation/statistics layers on top of phrase/doclist evaluation.
  - Unicode tokenizer plugs into FTS3 tokenizer module registration.
  - JSON subsystem is a full SQL surface plus JSONB storage/translation engine used by many JSON functions/operators.

### Risks and edge cases observed

- FTS3:
  - Bitmask-heavy snippet logic assumes bounded token windows (notably 64-bit masks); phrase coverage/highlight math is sensitive to offsets.
  - Corrupt doclists/position lists trigger `FTS_CORRUPT_VTAB`; many branches depend on varint correctness.
  - Matchinfo buffer reuse/reference-count logic is subtle and easy to misuse if modified.

- Unicode tokenizer:
  - Exception-list insertion is O(n) per insert (sorted array shifts), potentially expensive for large custom `tokenchars`/`separators`.
  - Behavior depends on generated Unicode tables; correctness is data-driven and hard to reason about manually.

- JSON/JSONB:
  - Parser/editor code is mutation-heavy with many offset/payload-size adjustments; high bug risk around `delta`, in-place edits, and header resizing.
  - JSON path handling has many compatibility branches (`$`, abbreviated paths for `->`/`->>`).
  - Superficial vs strict JSONB validation paths differ; malformed blobs may be accepted longer before erroring.
  - Recursion depth limit (`JSON_MAX_DEPTH`) prevents stack overflow but can reject deep inputs.

### Study notes

- Read order for comprehension:
  1. `JsonParse`/`JsonString`/`JsonCache` lifecycles
  2. `jsonbPayloadSize()` + node encoding rules
  3. `jsonTranslateTextToBlob()` and `jsonTranslateBlobToText()`
  4. `jsonLookupStep()` + edit helpers (`jsonBlobEdit`, `jsonAfterEditSizeAdjust`)
  5. SQL entrypoints (`jsonExtractFunc`, `jsonSetFunc`, `jsonValidFunc`)
- For FTS3, trace `sqlite3Fts3Snippet()` and `sqlite3Fts3Offsets()` end-to-end with a single phrase query to understand poslist iteration and tokenizer interaction.
