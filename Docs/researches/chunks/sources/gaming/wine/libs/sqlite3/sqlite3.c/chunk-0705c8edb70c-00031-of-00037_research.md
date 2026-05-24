## CHUNK Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes `7864320-8126464`)

### Scope in this chunk
This span crosses multiple amalgamated source sections:
- Tail of JSON registration (`json_each/json_tree` vtab registrar)
- Core of `rtree.c` (R-Tree and R*-Tree virtual table implementation)
- Embedded `geopoly.c` (polygon-based virtual table + scalar/aggregate funcs)
- Start of `icu.c` (ICU-backed regexp/case/like/collation)
- Full `fts3_icu.c` tokenizer implementation
- Beginning of `sqlite3rbu.h` + start of `sqlite3rbu.c` commentary/constants

### Purpose
- Provide spatial indexing via SQLite virtual tables (`rtree`, `rtree_i32`) with full read/write, query planning, integrity checking, and MATCH callback support.
- Extend R-Tree with polygon semantics (`geopoly`) and related geometry SQL functions.
- Add ICU-based Unicode features (case mapping, regexp, LIKE folding, collations).
- Add ICU tokenizer for FTS3.
- Introduce RBU (resumable bulk update) public API and state model (implementation starts here).

### Important symbols/configuration
- Compile gates: `SQLITE_ENABLE_RTREE`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_JSON`, `SQLITE_ENABLE_GEOPOLY`, `SQLITE_ENABLE_ICU`, `SQLITE_ENABLE_FTS3`, `SQLITE_ENABLE_RBU`.
- R-Tree core types: `Rtree`, `RtreeNode`, `RtreeCursor`, `RtreeCell`, `RtreeConstraint`, `RtreeSearchPoint`.
- Shadow schema invariants:
  - `%_node(nodeno, data)`, `%_parent(nodeno,parentnode)`, `%_rowid(rowid,nodeno,...)`
  - root node id is always `1`.
- Key R-Tree operations:
  - Node lifecycle: `nodeAcquire/nodeRelease/nodeWrite/nodeHash*`
  - Query: `rtreeFilter`, `rtreeStepToLeaf`, `rtreeBestIndex`, constraints (`RTREE_EQ/LE/LT/GE/GT/MATCH/QUERY`)
  - Mutation: `rtreeUpdate`, `ChooseLeaf`, `SplitNode`, `AdjustTree`, `rtreeDeleteRowid`
  - Validation/debug: `rtreeIntegrity`, `rtreecheck`, `rtreenode`, `rtreedepth`
- Geopoly:
  - Polygon parse/format: `geopoly_blob/json/svg/xform/area/ccw/bbox/regular`
  - Spatial predicates: `geopoly_overlap`, `geopoly_within`, `geopoly_contains_point`
  - VT hooks: `geopolyBestIndex`, `geopolyFilter`, `geopolyUpdate`, `geopolyFindFunction`
- ICU:
  - `icuLikeFunc`, `icuRegexpFunc`, `icuCaseFunc16`, `icuLoadCollation`, `sqlite3IcuInit`
- FTS3 ICU tokenizer:
  - `icuCreate/open/next/close`, `sqlite3Fts3IcuTokenizerModule`
- RBU header highlights:
  - staged state machine constants (`RBU_STAGE_*`, `RBU_STATE_*`)
  - APIs: open/step/close/progress/savepoint-like resumability controls

### Dependencies
- Heavy use of SQLite internals/APIs: virtual table module ABI, prepared statements, blob I/O, function/collation registration, auxdata/pointers.
- ICU C APIs: `uregex_*`, `u_strToUpper/Lower`, `ucol_*`, `ubrk_*`, UTF helpers.
- Platform/compiler intrinsics for endian conversion (`__builtin_bswap*`, `_byteswap_*`).

### Integration role
- `sqlite3RtreeInit()` registers:
  - scalar funcs (`rtreenode`, `rtreedepth`, `rtreecheck`)
  - virtual table modules (`rtree`, `rtree_i32`)
  - geopoly module (if enabled)
- `sqlite3IcuInit()` registers ICU SQL functions/collation loader.
- FTS3 ICU tokenizer is exposed to FTS3 module wiring.
- RBU section defines the resumable-update contract and state persistence schema used by later implementation.

### Risks / hotspots
- Corruption/consistency paths are numerous; failures map to `SQLITE_CORRUPT_VTAB` in many branches.
- Parent/child pointer maintenance and refcounting in node cache is subtle; loop-prevention checks exist but are critical.
- Split/reinsert logic (`SplitNode`, underfull node handling) is algorithmically complex and error-prone.
- Floating-point coordinate rounding (`rtreeValueDown/Up`) may affect boundary behavior.
- Geopoly parser/overlap engine is non-trivial and could be sensitive to malformed input and numerical edge cases.
- ICU LIKE implementation is recursive for `%` backtracking; guarded by pattern length limit.
- RBU comments already flag durability/rename portability caveats (atomicity and directory sync concerns).

### Study notes
- For follow-up, track how `idxStr` encoding from `rtreeBestIndex()` is consumed in `rtreeFilter()`.
- Verify shadow-table invariants against `rtreeIntegrity` checks when debugging data issues.
- If reviewing security posture, focus on function flags (`SQLITE_DIRECTONLY`, `SQLITE_INNOCUOUS`) and pointer-passing (`RtreeMatchArg`) boundaries.
- Next chunk likely continues concrete RBU engine internals (state transitions, VFS hooks, WAL/OAL handling).
