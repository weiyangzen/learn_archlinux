## Chunk `chunk-eb3477f85b53-00029-of-00037` (sqlite3.c, FTS3 area)

### Scope in this chunk
This slice covers the tail of `fts3_expr.c` test hooks, then most/all of embedded FTS3 modules: `fts3_hash.c`, `fts3_porter.c`, `fts3_tokenizer.c`, `fts3_tokenizer1.c`, `fts3_tokenize_vtab.c`, and a large central portion of `fts3_write.c` (ending mid-`sqlite3Fts3UpdateMethod`).

### Purpose and integration role
- Implements core FTS3 infrastructure around:
  - tokenizer registration/lookup and test interfaces,
  - built-in tokenizers (`simple`, `porter`),
  - hash table utility used by FTS subsystems,
  - tokenization virtual table (`fts3tokenize`),
  - index write path: pending terms, segment readers/writers, merges, incremental merge, optimize/rebuild/integrity operations.
- This is the “index maintenance engine” that bridges SQL-level commands (`optimize`, `rebuild`, `merge=`, `automerge=` etc.) with low-level segment b-tree mutation.

### Important symbols/configuration
- Compile gates:
  - `#if !defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS3)`
  - `SQLITE_TEST` adds test-only SQL functions/tunables.
- Key constants/macros:
  - `FTS3_NODE_PADDING`, `FTS3_NODE_CHUNKSIZE`, `FTS3_NODE_CHUNK_THRESHOLD`
  - `FTS_MAX_APPENDABLE_HEIGHT`
  - `FTS_STAT_DOCTOTAL`, `FTS_STAT_INCRMERGEHINT`, `FTS_STAT_AUTOINCRMERGE`
  - large `SQL_*` enum for prepared-statement cache slots.
- Key structures:
  - `Fts3Hash`, `Fts3HashElem`
  - tokenizers/cursors (`porter_*`, `simple_*`)
  - `Fts3tokTable`, `Fts3tokCursor`
  - write-path types: `PendingList`, `Fts3SegReader`, `SegmentWriter`, `SegmentNode`,
    `Fts3MultiSegReader`, `IncrmergeWriter`, `NodeReader`, `Blob`.
- Critical entry points:
  - tokenizer: `sqlite3Fts3InitTokenizer`, `sqlite3Fts3InitHashTable`, `fts3TokenizerFunc`
  - tokenize vtab: `sqlite3Fts3InitTok`
  - write/merge: `sqlite3Fts3PendingTermsFlush`, `sqlite3Fts3Incrmerge`, `sqlite3Fts3IntegrityCheck`
  - special commands dispatcher: `fts3SpecialInsert`.

### Dependencies
- Heavy dependency on SQLite core APIs:
  - SQL prep/step/reset/bind (`sqlite3_prepare_v3`, `sqlite3_step`, etc.),
  - blob I/O (`sqlite3_blob_open/reopen/read/close`) for segment block reads,
  - memory (`sqlite3_malloc64/realloc64/free`),
  - tokenizer module ABI (`sqlite3_tokenizer_module` callbacks).
- Internal FTS helpers assumed from other parts of `sqlite3.c`:
  - varint/doclist utilities, seg-reader cursor setup, dequote/error helpers.

### Risks and edge cases visible here
- Complex corruption-sensitive parsing:
  - many `FTS_CORRUPT_VTAB` checks on varints, prefix/suffix lengths, doclist bounds.
- Incremental merge complexity:
  - appendable segment logic, hint persistence, level/index repacking; easy place for subtle corruption/ordering bugs.
- Memory pressure/OOM paths:
  - frequent realloc growth (`PendingList`, node buffers, segment buffers); many graceful returns but high surface area.
- Tokenizer behavior limits:
  - `porter` stems ASCII words only; fallback copy-stemmer for mixed/non-alpha tokens.
  - `simple` tokenizer TODO notes around delimiter stability and UTF-8 case-insensitivity.
- Security/control surface:
  - `fts3_tokenizer()` pointer exchange is gated by `SQLITE_DBCONFIG_ENABLE_FTS3_TOKENIZER` or bound-value checks.

### Study notes
- Best reading order for this chunk:
  1. `fts3_tokenizer.c` (registration/lookup path),
  2. `fts3_tokenizer1.c` + `fts3_porter.c` (token production semantics),
  3. `fts3_write.c` pending terms (`fts3PendingTermsAdd*`) -> seg reader/writer (`fts3SegReader*`, `fts3SegWriter*`) -> merge paths (`fts3SegmentMerge`, `sqlite3Fts3Incrmerge`) -> maintenance commands (`fts3SpecialInsert`).
- Keep a map of `%_segdir` fields (`level`, `idx`, `start_block`, `leaves_end_block`, `end_block`, `root`) while tracing merges; most logic pivots on these invariants.
- This chunk ends mid-update path, so final xUpdate transaction semantics and caller error propagation continue in later chunks.
