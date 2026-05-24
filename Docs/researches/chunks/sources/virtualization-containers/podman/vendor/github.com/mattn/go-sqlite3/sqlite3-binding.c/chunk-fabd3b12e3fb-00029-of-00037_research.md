## Chunk Notes: `sqlite3-binding.c` (FTS3/FTS4 internals span)

### Scope and purpose
This chunk is a dense section of SQLite FTS3/FTS4 implementation inside the amalgamated `sqlite3-binding.c`, covering:
- FTS expression test hooks (`fts3_exprtest*`).
- Generic FTS hash table (`fts3_hash.c`).
- Built-in tokenizers (`porter`, `simple`) and tokenizer registry API.
- `fts3tokenize` virtual table module.
- Large part of write/merge/index-maintenance engine (`fts3_write.c`), including pending terms, segment readers/writers, incremental merge, optimize/rebuild/integrity-check, and xUpdate path.

### Important symbols/configuration
- Compile guards: `#if !defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS3)`.
- Test-only paths: many `#ifdef SQLITE_TEST` functions/interfaces.
- Security gate for tokenizer pointer API: `SQLITE_DBCONFIG_ENABLE_FTS3_TOKENIZER` via `fts3TokenizerEnabled()`.
- Merge/chunk tuning:
  - `FTS3_NODE_PADDING`
  - `FTS3_NODE_CHUNKSIZE`
  - `FTS3_NODE_CHUNK_THRESHOLD`
  - `FTS_MAX_APPENDABLE_HEIGHT`
- Stat IDs in `%_stat`: `FTS_STAT_DOCTOTAL`, `FTS_STAT_INCRMERGEHINT`, `FTS_STAT_AUTOINCRMERGE`.
- Large SQL statement enum (`SQL_*`) used by `fts3SqlStmt()` statement cache/binder.
- Core structs in write path: `PendingList`, `Fts3SegReader`, `SegmentWriter`, `SegmentNode`, `IncrmergeWriter`, `NodeReader`, `Blob`.

### Dependencies and integration role
- Tight integration with SQLite core APIs (`sqlite3_create_function`, `sqlite3_create_module_v2`, `sqlite3_blob_*`, `sqlite3_prepare_v3`, bind/step/reset lifecycle).
- Tokenizer registry is backed by `Fts3Hash`; tokenizers and virtual table consume the same module interface (`sqlite3_tokenizer_module`).
- Write engine coordinates `%_content`, `%_segments`, `%_segdir`, `%_docsize`, `%_stat` shadow tables.
- Query/runtime integration points:
  - Segment readers reused by query-side code (`fts3.c`) and merge code.
  - Special INSERT commands (`optimize`, `rebuild`, `integrity-check`, `merge=`, `automerge=`, `flush`) invoke maintenance workflows.
  - Deferred token/doclist support for FTS4 query optimization.

### Key behaviors observed
- Hash table supports string/binary keys, dynamic rehash, insert/replace/delete semantics, and optional key-copy ownership.
- Tokenizers:
  - `porter` does ASCII-centric stemming with fallback copier for non-[a-zA-Z]/long/digit-heavy terms.
  - `simple` lowercases ASCII and tokenizes by configurable ASCII delimiter map.
- `fts3tokenize` vtab requires `input = ?` filter and emits `(input, token, start, end, position)`.
- Segment I/O supports incremental blob reads for large nodes, with corruption guards around varint/doclist parsing.
- Merge logic covers:
  - pending-term flush to level segments,
  - level-to-level merges,
  - incremental merges with appendable-segment strategy and hints persisted in `%_stat`,
  - segment promotion/chomp/truncate/repack mechanics.
- Integrity check computes XOR checksums from both index scan and retokenized content table and compares results.

### Risks and sharp edges
- High complexity in varint/doclist parsing and segment mutation paths; corruption/OOB defenses exist but logic is intricate.
- Incremental blob loading plus pointer arithmetic is sensitive; correctness depends on padding and `fts3SegReaderRequire()` discipline.
- `fts3_tokenizer()` pointer blob API is dangerous if misused; mitigated by db-config gating and bind-origin checks.
- Tokenization/stemming behavior is intentionally ASCII-biased in critical places; multilingual expectations may not match.
- Many maintenance operations mutate multiple shadow tables; partial failures rely heavily on caller transaction semantics.

### Study notes
- For understanding data flow, trace: `sqlite3Fts3UpdateMethod` -> pending terms (`fts3PendingTermsAdd*`) -> flush/merge (`fts3SegmentMerge`, `fts3SegWriter*`) -> shadow table writes.
- For query/merge reading, focus on `Fts3SegReader` lifecycle: `...New` -> `...Next` -> docid iteration (`...FirstDocid`, `...NextDocid`).
- For admin operations, review `fts3SpecialInsert()` dispatch and downstream `optimize/rebuild/integrity-check/incrmerge` functions.
- The chunk includes both production and test-only interfaces; separate them mentally when mapping runtime behavior.
