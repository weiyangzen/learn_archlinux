## Chunk `chunk-eb3477f85b53-00037-of-00037` (tail of `sqlite3.c`)

### Purpose
This tail chunk closes out two embedded components in the SQLite amalgamation:

1. **FTS5 internals**:
- Unicode token-category lookup helpers.
- Varint encode/decode helpers used by FTS5 storage/index paths.
- Full **`fts5vocab` virtual table module** (`col`, `row`, `instance`) for inspecting FTS5 term statistics/instances.

2. **`stmt.c` extension**:
- Eponymous virtual table **`sqlite_stmt`** exposing all currently prepared statements and runtime statement-status counters.

It then ends with `sqlite3_sourceid()` and the amalgamation footer.

### Important symbols / configuration
- **Compile guards**
  - `#if !defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS5)` gates FTS5 section.
  - `#if !defined(SQLITE_CORE) || defined(SQLITE_ENABLE_STMTVTAB)` gates stmt virtual table.
  - `#ifndef SQLITE_OMIT_VIRTUALTABLE` disables vtab parts when virtual tables are omitted.
- **FTS5 Unicode/token helpers**
  - `sqlite3Fts5UnicodeCategory()`, `sqlite3Fts5UnicodeAscii()`.
  - Uses compressed tables (`aFts5UnicodeBlock`, `aFts5UnicodeMap`, `aFts5UnicodeData`) and binary search.
- **FTS5 varint helpers**
  - `sqlite3Fts5GetVarint32`, `sqlite3Fts5GetVarint`, `sqlite3Fts5PutVarint`, `fts5PutVarint64`, `sqlite3Fts5GetVarintLen`.
  - Macros: `SLOT_2_0`, `SLOT_4_2_0` for optimized masks.
- **`fts5vocab` vtab core**
  - Types: `Fts5VocabTable`, `Fts5VocabCursor`.
  - Modes: `FTS5_VOCAB_COL`, `FTS5_VOCAB_ROW`, `FTS5_VOCAB_INSTANCE`.
  - Planner bits: `FTS5_VOCAB_TERM_EQ/GE/LE`, `FTS5_VOCAB_COLUSED_MASK`.
  - Module registration: `sqlite3Fts5VocabInit()` via `sqlite3_create_module_v2(...,"fts5vocab",...)`.
- **`sqlite_stmt` vtab**
  - Row carrier: `StmtRow`; vtab/cursor: `stmt_vtab`, `stmt_cursor`.
  - Columns include SQL text + counters (`FULLSCAN_STEP`, `SORT`, `AUTOINDEX`, `VM_STEP`, `REPREPARE`, `RUN`, `MEMUSED`).
  - Registration: `sqlite3StmtVtabInit()` via `sqlite3_create_module(...,"sqlite_stmt",...)`.

### Dependencies
- Heavy dependence on internal SQLite/FTS5 APIs (iterators, poslist parsing, index query, structure refs, module APIs, stmt-status APIs).
- `fts5vocab` depends on FTS5 table config (`nCol`, `eDetail`, column names) and index iterators.
- `sqlite_stmt` depends on prepared-statement enumeration (`sqlite3_next_stmt`) and status reporting (`sqlite3_stmt_status`).

### Integration role
- **`fts5vocab`** is diagnostic/analytics surface for FTS5 indexes (term frequencies, per-column frequencies, raw instances).
- **Varint/unicode helpers** support low-level FTS5 correctness/performance.
- **`sqlite_stmt`** provides runtime introspection of prepared statements, useful for profiling/debugging query behavior in-process.
- Both are compiled into amalgamation and conditionally exposed by build flags.

### Risks / caveats
- `fts5vocab` correctness relies on FTS5 index integrity; code explicitly surfaces `FTS5_CORRUPT` on invalid column/position data.
- Cursor logic is stateful and dense; incorrect reset/iteration ordering can cause subtle EOF/count bugs.
- `fts5vocab` opens with a protective `bBusy` recursion check; recursive/self-referential table definitions still remain an edge case.
- `stmt` vtab snapshots statement list during `xFilter`; large numbers of prepared statements can allocate many `StmtRow` nodes.
- `stmt` stats are point-in-time and not transactional; values can change as statements execute.

### Study notes
- If reviewing behavior, focus first on:
  1. `fts5VocabFilterMethod()` argument decoding and iterator setup.
  2. `fts5VocabNextMethod()` branch differences for `ROW/COL/INSTANCE`.
  3. `fts5VocabColumnMethod()` interpretation of `eDetail` (`FULL`, `COLUMNS`, `NONE`).
- For performance-sensitive reading, inspect varint fast paths (1–3 byte cases) and fallback behavior.
- For extension users, `sqlite_stmt` is read-only introspection with minimal planner logic (`estimatedCost/Rows` fixed).
