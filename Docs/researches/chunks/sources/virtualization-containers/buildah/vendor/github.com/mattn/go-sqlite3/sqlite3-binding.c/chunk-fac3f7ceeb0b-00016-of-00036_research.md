## Chunk `chunk-fac3f7ceeb0b-00016-of-00036` Notes (`sqlite3-binding.c`)

### Scope and purpose
This chunk spans multiple SQLite amalgamated modules and covers critical runtime internals:
- External sorter merge-tree setup/execution (`vdbesort.c` tail).
- Bytecode inspection virtual tables (`vdbevtab.c`).
- In-memory/spillable rollback journal (`memjournal.c`).
- Generic AST walker (`walker.c`).
- Name resolution and semantic checks (`resolve.c`).
- Expression typing/collation/duplication/const-analysis/codegen helpers (`expr.c`, partial).

### Important symbols and configuration
- `SQLITE_MAX_WORKER_THREADS`: gates threaded incremental merge paths (`INCRINIT_NORMAL/TASK/ROOT`, background init routines).
- Sorter internals: `IncrMerger`, `MergeEngine`, `PmaReader`, `vdbeSorterSetupMerge`, `sqlite3VdbeSorterRewind/Next/Rowkey/Compare`.
- `SQLITE_ENABLE_BYTECODE_VTAB` and optional `SQLITE_ENABLE_STMT_SCANSTATUS`: enables `bytecode()` / `tables_used()` vtabs and `nexec`/`ncycle` columns.
- Journal behavior: `sqlite3JournalOpen(..., nSpill)` controls memory-only vs spill-to-disk journal implementation.
- Resolver/walker flags: `NC_*`, `EP_*`, `SF_*`, `TK_*` drive SQL semantics (name binding, aggregate/window legality, alias rewriting, correlated subquery tracking).
- Expr depth guard: `SQLITE_MAX_EXPR_DEPTH` and `sqlite3ExprCheckHeight`.

### Dependencies and integration role
- Integrates deeply with VDBE execution (`sqlite3Vdbe*`, opcodes, `Parse`, `Select`, `Expr`, `NameContext`).
- Depends on schema/catalog objects (`Table`, `Index`, `Schema`, `SrcList`) for resolution and optimizer metadata (`colUsed`, rowid handling, join-side constraints).
- Journal layer bridges VFS APIs (`sqlite3OsOpen/Write/Close`) with transient memory buffering.
- Sorter code bridges temp files, PMA readers, and optional worker threads for large ORDER BY / index builds.
- `bytecode` vtab exposes internal compiled statement op array (`Op`) for introspection/debug tooling.

### Risks and edge cases visible in this chunk
- Threading hazards are explicitly handled but complex: `INCRINIT_TASK` avoids self-join deadlocks; incorrect task/thread assignment would be fragile.
- Memory ownership is intricate (`exprDup`, deferred delete, `TK_SELECT_COLUMN` shared ownership patterns); easy source of leaks/UAF in modifications.
- Name resolution contains many legacy/compat paths (double-quoted string fallback, alias-in-WHERE extension); behavior can surprise users and affect diagnostics.
- FULL/RIGHT/LEFT join name matching logic and `USING` ambiguity handling is subtle; regressions here can silently change query semantics.
- `memjrnlCreateFile` rollback logic restores in-memory state on spill failure, but partial I/O failure paths are high-risk for correctness.
- Virtual table `bytecodevtabFilter` accepts SQL text or stmt-pointer; misuse/error reporting path is explicit but potentially security-sensitive in embedding contexts.

### Study notes
- Read sorter flow in order: `sqlite3VdbeSorterRewind` -> `vdbeSorterSetupMerge` -> merge-tree init (`vdbePmaReaderIncr*`) -> `sqlite3VdbeSorterNext`.
- For semantic behavior, follow `resolveExprStep()` + `lookupName()` with `walker.c` traversal rules; this is core for SQL name binding and aggregate/window legality.
- `expr.c` here is foundational utility code used by planner and codegen; changes ripple widely.
- Chunk ends mid-`sqlite3FindInIndex()` logic (IN-operator optimization), so index-selection rules are only partially visible in this slice.
