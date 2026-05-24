## CHUNK `chunk-3dd963b4dcf8-00031-of-00037` — `sqlite3-binding.c` (partial)

### Purpose (in this chunk)
This segment is a cross-module slice of SQLite amalgamation code that covers:
- Final JSON virtual table plumbing (`json_each`/`json_tree`) and JSON function registration.
- A large core of `rtree.c` (R-Tree virtual table implementation), including node I/O, search, insert/delete/split/reinsert, integrity checking, and module registration.
- `geopoly.c` (conditionally included inside `rtree.c`) for polygon operations and geopoly virtual table behavior.
- Start of `icu.c` and `fts3_icu.c` integration code (ICU collation/case/regexp/LIKE and ICU tokenizer).
- Start of `sqlite3rbu.c` public interface comments/header.

### Important symbols and configuration
- JSON:
  - `jsonEachFilter`, `jsonEachModule`, `sqlite3RegisterJsonFunctions`, `sqlite3JsonVtabRegister`.
  - Plan selection uses `idxNum` and constraint mapping (`argvIndex`, `omit`).
- R-Tree core types:
  - `Rtree`, `RtreeCursor`, `RtreeNode`, `RtreeCell`, `RtreeConstraint`, `RtreeSearchPoint`.
  - Storage constants: `RTREE_MAX_DIMENSIONS`, `RTREE_MAX_AUX_COLUMN`, `RTREE_MAX_DEPTH`, `RTREE_CACHE_SZ`, `HASHSIZE`.
- R-Tree virtual table API:
  - Module methods: `rtreeCreate/connect/open/filter/next/column/rowid/update/...`.
  - Planning: `rtreeBestIndex` with strategies (rowid lookup vs constrained scan).
- R-Tree algorithms:
  - Node lifecycle: `nodeAcquire/nodeWrite/nodeRelease`, hash cache helpers.
  - Query traversal: priority queue (`rtreeSearchPoint*`, `rtreeStepToLeaf`).
  - Mutations: `ChooseLeaf`, `SplitNode` (R*-tree split via `splitNodeStartree`), `AdjustTree`, delete/reinsert paths.
  - Consistency tools: `rtreecheck`, `rtreeIntegrity`.
- Geopoly:
  - Parsing/format conversion: `geopoly_blob/json/svg/xform/bbox`.
  - Spatial predicates: `geopoly_overlap`, `geopoly_within`, `geopoly_contains_point`.
  - Geopoly VT hooks: `geopolyBestIndex`, `geopolyFilter`, `geopolyUpdate`, function overloading via `geopolyFindFunction`.
- ICU/FTS3 ICU:
  - ICU SQL funcs: `icu_load_collation`, `regexp`, ICU-backed `upper/lower/like`.
  - ICU tokenizer module for FTS3 (`icuTokenizerModule`).
- Key compile-time gates:
  - `SQLITE_OMIT_JSON`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_RTREE`, `SQLITE_ENABLE_GEOPOLY`, `SQLITE_ENABLE_ICU`, `SQLITE_ENABLE_FTS3`, `SQLITE_RTREE_INT_ONLY`.
  - Endianness/intrinsics: `SQLITE_BYTEORDER`, `GCC_VERSION`, `MSVC_VERSION`.

### Dependencies
- SQLite internals/APIs: virtual table API, prepared statements, blob API, function registration, memory allocators.
- ICU libraries: `uregex`, `ucol`, `ustring`, `ubrk`, UTF helpers.
- Optional FTS3 tokenizer API (`sqlite3_tokenizer_module`).
- Heavy dependence on compile-time feature flags to include/exclude behavior.

### Integration role
- This chunk wires several optional SQLite subsystems into one amalgamated C unit:
  - JSON and R-Tree/Geopoly become SQL-visible via module/function registration.
  - ICU enriches string matching/collation/tokenization.
  - RBU section begins documenting resumable bulk update interface.
- R-Tree code here is not standalone utility code; it is tightly integrated with SQLite VT planning/execution and shadow-table persistence (`%_node`, `%_rowid`, `%_parent`).

### Risks and edge cases observed
- Corruption-sensitive paths are explicit (`SQLITE_CORRUPT_VTAB`, `RTREE_IS_CORRUPT`) and numerous.
- Complex reference-count and parent-pointer maintenance in R-Tree nodes; bugs here can leak or corrupt tree state.
- Endianness/alignment/intrinsic branches are performance-critical and architecture-sensitive.
- Query planner coupling (`idxStr` encoding, operator mapping) is brittle if constraints or operator semantics change.
- Geopoly and ICU add significant optional surface area; behavior differences depend on build flags and runtime data types.
- Recursive/iterative geometry logic and overlap sweep-line code are algorithmically dense and high-risk for corner cases.

### Study notes
- Best reading order for this chunk:
  1. `rtreeModule` method table + `rtreeBestIndex/filter/next/column/update`.
  2. Node primitives (`nodeAcquire/write/release`) and shadow-table mapping.
  3. Split/delete/reinsert flows (`SplitNode`, `deleteCell`, `rtreeDeleteRowid`).
  4. Integrity path (`rtreecheck`/`rtreeIntegrity`).
  5. Then geopoly VT specialization and ICU integration sections.
- Keep track of data model invariants:
  - Root node id `1`, depth encoding in root header, cell count bounds, parent/rowid shadow-table consistency.
- For debugging behavior, `rtreenode`, `rtreedepth`, and `rtreecheck` are key observability hooks included in this slice.
