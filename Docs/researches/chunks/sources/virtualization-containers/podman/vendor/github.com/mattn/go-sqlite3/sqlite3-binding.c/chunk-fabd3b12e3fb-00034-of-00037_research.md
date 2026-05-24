## CHUNK Notes — `sqlite3-binding.c` (FTS5 core/parser/aux/index internals)

### Purpose in this chunk
This slice is a major FTS5 internals block inside SQLite amalgamation. It wires together:
- Cross-module FTS5 interfaces (`storage`, `expr`, `aux`, `tokenizer`, `vocab`, Unicode helpers).
- Lemon-generated MATCH parser tables/runtime (`fts5parse.y` output).
- Built-in FTS5 auxiliary functions (`highlight`, `snippet`, `bm25`, `fts5_get_locale`).
- FTS5 utility primitives (buffer growth, varint/poslist encoding, termset/hash helpers).
- FTS5 config parsing/validation for virtual table options and runtime config keys.
- Expression tree build/eval engine (`AND/OR/NOT`, phrase/NEAR, colsets, token/synonym handling).
- In-memory token→doclist hash and on-disk `%_data` index format documentation/constants.

### Important symbols and configuration
- Parser/token constants: `FTS5_OR/AND/NOT/...`, Lemon tables (`fts5yy_action`, `fts5yy_lookahead`, rules).
- Parser controls: `fts5YYSTACKDEPTH` (fixed 100), `fts5YYNOERRORRECOVERY=1`, explicit stack overflow error.
- Aux function registration: `sqlite3Fts5AuxInit()` creates `snippet`, `highlight`, `bm25`, `fts5_get_locale`.
- Ranking internals: `Fts5Bm25Data` caches `avgdl`, per-phrase `IDF`; BM25 constants `k1=1.2`, `b=0.75`.
- Config defaults/limits: `FTS5_DEFAULT_PAGE_SIZE`, merge defaults, `FTS5_MAX_PAGE_SIZE`, delete-merge default.
- Special option parsing: `prefix`, `tokenize`, `content`, `content_rowid`, `detail`, `columnsize`, `locale`, `tokendata`, `contentless_*`.
- Runtime config keys: `pgsz`, `hashsize`, `automerge`, `usermerge`, `crisismerge`, `deletemerge`, `rank`, `secure-delete`, `insttoken`.
- Expression depth guard: `SQLITE_FTS5_MAX_EXPR_DEPTH` (default 256).
- Index rowid layout macros: `FTS5_SEGMENT_ROWID`, `FTS5_DLIDX_ROWID`, `FTS5_TOMBSTONE_ROWID`, plus structure format marker `FTS5_STRUCTURE_V2`.

### Dependencies and coupling
- Heavy dependency on SQLite core APIs: memory allocators, SQL prep/step/finalize, UDF APIs, varints.
- Depends on FTS5 interfaces from other units (`fts5_storage.c`, `fts5_expr.c`, `fts5_tokenizer.c`, `fts5_index.c` etc.) but exposed here via amalgamated static symbols.
- Tokenization path depends on tokenizer version (`pApi1` vs `pApi2`) and locale support (`xColumnLocale`, `xTokenize_v2`).
- Expression evaluation tightly coupled to `Fts5IndexIter` cursor semantics (`sqlite3Fts5IterNext/NextFrom/Eof/...`).

### Integration role
- This is the central “glue + engine” layer translating SQL `MATCH` syntax and FTS options into executable query trees and index iterator operations.
- It also provides user-facing scoring/snippet/highlight behavior and validates feature combinations (`detail`, contentless modes, locale, tokendata).
- Index/hash/rowid format constants here define storage contracts that must remain stable across read/write and version transitions.

### Risks and sharp edges
- Parser stack fixed-size by default; deeply nested expressions can overflow (`fts5: parser stack overflow`).
- Feature compatibility is strict; invalid combinations (`contentless_delete` with content table or `columnsize=0`, column queries with `detail=none`) fail at parse/config time.
- `detail!=full` significantly changes phrase/NEAR capabilities; logic branches can surprise callers expecting full positional behavior.
- Complexity in synonym/NEAR/poslist merge paths increases risk of subtle correctness bugs under edge cases.
- Runtime config loading enforces version compatibility; mismatched `%_config` version requires rebuild.
- Memory pressure/OOM handling is pervasive; correctness depends on propagating `rc` and cleanup paths.

### Study notes
- Best reading order for this chunk:
1. FTS5 parser grammar tables and reduce actions (what MATCH grammar accepts).
2. `sqlite3Fts5ParseTerm/Node/SetColset` (AST construction).
3. `fts5ExprNode*` test/next functions (iterator semantics for AND/OR/NOT/NEAR).
4. Aux UDFs (`highlight`, `snippet`, `bm25`) to see how phrase instances are consumed.
5. Config parse/load paths (`sqlite3Fts5ConfigParse`, `sqlite3Fts5ConfigSetValue`, `sqlite3Fts5ConfigLoad`).
6. Hash/index-format sections for ingestion and on-disk mapping expectations.
