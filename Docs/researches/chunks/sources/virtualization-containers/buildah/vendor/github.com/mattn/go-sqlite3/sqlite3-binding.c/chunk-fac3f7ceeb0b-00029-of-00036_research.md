## `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `fac3f7ceeb0b-00029-of-00036`)

### Purpose
This chunk covers core FTS3/FTS4 write-path and maintenance logic plus snippet/matchinfo/unicode tokenizer internals inside the SQLite amalgamation:
- Statement preparation/binding cache for FTS shadow-table SQL.
- Index mutation pipeline (insert/delete/update, pending terms, flush, merge, incremental merge, optimize/rebuild/integrity-check).
- Segment reader/writer machinery for `%_segments` and `%_segdir`.
- Query-time helpers for `snippet()`, `offsets()`, and `matchinfo()`.
- Start of Unicode tokenizer and Unicode classification table.

### Important symbols / configuration
- SQL statement dispatch: `fts3SqlStmt()`, `fts3SqlExec()`, `azSql[]` (mapped by `SQL_*` enum IDs).
- Shadow tables: `%_content`, `%_segments`, `%_segdir`, `%_docsize`, `%_stat`.
- Level mapping: `getAbsoluteLevel()` using `FTS3_SEGDIR_MAXLEVEL` (1024-level blocks per langid/index).
- Pending-term path: `fts3PendingTermsAdd*`, `sqlite3Fts3PendingTermsFlush()`.
- Segment IO/readers: `sqlite3Fts3ReadBlock()`, `Fts3SegReader*`, `sqlite3Fts3SegReaderStep()`.
- Merge ops: `fts3SegmentMerge()`, `sqlite3Fts3Incrmerge()`, hint storage via `%_stat` (`FTS_STAT_INCRMERGEHINT`).
- Maintenance commands via special insert: `"optimize"`, `"rebuild"`, `"integrity-check"`, `"merge=A,B"`, `"automerge=X"`, `"flush"`.
- Snippet/matchinfo flags: `FTS3_MATCHINFO_*` (`p,c,n,a,l,s,x,y,b`), default `"pcx"`.
- Unicode tokenizer options: `remove_diacritics=0|1|2`, `tokenchars=...`, `separators=...`.

### Dependencies
- Heavy use of SQLite C APIs: prepared statements, blob I/O (`sqlite3_blob_*`), tokenizer module callbacks, varint encode/decode helpers.
- Relies on FTS internal structs/functions (`Fts3Table`, `Fts3Expr`, `Fts3MultiSegReader`, hash/doclist utilities, deferred-token evaluation).
- Conditional compilation gates behavior (`SQLITE_ENABLE_FTS3/FTS4`, `SQLITE_DISABLE_FTS3_UNICODE`, debug/test blocks).

### Integration role
- This is the operational core of FTS3/FTS4 index lifecycle:
  - `xUpdate` calls update shadow tables, pending terms, docsize/stat totals.
  - Pending terms flush into segments, then segment merge/promote/incremental merge maintain index shape.
  - Query-side functions (`snippet`, `offsets`, `matchinfo`) consume phrase/doclist state from the same segment infrastructure.
  - Unicode tokenizer module plugs into tokenizer interface used by both indexing and query highlighting/stats.

### Risks / sharp edges
- Corruption-sensitive paths: many `FTS_CORRUPT_VTAB` checks on varints, doclists, term ordering, segment boundaries.
- Locking sensitivity: explicit shared-cache write-lock acquisition (`fts3Writelock`) to avoid commit-time lock failures.
- Complex incremental-merge state: appendable-segment markers, negative leaf-data signaling, hint blob push/pop; easy to break if invariants drift.
- Memory pressure points: repeated realloc/grow buffers in pending lists, segment/node writers, snippet/matchinfo buffers.
- Ordering assumptions are strict (term monotonicity/docid deltas); violations can silently cascade into bad merges or wrong query stats.

### Study notes
- Best entry flow to trace: `sqlite3Fts3UpdateMethod()` → `fts3InsertData()/fts3DeleteByRowid()` → pending terms → `sqlite3Fts3PendingTermsFlush()`.
- For merge behavior, trace `fts3SegmentMerge()` and `sqlite3Fts3Incrmerge()` side-by-side; they share reader/writer primitives but differ in output allocation and truncation/chomp logic.
- For query diagnostics, compare how `snippet()`, `offsets()`, and `matchinfo()` each consume phrase poslists; same raw data, different aggregation/output contracts.
- Unicode tokenizer behavior is partly data-driven (`sqlite3FtsUnicodeIsalnum()` table); normalization and exception rules are critical for token consistency across index/query phases.
