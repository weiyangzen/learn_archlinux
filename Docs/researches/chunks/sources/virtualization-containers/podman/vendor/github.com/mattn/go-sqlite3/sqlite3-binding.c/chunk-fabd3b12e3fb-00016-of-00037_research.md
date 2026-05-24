## Chunk Notes: `sqlite3-binding.c` (chunk-fabd3b12e3fb-00016-of-00037)

### Scope in this chunk
This chunk spans multiple SQLite amalgamated subfiles:
- tail/major body of `vdbesort.c` (external sorter, PMA merge, threaded merge)
- full `vdbevtab.c` (bytecode/tables_used virtual tables)
- full `memjournal.c` (in-memory rollback journal with spill-to-disk)
- full `walker.c` (AST walker utilities)
- large middle of `resolve.c` (name resolution and semantic checks)
- beginning/mid `expr.c` (expression affinity/collation/vector/codegen helpers, expr dup/delete/list ops)

---

### 1) `vdbesort.c` (sorting/PMA/merge engine)
**Purpose**
Implements SQLite’s sorter backend: in-memory list collection, spill to PMA temp files, multi-way merge, optional worker-thread acceleration, and row-by-row sorted output.

**Important symbols/config**
- Core types: `VdbeSorter`, `SortSubtask`, `PmaReader`, `PmaWriter`, `MergeEngine`, `IncrMerger`.
- Entry points: `sqlite3VdbeSorterInit`, `sqlite3VdbeSorterWrite`, `sqlite3VdbeSorterRewind`, `sqlite3VdbeSorterNext`, `sqlite3VdbeSorterRowkey`, `sqlite3VdbeSorterCompare`, reset/close.
- Optimized comparators: `vdbeSorterCompareInt`, `vdbeSorterCompareText`, generic `vdbeSorterCompare`.
- Compile/runtime knobs: `SQLITE_MAX_WORKER_THREADS`, `SQLITE_MAX_MMAP_SIZE`, `SORTER_MAX_MERGE_COUNT`, `db->nMaxSorterMmap`, `SQLITE_CONFIG_SMALL_MALLOC`.

**Dependencies**
- VFS/file APIs (`sqlite3OsOpenMalloc`, `Read/Write/Fetch/Unfetch`, file control hints).
- Thread APIs (`sqlite3ThreadCreate/Join`) when enabled.
- VDBE record unpack/compare helpers (`sqlite3VdbeRecordUnpack/Compare`).

**Integration role**
Critical path for `ORDER BY`, index creation sorting, and uniqueness checks (`OP_SorterCompare` path).

**Risks**
- Complex dual paths (mmap vs buffered I/O; single-thread vs multi-thread) increase edge-case surface.
- Thread join/swap sequencing (`vdbeIncrSwap`, join-all) is correctness-sensitive.
- Heavy reliance on cached unpacked records and flag invariants can hide subtle comparison/order bugs.

---

### 2) `vdbevtab.c` (bytecode introspection virtual tables)
**Purpose**
Exposes prepared-statement internals as virtual tables/functions: `bytecode()` and `tables_used()`.

**Important symbols/config**
- Module methods: `bytecodevtabConnect/Open/Filter/Next/Column/BestIndex/...`.
- Registration: `sqlite3VdbeBytecodeVtabInit`.
- Guards: `SQLITE_ENABLE_BYTECODE_VTAB`, `!SQLITE_OMIT_VIRTUALTABLE`.
- Optional columns gated by `SQLITE_ENABLE_STMT_SCANSTATUS`.

**Dependencies**
Uses internal VDBE inspection APIs (`sqlite3VdbeNextOpcode`, `sqlite3VdbeDisplayP4`, opcode metadata, schema hashes).

**Integration role**
Debug/analysis tooling surface; not core query execution path but tightly coupled to internal opcode structures.

**Risks**
- Accepts either SQL text or `stmt-pointer`; statement lifetime/ownership (`needFinalize`) must be correct.
- `tables_used` resolution scans schema hash tables; accuracy tied to opcode metadata and schema state.

---

### 3) `memjournal.c` (in-memory journal)
**Purpose**
Implements `sqlite3_file` journal backend that keeps data in heap chunks and optionally spills to disk.

**Important symbols/config**
- Types: `MemJournal`, `FileChunk`, `FilePoint`.
- Ops: `memjrnlRead/Write/Truncate/Close/FileSize`, spill via `memjrnlCreateFile`.
- Public wrappers: `sqlite3JournalOpen`, `sqlite3MemJournalOpen`, `sqlite3JournalCreate`, `sqlite3JournalIsInMemory`, `sqlite3JournalSize`.
- Knobs: `nSpill`, `MEMJOURNAL_DFLT_FILECHUNKSIZE`, `SQLITE_ENABLE_ATOMIC_WRITE`, `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`.

**Dependencies**
VFS open/write/close methods for spill path; otherwise heap-only chunk list management.

**Integration role**
Transaction rollback journaling for `:memory:` and memory journal mode; performance optimization for small statement journals.

**Risks**
- Spill transition must be lossless (`memjrnlCreateFile` rollback path restores in-memory state on failure).
- Chunk cursor arithmetic/readpoint caching is subtle and easy to regress.

---

### 4) `walker.c` (AST traversal)
**Purpose**
Generic walker framework for expression/select trees with callback-driven traversal control.

**Important symbols**
- `sqlite3WalkExprNN`, `sqlite3WalkExprList`, `sqlite3WalkSelect`, `sqlite3WalkSelectExpr`, `sqlite3WalkSelectFrom`.
- No-op helpers and depth tracking callbacks (`sqlite3WalkerDepthIncrease/Decrease`).
- Window-specific traversal guarded by `!SQLITE_OMIT_WINDOWFUNC`.

**Integration role**
Foundation utility used by resolver and other semantic/transform passes.

**Risks**
- Callback contract (`WRC_Continue/Prune/Abort`) must be respected to avoid partial traversal bugs.
- Deep recursion paths interact with expression-depth constraints elsewhere.

---

### 5) `resolve.c` (name/function resolution, semantic validation)
**Purpose**
Resolves identifiers to table/column/register references, validates function usage, handles aliases, ORDER/GROUP BY mapping, and correlated subquery tracking.

**Important symbols/config**
- Name resolution core: `lookupName`, `resolveAlias`, `resolveExprStep`, `resolveSelectStep`.
- Public APIs: `sqlite3ResolveExprNames`, `sqlite3ResolveExprListNames`, `sqlite3ResolveSelectNames`, `sqlite3ResolveSelfReference`.
- Behavior gates: DQS flags (`SQLITE_DqsDDL/DML`), many `NC_*` flags, trigger/upsert handling, rowid/view/rename conditionals.

**Dependencies**
Parser context (`Parse`, `NameContext`), schema metadata, auth checks, function registry, walker.

**Integration role**
Mandatory semantic phase before planning/codegen; establishes column bindings and aggregate/window legality.

**Risks**
- Extremely branch-heavy logic around JOIN/USING/FULL JOIN, aliases, trigger/upsert pseudo-tables.
- Legacy compatibility behavior (double-quoted string fallback) can mask user errors by design.

---

### 6) `expr.c` (early/mid expression utilities in this chunk)
**Purpose**
Provides expression typing/affinity/collation logic, vector comparison codegen, expression construction/duplication/deletion, and expression-list growth helpers.

**Important symbols/config**
- Affinity/collation: `sqlite3ExprAffinity`, `sqlite3ExprCollSeq`, `sqlite3CompareAffinity`.
- Vector/codegen: `codeVectorCompare`, `sqlite3ExprVectorSize`, `sqlite3ExprForVectorField`.
- Lifecycle: `sqlite3ExprAlloc/PExpr/Delete/Dup`, `sqlite3ExprListAppend*`.
- Limits: `SQLITE_MAX_EXPR_DEPTH` enforcement (`sqlite3ExprCheckHeight`), plus OMIT guards for subquery/window/CTE.

**Dependencies**
VDBE opcode emission, parser allocator, AST node flags (`EP_*` invariants).

**Integration role**
Shared low-level substrate for resolver, planner, and bytecode generation.

**Risks**
- Ownership/aliasing rules in dup/delete for `TK_SELECT_COLUMN` are subtle.
- Flag-driven structure reduction (`EP_Reduced`, `EP_TokenOnly`) is performance-critical but correctness-sensitive.

---

### Study notes
- Follow sorter lifecycle end-to-end: `SorterInit -> Write -> FlushPMA -> SetupMerge -> Rewind/Next`.
- Track `NC_*` and `EP_*` flags as first-class state machines in resolver/expr code.
- For debugging behavior differences, check compile-time feature guards first (`OMIT_*`, `ENABLE_*`, thread/mmap limits).
