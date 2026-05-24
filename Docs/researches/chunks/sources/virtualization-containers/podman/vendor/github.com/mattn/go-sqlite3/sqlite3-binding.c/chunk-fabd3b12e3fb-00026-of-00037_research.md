## `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `chunk-fabd3b12e3fb-00026-of-00037`)

### Purpose
This chunk is the core of SQLite’s generated SQL front-end:
- Lemon-generated parser engine (`parse.c` section): parser tables, stack machine, shift/reduce logic, semantic actions.
- Start of tokenizer (`tokenize.c`): character classification, keyword recognition setup.
- Generated keyword hash (`keywordhash.h` inline): fast mapping from identifier text to token codes.

### Important symbols / configuration
- Parser control macros and limits:
  - `YYCODETYPE`, `YYACTIONTYPE`, `YYMINORTYPE`, `YYSTACKDEPTH` (default 50), `YYDYNSTACK=1`, `YYFALLBACK=1`.
  - Parser size constants: `YYNSTATE=600`, `YYNRULE=412`, `YYNTOKEN=187`.
- Core parser tables:
  - `yy_action`, `yy_lookahead`, `yy_shift_ofst`, `yy_reduce_ofst`, `yy_default`.
  - `yyFallback[]` maps many keywords to `ID` fallback.
- Parser runtime structures/functions:
  - `yyStackEntry`, `yyParser`.
  - `yyGrowStack`, `sqlite3ParserInit/Alloc/Finalize/Free`.
  - `yy_find_shift_action`, `yy_find_reduce_action`, `yy_shift`, `yy_reduce`, `yy_syntax_error`, `yy_accept`.
- Semantic-value union (`YYMINORTYPE`) carries AST-related types (`Expr*`, `Select*`, `ExprList*`, `SrcList*`, `Window*`, etc.).
- Large reduce-action switch invokes SQL semantic handlers (e.g., `sqlite3SelectNew`, `sqlite3CreateTable`, `sqlite3Insert`, `sqlite3Alter*`, window/upsert/trigger builders).
- Tokenizer setup:
  - Char classes `CC_*`, lookup table `aiClass[]` (ASCII/EBCDIC variants), `charMap`.
  - `keywordCode()` with generated arrays (`aKWHash`, `aKWNext`, `aKWLen`, `aKWOffset`, `aKWCode`, `zKWText`).

### Dependencies
- Internal SQLite types/APIs: `Parse`, `Token`, `Expr`, `Select`, `SrcList`, `With`, `Window`, `TriggerStep`, and many `sqlite3*` semantic/build functions.
- Parser stack alloc hooks: `parserStackRealloc`, `parserStackFree`, `parserStackSizeLimit`.
- Compile-time feature flags: `NDEBUG`, `YYCOVERAGE`, `YYTRACKMAXSTACKDEPTH`, `SQLITE_ASCII`/`SQLITE_EBCDIC`, `YYNOERRORRECOVERY`, `YYFALLBACK`.

### Integration role
- Receives tokens from tokenizer, executes grammar reductions, builds/links AST structures, and triggers statement compilation side effects through semantic callbacks.
- Error/diagnostic path is centralized here (`parserSyntaxError`, `sqlite3ErrorMsg`, stack overflow handling with “Recursion limit”).
- Keyword fallback and wildcard handling provide SQL compatibility behavior (keywords used contextually as identifiers).

### Risks / maintenance concerns
- Generated-table fragility: manual edits are high risk; changes should come from grammar/generator.
- Stack/recursion behavior depends on dynamic growth and size limits; malformed/deep SQL can hit overflow path.
- Memory-lifetime correctness is destructor-driven; mismatch in semantic actions can leak/free wrong AST nodes.
- Heavy compile-time branching makes behavior/debugging differ by build options.
- Keyword hash/classifier tables must stay synchronized with tokenizer/parser tokens.

### Study notes
- For parser debugging, focus on `sqlite3ParserTrace`, `yyTokenName`, `yyRuleName`, and reduce-case numbers.
- To understand a grammar behavior, trace:
  1. token code (`yyTokenName`)  
  2. shift/reduce path (`yy_find_shift_action` / `yy_reduce`)  
  3. corresponding semantic action case calling `sqlite3*` helpers.
- Tokenization and keyword matching are performance-optimized via table lookup and generated hash logic; this is critical to parse throughput.
