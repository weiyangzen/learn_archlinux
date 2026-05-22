# Research: sources/base-system/bash/lib/intl/plural.h

## Purpose
Generated Bison parser interface header for plural-expression parsing.

## Important Symbols / Config
- Token enum (`YYTOKENTYPE`): includes grouped operator tokens and `NUMBER`.
- Semantic union `YYSTYPE`: numeric literal, operator enum, expression pointer.
- Parser prototype: `int __gettextparse (struct parse_args *arg);`.
- Debug toggle export: `__gettextdebug` when `YYDEBUG` is enabled.

## Dependencies
- Requires types declared in `plural-exp.h` (`enum expression_operator`, `struct expression`, `struct parse_args`).
- Must match generated `plural.c` exactly.

## Integration Role
Contract between plural parser callers and generated parser implementation.

## Risks / Edge Cases
- Generated artifact; manual edits are fragile.
- ABI/type mismatch with `plural.c` or `plural-exp.h` can break parsing.

## Study Notes
- Useful to confirm token/value ABI when troubleshooting parser regeneration issues.
