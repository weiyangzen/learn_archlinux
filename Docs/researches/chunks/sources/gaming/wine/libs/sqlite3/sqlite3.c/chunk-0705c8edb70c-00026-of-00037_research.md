### `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `0705c8edb70c-00026-of-00037`)

**Purpose**
- Contains the generated SQLite SQL front-end core:
  - Lemon parser tables and parser engine (`yy_action`, `yy_lookahead`, shift/reduce/default tables).
  - Grammar metadata (`yyTokenName`, `yyRuleName`, `yyRuleInfoLhs/NRhs`).
  - Reduce-action code mapping SQL syntax to SQLite AST/codegen calls.
  - Start of tokenizer (`tokenize.c`) and keyword recognizer (`keywordhash.h`).

**Important symbols/config**
- Parser tables: `yy_action`, `yy_lookahead`, `yy_shift_ofst`, `yy_reduce_ofst`, `yy_default`.
- Fallback behavior: `yyFallback[]` under `#ifdef YYFALLBACK` (many keywords can fall back to `ID`).
- Parser runtime structs:
  - `yyStackEntry` (state + major/minor token).
  - `yyParser` (stack pointers, error counter, optional max-depth tracking).
- Core parser funcs:
  - Allocation/lifecycle: `sqlite3ParserInit`, `sqlite3ParserAlloc`, `sqlite3ParserFinalize`, `sqlite3ParserFree`.
  - Engine: `yy_find_shift_action`, `yy_find_reduce_action`, `yy_shift`, `yy_reduce`, `sqlite3Parser`.
  - Error/trace: `yy_syntax_error`, `yy_parse_failed`, `sqlite3ParserTrace`, stack overflow handler.
- Compile-time switches heavily alter behavior:
  - `NDEBUG`, `YYCOVERAGE`, `YYGROWABLESTACK`, `YYNOERRORRECOVERY`, `YYERRORSYMBOL`, `YYTRACKMAXSTACKDEPTH`.
  - Tokenizer/charset: `SQLITE_ASCII` vs `SQLITE_EBCDIC`.
  - Feature flags: `SQLITE_OMIT_WINDOWFUNC`, `SQLITE_OMIT_FLOATING_POINT`, `SQLITE_OMIT_BLOB_LITERAL`.

**Dependencies**
- Calls many SQLite internal builders/destructors from reduce actions:
  - e.g. `sqlite3SelectNew/Delete`, `sqlite3Expr*`, `sqlite3SrcList*`, `sqlite3CreateIndex`, `sqlite3Insert`, `sqlite3Update`, `sqlite3DeleteFrom`, trigger/window/CTE helpers.
- Depends on token constants (`TK_*`) and parser context (`pParse`) from broader SQLite internals.

**Integration role**
- This is the central SQL parse pipeline:
  1. `sqlite3GetToken()` classifies bytes into tokens.
  2. Keyword hash maps identifiers to `TK_*` keyword tokens.
  3. `sqlite3Parser()` shift/reduce loop builds AST / emits semantic actions.
  4. Parser reduce actions call SQLite planner/codegen entry points.

**Risks / edge cases**
- Generated-table integrity is critical; manual edits are brittle.
- Fallback-to-`ID` can change parse outcomes in subtle grammar contexts.
- Window keyword disambiguation (`WINDOW/OVER/FILTER`) is context-sensitive and fragile.
- Stack growth/OOM path (`yyGrowStack`, `yyStackOverflow`) directly affects parser robustness.
- Tokenizer corner cases: quoted identifiers/strings, blob literals, numeric formats (`TK_QNUMBER`), comments, illegal trailing identifier chars.

**Study notes**
- For parser behavior, follow `sqlite3Parser()` loop + `yy_find_shift_action()` + `yy_reduce()`.
- Use `yyRuleName[]` and reduce cases to map SQL grammar to internal actions.
- For lexical behavior, focus on `aiClass[]` and `sqlite3GetToken()` switch.
- `keywordhash.h` is generated (`mkkeywordhash.c`); don’t hand-maintain keyword mappings.
