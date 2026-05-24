## Chunk Notes: `sqlite3.c` (embedded `pragma.c` -> `prepare.c` -> early `select.c`)

### 1) Purpose in this chunk
- Implements SQLite PRAGMA parsing/execution (`sqlite3Pragma`) with a large dispatch table and per-pragma handlers.
- Adds PRAGMA introspection as eponymous virtual tables (`pragma_*` module).
- Starts schema-load/prepare pipeline (`sqlite3InitOne`, `sqlite3Prepare`, `sqlite3LockAndPrepare`, `sqlite3_prepare*`, `sqlite3_prepare16*`).
- Starts SELECT codegen internals (join normalization, DISTINCT/sort handling, inner loop row emission).

### 2) Important symbols and configuration
- Core PRAGMA helpers:
  - `getSafetyLevel`, `sqlite3GetBoolean`, `getLockingMode`, `getAutoVacuum`, `getTempStore`
  - `setPragmaResultColumnNames`, `returnSingleInt`, `returnSingleText`, `setAllPagerFlags`
  - `pragmaLocate`, `sqlite3JournalModename`
- Major PRAGMA handlers shown:
  - Pager/file behavior: `PAGE_SIZE`, `JOURNAL_MODE`, `LOCKING_MODE`, `SYNCHRONOUS`, `MMAP_SIZE`, `CACHE_SIZE`, `CACHE_SPILL`, `TEMP_STORE`
  - Schema/meta: `HEADER_VALUE` (`schema_version`, `user_version`, etc.), `ENCODING`
  - Integrity/maintenance: `INTEGRITY_CHECK`, `FOREIGN_KEY_CHECK`, `OPTIMIZE`, `WAL_CHECKPOINT`, `WAL_AUTOCHECKPOINT`
- PRAGMA optimize tuning:
  - `SQLITE_DEFAULT_OPTIMIZE_LIMIT` (default 2000) controls bounded ANALYZE work for `PRAGMA optimize`.
- Compile-time feature gates heavily control code paths:
  - `SQLITE_OMIT_PRAGMA`, `SQLITE_OMIT_PAGER_PRAGMAS`, `SQLITE_OMIT_WAL`, `SQLITE_OMIT_AUTOVACUUM`, `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_UTF16`, `SQLITE_ENABLE_SORTER_REFERENCES`, `SQLITE_DEBUG`, etc.

### 3) Dependencies and cross-module coupling
- PRAGMA execution depends on:
  - VDBE opcode emission (`sqlite3VdbeAddOp*`, `OP_*` family)
  - Btree/Pager (`sqlite3Btree*`, `sqlite3Pager*`)
  - VFS/file-control interface (`sqlite3_file_control`, `SQLITE_FCNTL_PRAGMA`, `SQLITE_FCNTL_MMAP_SIZE`)
  - Auth + schema state (`sqlite3AuthCheck`, `sqlite3ReadSchema`, schema cookies)
- Prepare/init path depends on:
  - Parser (`sqlite3RunParser`), schema loader (`sqlite3InitCallback`), btree metadata, transaction state.
  - Reprepare path (`sqlite3Reprepare`) swaps VDBE programs after schema changes.
- SELECT codegen slice depends on:
  - Expression resolver, collation/affinity machinery, VDBE sorter/distinct ops, join flags (`JT_*`, `EP_OuterON`).

### 4) Integration role
- This is central “plumbing” code:
  - PRAGMA is the SQL-facing control surface for runtime DB behavior and diagnostics.
  - Prepare/init is the compilation and schema synchronization backbone for all SQL execution.
  - SELECT internals here shape semantic correctness (JOIN/USING rewrite) and performance (sorter, distinct, limit/offset strategy).

### 5) Risks and edge cases visible in this chunk
- High-impact PRAGMAs can alter durability/corruption risk:
  - `journal_mode=OFF`, `synchronous`, `writable_schema`, manual `schema_version`.
  - Defensive mode checks block some dangerous settings, but not all runtime combinations.
- `integrity_check`/`foreign_key_check` generate large VDBE programs and can be expensive on big schemas.
- Global mutable state PRAGMAs (`temp_store_directory`, `data_store_directory`) use static mutex-protected globals and are compile-flag/platform sensitive.
- Schema init tolerates partial loads under `SQLITE_NoSchemaError`; useful for recovery but increases behavioral complexity.
- Join rewrite logic (NATURAL/USING/ON, RIGHT/FULL handling paths) is correctness-sensitive and easy to regress.

### 6) Study notes
- Follow call chain:
  - `sqlite3Pragma` -> per-case opcode generation -> runtime pager/btree effects.
  - `sqlite3LockAndPrepare` -> `sqlite3Prepare` -> parser/schema checks -> VDBE.
- For debugging pragmas, inspect emitted opcodes around `OP_JournalMode`, `OP_Checkpoint`, `OP_IntegrityCk`, `OP_SqlExec`.
- For SELECT behavior, focus on:
  - `sqlite3ProcessJoin` (ON/USING rewrite),
  - `codeDistinct`/`fixDistinctOpenEph`,
  - `pushOntoSorter`/`generateSortTail`,
  - limit/offset register setup (`computeLimitRegisters`).
