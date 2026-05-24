## CHUNK: `sqlite3-binding.c` (tail region, FTS5 + stmt vtab + amalgamation epilogue)

### Purpose
This chunk contains three functional areas near the end of the SQLite amalgamation embedded in `go-sqlite3`:

1. FTS5 Unicode/varint helpers used by FTS5 indexing internals.
2. `fts5vocab` virtual table implementation (introspection over an existing FTS5 index).
3. `sqlite_stmt` virtual table implementation (introspection over prepared statements), followed by `sqlite3_sourceid()` and amalgamation end guards.

### Important Symbols / Configuration
- Unicode/token helpers:
  - `sqlite3Fts5UnicodeCategory()`, `sqlite3Fts5UnicodeAscii()`
  - Uses generated tables (`aFts5UnicodeBlock`, `aFts5UnicodeMap`, `aFts5UnicodeData`) for category lookup and ASCII token classification.
- Varint codec:
  - `sqlite3Fts5GetVarint32()`, `sqlite3Fts5GetVarint()`, `fts5PutVarint64()`, `sqlite3Fts5PutVarint()`, `sqlite3Fts5GetVarintLen()`
  - Macros: `SLOT_2_0`, `SLOT_4_2_0`, `FTS5_NOINLINE`.
- `fts5vocab` vtab:
  - Types: `Fts5VocabTable`, `Fts5VocabCursor`
  - Modes: `FTS5_VOCAB_COL`, `FTS5_VOCAB_ROW`, `FTS5_VOCAB_INSTANCE`
  - Planner flags: `FTS5_VOCAB_TERM_EQ/GE/LE`, `FTS5_VOCAB_COLUSED_MASK`
  - Main entry: `sqlite3Fts5VocabInit()` registers module name `"fts5vocab"`.
- `stmt` vtab:
  - Types: `StmtRow`, `stmt_vtab`, `stmt_cursor`
  - Columns: SQL text plus stmt-status metrics (`FULLSCAN_STEP`, `SORT`, `AUTOINDEX`, `VM_STEP`, `REPREPARE`, `RUN`, `MEMUSED`)
  - Registration: `sqlite3StmtVtabInit()` exposes module `"sqlite_stmt"` (extension init via `sqlite3_stmt_init` when not core build).
- Build guards:
  - FTS5 code gated by `!defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS5)`
  - stmt vtab gated by `!defined(SQLITE_CORE) || defined(SQLITE_ENABLE_STMTVTAB)` and `!SQLITE_OMIT_VIRTUALTABLE`.

### Dependencies
- Internal SQLite/FTS5 APIs: `sqlite3Fts5IndexQuery`, `sqlite3Fts5Iter*`, `sqlite3Fts5StructureRef/Test/Release`, `sqlite3Fts5FlushToDisk`, `sqlite3Fts5TableFromCsrid`, poslist decoders.
- SQLite vtab API lifecycle: `xConnect/xCreate/xBestIndex/xOpen/xFilter/xNext/xColumn/xRowid/xEof/xClose`.
- Standard SQLite memory and stmt APIs: `sqlite3_malloc64/free`, `sqlite3_prepare_v2`, `sqlite3_next_stmt`, `sqlite3_stmt_status`, `sqlite3_sql`.

### Integration Role
- `fts5vocab` provides SQL-visible introspection of term/document statistics from FTS5 indexes, used for analysis/debugging/search diagnostics.
- `sqlite_stmt` provides runtime visibility into active prepared statements and execution counters, useful for profiling and observability.
- Both modules are optional features wired into the amalgamated library and activated by compile-time flags.

### Risks / Edge Cases
- FTS5 cursor logic is stateful and dense; incorrect iterator/structure lifetime handling would risk stale reads or corruption signaling (`FTS5_CORRUPT`).
- `fts5vocab` recursion guard (`bBusy`) prevents recursive self-reference; misuse around this path can surface “recursive definition” errors.
- `term <=` bound uses copied raw text bytes; binary/text collation assumptions are bytewise (`memcmp`) in this path.
- Varint routines are performance-optimized and branch-heavy; subtle bugs here would affect index encoding/decoding correctness broadly.
- `sqlite_stmt` snapshots current prepared statements into heap rows on filter; memory usage scales with statement count and SQL text length.

### Study Notes
- Good call-flow to trace: `fts5VocabFilterMethod()` -> `fts5VocabNextMethod()` -> `fts5VocabColumnMethod()`.
- For FTS5 behavior, compare handling across `FTS5_DETAIL_FULL`, `FTS5_DETAIL_COLUMNS`, `FTS5_DETAIL_NONE`.
- For performance understanding, inspect why 1/2/3-byte varint cases are manually unrolled and larger cases delegated.
- This is amalgamated vendor code; prefer upstream SQLite diffs for semantic changes rather than local edits.
