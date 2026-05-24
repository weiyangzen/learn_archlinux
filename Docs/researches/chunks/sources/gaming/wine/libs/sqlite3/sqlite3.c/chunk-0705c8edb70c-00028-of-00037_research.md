## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `7077888-7340032`) — FTS3/FTS4 core + aux + expr parser slice

### Purpose
This chunk is the operational core of SQLite FTS3/FTS4 in the amalgamation: virtual table lifecycle, query planning/execution, doclist/poslist encoding and merge logic, MATCH expression parsing/evaluation, module registration, and the `fts4aux` analytics vtab.

### Important symbols / configuration
- Core structs: `Fts3Table`, `Fts3Cursor`, `Fts3Expr`, `Fts3Phrase`, `Fts3MultiSegReader`, `TermSelect`.
- Virtual table entry points in `fts3Module`: `xCreate/xConnect/xBestIndex/xFilter/xNext/xColumn/...` plus savepoint/integrity hooks.
- Key init path: `sqlite3Fts3Init()` registers tokenizers (`simple`, `porter`, optional `unicode61`, `icu`), overloads `snippet/offsets/matchinfo/optimize`, registers `fts3` and `fts4`.
- FTS4 options parsed in `fts3InitVtab()`: `matchinfo`, `prefix`, `compress`, `uncompress`, `order`, `content`, `languageid`, `notindexed`.
- Compile/version guards: `SQLITE_ENABLE_FTS3`, `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_ENABLE_ICU`, `SQLITE_ENABLE_FTS3_PARENTHESIS`, `SQLITE_TEST`, plus runtime gates for `estimatedRows`/`idxFlags`.

### Dependencies and integration role
- Deeply tied to SQLite vtab and SQL APIs (`sqlite3_declare_vtab`, `sqlite3_prepare_v3`, `sqlite3_exec`, `sqlite3_overload_function`, etc.).
- Uses tokenizer module API (`sqlite3_tokenizer_module`) and FTS segment readers/writers from other FTS units.
- `fts4aux` module (`fts3aux_*`) exposes term/doc/occurrence stats by scanning segment doclists.
- Expression parser (`fts3_expr`) feeds execution engine (`fts3Eval*`) used by `xFilter/xNext` for MATCH queries.

### Risks / fragile areas
- Heavy manual varint/doclist parsing and reverse-walking; corruption handling is explicit (`FTS_CORRUPT_VTAB`) but easy to regress.
- Complex memory ownership across many temporary/merged doclists; multiple free/reset paths.
- Deferred-token and incremental-doclist optimizations have subtle correctness/perf tradeoffs, especially with NEAR/OR and `content=...`.
- Planner behavior in `xBestIndex` is nuanced (MATCH usability, docid range/langid constraints, sort consumption) and affects correctness and performance.
- Reentrancy/lock-sensitive paths (`p->bLock`, savepoint flushing, pending terms) are delicate.

### Study notes
- Trace query flow in order: `fts3BestIndexMethod()` → `fts3FilterMethod()` → `fts3EvalStart()/fts3EvalNext()` → `fts3ColumnMethod()`.
- For correctness, focus on doclist primitives (`fts3Poslist*`, `fts3Doclist*`, `fts3EvalNearTest`, deferred token checks).
- For schema/DDL behavior, study `fts3InitVtab()`, `fts3CreateTables()`, `fts3DestroyMethod()`, `fts3RenameMethod()`.
- Chunk ends at start of `fts3_hash.c` (generic hash impl used by tokenizer registry).
