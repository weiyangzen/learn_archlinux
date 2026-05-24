## Chunk Notes: `sqlite3-binding.c` (FTS5 index internals, partial)

### Purpose
This chunk implements the core of SQLite FTS5 on-disk index lifecycle:  
- segment/page reading and writing (`%_data`, `%_idx`),  
- term/doclist iteration (forward, reverse, one-term seek),  
- doclist-index (`dlidx`) acceleration, tombstone handling,  
- segment merge/automerge/crisis-merge, secure-delete edits,  
- query iterator construction (including `tokendata=1` behavior),  
- integrity-check/debug decode helpers.

### Important symbols and configuration
- Data structures: `Fts5SegIter`, `Fts5Iter`, `Fts5SegWriter`, `Fts5DlidxIter`, `Fts5TombstoneArray`, `Fts5TokenDataIter`.
- Key flags/macros:
  - `FTS5_SEGITER_ONETERM`, `FTS5_SEGITER_REVERSE`
  - `FTS5INDEX_QUERY_*` flags (scan/prefix/desc/skip-empty/no-output/etc.)
  - `FTS5_CORRUPT_*` error helpers
  - `SZ_FTS5STRUCTURE`, `SZ_FTS5DLIDXITER`, `SZ_FTS5TOMBSTONEARRAY`.
- Config-sensitive paths:
  - `eDetail`: `FTS5_DETAIL_NONE`, `FULL`, `COLUMNS`
  - `bSecureDelete`, `bContentlessDelete`, `nAutomerge`, `nCrisisMerge`, `nDeleteMerge`, `nHashSize`
  - structure format switch via `FTS5_STRUCTURE_V2` and origin/tombstone counters.

### Dependencies
- SQLite C API heavily used: `sqlite3_blob_*`, `sqlite3_prepare_v3`, `sqlite3_step/reset/finalize`, bind APIs, alloc APIs.
- FTS5 utility layer: varint encode/decode, buffer ops (`sqlite3Fts5Buffer*`), hash APIs (`sqlite3Fts5Hash*`), config/error helpers.
- Storage contract depends on FTS5 rowid encoding macros (`FTS5_SEGMENT_ROWID`, `FTS5_DLIDX_ROWID`, `FTS5_TOMBSTONE_ROWID`, etc.).

### Integration role
This is the central execution engine between:
- in-memory pending token hash writes, and
- persisted segment B-tree blobs in `%_data` + routing entries in `%_idx`.

It underpins both write path (flush/merge/delete) and read path (search/scan/prefix/tokendata), then validates consistency via integrity-check code.

### Risks / fragility points
- Many manual offset/varint/page-boundary operations; corruption checks are present but logic is dense.
- Complex branching by mode (`detail`, reverse scan, secure-delete, tokendata) increases regression surface.
- Merge + trim + secure-delete mutate segment layout in-place; subtle bugs could desync `%_idx` vs `%_data`.
- Tombstone hash rebuild/rehash paths are non-trivial and sensitive to page sizing/load factors.
- Several `TODO` markers indicate known rough edges.

### Study notes
- Read this in execution order:
  1. low-level page/data read/write (`fts5DataRead/Write/Delete`),
  2. segment iterators (`fts5SegIter*`), then multi-merge iterator (`fts5MultiIter*`),
  3. segment writer/flush (`fts5Write*`) and merge (`fts5IndexMerge*`),
  4. secure-delete/tombstone paths,
  5. query assembly (`sqlite3Fts5IndexQuery`, tokendata helpers),
  6. integrity-check functions.
- Keep a map of page layout fields (`szLeaf`, first-rowid offset, pgidx footer) while tracing.
- For review/debug, prioritize invariants around `iLeafOffset`, `iEndofDoclist`, rowid delta progression, and pgidx term offsets.
