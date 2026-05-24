## Chunk Notes: `sqlite3-binding.c` (json/rtree/geopoly/icu/fts3_icu/rbu boundary)

### Purpose (in this chunk)
This slice is a major extension hub inside the SQLite amalgamation vendored by `go-sqlite3`:

- Finishes JSON virtual table plumbing (`json_each`/`json_tree`) and JSON function registration.
- Contains most of `rtree.c` (R-Tree virtual table core): node storage, search, update/split/reinsert, integrity checks, and module registration.
- Includes optional `geopoly.c` (polygon ops implemented on top of R-Tree internals).
- Begins ICU integration (`icu.c`): ICU-backed `LIKE`, `REGEXP`, case mapping, and collations.
- Includes ICU tokenizer for FTS3 (`fts3_icu.c`).
- Starts `sqlite3rbu.c` / `sqlite3rbu.h` (resumable bulk update API docs and interfaces).

### Important symbols / configuration
- JSON VT: `jsonEachFilter`, `jsonEachModule`, `sqlite3RegisterJsonFunctions`, `sqlite3JsonVtabRegister`.
- R-Tree module core:
  - Types: `Rtree`, `RtreeNode`, `RtreeCursor`, `RtreeConstraint`, `RtreeSearchPoint`, `RtreeCell`.
  - Limits/macros: `RTREE_MAX_DIMENSIONS`, `RTREE_MAX_DEPTH`, `RTREE_MINCELLS`, `RTREE_MAXCELLS`, `RTREE_CACHE_SZ`.
  - Coord mode: `RTREE_COORD_REAL32` vs `RTREE_COORD_INT32`, `SQLITE_RTREE_INT_ONLY`.
  - VT methods: `rtreeBestIndex`, `rtreeFilter`, `rtreeNext`, `rtreeColumn`, `rtreeUpdate`, `rtreeIntegrity`.
  - Registration: `sqlite3RtreeInit`, `sqlite3_rtree_geometry_callback`, `sqlite3_rtree_query_callback`.
- Optional feature gates:
  - `SQLITE_ENABLE_GEOPOLY` enables `geopolyModule` and geopoly SQL functions.
  - `SQLITE_ENABLE_ICU` / `SQLITE_ENABLE_ICU_COLLATIONS` enable ICU extension pieces.
  - `SQLITE_ENABLE_FTS3` + ICU enables `sqlite3Fts3IcuTokenizerModule`.
- ICU symbols: `icuLikeFunc`, `icuRegexpFunc`, `icuCaseFunc16`, `icuLoadCollation`, `sqlite3IcuInit`.
- Geopoly symbols: `geopolyOverlap`, `geopolyBBox`, `geopolyUpdate`, `geopolyBestIndex`, `sqlite3_geopoly_init`.

### Dependencies
- SQLite virtual table API, statement API, blob I/O API, function registration APIs.
- ICU libraries/headers: `uregex`, `ustring`, `ucol`, `ubrk`, UTF helpers.
- Platform/compiler intrinsics for endianness and byte swap (`GCC_VERSION`, `MSVC_VERSION`, `SQLITE_BYTEORDER`).
- Optional callback contracts from host app:
  - R-Tree MATCH callbacks (`sqlite3_rtree_geometry_callback`, `sqlite3_rtree_query_callback`).
  - ICU collations loaded at runtime via SQL function.

### Integration role in repo
In Podman’s vendored `go-sqlite3` C binding, this chunk provides advanced SQLite capabilities that may be compiled in/out by build tags/CFLAGS. It is not Podman-specific logic; it is upstream SQLite extension machinery embedded in the amalgamated C source.

### Risks / sharp edges
- Heavy compile-time variability: behavior and available SQL functions change with flags (`GEOPOLY`, `ICU`, `FTS3`, `RTREE_INT_ONLY`).
- Complex memory/reference management in R-Tree node cache (`nRef`, parent links, hash table) can fail hard on corruption paths.
- Callback-driven MATCH/query functions can return errors or unexpected scoring/within semantics; correctness depends on caller implementations.
- Geopoly overlap algorithm is nontrivial sweep-line logic; sensitive to numeric precision and edge cases.
- ICU-backed LIKE/REGEXP/collation semantics differ from default SQLite behavior (potential query behavior drift).
- RBU section indicates operational caveats (rename portability, crash consistency windows), though implementation body is beyond this chunk.

### Study notes
- This is a stitched amalgamation region; logical file boundaries are marked by comments (`Begin file ...`).
- For R-Tree behavior, pair this chunk with earlier/later `rtree.c` fragments to track full lifecycle and error propagation.
- For ICU/FTS tokenizer behavior, verify actual compile flags used by this repository’s build to know if code paths are active.

