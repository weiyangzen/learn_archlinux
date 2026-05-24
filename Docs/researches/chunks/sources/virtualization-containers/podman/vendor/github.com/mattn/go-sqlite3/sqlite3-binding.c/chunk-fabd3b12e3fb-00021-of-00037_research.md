### Chunk Notes: `sqlite3-binding.c` (pragma.c → prepare.c → select.c transition)

- **Purpose:** This chunk covers three core subsystems in SQLite’s amalgamation: PRAGMA execution (`sqlite3Pragma` and helpers), SQL/schema preparation (`sqlite3Prepare*`, `sqlite3Init*`), and early SELECT execution/planning helpers (`select.c` setup, DISTINCT/sorter/join handling).
- **Scope boundary:** It begins mid-`pragma.c`, includes a large PRAGMA switch and pragma virtual table module, then transitions into `prepare.c`, and finally into the opening/mid sections of `select.c` (ending mid-function).

- **Key symbols and behavior (PRAGMA):**
- `SQLITE_DEFAULT_OPTIMIZE_LIMIT` defaulted to `2000`; used by `PRAGMA optimize` to cap ANALYZE runtime.
- Parsers/helpers: `getSafetyLevel`, `sqlite3GetBoolean`, `getLockingMode`, `getAutoVacuum`, `getTempStore`.
- Core dispatcher: `sqlite3Pragma(...)` does auth checks, optional `SQLITE_FCNTL_PRAGMA` handoff to VFS, pragma lookup (`pragmaLocate`), then opcode generation per pragma type.
- High-impact handlers shown: `journal_mode`, `synchronous`, `cache_size`, `cache_spill`, `mmap_size`, `temp_store(_directory)`, `auto_vacuum`, `integrity_check/quick_check`, `optimize`, `wal_checkpoint`, `analysis_limit`, heap/thread limits.
- Introspection output handlers: `table_info`, `table_list`, `index_info`, `function_list`, `module_list`, `pragma_list`, etc.
- Virtual-table bridge: `pragmaVtab*` and `sqlite3PragmaVtabRegister` expose pragmas as eponymous virtual tables (`pragma_*`).

- **Key symbols and behavior (prepare/init):**
- Corruption/error path: `corruptSchema`.
- Schema bootstrap/read: `sqlite3InitCallback`, `sqlite3InitOne`, `sqlite3Init`, `sqlite3ReadSchema`, `schemaIsValid`.
- Statement compile/retry path: `sqlite3Prepare`, `sqlite3LockAndPrepare`, `sqlite3Reprepare`, API entrypoints `sqlite3_prepare*` and UTF-16 variants.
- Parse lifecycle management: `sqlite3ParseObjectInit`, `sqlite3ParseObjectReset`, `sqlite3ParserAddCleanup`.
- Important retry/robustness constant: `SQLITE_MAX_PREPARE_RETRY` (default 25).

- **Key symbols and behavior (select.c portion):**
- Core structs: `DistinctCtx`, `SortCtx`, `RowLoadInfo`.
- Construction/cleanup: `sqlite3SelectNew`, `sqlite3SelectDelete`, `clearSelect`.
- Join normalization/rewrites: `sqlite3JoinType`, `sqlite3ProcessJoin`, `sqlite3SetJoinExpr`, `unsetJoinExpr`.
- Inner-loop data flow: `innerLoopLoadRow`, `makeSorterRecord`, `pushOntoSorter`, `selectInnerLoop`.
- DISTINCT machinery: `codeDistinct`, `fixDistinctOpenEph`.
- Sort tail emission: `generateSortTail`.
- Metadata/type propagation: `columnTypeImpl`, `generateColumnTypes`, `sqlite3GenerateColumnNames`, `sqlite3ColumnsFromExprList`, `sqlite3SubqueryColumnTypes`.
- Compound/recursive SELECT flow appears with `multiSelect*`, including recursive CTE queue/distinct logic.

- **Compile-time configuration dependencies:**
- Heavy use of feature gates: `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_OS_WIN`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_SORTER_REFERENCES`, `SQLITE_OMIT_CTE`, `SQLITE_OMIT_UTF16`, etc.
- Behavior materially changes per build flags (available pragmas, introspection, UTF16 APIs, virtual tables, locking style, integrity checks).

- **Integration role in system:**
- PRAGMA layer is the control plane for connection/runtime/storage tuning and diagnostics.
- Prepare/init layer is the compiler front door plus schema loading/validation safety net.
- Select layer ties parser output to VDBE bytecode for row production, ordering, distinctness, and compound query execution.

- **Risks / sharp edges:**
- PRAGMA side effects can be connection-wide (`flags`, pager settings) and sometimes all-database (`locking_mode`, `cache_spill` behavior paths).
- Some pragmas are restricted by transaction state or defensive mode (`synchronous` in txn, `journal_mode=off`, `schema_version` writes).
- `integrity_check` and `optimize` can be expensive on large schemas; runtime limits are heuristic.
- Schema loading is corruption-sensitive; malformed `sqlite_schema` can trigger partial-load/no-schema-error fallback modes.
- Complex SELECT rewrite/bytecode paths are easy regression points (especially JOIN ON/USING semantics, DISTINCT strategy, sorter-reference optimization).

- **Study notes (recommended reading path):**
- Start with `sqlite3Pragma` dispatch + `PragmaName` table usage.
- Then trace `sqlite3_prepare_v3` → `sqlite3LockAndPrepare` → `sqlite3Prepare` → `sqlite3RunParser`.
- For query execution, follow `selectInnerLoop` + `pushOntoSorter` + `generateSortTail`, then compound paths (`multiSelect*`).
