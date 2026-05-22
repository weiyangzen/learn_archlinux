# Research: sources/base-system/bash/lib/intl/plural.y

## Purpose
Canonical grammar for gettext plural-form expressions. Generates parser code that turns plural formulas into expression trees.

## Important Symbols / Config
- Parse/lex parameters: `struct parse_args *arg`.
- Tree constructors: `new_exp`, `new_exp_0/1/2/3`.
- Grammar rules for ternary, logical, comparison, arithmetic, `!`, variable `n`, constants, parentheses.
- Lexer `yylex` tokenizes compact operator groups (`EQUOP2`, `CMPOP2`, `ADDOP2`, `MULOP2`).
- Cleanup: `FREE_EXPRESSION` recursively frees expression trees.

## Dependencies
- Uses `plural-exp.h` expression model and `attribute.h` helpers.
- Generates `plural.c` and `plural.h` through Bison.

## Integration Role
Single source of truth for plural parser behavior used by gettext message plural selection.

## Risks / Edge Cases
- Numeric lexer uses `unsigned long int`; overflow is not explicitly diagnosed.
- Syntax errors are intentionally silent (`yyerror` no-op), so callers must detect failure by return/result state.

## Study Notes
- Best entry point for changing plural grammar semantics.
- Operator precedence mirrors C-style precedence for supported operators.
