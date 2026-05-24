## Chunk `chunk-0705c8edb70c-00021-of-00037`  
**Source:** `sources/gaming/wine/libs/sqlite3/sqlite3.c` (partial view)

### Purpose
This chunk covers three major SQLite subsystems embedded in the amalgamation:
- End of **`pragma.c`**: PRAGMA dispatch and execution codegen (including `integrity_check`, schema/header pragmas, WAL/checkpoint pragmas, memory/thread limits, optimize).
- Most of **`prepare.c`** start: schema loading, corruption handling, SQL prepare/lock/reprepare flow (`sqlite3_prepare*` families).
- Start of **`select.c`**: SELECT planning/codegen helpers (joins, DISTINCT, sorter pipeline, result metadata, compound SELECT handling).

### Important symbols and configuration
- PRAGMA core entry point: `sqlite3Pragma(Parse*, Token*, Token*, Token*, int)`.
- Integrity helpers: `integrityCheckResultRow`, `tableSkipIntegrityCheck`, large `PragTyp_INTEGRITY_CHECK` case.
- PRAGMA virtual table bridge: `pragmaVtab*` methods + `sqlite3PragmaVtabRegister` (`pragma_<name>` eponymous VT).
- Prepare path:
  - `sqlite3Prepare` (parser + VDBE compile),
  - `sqlite3LockAndPrepare` (mutex + btree lock + retry loop),
  - `sqlite3Reprepare` (schema-change recompile),
  - `sqlite3_prepare/_v2/_v3` and UTF-16 variants.
- Schema init path: `sqlite3InitCallback`, `sqlite3InitOne`, `sqlite3Init`, `sqlite3ReadSchema`, `schemaIsValid`.
- SELECT internals: `sqlite3ProcessJoin`, `selectInnerLoop`, `pushOntoSorter`, `codeDistinct`, `generateSortTail`, `multiSelect*`.
- Compile-time feature gates heavily branch behavior:
  - `SQLITE_OMIT_*` families (`PAGER_PRAGMAS`, `AUTOVACUUM`, `FOREIGN_KEY`, `INTEGRITY_CHECK`, `UTF16`, `VIRTUALTABLE`, etc.).
  - Debug/test-only paths: `SQLITE_DEBUG`, `SQLITE_TEST`.
  - Optional features: `SQLITE_ENABLE_SORTER_REFERENCES`, `SQLITE_ENABLE_COLUMN_METADATA`, `SQLITE_OMIT_CTE`.

### Dependencies and cross-module coupling
- Strong coupling to **VDBE opcodes** (`OP_ResultRow`, `OP_IntegrityCk`, `OP_SorterInsert`, `OP_SqlExec`, etc.).
- Uses pager/btree/schema/file-control layers (`sqlite3Btree*`, `sqlite3Pager*`, `sqlite3_file_control`).
- Depends on parse/AST structures (`Parse`, `Select`, `Expr`, `SrcList`, `Table`, `Index`) and planner metadata.
- PRAGMA path bridges SQL layer to VFS through `SQLITE_FCNTL_PRAGMA` and to modules via pragma virtual-table wrapper.
- Prepare flow coordinates parser, schema cache, shared-cache locking, and statement lifecycle.

### Integration role
- This is core “control plane” logic:
  - PRAGMA handling configures runtime/database behavior and emits VM programs.
  - Prepare/init code ensures schema correctness, locks, and deterministic statement compilation/recompilation.
  - SELECT codegen transforms AST into executable VM loops for ordering, distinctness, joins, recursion, and compound queries.
- It connects user SQL text to low-level execution semantics and safety checks.

### Risks and edge cases visible in this chunk
- PRAGMA side-effects are broad (global flags, per-db pager settings, schema cookies, temp/data dirs); misuse can affect all attached DBs.
- Defensive-mode checks prevent dangerous changes (e.g., disallowing `journal_mode=OFF`, blocking schema cookie writes).
- `integrity_check` code is complex and register-heavy; high risk for subtle regression in error accounting, index/table cross-checking, STRICT typing checks.
- Schema init tolerates partially corrupt schema under `SQLITE_NoSchemaError`; useful but can mask deeper corruption states.
- Prepare retry and schema-reset loops (`SQLITE_ERROR_RETRY`, `SQLITE_SCHEMA`) are correctness-critical for concurrency.
- SELECT sorter/distinct/compound logic has many destination modes (`SRT_*`); small opcode/label mistakes can break result correctness.

### Study notes
- Follow execution paths in this order:
  1. `sqlite3Pragma` switch cases for behavior toggles.
  2. `sqlite3Prepare` + `sqlite3LockAndPrepare` for compile/retry/lock semantics.
  3. `sqlite3InitOne` + `sqlite3InitCallback` for schema bootstrap.
  4. `selectInnerLoop` + `pushOntoSorter` + `generateSortTail` for row production/sorting.
  5. `multiSelect` / recursive CTE handling for compound query control flow.
- When reading, track register ownership (`pParse->nMem`) and cursor ids (`pParse->nTab`)—they are central to correctness in this code.
