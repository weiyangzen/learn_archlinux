## Chunk Notes — `sqlite3.c` (JSON tail, R-Tree/GeoPoly core, ICU/FTS3-ICU start, RBU header start)

### Purpose
This chunk transitions from the end of `json.c` into a large portion of `rtree.c`, then starts `icu.c`, `fts3_icu.c`, and `sqlite3rbu.h` text.  
It mainly defines:
- JSON function and virtual-table registration.
- Full R-Tree virtual table engine internals (storage, search, insert/delete/split, integrity checks).
- Optional GeoPoly extension layered on R-Tree.
- ICU-based SQL functions/collations and ICU tokenizer hooks.
- Beginning of RBU public API docs (no core implementation yet in this chunk).

### Important symbols and configuration
- JSON:
  - `jsonEachBestIndex()`, `jsonEachFilter()`, `jsonEachModule`
  - `sqlite3RegisterJsonFunctions()`, `sqlite3JsonVtabRegister()`
  - Compile gates: `!SQLITE_OMIT_JSON`, `!SQLITE_OMIT_VIRTUALTABLE`
- R-Tree core:
  - Types: `Rtree`, `RtreeCursor`, `RtreeNode`, `RtreeCell`, `RtreeConstraint`, `RtreeSearchPoint`
  - Module entry points: `rtreeModule` (`xBestIndex`, `xFilter`, `xUpdate`, txn hooks, integrity)
  - Core ops: `nodeAcquire/nodeRelease`, `rtreeStepToLeaf`, `ChooseLeaf`, `SplitNode`, `AdjustTree`, `rtreeInsertCell`, `rtreeDeleteRowid`
  - Shadow tables: `%_node`, `%_parent`, `%_rowid`
  - Limits/macros: `RTREE_MAX_DIMENSIONS=5`, `RTREE_MAX_DEPTH=40`, `RTREE_MAX_AUX_COLUMN=100`
- GeoPoly (`SQLITE_ENABLE_GEOPOLY`):
  - `geopolyModule`, functions like `geopoly_overlap`, `geopoly_within`, `geopoly_bbox`, `geopoly_area`
  - Uses R-Tree bbox indexing plus polygon post-processing
- ICU (`SQLITE_ENABLE_ICU` / `SQLITE_ENABLE_ICU_COLLATIONS`):
  - Functions: ICU `LIKE`, `REGEXP`, `upper/lower`, `icu_load_collation`
  - Registration: `sqlite3IcuInit()`
- FTS3 ICU tokenizer:
  - `icuTokenizerModule`, `sqlite3Fts3IcuTokenizerModule()`
- RBU:
  - Header/API contract text begins (`sqlite3rbu_open`, `sqlite3rbu_step`, etc.).

### Dependencies
- SQLite VTab/module APIs (`sqlite3_module`, `sqlite3_create_module_v2`, `sqlite3_vtab_*`).
- SQLite statement/blob APIs for shadow table access (`sqlite3_blob_*`, `sqlite3_prepare_v3`, bind/step/reset).
- Optional ICU libs (`uregex`, `ucol`, `ubrk`, UTF conversion APIs).
- Platform/compiler intrinsics for endian swap (`__builtin_bswap*`, MSVC intrinsics).
- Extensive compile-time feature flags controlling inclusion paths.

### Integration role in SQLite
- Registers table-valued JSON functions and scalar/aggregate JSON routines.
- Provides the spatial index virtual table implementation (`rtree`, `rtree_i32`) and optional `geopoly`.
- Exposes debug/integrity SQL functions (`rtreenode`, `rtreedepth`, `rtreecheck`).
- Bridges ICU into SQLite SQL and collation behavior.
- Supplies ICU tokenizer module for FTS3 when enabled.

### Risks and edge cases
- Refcount/lifecycle complexity in R-Tree node cache (`nRef`, parent chains, hash table) can cause leaks/corruption if invariants fail.
- Corruption handling is defensive (`SQLITE_CORRUPT_VTAB`, depth/cell-count checks), but many paths depend on shadow-table consistency.
- Split/reinsert/delete logic is algorithmically dense; subtle bugs can affect index correctness.
- Float/int coordinate mode differences (`RTREE_COORD_REAL32` vs `INT32`) and rounding helpers can affect boundary behavior.
- GeoPoly parsing/geometry operations are sensitive to malformed inputs and numeric robustness.
- ICU regex/case/collation paths depend on external library behavior and encoding conversions.

### Study notes
- Best entry flow for R-Tree reads: `rtreeBestIndex()` → `rtreeFilter()` → `rtreeStepToLeaf()` → `rtreeColumn()/rtreeRowid()`.
- Best entry flow for writes: `rtreeUpdate()` → delete/insert helpers (`rtreeDeleteRowid`, `ChooseLeaf`, `rtreeInsertCell`, `SplitNode`).
- For integrity behavior, read `rtreecheck()` + `rtreeCheckNode()` family.
- For GeoPoly, first map SQL surface (`geopoly_*` funcs), then inspect how it reuses R-Tree constraints via bbox.
- This is amalgamated code; file-boundary comments (`Begin file ...`) are key for orienting subsystem ownership.
