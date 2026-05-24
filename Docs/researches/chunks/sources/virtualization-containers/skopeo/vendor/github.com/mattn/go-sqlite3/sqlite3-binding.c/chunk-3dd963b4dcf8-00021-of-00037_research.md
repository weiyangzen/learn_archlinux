## `sqlite3-binding.c` (chunk `5242880-5505024`) — PRAGMA/Prepare/Select core paths

### Purpose
This chunk is a high-impact core slice of SQLite’s amalgamation implementing:
- `PRAGMA` parsing/execution (`sqlite3Pragma`) plus pragma virtual-table exposure (`pragma_*` eponymous vtabs).
- Schema/bootstrap and statement compilation pipeline (`sqlite3Init*`, `sqlite3Prepare*`, `sqlite3LockAndPrepare`, `sqlite3Reprepare`).
- Early SELECT planning/execution machinery (`DistinctCtx`, `SortCtx`, join normalization, sorter/distinct pipelines, compound/recursive SELECT handling start).

### Important symbols and configuration
- `SQLITE_DEFAULT_OPTIMIZE_LIMIT` (default `2000`): caps `ANALYZE` work during `PRAGMA optimize` when mask bit `0x10` is active.
- Parse helpers: `getSafetyLevel`, `sqlite3GetBoolean`, `getLockingMode`, `getAutoVacuum`, `getTempStore`.
- PRAGMA dispatch core: `pragmaLocate`, `setPragmaResultColumnNames`, `returnSingleInt`, `returnSingleText`, big `switch(pPragma->ePragTyp)`.
- Safety/flags: `setAllPagerFlags`, defensive checks blocking risky modes (`journal_mode=OFF`, `schema_version` writes in defensive mode).
- Integrity infrastructure: `integrityCheckResultRow`, `tableSkipIntegrityCheck`, large `PragTyp_INTEGRITY_CHECK` VDBE program generator.
- Prepare pipeline: `sqlite3Prepare`, `sqlite3LockAndPrepare`, `sqlite3Prepare16`, `sqlite3Reprepare`, `schemaIsValid`.
- Select execution scaffolding: `sqlite3ProcessJoin`, `selectInnerLoop`, `pushOntoSorter`, `codeDistinct`, `generateSortTail`, compound-select helpers.
- Heavy compile-time feature gates: `SQLITE_OMIT_PRAGMA`, `SQLITE_OMIT_PAGER_PRAGMAS`, `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_WAL`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_ENABLE_SORTER_REFERENCES`, `SQLITE_ENABLE_COLUMN_METADATA`, etc.

### Dependencies
- Deeply coupled to core internals: `Parse`, `Vdbe`, `Btree`, `Pager`, `Schema`, `Table`, `Index`, `Expr`, `Select`, `sqlite3_file_control`.
- Emits low-level opcodes (`OP_*`) rather than executing behavior directly; runtime behavior depends on VDBE engine.
- Uses global/static SQLite state in places (`sqlite3_temp_directory`, mutex-protected temp-dir settings, connection flags).

### Integration role
- This is the control plane between SQL text and executable VM bytecode.
- PRAGMA path configures durability, cache, mmap, WAL, schema headers, diagnostics, and optimization behavior at connection/database scope.
- Prepare path enforces schema consistency and retry/reprepare semantics under schema churn/locking.
- Select path starts the relational execution plan lowering (join rewrite, DISTINCT/order handling, recursive CTE and compound select orchestration).

### Risks and sharp edges
- Behavior is highly build-configuration dependent; omitted features alter SQL surface and side effects.
- PRAGMA side effects can be global or cross-schema (`locking_mode`, `cache_spill`, temp/data directory), with transactional restrictions.
- Integrity check and optimize can be expensive on large schemas; runtime capped partly by analysis-limit logic.
- Defensive-mode branches prevent dangerous operations; disabling defensive protections in embeddings increases corruption risk.
- Complex VDBE-generation branches (especially joins, DISTINCT/sorter refs, recursive/compound SELECT) are regression-prone with subtle semantic constraints.

### Study notes
- Read this chunk as three modules: `pragma.c` tail, `prepare.c` core, `select.c` prologue.
- Track dataflow as: SQL text → parser structures → VDBE op emission (`sqlite3VdbeAddOp*`) → runtime.
- For PRAGMA analysis, follow `pragmaLocate` + `ePragTyp` cases and note mask/flag semantics.
- For correctness debugging, prioritize schema init/validation (`sqlite3InitOne`, `schemaIsValid`) and join rewrite (`sqlite3ProcessJoin`) paths.
