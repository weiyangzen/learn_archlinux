## Chunk Notes: `sqlite3-binding.c` (FTS3/FTS4 core + aux/tokenizer modules)

### Purpose
This chunk is the heart of SQLite FTS3/FTS4 query execution and tokenizer plumbing inside the vendored amalgamation. It covers:
- Doclist/poslist merge logic (`OR`, phrase distance, NEAR handling, deferred-token evaluation).
- FTS virtual table methods (`xFilter`, `xNext`, `xColumn`, transaction/savepoint hooks, integrity, rename).
- FTS module/function registration (`fts3`, `fts4`, `fts4aux`, `fts3tokenize`, overloaded `snippet/offsets/matchinfo/optimize`).
- MATCH parser implementation (`fts3_expr.c`) and expression-tree balancing.
- Tokenizer infrastructure (`fts3_tokenizer.c`, `simple`, `porter`) and hash table backend.
- Start of write-path definitions (`fts3_write.c` structs/constants).

### Important symbols/configuration
- Doclist encoding/merge:
  - `fts3GetDeltaVarint3`, `fts3PutDeltaVarint3`, `DOCID_CMP`
  - `fts3DoclistOrMerge`, `fts3DoclistPhraseMerge`, `sqlite3Fts3DoclistNext/Prev`
- Query runtime:
  - `fts3TermSelect*`, `fts3Eval*` family (`Start`, `NextRow`, `TestDeferred`, `NearTest`, `PhraseStats`, etc.)
  - Deferred-token selection heuristic: `fts3EvalTokenCosts`, `fts3EvalSelectDeferred`
- Vtab interface:
  - `fts3FilterMethod`, `fts3NextMethod`, `fts3ColumnMethod`, `fts3RowidMethod`, `fts3SyncMethod`, savepoint/rollback handlers
- Registration/init:
  - `sqlite3Fts3Init`, `fts3Module`, tokenizer hash (`hashDestroy`)
- Parser:
  - `sqlite3Fts3ExprParse`, `fts3ExprParse`, `fts3ExprBalance`, `fts3ExprCheckDepth`
  - Syntax switch via `sqlite3_fts3_enable_parentheses` and `SQLITE_ENABLE_FTS3_PARENTHESIS`
- Build flags seen:
  - `SQLITE_ENABLE_FTS3`, `SQLITE_CORE`, `SQLITE_DISABLE_FTS3_UNICODE`, `SQLITE_ENABLE_ICU`, `SQLITE_TEST`
- Tokenizer exposure/security:
  - `fts3TokenizerEnabled()` gate for pointer-based `fts3_tokenizer()` access

### Dependencies and integration role
- Tight coupling to SQLite core APIs (`sqlite3_prepare_v3`, `sqlite3_step`, `sqlite3_db_config`, vtab/module APIs, varint helpers).
- Depends on other FTS internals not fully in chunk (`fts3Poslist*`, `sqlite3Fts3Msr*`, pending-term flush/merge paths).
- Integrates read-path (query evaluation), metadata/introspection (`fts4aux`), and tokenizer tooling into one runtime.

### Risks / sharp edges
- Memory ownership is intricate (many malloc/free handoffs in merges and deferred lists); easy leak/UAF surface if modified.
- Delta-varint + ascending/descending docid handling is correctness-critical; sign/direction mistakes silently corrupt match results.
- Deferred-token optimization trades correctness complexity for performance; bugs can appear in NEAR/OR combinations.
- Pointer blob tokenizer APIs are sensitive; guarded, but still a security-relevant surface.
- Parser behavior changes with compile flags (legacy vs parenthesized syntax), so tests must cover both modes when enabled.

### Study notes
- Best trace for query flow: `xFilter -> fts3EvalStart -> fts3EvalNext/fts3EvalNextRow -> sqlite3Fts3EvalTestDeferred`.
- For ranking/snippets correctness, focus on `fts3EvalNearTest`, `fts3EvalDeferredPhrase`, and `sqlite3Fts3EvalPhrasePoslist`.
- For tokenizer behavior/debugging, inspect `fts3_tokenizer.c` (`fts3_tokenizer`, `fts3tokenize` vtab) plus `simple`/`porter` implementations.
- This chunk begins `fts3_write.c` with core constants/structs; write/merge execution details continue in later chunks.
