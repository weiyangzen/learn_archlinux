### `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (chunk `eb3477f85b53-00026-of-00037`)

**Purpose**
- Implements the core of SQLite’s SQL front-end in this region: Lemon-generated parser metadata/tables, parser runtime (shift/reduce engine, stack management, error handling), and the start of tokenizer/keyword recognition code.

**Important symbols and configuration**
- Parser compile-time controls: `YYNSTATE=600`, `YYNRULE=412`, `YYNTOKEN=187`, `YYSTACKDEPTH=50`, `YYDYNSTACK=1`, `YYFALLBACK=1`, `YYWILDCARD=102`.
- Core parser types: `YYMINORTYPE` union (semantic values like `Expr*`, `Select*`, `SrcList*`, `Window*`, etc.), `yyStackEntry`, `yyParser`.
- Main parse tables: `yy_action[]`, `yy_lookahead[]`, `yy_shift_ofst[]`, `yy_reduce_ofst[]`, `yy_default[]`.
- Grammar metadata: `yyTokenName[]`, `yyRuleName[]`, `yyRuleInfoLhs[]`, `yyRuleInfoNRhs[]`.
- Fallback map: `yyFallback[]` (many keywords can fall back to `ID`).
- Parser runtime functions: `sqlite3ParserInit/Alloc/Free/Finalize`, `yy_find_shift_action`, `yy_find_reduce_action`, `yy_shift`, `yy_reduce`, `yy_destructor`, `yyStackOverflow`, `yy_syntax_error`, `sqlite3Parser`.
- Tokenizer setup starts: char classes (`CC_*`), `aiClass[]`, `charMap()`, generated keyword hash structures (`zKWText`, `aKWHash`, `aKWNext`, `aKWLen`, `aKWOffset`, `aKWCode`), `keywordCode()`.

**Dependencies**
- Heavy coupling to SQLite internal AST/runtime APIs: e.g. `sqlite3SelectNew/Delete`, `sqlite3Expr*`, `sqlite3SrcList*`, `sqlite3CreateIndex`, `sqlite3Insert/Update/DeleteFrom`, trigger/window/CTE builders, pragma/vacuum/attach/alter handlers.
- Uses parser context macros tied to `Parse *pParse` (`sqlite3ParserCTX_*`), allocator hooks (`parserStackRealloc`, `parserStackFree`, `parserStackSizeLimit`).
- Debug/coverage behaviors gated by `NDEBUG`, `YYCOVERAGE`, `YYTRACKMAXSTACKDEPTH`, `YYNOERRORRECOVERY`.

**Integration role**
- This is the central bridge from SQL text to executable internal representation:
  - Token stream enters `sqlite3Parser(...)`.
  - Shift/reduce tables drive grammar recognition.
  - Reduce actions call semantic builders/mutators on `Parse`.
  - Destructors guarantee AST/list/window cleanup on pop/failure.
- The tokenizer section directly feeds parser token codes and handles keyword-vs-identifier classification.

**Risks and maintenance concerns**
- Generated-table fragility: manual edits to parser tables/rule arrays are high-risk and non-maintainable; source grammar regeneration is expected workflow.
- Memory-safety depends on destructor coverage matching semantic allocations; missing cases can leak.
- Stack behavior depends on dynamic growth and size limit callback; deep/complex SQL can still hit recursion/stack limits (`"Recursion limit"` error path).
- Fallback keyword behavior (`YYFALLBACK`) can intentionally blur keyword/identifier boundaries; changes can alter parse ambiguity and compatibility.
- Tokenizer class table and keyword hash are performance-critical and tightly tuned; small mistakes can break lexical classification.

**Study notes**
- Read this chunk in three passes:
  1. Parser mechanics (`yy_find_*`, `yy_shift`, `yy_reduce`, error/accept/finalize paths).
  2. Semantic actions in `yy_reduce` (map grammar rules to SQLite API calls).
  3. Tokenizer prelude (`CC_*`, `aiClass[]`, `keywordCode()` data layout).
- If auditing behavior changes, diff grammar rules (`yyRuleName`) and reduce actions together; table changes alone are hard to reason about without rule mapping.
