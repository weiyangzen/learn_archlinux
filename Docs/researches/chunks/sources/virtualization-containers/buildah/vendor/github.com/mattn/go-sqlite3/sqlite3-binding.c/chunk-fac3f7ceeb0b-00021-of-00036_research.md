## Chunk `chunk-fac3f7ceeb0b-00021-of-00036` — `sqlite3-binding.c` (partial)

### Purpose (what this chunk covers)
This slice spans three major SQLite internals inside the amalgamation:

1. Tail of `pragma.c`: runtime codegen for many `PRAGMA` commands (integrity checks, encoding, header cookies, WAL, optimize, memory/thread limits), plus eponymous pragma virtual-table support.
2. Core of `prepare.c`: schema loading/validation and SQL statement preparation (`sqlite3_prepare*`, reprepare path, schema-lock checks).
3. Early/mid `select.c`: SELECT AST utilities plus heavy codegen paths for DISTINCT/ORDER BY/sorter use, compound SELECT handling (`UNION/EXCEPT/INTERSECT`), flattening logic, and cursor renumbering/substitution machinery.

### Important symbols and behaviors
- PRAGMA execution/codegen:
  - `PragTyp_*` switch arms (e.g. `PragTyp_OPTIMIZE`, `PragTyp_WAL_CHECKPOINT`, `PragTyp_THREADS`, `PragTyp_ANALYSIS_LIMIT`).
  - `OP_*` VDBE op emission (`OP_SqlExec`, `OP_Checkpoint`, `OP_SetCookie`, `OP_ResultRow`, etc.).
  - `pragmaVtab*` (`Connect/BestIndex/Filter/Next/Column/...`) and `sqlite3PragmaVtabRegister()` expose pragmas as eponymous virtual tables.
- Prepare/schema path:
  - `corruptSchema()`, `sqlite3InitCallback()`, `sqlite3InitOne()`, `sqlite3Init()`, `sqlite3ReadSchema()`, `schemaIsValid()`.
  - `sqlite3Prepare()` + `sqlite3LockAndPrepare()` retry loop (`SQLITE_ERROR_RETRY`, one-shot schema reset on `SQLITE_SCHEMA`).
  - Public APIs: `sqlite3_prepare`, `sqlite3_prepare_v2/v3`, UTF-16 variants, and `sqlite3Reprepare()`.
- SELECT planning/codegen:
  - AST lifecycle: `sqlite3SelectNew/Delete`, `clearSelect`.
  - Join/ON/USING rewrites: `sqlite3ProcessJoin`, `sqlite3SetJoinExpr`, `unsetJoinExpr`.
  - Inner-loop and sorter pipeline: `selectInnerLoop`, `pushOntoSorter`, `generateSortTail`, `codeDistinct`, `fixDistinctOpenEph`.
  - Compound SELECT engines: `multiSelect`, `multiSelectOrderBy`, `generateOutputSubroutine`, recursive CTE path `generateWithRecursiveQuery`.
  - Flattening/substitution internals: `flattenSubquery`, `substExpr/substSelect`, cursor remapping (`renumberCursors`).

### Compile-time flags / configuration gates seen
- Feature gates: `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_OMIT_PRAGMA`, `SQLITE_OMIT_UTF16`, `SQLITE_OMIT_WAL`, `SQLITE_OMIT_CTE`, `SQLITE_OMIT_SUBQUERY`, `SQLITE_OMIT_VIEW`, `SQLITE_OMIT_EXPLAIN`.
- Diagnostics/debug/test gates: `SQLITE_DEBUG`, `SQLITE_TEST`, `SQLITE_COVERAGE_TEST`, `SQLITE_ENABLE_SORTER_REFERENCES`, `SQLITE_ENABLE_COLUMN_METADATA`, `SQLITE_ENABLE_API_ARMOR`.
- Runtime flags influencing behavior: `SQLITE_Defensive`, `SQLITE_IgnoreChecks`, `DBFLAG_EncodingFixed`, `SQLITE_PREPARE_PERSISTENT`, `SQLITE_PREPARE_SAVESQL`.

### Dependencies and integration role
- Tight coupling with VDBE codegen (`sqlite3VdbeAddOp*`, opcode semantics).
- Uses parser/AST objects (`Parse`, `Select`, `Expr`, `SrcList`, `ExprList`) and btree/schema primitives.
- Bridges SQL surface to execution internals:
  - PRAGMA text -> VDBE op programs.
  - SQL text -> prepared VM with schema consistency guarantees.
  - SELECT syntax -> optimized bytecode (sorting, distinctness, merge/compound execution, flattening).

### Risks / sensitive areas
- Subtle correctness dependencies in flattening and join-tag propagation (`EP_OuterON`, `w.iJoin`) can cause semantic regressions.
- Compound SELECT ORDER BY merge and DISTINCT paths depend on exact `KeyInfo`/collation/permutation setup.
- PRAGMA writes to schema cookies and encoding are safety-sensitive; defensive mode handling (`schema_version` no-op) is critical.
- Reprepare/schema-lock handling is concurrency-sensitive; mistakes lead to stale-schema execution or false failures.
- Many paths are macro-gated; build-variant drift can hide bugs.

### Study notes (next passes)
- Trace one end-to-end path: `sqlite3_prepare_v3` -> `sqlite3LockAndPrepare` -> `sqlite3Prepare` -> `sqlite3RunParser` -> SELECT codegen.
- For SELECT performance behavior, focus on:
  - `selectInnerLoop` + `pushOntoSorter` + `generateSortTail`.
  - `multiSelectOrderBy` coroutine merge algorithm.
- For PRAGMA understanding, map each `PragTyp_*` arm to emitted opcodes and runtime side effects.
- Keep in mind this is an amalgamated vendor file; logical ownership is split across upstream `pragma.c`, `prepare.c`, and `select.c`.
