## `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `fac3f7ceeb0b-00031-of-00036`)

**Purpose**
- This chunk spans multiple SQLite extension subsystems embedded in the amalgamation:
  - Core R-Tree mutation/query/integrity logic (`rtree.c` tail).
  - Optional Geopoly extension built on R-Tree internals (`geopoly.c`).
  - ICU integration for collation/LIKE/REGEXP/case mapping (`icu.c`).
  - FTS3 ICU tokenizer (`fts3_icu.c`).
  - Beginning of Resumable Bulk Update engine (`sqlite3rbu.c`/`sqlite3rbu.h`).

**Important symbols and configuration**
- R-Tree structural maintenance: `AdjustTree`, `SplitNode`, `splitNodeStartree`, `deleteCell`, `removeNode`, `fixBoundingBox`, `rtreeInsertCell`, `rtreeDeleteRowid`.
- Mapping/shadow-table ops: `rowidWrite`, `parentWrite`, `updateMapping`; shadow tables are `%_node`, `%_parent`, `%_rowid`.
- Constraint/error paths: `rtreeConstraintError`, corruption guards via `RTREE_IS_CORRUPT`, `SQLITE_CORRUPT_VTAB`.
- VTAB hooks: `rtreeModule` (`xUpdate`, transaction/savepoint, `xShadowName`, `xIntegrity`), plus `rtreeSqlInit`, `rtreeInit`.
- Debug/integrity helpers: `rtreenode`, `rtreedepth`, `rtreecheck`, `rtreeIntegrity`.
- Geopoly module: `geopolyModule`, `geopolyFilter`, `geopolyBestIndex`, `geopolyUpdate`, plus geometry functions (`geopoly_overlap`, `geopoly_within`, `geopoly_bbox`, etc.).
- ICU module registration: `sqlite3IcuInit`; key funcs `icuLikeFunc`, `icuRegexpFunc`, `icuCaseFunc16`, `icuLoadCollation`.
- FTS3 ICU tokenizer: `icuCreate/open/next/close`, `sqlite3Fts3IcuTokenizerModule`.
- RBU setup and state machine constants: `RBU_STATE_*`, `RBU_STAGE_*`, object iterator machinery (`RbuObjIter`), and fossil-delta patching (`rbuDeltaApply`, `rbuFossilDeltaFunc`).
- Compile-time gates: `SQLITE_ENABLE_GEOPOLY`, `SQLITE_ENABLE_ICU`, `SQLITE_ENABLE_FTS3`, `SQLITE_ENABLE_RBU`, `SQLITE_RTREE_INT_ONLY`, `RBU_ENABLE_DELTA_CKSUM`.

**Dependencies**
- Heavy SQLite internal API usage: `sqlite3_prepare_v2/v3`, virtual table module interfaces, statement binding/reset/finalize, sqlite3_str/sqlite3_mprintf builders.
- ICU library headers/types/APIs: `uregex`, `ucol`, `ustring`, `ubrk`, UTF helpers.
- Geopoly and RBU both depend on lower-level R-Tree/SQLite internals and careful blob/layout handling.

**Integration role**
- This vendored amalgamation is where go-sqlite3 gets optional advanced capabilities at compile time.
- The chunk shows extension registration points (`sqlite3RtreeInit`, `sqlite3_geopoly_init`, `sqlite3IcuInit`) that control feature availability in the final SQLite binary used by Buildah tooling.

**Risks and edge cases**
- R-Tree correctness is sensitive to parent/rowid mapping consistency; many corruption checks exist, indicating high fragility if shadow tables drift.
- Float coordinate rounding (`rtreeValueDown/Up`) is intentionally directional; subtle numeric behavior can affect spatial boundary correctness.
- Geopoly parsing/overlap logic is non-trivial and memory-allocation-heavy; malformed JSON/BLOB and degenerate geometry are key risk zones.
- ICU LIKE implementation is recursive for `%` patterns; guarded by `SQLITE_MAX_LIKE_PATTERN_LENGTH` to mitigate pathological cases.
- RBU has explicit caveats (rename portability, crash consistency windows, external writer interference); resumability depends on faithful `rbu_state`.

**Study notes**
- Treat this chunk as a seam between subsystems: R-Tree core → Geopoly spatial layer → ICU text layer → RBU bulk-update layer.
- For targeted auditing, follow entry points first:
  - Spatial writes: `rtreeUpdate` / `geopolyUpdate`.
  - Spatial integrity: `rtreecheck`/`rtreeIntegrity`.
  - Text behavior: `sqlite3IcuInit` registration map.
  - Bulk update flow: `sqlite3rbu_*` API + `RBU_STATE_*` transitions.
- This chunk ends mid-function in RBU SQL preparation, so final control-flow for statement assembly continues in the next chunk.
