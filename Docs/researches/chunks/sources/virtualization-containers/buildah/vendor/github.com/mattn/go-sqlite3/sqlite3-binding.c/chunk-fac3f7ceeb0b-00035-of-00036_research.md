### CHUNK: `sqlite3-binding.c` (FTS5 index + VT core, partial)

**Purpose**
- This chunk covers core FTS5 internals for:
  - reading/formatting iterator outputs (including column filtering),
  - writing segment leaf/doclist data,
  - segment merge/automerge/crisis-merge/optimize flows,
  - secure-delete and contentless-delete tombstone handling,
  - query iterator setup (normal/prefix/tokendata),
  - integrity-check and debug decode helpers,
  - transition into FTS5 virtual table planning/filter/update/transaction/cursor code.
- The chunk starts/ends mid-function, so some entry/exit context is outside this view.

**Important symbols and configuration**
- Detail modes drive encoding/decoding behavior:
  - `FTS5_DETAIL_NONE`, `FTS5_DETAIL_COLUMNS`, `FTS5_DETAIL_FULL`.
- Iterator output dispatch:
  - `fts5IterSetOutputs_None/Nocolset/ZeroColset/Col/Col100/Full`,
  - selected by `fts5IterSetOutputCb()`.
- Query/scan flags:
  - `FTS5INDEX_QUERY_*` (e.g. `SCAN`, `SKIPEMPTY`, `NOOUTPUT`, `DESC`, `PREFIX`, `NOTOKENDATA`).
- Merge/write controls:
  - `nAutomerge`, `nCrisisMerge`, `nWorkUnit`, `nUsermerge`.
- Secure delete:
  - `FTS5_CURRENT_VERSION_SECUREDELETE`,
  - `fts5DoSecureDelete()`, `fts5SecureDeleteOverflow()`, `%_idx` cleanup.
- Tokendata mode:
  - `bTokendata`, `Fts5TokenDataIter`, `Fts5TokenDataMap`,
  - prefix/full-token mapping for `xInstToken()` support.
- Contentless-delete tombstones:
  - segment tombstone pages (`nPgTombstone`), rehash/rebuild logic.

**Dependencies**
- Heavy dependence on FTS5 internals (`Fts5Index`, `Fts5Iter`, `Fts5SegIter`, `Fts5Structure`, `Fts5Data`, `Fts5Buffer`).
- SQLite APIs: statements, blobs, vtab methods, memory allocation.
- Coupled modules: storage (`sqlite3Fts5Storage*`), expression engine (`sqlite3Fts5Expr*`), tokenizer (`sqlite3Fts5Tokenize`), structure/page IO helpers (`fts5DataRead/Write`, `fts5StructureRead/Write`), hash layer (`sqlite3Fts5Hash*`).

**Integration role**
- This is the indexing “engine room” beneath FTS5 SQL-facing behavior:
  - write path: `BeginWrite`/`IndexWrite` -> hash -> flush to level-0 segments -> automerge/optimize,
  - read path: `IndexQuery` -> multi-segment iterators -> optional colset/tokendata shaping,
  - maintenance path: secure-delete/contentless-delete/integrity-check,
  - vtab path: `xBestIndex`, `xFilter`, `xNext`, `xUpdate`, transaction callbacks.
- It bridges low-level page/doclist encoding with high-level MATCH/rank/rowid query plans.

**Key risks and edge cases**
- Page-boundary and varint math is delicate (doclist/poslist spanning leaves, footer/pgidx shifts).
- Secure-delete rewrite paths are complex and corruption-sensitive; many `FTS5_CORRUPT_*` guards indicate high fragility.
- Merge trimming (`fts5TrimSegments`) can corrupt if segment page ownership assumptions are violated (explicitly noted in comments).
- Memory pressure paths are numerous (`realloc`, dynamic buffers, iterator arrays) with frequent OOM branching.
- Tokendata map accumulation/sorting can be large for broad prefix matches.
- Planner/filter logic mixes MATCH/rank/rowid/pattern constraints; subtle behavior differences by table mode (`contentless`, `tokendata`, locale, detail mode).

**Study notes**
- Follow these control paths first:
  1. `sqlite3Fts5IndexWrite()` -> `fts5FlushOneHash()` -> `fts5WriteAppend*()` -> `fts5WriteFinish()`.
  2. `fts5IndexMerge()` / `fts5IndexMergeLevel()` for compaction policy.
  3. `sqlite3Fts5IndexQuery()` and tokendata branches (`fts5SetupTokendataIter`, `fts5SetupPrefixIter`).
  4. `fts5DoSecureDelete()` and overflow helpers for physical data removal.
  5. `fts5BestIndexMethod()` + `fts5FilterMethod()` to map SQL constraints to iterator plans.
- The chunk includes debug/test-only decode and virtual-table helpers (`fts5_decode`, `fts5_structure`) useful for inspecting on-disk state during research.
