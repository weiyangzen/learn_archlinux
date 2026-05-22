# Research: sources/base-system/bash/lib/intl/plural-exp.c

## Purpose
Handles extraction/parsing of plural form metadata and provides default Germanic plural rule when metadata is missing/invalid.

## Important Symbols / Config
- `GERMANIC_PLURAL`: AST representing `n != 1`.
- `EXTRACT_PLURAL_EXPRESSION(nullentry, pluralp, npluralsp)`:
  - parses `nplurals=` and `plural=` from header string,
  - invokes `PLURAL_PARSE`,
  - falls back to Germanic rule (`npluralsp = 2`) on failure.
- `HAVE_STRUCT_INITIALIZER` gates const compile-time initialization vs runtime init helper.

## Dependencies
- `plural-exp.h`, libc string/ctype/stdlib.
- Parser function from yacc/bison side (`PLURAL_PARSE`).

## Integration Role
Feeds plural selection expression tree used when choosing translated plural forms from catalogs.

## Risks
- Header scanning via `strstr` is simplistic; malformed headers quietly degrade to fallback rule.
- Fallback may hide data quality issues in catalogs.

## Study Notes
- Default behavior intentionally favors English/Germanic plural semantics when no valid rule is available.
