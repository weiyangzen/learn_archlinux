## Chunk Notes: `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (FTS5 internals, bytes 8,912,896–9,175,040)

### Purpose
This chunk implements the core of SQLite FTS5 index storage/iteration/merge logic: segment metadata, leaf/doclist encoding, seek/scan iterators, multi-segment merge iteration, flush/merge/automerge pipelines, secure-delete/contentless-delete handling, tokendata query support, and integrity-check machinery.

### Important symbols and configuration
- Core structures: `Fts5Structure`, `Fts5StructureLevel`, `Fts5StructureSegment`, `Fts5SegIter`, `Fts5Iter`, `Fts5DlidxIter`, `Fts5SegWriter`, `Fts5TombstoneArray`, `Fts5TokenDataIter`.
- Iterator flags: `FTS5_SEGITER_ONETERM`, `FTS5_SEGITER_REVERSE`.
- Storage/encoding helpers: `fts5GetU16/U32/U64`, `fts5PutU16/U32/U64`, varint readers/writers.
- Data-path functions:
  - Read/write/delete low-level rows: `fts5DataRead`, `fts5DataWrite`, `fts5DataDelete`, `fts5DataRemoveSegment`.
  - Structure serialization: `fts5StructureDecode`, `fts5StructureRead`, `fts5StructureWrite`, COW via `fts5StructureMakeWritable`.
  - Segment iteration: `fts5SegIterInit`, `fts5SegIterSeekInit`, `fts5SegIterNext*`, reverse/doclist-index helpers.
  - Multi-way merge iterator: `fts5MultiIter*`.
  - Writer/flush: `fts5WriteAppendTerm/Rowid`, `fts5WriteFlushLeaf`, `fts5WriteFinish`, `fts5FlushOneHash`.
  - Merge policy: `fts5IndexMergeLevel`, `fts5IndexMerge`, `fts5IndexAutomerge`, `fts5IndexCrisismerge`.
- Config-sensitive branches rely heavily on:
  - `eDetail` (`NONE`, `COLUMNS`, `FULL`)
  - `bSecureDelete`, `bContentlessDelete`, `nDeleteMerge`
  - `nAutomerge`, `nCrisisMerge`, `nUsermerge`
  - `bTokendata`, `bPrefixIndex`, `bPrefixInsttoken`
  - page size/cookie/version (`pgsz`, `iCookie`, `iVersion`)

### Dependencies
- SQLite core APIs: `sqlite3_blob_*`, `sqlite3_prepare_v3`, `sqlite3_step/reset/finalize`, alloc/free.
- FTS5 internal helpers: `sqlite3Fts5Buffer*`, `sqlite3Fts5Hash*`, `sqlite3Fts5Poslist*`, varint utilities, config error/reporting.

### Integration role
This is the FTS5 index engine layer between virtual-table operations and physical `%_data` / `%_idx` tables. It owns:
- on-disk layout maintenance,
- query-time merge traversal across LSM-like segment levels,
- write-time segment construction and background/triggered merges,
- special policies for secure-delete and contentless-delete tombstones,
- validation via integrity checks.

### Risks and tricky areas
- Heavy pointer/offset arithmetic on compressed page formats; corruption handling is explicit but complexity is high.
- Reverse iteration and doclist-index navigation (`dlidx`) are stateful and easy to regress.
- Secure-delete path edits leaf/internal metadata in place; high risk for subtle index inconsistency.
- Tombstone hash rebuild/resizing logic (4-byte vs 8-byte keys) has collision/load-factor edge cases.
- Multiple performance-sensitive hot paths (`fts5SegIterNext`, merge tree compare/advance) with mode-dependent behavior.

### Study notes
- Study in flows: `IndexWrite -> FlushOneHash -> Merge/Automerge` and `IndexQuery -> SegIterSeek/HashInit -> MultiIterNext`.
- Track data layout invariants: leaf header fields, pgidx offsets, doclist size encoding, rowid delta rules.
- Compare behavior across `detail=none/col/full`.
- Focus tests on secure-delete edits, contentless-delete tombstones, reverse scans, and prefix/tokendata queries.
- Note existing TODO markers (`TODO1`, `TODO2`) as likely maintenance hotspots.
