## CHUNK Notes — `sqlite3-binding.c` (chunk `...00037-of-00037`)

### Purpose
This final chunk closes the SQLite amalgamation and includes three main areas:
1. Tail of generated FTS5 Unicode classification tables and lookup helpers.
2. FTS5 varint encode/decode utilities plus the `fts5vocab` virtual table implementation.
3. `stmt.c` eponymous virtual table (`sqlite_stmt`) exposing prepared-statement metadata.

### Important symbols and configuration
- Unicode/FTS5:
  - `sqlite3Fts5UnicodeCategory()`: binary-searches compressed tables (`aFts5UnicodeBlock`, `aFts5UnicodeMap`, `aFts5UnicodeData`) to classify codepoints.
  - `sqlite3Fts5UnicodeAscii()`: precomputes ASCII token-character map.
- Varint routines:
  - `sqlite3Fts5GetVarint32()`, `sqlite3Fts5GetVarint()`, `sqlite3Fts5PutVarint()`, `fts5PutVarint64()`, `sqlite3Fts5GetVarintLen()`.
  - Tuned/unrolled fast paths for 1–3 byte cases; constants `SLOT_2_0`, `SLOT_4_2_0`.
- FTS5 vocab vtab:
  - Types: `FTS5_VOCAB_COL`, `FTS5_VOCAB_ROW`, `FTS5_VOCAB_INSTANCE`.
  - Planner flags: `FTS5_VOCAB_TERM_EQ/GE/LE`, plus `FTS5_VOCAB_COLUSED_MASK`.
  - Core methods: `fts5VocabBestIndexMethod`, `fts5VocabFilterMethod`, `fts5VocabNextMethod`, `fts5VocabColumnMethod`.
  - Registration: `sqlite3Fts5VocabInit()` via `sqlite3_create_module_v2(..., "fts5vocab", ...)`.
- Statement vtab (`stmt.c`):
  - Columns include SQL text plus counters from `sqlite3_stmt_status()` (`FULLSCAN_STEP`, `SORT`, `AUTOINDEX`, `VM_STEP`, `REPREPARE`, `RUN`, `MEMUSED`).
  - Registration: `sqlite3StmtVtabInit()` as module `"sqlite_stmt"`.
  - Extension entrypoint: `sqlite3_stmt_init(...)` when built as loadable extension.
- Compile-time gates:
  - `SQLITE_ENABLE_FTS5`, `SQLITE_ENABLE_STMTVTAB`, `SQLITE_OMIT_VIRTUALTABLE`, `SQLITE_CORE`, `USE_LIBSQLITE3`, and optional `SQLITE_NOINLINE`.

### Dependencies
- Deeply coupled to SQLite internal FTS5/index APIs:
  - `sqlite3Fts5IndexQuery`, `sqlite3Fts5IterNextScan`, `sqlite3Fts5PoslistNext64`, `sqlite3Fts5StructureRef/Test/Release`, `sqlite3Fts5FlushToDisk`, etc.
- Uses virtual-table API contracts (`sqlite3_module`, xBestIndex/xFilter/xNext/xColumn).
- `stmt.c` relies on statement introspection APIs: `sqlite3_next_stmt`, `sqlite3_sql`, `sqlite3_stmt_status`, `sqlite3_stmt_busy`, `sqlite3_stmt_readonly`.

### Integration role
- Provides FTS5 vocabulary introspection (`fts5vocab`) used for term/document/instance analytics against existing FTS5 indexes.
- Provides runtime observability of prepared statements (`sqlite_stmt`) for diagnostics/profiling.
- Ends by exporting `sqlite3_sourceid()` and closing amalgamation guards.

### Risks and edge cases
- Varint code is highly optimized bit-manipulation logic; fragile to local edits.
- `fts5vocab` correctness depends on `eDetail` mode (`FULL/COLUMNS/NONE`) and careful poslist decoding.
- Manual memory lifecycle in cursors (`zLeTerm`, iterators, buffers, linked rows) is error-prone if modified.
- `fts5VocabOpenMethod()` recursion guard (`bBusy`) prevents self-reference loops; regressions here could deadlock/fail unexpectedly.
- Corruption checks (`FTS5_CORRUPT`) appear in column/position decoding paths; malformed index data can terminate scans.

### Study notes
- `idxNum` encoding is worth tracing: lower bits carry `colUsed`, higher bits encode term constraints.
- For `FTS5_VOCAB_ROW`, `cnt` computation is skipped unless requested (`colUsed` optimization).
- `instance` table behavior differs materially when `eDetail==FTS5_DETAIL_NONE` (no position-level output).
- This is vendor amalgamated code; safest maintenance pattern is upstream sync, not local refactor.
