## Chunk Notes: `sqlite3-binding.c` (bytes 4,456,448–4,718,592)

### Purpose in this chunk
This slice is SQLite core logic for:
- `ANALYZE` statistics generation and loading (`analyze.c` tail).
- `ATTACH`/`DETACH` database handling plus schema-fixing walkers (`attach.c`).
- Authorizer API plumbing (`auth.c`).
- Large part of schema/build pipeline (`build.c`): table/index creation, drop/reindex paths, source-list handling, transaction/savepoint codegen, and VDBE finalization.

### Important symbols and behaviors
- Stats/ANALYZE path:
  - `statGet`, `callStatGet`, `analyzeOneTable`, `analyzeDatabase`, `analyzeTable`, `sqlite3Analyze`.
  - `decodeIntArray`, `analysisLoader`, `sqlite3AnalysisLoad`, `loadStat4`, `loadStatTbl`, `initAvgEq`.
  - Builds/reads `sqlite_stat1` and optionally `sqlite_stat4` samples for planner estimates.
- Attach/detach path:
  - `attachFunc`, `detachFunc`, `codeAttach`, `sqlite3Attach`, `sqlite3Detach`.
  - Handles db slot allocation (`db->aDb` growth/collapse), schema reload, pager/locking mode propagation, and detach safety checks.
- Authorization:
  - `sqlite3_set_authorizer`, `sqlite3AuthCheck`, `sqlite3AuthRead`, `sqlite3AuthReadCol`, context push/pop.
  - Converts authorizer decisions into parse errors or expression rewrites (`TK_NULL` on `SQLITE_IGNORE` reads).
- Build/schema core:
  - Schema lookup and validation: `sqlite3FindTable`, `sqlite3LocateTable`, `sqlite3FindIndex`, `sqlite3CheckObjectName`.
  - DDL assembly: `sqlite3StartTable`, `sqlite3AddColumn`, `sqlite3AddPrimaryKey`, `sqlite3CreateIndex`, `sqlite3EndTable`.
  - WITHOUT ROWID conversion: `convertToWithoutRowidTable`.
  - Drop/reindex/refill: `sqlite3DropTable`, `sqlite3DropIndex`, `sqlite3RefillIndex`, `sqlite3Reindex`.
  - Parse/VDBE finishing: `sqlite3FinishCoding`, `sqlite3BeginWriteOperation`, `sqlite3MayAbort`, transaction/savepoint emitters.

### Compile-time/config controls seen
- `SQLITE_ENABLE_STAT4`, `SQLITE_OMIT_ANALYZE`.
- `SQLITE_OMIT_ATTACH`, `SQLITE_OMIT_AUTHORIZATION`.
- `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_AUTOINCREMENT`, `SQLITE_OMIT_REINDEX`.
- `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_COSTMULT`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_ENABLE_SORTER_REFERENCES`.
- Behavior pivots on defensive/runtime flags like `SQLITE_Defensive`, writable schema mode, and analysis limits (`db->nAnalysisLimit`).

### Dependencies and integration role
- Tight coupling with parser/VDBE layers: `Parse`, `Vdbe`, opcode emitters (`OP_*`), nested parse SQL generation.
- Uses schema/hash tables (`tblHash`, `idxHash`, `fkeyHash`) and btree/pager APIs for on-disk changes.
- Feeds query planner statistics (`Index.aiRowLogEst`, `Index.aSample`, `Table.nRowLogEst`) and keeps them synchronized with `sqlite_stat*`.
- Works with connection-global state (`db->aDb`, schema cookies, auth callback pointers, lookaside controls).

### Risk hotspots
- Heavy statefulness across parse + runtime codegen; small ordering mistakes can cause schema-cookie/versioning bugs.
- Feature-flag combinatorics (`STAT4`, virtual tables, WITHOUT ROWID, generated columns) create many divergent paths.
- Memory ownership is delicate (`sqlite3DbMalloc*`, `sqlite3DbFree`, reused arrays, sample buffers with corruption padding).
- ATTACH/DETACH modifies shared connection structures and must preserve invariants under errors/partial init.
- Security-sensitive checks rely on correct authorizer and object-name filtering; bypasses in special parse/init modes are intentional but subtle.

### Study notes
- Read flow in this order for comprehension: `sqlite3Analyze` → `analyzeOneTable` → `sqlite3AnalysisLoad`; then `sqlite3StartTable` → `sqlite3CreateIndex` → `sqlite3EndTable`.
- Track `Parse` fields (`nTab`, `nMem`, `cookieMask`, `writeMask`, `isMultiWrite`, `mayAbort`) to understand statement safety and transaction behavior.
- Pay special attention to WITHOUT ROWID transformation and index tail-column logic; it affects uniqueness semantics and planner metadata.
- This chunk ends mid-function (`sqlite3KeyInfoOfIndex`), so key-info construction details continue beyond the provided bytes.
