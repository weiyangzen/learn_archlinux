### `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `3dd963b4dcf8-00035-of-00037`)

**Purpose**
- Core FTS5 index backend logic for on-disk segment I/O, iteration, merging, delete handling, and integrity checks.
- Implements how `%_data` and `%_idx` records are read/written and how query iterators are built across segment trees and in-memory hash state.

**Key symbols and config paths**
- Core structs: `Fts5SegIter`, `Fts5Iter`, `Fts5SegWriter`, `Fts5DlidxIter`, `Fts5TombstoneArray`, `Fts5TokenDataIter`.
- Iterator flags: `FTS5_SEGITER_ONETERM`, `FTS5_SEGITER_REVERSE`.
- Corruption paths: `FTS5_CORRUPT_ROWID`, `FTS5_CORRUPT_ITER`, `FTS5_CORRUPT_IDX`.
- Detail modes branch behavior heavily: `FTS5_DETAIL_NONE`, `FTS5_DETAIL_COLUMNS`, `FTS5_DETAIL_FULL`.
- Important config knobs used in logic: `nAutomerge`, `nCrisisMerge`, `nDeleteMerge`, `bContentlessDelete`, `bSecureDelete`, `iVersion`, prefix-index settings, tokendata mode.

**Major functional areas in this chunk**
- **Structure lifecycle**: decode/encode/COW (`fts5StructureDecode`, `fts5StructureWrite`, `fts5StructureMakeWritable`, read/invalidate/refcount helpers).
- **Segment/doclist iteration**: page stepping, term/rowid/poslist decoding, reverse iteration, dlidx-assisted skipping (`fts5SegIter*`, `fts5DlidxIter*`).
- **Merged iterator engine**: tournament-tree winner tracking and dedup (`fts5MultiIterDoCompare`, `fts5MultiIterNext`, `fts5MultiIterFinishSetup`).
- **Write path and merges**: page assembly, prefix compression, dlidx writing, flush, level merge/promote/automerge/crisismerge (`fts5Write*`, `fts5IndexMerge*`, `fts5FlushOneHash`).
- **Delete handling**:
  - secure-delete physical rewrite path (`fts5DoSecureDelete`, overflow cleanup, `%_idx` cleanup).
  - contentless-delete tombstones with hash-page rebuild/rehash (`fts5IndexTombstone*`).
- **Query setup variants**: direct term lookup, prefix scan fallback, tokendata iter composition, per-row token mapping.
- **Integrity check**: segment internal consistency, pgidx/doclist-index consistency, checksum-based validation.

**Dependencies**
- SQLite C APIs: blob I/O (`sqlite3_blob_*`), SQL statements (`sqlite3_prepare_v3`, bind/step/reset/finalize), memory allocators.
- FTS5 internal helpers (outside this chunk): varint/buffer/hash/poslist/config utilities (`sqlite3Fts5*`, `fts5*` helpers/macros).

**Integration role**
- This is the operational core behind FTS5 virtual-table indexing/query behavior in the vendored SQLite amalgamation used by `go-sqlite3`.
- It connects higher-level tokenization/query APIs to physical segment storage, compaction policy, and corruption/error surfaces.

**Risks / audit hotspots**
- Dense varint/offset arithmetic across page boundaries (high corruption/OOB risk if invariants break).
- Complex reverse + dlidx + one-term iterator state transitions.
- Secure-delete rewrite logic mutates term/footer layout in place; subtle invariants (`szLeaf`, rowid pointers, pgidx deltas).
- Tombstone hash rebuild heuristics (load/collision behavior, page-count growth) can affect performance and correctness under heavy deletes.
- Many paths convert underlying SQLite `SQLITE_ERROR` to corruption semantics; operationally important for debugging.

**Study notes**
- Best reading order: structure read/write → single `SegIter` lifecycle → `MultiIter` winner-tree logic → writer/merge pipeline → delete/tombstone paths → integrity-check.
- Track these invariants while reading: `szLeaf <= nn`, `iLeafOffset` semantics, doclist boundary fields (`iEndofDoclist`), and ownership/refcount rules for `Fts5Data`/structure/tombstone arrays.
