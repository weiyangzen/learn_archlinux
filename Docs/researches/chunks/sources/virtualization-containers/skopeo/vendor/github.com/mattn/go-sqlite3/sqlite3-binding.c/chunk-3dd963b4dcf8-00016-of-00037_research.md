## Chunk Notes: `sqlite3-binding.c` (chunk-3dd963b4dcf8-00016-of-00037)

This chunk is part of SQLite’s amalgamation and spans the end of `vdbesort.c`, all of `vdbevtab.c`, `memjournal.c`, `walker.c`, large parts of `resolve.c`, and start of `expr.c`.

### 1) Sorter/PMA pipeline (`vdbesort.c` tail)
- **Purpose:** External sort implementation for VDBE: in-memory record accumulation, flush to PMA temp files, multi-way merge, incremental merge, and row iteration.
- **Key symbols:** `PmaReader`, `PmaWriter`, `MergeEngine`, `IncrMerger`, `VdbeSorter`, `SortSubtask`, `sqlite3VdbeSorterInit/Write/Rewind/Next/Rowkey/Compare/Reset/Close`.
- **Config gates:** `SQLITE_MAX_WORKER_THREADS`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_MAX_PMASZ`, `SQLITE_CONFIG_SMALL_MALLOC`, `SORTER_MAX_MERGE_COUNT`.
- **Dependencies:** VFS/file APIs (`sqlite3OsOpen/Read/Write/Fetch/Unfetch`), varint codecs, record unpack/compare (`sqlite3VdbeRecordUnpack/Compare`), threading (`sqlite3ThreadCreate/Join`), B-tree page size.
- **Integration role:** Core execution path for `ORDER BY`, temp indexes, and unique index build validation (`OP_SorterCompare` path).
- **Risks:** Complex thread/file handoff, subtle EOF/swap logic in incremental merges, memory-map fallback correctness, and comparator specialization assumptions (`TEXT BINARY`, integer serial types).

### 2) Bytecode inspection virtual tables (`vdbevtab.c`)
- **Purpose:** Implements `bytecode()` and `tables_used()` virtual tables for introspection of prepared statements.
- **Key symbols:** `bytecodevtab`, `bytecodevtab_cursor`, module callbacks (`xConnect/xBestIndex/xFilter/xNext/xColumn`), `sqlite3VdbeBytecodeVtabInit`.
- **Config gates:** `SQLITE_ENABLE_BYTECODE_VTAB`, `SQLITE_OMIT_VIRTUALTABLE`, optional `SQLITE_ENABLE_STMT_SCANSTATUS`.
- **Dependencies:** VDBE internals (`sqlite3VdbeNextOpcode`, opcode metadata, schema hash tables for table/index lookup).
- **Integration role:** Diagnostic/debug surface, not core query execution.
- **Risks:** Tight coupling to VDBE internal representation and schema internals; feature availability is compile-time dependent.

### 3) In-memory journal (`memjournal.c`)
- **Purpose:** Journal backend that buffers rollback journal data in memory and optionally spills to disk.
- **Key symbols:** `MemJournal`, `FileChunk`, `FilePoint`, `memjrnlRead/Write/Truncate/CreateFile`, `sqlite3JournalOpen`, `sqlite3JournalCreate`, `sqlite3JournalIsInMemory`.
- **Config behavior:** `nSpill==0` uses real VFS file immediately; `nSpill<0` always memory; `nSpill>0` memory-then-spill.
- **Dependencies:** VFS I/O methods, chunked linked-list buffering.
- **Integration role:** Used by `:memory:` DBs, `journal_mode=MEMORY`, statement journals, and atomic write flows.
- **Risks:** Read/write offset bookkeeping over chunk list, spill transition correctness, and truncate behavior under append-only assumptions.

### 4) AST walker utilities (`walker.c`)
- **Purpose:** Generic traversal framework for `Expr`/`Select` trees with callback-controlled pruning/abort.
- **Key symbols:** `sqlite3WalkExpr/ExprNN`, `sqlite3WalkExprList`, `sqlite3WalkSelect`, `sqlite3WalkSelectExpr/From`, `WRC_Continue/Prune/Abort`.
- **Config gates:** window-function traversal under `!SQLITE_OMIT_WINDOWFUNC`.
- **Dependencies:** Parser tree structures (`Expr`, `Select`, `Window`, `SrcList`).
- **Integration role:** Shared infrastructure used by resolver, analysis, rewrite, and validation passes.
- **Risks:** Callback contracts are strict; misuse of return codes can silently skip needed traversal.

### 5) Name resolution and semantic checks (`resolve.c`)
- **Purpose:** Resolve identifiers to columns/tables/registers, enforce context rules, validate functions/aggregates/windows, resolve `ORDER BY`/`GROUP BY`.
- **Key symbols:** `lookupName`, `resolveExprStep`, `resolveSelectStep`, `sqlite3ResolveExprNames`, `sqlite3ResolveSelectNames`, `resolveAlias`, `resolveCompoundOrderBy`.
- **Notable behaviors:** alias-in-WHERE compatibility extension, FULL JOIN `USING` coalesce handling, trigger `old/new`, UPSERT `excluded`, double-quoted string fallback policy.
- **Config gates:** many (`SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_UPSERT`, `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_ENABLE_UNKNOWN_SQL_FUNCTION`, etc.).
- **Dependencies:** walker framework, schema/source lists, function registry/auth hooks, window subsystem.
- **Integration role:** Critical semantic phase before planning/codegen.
- **Risks:** High-complexity ambiguity handling, legacy compatibility quirks (double-quoted identifiers as strings), and context-flag interactions (`NC_*`) that can change legality of syntax.

### 6) Expression core (start of `expr.c`)
- **Purpose:** Expression metadata and constructors/duplication/deletion utilities; affinity/collation/type inference; vector comparison codegen support.
- **Key symbols:** `sqlite3ExprAffinity`, `sqlite3ExprDataType`, `sqlite3ExprCollSeq`, `sqlite3ExprAlloc/PExpr/ExprDup/ExprDelete`, vector helpers, function expression builders.
- **Dependencies:** parser, VDBE codegen, collation registry, select/expr list duplication paths.
- **Integration role:** Foundation layer used everywhere from parsing through bytecode generation.
- **Risks:** Memory ownership and reduced-expression duplication paths are subtle; vector/subquery handling requires careful register/lifetime discipline.

### Study Notes
- Track lifecycle end-to-end for sorter: `Write -> FlushPMA -> Rewind -> SetupMerge -> Next`.
- Map `NC_*` flags in resolver to exact prohibitions (`CHECK`, partial index, generated columns, etc.).
- For debugging behavior differences, always check compile-time gates first (`SQLITE_MAX_WORKER_THREADS`, `SQLITE_ENABLE_BYTECODE_VTAB`, `SQLITE_OMIT_*`).
