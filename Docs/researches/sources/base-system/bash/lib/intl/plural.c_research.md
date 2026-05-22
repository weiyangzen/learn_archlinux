# Research: sources/base-system/bash/lib/intl/plural.c

## Purpose
Generated Bison parser implementation for gettext plural-form expressions. It parses formulas like `n != 1` into an expression tree used later to pick plural message variants.

## Important Symbols / Config
- Parser entry: `yyparse` (macro-mapped to `__gettextparse` / `PLURAL_PARSE`).
- Lexer + grammar actions embedded from `plural.y`: `yylex`, `new_exp_*`, `FREE_EXPRESSION`, `yyerror`.
- Bison token set: `EQUOP2`, `CMPOP2`, `ADDOP2`, `MULOP2`, `NUMBER`, plus literal tokens.
- Generated parser tables and stack management (`yypact`, `yytable`, `YYINITDEPTH`, etc.).

## Dependencies
- Includes generated interface `plural.h` and runtime headers (`plural-exp.h`, `attribute.h`, libc headers).
- Behavior depends on Bison-generated internals and compile-time flags (`YYDEBUG`, allocation/stack macros).

## Integration Role
Low-level parsing backend used by gettext plural-evaluation pipeline. `plural.y` is the maintainable source; this file is generated output used at build/runtime.

## Risks / Edge Cases
- Generated code should not be hand-edited; changes will be overwritten.
- Lexer accepts a constrained expression language (no bitwise ops/unary minus).
- Memory handling relies on correct tree ownership; malformed or OOM parse paths return failure.

## Study Notes
- Treat `plural.y` as canonical for grammar logic.
- Use this file mainly for debugging parser behavior or Bison compatibility issues.
