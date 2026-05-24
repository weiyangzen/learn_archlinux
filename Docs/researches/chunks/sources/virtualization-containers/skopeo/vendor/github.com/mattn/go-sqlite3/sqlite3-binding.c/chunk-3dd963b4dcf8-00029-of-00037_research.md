## Chunk `3dd963b4dcf8-00029-of-00037` research notes  
Partial view of `sqlite3-binding.c` (SQLite FTS3/FTS4 internals in amalgamated form).

### Purpose in this chunk
- This chunk spans core FTS3 infrastructure: expression test hooks, generic hash table, tokenizer framework (`simple`, `porter`), tokenizer virtual table (`fts3tokenize`), and a large part of write/merge/index-maintenance logic (`fts3_write.c`).
- It is the “plumbing layer” between SQL-facing FTS operations and low-level segment/doclist storage.

### Important symbols and configuration
- Compile guards: `#if !defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS3)` gate nearly all code.
- Test-only hooks: `SQLITE_TEST` enables tokenizer test SQL functions and tunable node chunk thresholds.
- Tokenizer registration and safety:
  - `sqlite3Fts3InitHashTable`, `fts3TokenizerFunc`, `sqlite3Fts3InitTokenizer`.
  - Runtime gate via `SQLITE_DBCONFIG_ENABLE_FTS3_TOKENIZER` (`fts3TokenizerEnabled`).
- Hash implementation:
  - `sqlite3Fts3HashInit/Clear/Find/Insert`, key modes `FTS3_HASH_STRING` and `FTS3_HASH_BINARY`.
- Tokenizers:
  - `sqlite3Fts3PorterTokenizerModule` (stemming tokenizer).
  - `sqlite3Fts3SimpleTokenizerModule` (ASCII-ish lowercase tokenizer with delimiter table).
- Tokenization vtab:
  - `sqlite3Fts3InitTok` registers `fts3tokenize` module.
- Segment/write path:
  - `sqlite3Fts3PrepareStmt`, `fts3SqlStmt`, `sqlite3Fts3ReadBlock`, `sqlite3Fts3SegmentsClose`.
  - Pending term accumulation: `PendingList`, `fts3PendingTermsAdd`, `sqlite3Fts3PendingTermsFlush`.
  - Segment readers/writers: `Fts3SegReader`, `SegmentWriter`, `fts3SegReaderNext`, `fts3SegWriterAdd/Flush`.
  - Merge and maintenance commands: optimize/rebuild/integrity-check/incrmerge/automerge (`fts3SpecialInsert`, `sqlite3Fts3Incrmerge`).

### Dependencies and coupling
- Heavy dependence on SQLite core APIs (`sqlite3_create_function`, `sqlite3_prepare_v3`, blob I/O, varint helpers, virtual table API).
- Depends on FTS3 internal types/macros (`Fts3Table`, `Fts3HashElem`, `Fts3MultiSegReader`, `FTS3_VARINT_MAX`, `FTS_CORRUPT_VTAB`, etc.) defined elsewhere in amalgamation.
- Optional dependency on Tcl objects for tokenizer test interfaces under `SQLITE_TEST`.

### Integration role
- Bridges SQL operations (`INSERT INTO fts_table(fts_table) VALUES('optimize')`, tokenizer SQL functions, vtab scans) to internal segment tree manipulation and doclist encoding.
- Central for correctness/performance of indexing and query-time term/doclist iteration.
- Provides compatibility pathways for extension/core builds and legacy segment metadata formats.

### Risks and sharp edges
- Very high algorithmic complexity in `fts3_write.c` merge/chomp/promote flows; regressions here can silently corrupt index state.
- Pointer-as-BLOB tokenizer API is dangerous if misconfigured; mitigated by tokenizer-enable checks and bind-origin checks, but still security-sensitive.
- Tokenizer behavior is largely ASCII-centric (`simple`, porter fallback rules); non-ASCII semantics may surprise users.
- Corruption handling is pervasive (`FTS_CORRUPT_VTAB`), but malformed varints/doclists can still create hard-to-debug failures.
- Incremental blob reads and node padding reduce overread risk, but boundary math remains delicate.
- Chunk ends mid-function (`sqlite3Fts3UpdateMethod`), so update-path conclusions are incomplete.

### Study notes
- For understanding flow, trace in order: `fts3PendingTermsAdd` -> `sqlite3Fts3PendingTermsFlush` -> `fts3SegmentMerge` -> `fts3SegWriterFlush`.
- For query-side doclist behavior, pair this with reader/decoder logic in other chunks (`fts3.c` and remaining `fts3_write.c`).
- Pay special attention to `level/idx` invariants in `%_segdir` and absolute-level mapping (`getAbsoluteLevel`), as many merge operations depend on them.
