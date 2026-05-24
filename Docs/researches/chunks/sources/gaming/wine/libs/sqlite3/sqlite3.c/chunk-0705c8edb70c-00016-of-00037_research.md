## Chunk Notes: `sqlite3.c` (amalgamated slice, sorter → expr)

This chunk spans the tail/head of several embedded SQLite source modules inside the amalgamation. It is not one single subsystem; it transitions across sorter execution, virtual-table introspection, journaling, AST walking, name resolution, and expression utilities.

### 1) `vdbesort.c` (external sorter, PMA, merge tree, threading)
- **Purpose**: Implements VDBE sorter pipeline: in-memory record accumulation, spill to PMA temp files, k-way merge (including incremental merge trees), row iteration APIs.
- **Key symbols**:
  - Readers/writers: `PmaReader`, `PmaWriter`, `vdbePmaReader*`, `vdbePmaWrite*`
  - Sort core: `sqlite3VdbeSorterInit/Write/Rewind/Next/Rowkey/Compare/Reset/Close`
  - Merge: `MergeEngine`, `IncrMerger`, `vdbeMergeEngine*`, `vdbeIncr*`
  - Threading hooks (guarded): `vdbeSorterCreateThread`, `vdbeSorterJoinThread`, `vdbeSorterFlushThread`
- **Config/flags**:
  - `SQLITE_MAX_WORKER_THREADS`, `SORTER_MAX_MERGE_COUNT`
  - `SQLITE_MAX_MMAP_SIZE`, `db->nMaxSorterMmap`
  - `KEYINFO_ORDER_BIGNULL`, sort flags/collation assumptions
- **Dependencies**:
  - VFS I/O (`sqlite3OsRead/Write/Fetch/Unfetch/OpenMalloc`)
  - VDBE record codecs (`sqlite3VdbeRecordUnpack/Compare`)
  - Btree page size and db cache limits.
- **Integration role**: Backend for `OP_Sorter*` opcodes and index-build sort paths; supports stable-sort optimization for some single-threaded CREATE INDEX cases (`nField` override).
- **Risks / tricky parts**:
  - Thread coordination and ownership of per-task buffers/files.
  - EOF/offset correctness in incremental refill/swap.
  - Optimized compare fast paths (`TEXT`/`INTEGER`) rely on record encoding invariants.
  - Memory mode switching (`list.aMemory` vs per-node alloc) is subtle.

### 2) `vdbevtab.c` (`bytecode()` / `tables_used()` virtual tables)
- **Purpose**: Optional introspection virtual tables exposing prepared-statement opcodes and referenced tables/indexes.
- **Key symbols**:
  - Vtab/cursor: `bytecodevtab`, `bytecodevtab_cursor`
  - Methods: `bytecodevtabConnect/Open/Filter/Next/Column/BestIndex`
  - Init: `sqlite3VdbeBytecodeVtabInit`
- **Config**:
  - Enabled by `SQLITE_ENABLE_BYTECODE_VTAB` and not `SQLITE_OMIT_VIRTUALTABLE`
  - Optional scan stats columns depend on `SQLITE_ENABLE_STMT_SCANSTATUS`.
- **Dependencies**:
  - VDBE internals (`sqlite3VdbeNextOpcode`, opcode metadata, p4 rendering).
  - Schema hash tables for `tables_used()` mapping root-page to table/index.
- **Integration role**: Diagnostics/debug tooling surface over existing compiled statements.
- **Risk**: API is tightly coupled to internal VDBE structures and compile-time options.

### 3) `memjournal.c` (in-memory rollback journal with spill-to-disk)
- **Purpose**: `sqlite3_file` implementation that stores journal data in linked memory chunks; optionally spills to real VFS file.
- **Key symbols**:
  - Data structs: `MemJournal`, `FileChunk`, `FilePoint`
  - I/O methods: `memjrnlRead/Write/Truncate/FileSize/Close`
  - Spill switch: `memjrnlCreateFile`
  - Public entry points: `sqlite3JournalOpen`, `sqlite3MemJournalOpen`, `sqlite3JournalCreate`, `sqlite3JournalIsInMemory`
- **Config**:
  - `nSpill`: 0 => always disk, <0 => always memory, >0 => memory then spill threshold.
  - Atomic-write related paths guarded by `SQLITE_ENABLE_ATOMIC_WRITE` / `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`.
- **Dependencies**: VFS `sqlite3OsOpen/Write/Close` when spilling.
- **Integration role**: Transaction/statement journal backend, especially for `:memory:` DBs and small temp journals.
- **Risks**:
  - Append/truncate assumptions with special first-28-byte overwrite exception.
  - Correctness during spill failure recovery (restoring in-memory state).

### 4) `walker.c` (AST traversal framework)
- **Purpose**: Generic parse-tree traversal for expressions/selects/window clauses with callback control (`WRC_Continue/Prune/Abort`).
- **Key symbols**:
  - Walkers: `sqlite3WalkExprNN`, `sqlite3WalkExprList`, `sqlite3WalkSelect`, `sqlite3WalkSelectExpr/From`
  - Utilities: depth tracking callbacks, no-op callbacks.
- **Config**: Window traversal guarded by `SQLITE_OMIT_WINDOWFUNC`.
- **Integration role**: Shared infrastructure used by resolver, rewrite, analysis, and validation passes.
- **Risk**: Callback contracts must be respected; wrong prune/abort behavior can silently skip semantic checks.

### 5) `resolve.c` (name resolution + semantic checks)
- **Purpose**: Resolves identifiers to columns/tables/registers; validates function usage, aggregates/windows, ORDER/GROUP BY binding, trigger/upsert pseudo-tables.
- **Key symbols**:
  - Core resolver: `lookupName`, `resolveExprStep`, `resolveSelectStep`
  - Public APIs: `sqlite3ResolveExprNames`, `sqlite3ResolveExprListNames`, `sqlite3ResolveSelectNames`, `sqlite3ResolveSelfReference`
  - ORDER/GROUP helpers: `resolveOrderGroupBy`, `resolveCompoundOrderBy`
- **Important behaviors**:
  - Handles aliases (`resolveAlias`), rowid logic, FULL JOIN USING coalesce synthesis.
  - Supports legacy double-quoted-string fallback when enabled.
  - Enforces context restrictions (`NC_*` flags) for CHECK/index expr/generated columns.
- **Dependencies**:
  - Walker framework, schema/src metadata, function registry/auth hooks.
- **Risks**:
  - Many edge-case branches (nested FROM, RIGHT/FULL join ambiguity, trigger/RETURNING/upsert contexts).
  - Backward-compatibility behavior (double-quoted strings) can hide typos.

### 6) `expr.c` (expression typing/collation/duplication/codegen helpers, partial)
- **Purpose (seen portion)**: Expression affinity/type inference, collation derivation, vector expression handling, compare codegen helpers, expression tree allocation/dup/free infrastructure.
- **Key symbols**:
  - Typing/collation: `sqlite3ExprAffinity`, `sqlite3ExprDataType`, `sqlite3ExprCollSeq*`, `sqlite3CompareAffinity`
  - Vector compare helpers: `sqlite3ExprVectorSize`, `sqlite3VectorFieldSubexpr`, `codeVectorCompare`
  - Memory/dup: `sqlite3ExprAlloc`, `sqlite3PExpr`, `sqlite3ExprDup`, `sqlite3ExprDeleteNN`
- **Config**:
  - Expression depth checks under `SQLITE_MAX_EXPR_DEPTH`.
  - Optional window/CTE/subquery sections behind corresponding `SQLITE_OMIT_*` flags.
- **Integration role**: Central expression layer consumed by parser, resolver, planner, and VDBE codegen.
- **Risks**:
  - Complex ownership/lifetime rules (reduced/full expr formats, shared/select-column nodes).
  - Subtle flag invariants (`EP_*`) and special-case node semantics.

## Study Notes
1. Track control flow from `sqlite3VdbeSorterWrite()` → `...Rewind()` → `...Next()` to understand runtime sorting behavior.
2. For semantic analysis, read `resolveExprStep()` with `NC_*` flags table side-by-side.
3. For memory safety comprehension, follow `sqlite3ExprDup()` + `sqlite3ExprDeleteNN()` invariants and `TK_SELECT_COLUMN` exceptions.

