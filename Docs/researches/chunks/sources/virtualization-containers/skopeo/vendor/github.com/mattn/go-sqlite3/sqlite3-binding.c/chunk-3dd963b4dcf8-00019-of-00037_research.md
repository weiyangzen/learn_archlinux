## Chunk Notes: `sqlite3-binding.c` (build/callback/delete/func/fkey sections)

**Scope in this chunk**
- This slice of the SQLite amalgamation covers:
  - End of `build.c` (index creation/rebuild/drop, schema/transaction prep, CTE helpers)
  - `callback.c` (collation + function lookup/registration + schema object lifecycle)
  - Start of `delete.c` (DELETE codegen, read-only checks, row/index delete helpers)
  - Large part of `func.c` (core scalar/aggregate/window SQL functions and registration)
  - Start of `fkey.c` (foreign key enforcement model + parent-index lookup/check scaffolding)

### Purpose
- Implements core compiler/runtime plumbing for:
  - DDL index lifecycle (`CREATE INDEX`, `DROP INDEX`, `REINDEX`)
  - FROM-clause/source-list AST management
  - Transaction/savepoint opcode emission
  - Collation and SQL function resolution/registration
  - DELETE statement VDBE generation (including triggers/FK/view/one-pass paths)
  - Built-in SQL function implementations (string/numeric/pattern/aggregate/window)
  - Foreign-key validation strategy (immediate vs deferred)

### Important symbols and configuration
- Index lifecycle and planner metadata:
  - `sqlite3CreateIndex`, `sqlite3RefillIndex`, `sqlite3DropIndex`
  - `sqlite3AllocateIndexObject`, `sqlite3DefaultRowEst`, `sqlite3KeyInfoOfIndex`
- Source-list and parser AST utilities:
  - `sqlite3SrcList*`, `sqlite3IdList*`, `sqlite3SrcItemAttachSubquery`
- Transaction/schema control:
  - `sqlite3BeginTransaction`, `sqlite3EndTransaction`, `sqlite3Savepoint`
  - `sqlite3BeginWriteOperation`, `sqlite3MultiWrite`, `sqlite3MayAbort`
  - `sqlite3CodeVerifySchema*`, `sqlite3OpenTempDatabase`
- DELETE codegen path:
  - `sqlite3DeleteFrom`, `sqlite3GenerateRowDelete`, `sqlite3GenerateRowIndexDelete`, `sqlite3GenerateIndexKey`
- Function/collation infrastructure:
  - `sqlite3FindCollSeq`, `sqlite3GetCollSeq`, `sqlite3LocateCollSeq`
  - `sqlite3FindFunction`, `sqlite3RegisterBuiltinFunctions`, `sqlite3RegisterLikeFunctions`
- FK subsystem entry points:
  - `sqlite3FkLocateIndex`, `fkLookupParent` (and `fkScanChildren` begins but is truncated)

- Key compile-time gates seen repeatedly:
  - `SQLITE_OMIT_*` (e.g. `FOREIGN_KEY`, `TRIGGER`, `VIEW`, `REINDEX`, `CTE`, `LOAD_EXTENSION`)
  - `SQLITE_ENABLE_*` (e.g. `UPDATE_DELETE_LIMIT`, `WINDOWFUNC`, `MATH_FUNCTIONS`, `PERCENTILE`, `FILESTAT`)
  - Behavior toggles: `SQLITE_CASE_SENSITIVE_LIKE`, `SQLITE_LIKE_DOESNT_MATCH_BLOBS`

### Dependencies
- Heavy coupling to SQLite internals:
  - Parser/AST (`Parse`, `Expr`, `SrcList`, `With`, `Cte`)
  - Schema/catalog (`Table`, `Index`, `Schema`, hash tables)
  - VDBE opcode layer (`sqlite3VdbeAddOp*`, `OP_*` instructions)
  - Storage/pager (`Btree`, `Pager`, `sqlite3_file`, VFS hooks)
- Cross-module expectations:
  - Collation/function registries influence planning and execution semantics.
  - FK/delete/index codegen relies on consistent cursor/register contracts.

### Integration role in the vendored project
- This vendored file is the embedded SQLite engine used by `go-sqlite3`; it is foundational runtime code, not app-specific logic.
- Any behavior in SQL parsing/planning/execution, DDL, constraints, or built-in SQL functions in the consuming project ultimately flows through these routines.

### Risks and sharp edges
- Very high complexity and macro-gated branching; behavior varies significantly by build flags.
- FK deferred-counter model is explicitly documented with known limitations (diagnostic ambiguity, sensitivity to pre-existing violations).
- Delete/index codegen has fragile register/cursor and one-pass optimizations; trigger/FK/view interactions are easy regression points.
- Missing collations can mark indexes `bNoQuery`, altering planner behavior until schema reload.
- Pattern matching (`LIKE/GLOB`) can degrade; guard exists via pattern-length limit.
- Some window/percentile paths trade algorithmic optimality for simplicity (notably inverse/window maintenance costs).

### Study notes
- Read this chunk as “compiler + runtime glue,” not isolated helpers.
- Good trace points:
  - DDL: `sqlite3CreateIndex` → `sqlite3RefillIndex`
  - DML delete: `sqlite3DeleteFrom` → `sqlite3GenerateRowDelete`/`sqlite3GenerateRowIndexDelete`
  - Function resolution: `sqlite3FindFunction` + `matchQuality`
  - Collation resolution: `sqlite3LocateCollSeq` → `sqlite3GetCollSeq`
- Chunk ends mid-`fkScanChildren`; full FK child-scan behavior is incomplete in this excerpt and needs next chunk for full control flow.
