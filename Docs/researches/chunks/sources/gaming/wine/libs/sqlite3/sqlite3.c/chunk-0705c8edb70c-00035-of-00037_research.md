### CHUNK: `chunk-0705c8edb70c-00035-of-00037` ([sqlite3.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/sqlite3/sqlite3.c))

**Purpose**
This chunk is the core of FTS5 index maintenance/query execution logic: structure serialization, segment iteration, merge/write pipelines, secure-delete and tombstone handling, tokendata query support, and integrity/debug tooling.

**Important symbols and configuration**
- `fts5Structure*` family (`Decode/Write/Read/MakeWritable/AddLevel/ExtendLevel/Promote`): manages on-disk `%_data` structure record with copy-on-write refcounting (`nRef`) and V2 metadata (`origin`, tombstone stats).
- `fts5SegIter*`, `fts5DlidxIter*`, `fts5MultiIter*`: segment/doclist iterators and a tournament-tree merge iterator (`aFirst[]`) with dedup/same-term rowid ordering.
- Query entry points: `sqlite3Fts5IndexQuery`, `sqlite3Fts5IterNext`, `sqlite3Fts5IterNextFrom`, `sqlite3Fts5IterTerm`, token extraction helpers.
- Write/flush pipeline: `fts5WriteInit`, `fts5WriteAppendTerm/Rowid/PoslistData`, `fts5WriteFlushLeaf/Btree`, `fts5FlushOneHash`, `fts5IndexFlush`.
- Merge pipeline: `fts5IndexMergeLevel`, `fts5IndexMerge`, `fts5IndexAutomerge`, `fts5IndexCrisismerge`, `sqlite3Fts5IndexOptimize`, `sqlite3Fts5IndexMerge`.
- Contentless delete/tombstones: `fts5IndexTombstoneAdd/Rebuild/Rehash`, `sqlite3Fts5IndexContentlessDelete`, and secure-delete path `fts5FlushSecureDelete` / `fts5DoSecureDelete`.
- Config-sensitive branches: `eDetail` (`NONE/COLUMNS/FULL`), `bTokendata`, `bContentlessDelete`, `nAutomerge`, `nCrisisMerge`, `nDeleteMerge`, secure-delete version flags.
- Debug/test-only code under `SQLITE_TEST` / `SQLITE_FTS5_DEBUG` and `SQLITE_DEBUG`: decode helpers, integrity cross-checks, extra vtab/scalar functions.

**Dependencies**
- SQLite VM/SQL APIs: prepared statements, `sqlite3_step/reset/bind`, blob I/O.
- FTS5 internal utilities/macros from elsewhere: varint codecs, leaf/page helpers, rowid encoders (`FTS5_SEGMENT_ROWID`, `FTS5_DLIDX_ROWID`, `FTS5_TOMBSTONE_ROWID`), buffer alloc/append helpers, hash APIs.
- Strong coupling to `%_data`, `%_idx`, and `%_config` tables and FTS5 page format invariants.

**Integration role**
This chunk is the operational heart between high-level FTS5 API calls and low-level persistent index layout. It handles:
- ingesting pending hash entries into segment pages,
- compaction/merge scheduling,
- query-time traversal (forward/reverse, prefix, tokendata),
- deletion semantics (logical deletes, secure physical removal, tombstones),
- self-check/debug decode surfaces.

**Risks**
- High corruption sensitivity: many offset/varint/page-boundary manipulations; subtle bugs can silently corrupt index pages.
- Complex mode matrix (`detail`, secure-delete, tokendata, prefix scan, reverse iterators) increases regression risk.
- Performance hotspots: iterator advance paths and merge/write loops are heavily optimized and fragile.
- Tombstone rehash/rebuild logic has load-factor/key-size transitions that are easy to break in edge cases (large rowids, sparse tables).

**Study notes**
- Read in this order: structure encode/decode → seg/dlidx iterators → multi-iterator merge logic → writer/flush pipeline → merge scheduler → delete/tombstone paths → query entry points → integrity/debug.
- Track invariants explicitly: term ordering, rowid monotonicity per mode, page header/footer consistency, `nMerge/nSeg/nSegment` consistency, and tombstone page distribution.
- For changes, prioritize tests around cross-page poslists, reverse iteration, secure-delete rewrites, and prefix/tokendata query behavior.
