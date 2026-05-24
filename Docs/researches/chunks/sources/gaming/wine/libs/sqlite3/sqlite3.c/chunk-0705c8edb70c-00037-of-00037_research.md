## Chunk Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (end segment)

### Purpose in this chunk
- Finalizes two virtual-table features inside the SQLite amalgamation:
  - `fts5vocab` module internals (FTS5 token/term introspection).
  - `sqlite_stmt` eponymous virtual table (`stmt.c`) exposing prepared-statement runtime stats.
- Ends with library identity export: `sqlite3_sourceid()`.

### Important symbols and configuration
- FTS5 vocab init/registration:
  - `fts5VocabInitVtab()`, `fts5VocabConnectMethod()`, `fts5VocabCreateMethod()`
  - `fts5VocabBestIndexMethod()`, `fts5VocabOpenMethod()`, `fts5VocabFilterMethod()`, `fts5VocabNextMethod()`, `fts5VocabColumnMethod()`
  - `sqlite3Fts5VocabInit()` registers module name `"fts5vocab"` via `sqlite3_create_module_v2`.
- FTS5 vocab query behavior:
  - Recognizes `term` constraints: `=`, `<=/<`, `>=/>`.
  - Encodes plan flags in `idxNum` (`FTS5_VOCAB_TERM_EQ/GE/LE`, plus `colUsed` mask).
  - Consumes `ORDER BY term ASC` (`orderByConsumed=1`).
- FTS5 vocab modes:
  - Schema variants selected by table type (`col`, `row`, `instance`) via `fts5VocabTableType()`.
  - Behavior depends on FTS5 detail level: `FTS5_DETAIL_FULL`, `COLUMNS`, `NONE`.
- Statement vtab (`stmt.c`):
  - Core structs: `StmtRow`, `stmt_vtab`, `stmt_cursor`.
  - Column constants `STMT_COLUMN_*` map to SQL + metrics (`nscan`, `nsort`, `naidx`, `nstep`, `reprep`, `run`, `mem`).
  - Module name: `"sqlite_stmt"` via `sqlite3_create_module`.
- Compile-time guards:
  - FTS5 section under `!SQLITE_CORE || SQLITE_ENABLE_FTS5`.
  - stmt section under `!SQLITE_CORE || SQLITE_ENABLE_STMTVTAB` and not `SQLITE_OMIT_VIRTUALTABLE`.

### Dependencies
- Heavy internal FTS5 APIs: index iteration, structure refs, position-list decoding, flush-to-disk, cursor-id lookup (`sqlite3Fts5*` family).
- SQLite virtual table API: `sqlite3_module` callbacks, `sqlite3_declare_vtab`, planner contract (`sqlite3_index_info`).
- Statement stats APIs: `sqlite3_next_stmt`, `sqlite3_sql`, `sqlite3_stmt_status`, `sqlite3_stmt_busy`, `sqlite3_stmt_readonly`.

### Integration role
- `fts5vocab` provides introspection over an existing FTS5 table, not standalone storage.
- `sqlite_stmt` exposes currently prepared statements for diagnostics/profiling (`SELECT * FROM sqlite_stmt` style usage).
- Both are plugged into the extension/module registration path and compiled into amalgamated `sqlite3.c`.

### Risks / edge cases visible here
- FTS5 recursion guard (`pTab->bBusy`) avoids recursive self-definition during `xOpen`.
- FTS5 corruption checks present (`FTS5_CORRUPT`) when decoded column ids are out of range.
- In `fts5VocabColumnMethod()`, integer outputs are emitted only when `iVal>0`; zero counts may be returned as SQL NULL (intentional or subtle semantic choice to verify).
- `stmtFilter()` builds a full linked-list snapshot of statements each scan; potential memory pressure if many active statements.
- `stmt` metrics stored as `int`; large `sqlite3_stmt_status()` values could truncate in extreme long-running workloads.

### Study notes
- For FTS5 vocab understanding, trace control flow: `xFilter` → `sqlite3Fts5IndexQuery` → `xNext` aggregation logic by `eType`.
- Pay attention to detail-mode branches (`FULL/COLUMNS/NONE`) because returned columns/meaning differ significantly.
- For `sqlite_stmt`, key learning is how an eponymous read-only vtab snapshots runtime engine state with minimal planner logic (`estimatedCost/Rows` fixed).
