## Chunk Notes: `sqlite3-binding.c` (parser tables, parser runtime, tokenizer start, keyword hash)

### Purpose
This chunk is the core SQL front-end for embedded SQLite in the vendored amalgamation:
- Lemon-generated parser configuration/tables/runtime (`yy_action`, `yy_lookahead`, shift/reduce logic).
- SQL grammar reduction actions that build/transform SQLite AST and invoke compile-time statement handlers.
- Start of tokenizer (`tokenize.c`) and generated keyword recognizer (`keywordhash.h`).

### Important symbols and configuration
- Parser sizing/control:
  - `YYNSTATE=600`, `YYNRULE=412`, `YYNTOKEN=187`, `YYSTACKDEPTH=50`
  - `YYDYNSTACK=1` with `YYREALLOC=parserStackRealloc`, `YYFREE=parserStackFree`
  - `YYSIZELIMIT=parserStackSizeLimit`
- Fallback/wildcard behavior:
  - `YYFALLBACK=1` and `yyFallback[]` map many keywords to `ID` in parse-retry paths.
  - `YYWILDCARD=102`
- Parser data types:
  - `YYMINORTYPE` union carries semantic values (`Expr*`, `Select*`, `SrcList*`, `Window*`, etc.).
  - `yyStackEntry`, `yyParser` hold parser stack/state/context (`Parse *pParse`).
- Debug/coverage facilities:
  - `sqlite3ParserTrace`, `yyTokenName[]`, `yyRuleName[]`
  - Optional `YYCOVERAGE` matrix and `sqlite3ParserCoverage()`.
- Tokenizer classes:
  - `CC_*` enum + `aiClass[]` fast character classification table.
  - `keywordCode()` and generated keyword hash arrays (`aKWHash`, `aKWNext`, `aKWCode`, etc.).

### Dependencies
- Heavy reliance on SQLite internal APIs/types: `Parse`, `Expr`, `Select`, `SrcList`, `Window`, `IdList`, `TriggerStep`, and many `sqlite3*` builder/cleanup helpers.
- Generated artifacts from:
  - Lemon grammar (`parse.y` -> parser tables/actions)
  - `mkkeywordhash.c` (`keywordhash.h`).
- Compile-time behavior gates: `NDEBUG`, `YYCOVERAGE`, `SQLITE_ASCII`/`SQLITE_EBCDIC`, `YYNOERRORRECOVERY`, `YYERRORSYMBOL`.

### Integration role
- This is the SQL parse/tokenize layer bridging raw SQL text to internal AST/bytecode generation.
- In this vendored context (`mattn/go-sqlite3`), it is part of SQLite’s embedded C engine used by the Go SQLite driver.
- Handles broad SQL surface: DDL/DML, CTEs, UPSERT, window functions, triggers, pragma, alter table, virtual table syntax.

### Risks and maintenance concerns
- Generated dense tables/actions are hard to manually review; direct edits are brittle.
- Parser stack overflow path reports `"Recursion limit"`; deep/complex SQL can hit this limit depending on size constraints.
- Fallback keyword-to-identifier behavior can produce context-sensitive parse surprises.
- Destructor correctness is critical; mismatches can leak/free wrong AST objects.
- Tokenizer behavior is encoding-class dependent (`ASCII` vs `EBCDIC`) and tightly coupled to class tables.

### Study notes
- To understand grammar behavior, map `yyRuleName[]` indices to `yy_reduce` switch cases.
- For parser debugging, enable non-`NDEBUG` builds and use `sqlite3ParserTrace()`.
- Prefer tracing from grammar source (`parse.y`) and generator tools over hand-editing this amalgamated output.
- Keyword handling path: `sqlite3GetToken()` classifies text, `keywordCode()` decides `TK_*` keyword vs `TK_ID`, parser fallback may still reinterpret certain keywords as identifiers.
