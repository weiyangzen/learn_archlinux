# Research: sources/base-system/bash/include/chartypes.h

## Purpose
Wraps and extends `<ctype.h>` with safer classification macros and fallback definitions, ensuring predictable character classification/conversion across platforms and locales.

## Important Symbols / Config
- Include guard: `_SH_CHARTYPES_H`.
- Domain guard macro: `IN_CTYPE_DOMAIN(c)` to avoid UB from negative `char` values.
- Normalized macros: `ISPRINT`, `ISDIGIT`, `ISALNUM`, `ISALPHA`, `ISCNTRL`, `ISLOWER`, `ISPUNCT`, `ISSPACE`, `ISUPPER`, `ISXDIGIT`, `ISBLANK`, `ISGRAPH`.
- Utility macros: `ISWORD`, `HEXVALUE`, `ISOCTAL`, `OCTVALUE`, `TOLOWER`, `TOUPPER`, `TOCTRL`, `UNCTRL`.
- Fallback `isspace`, `isprint`, `isxdigit` definitions when libc lacks them.

## Dependencies
- Includes `<ctype.h>`.
- Behavior keyed by configure macros like `HAVE_ISBLANK`, `HAVE_ISGRAPH`, `HAVE_STDLIB_H`, `HAVE_STRING_H`.

## Integration Role
Used by parser/expansion layers for lexical classification and escape handling with explicit safety around signed-char behavior.

## Risks
- Macro-heavy API can evaluate arguments multiple times if callers pass expressions with side effects.
- `IN_CTYPE_DOMAIN` set to `1` under C89 proxy assumptions may rely on libc quality.

## Study Notes
- `TOCTRL` behavior intentionally normalizes `\cE` and `\ce` equivalently in `$'...'` handling.
- Header balances speed (macros) and legacy portability.
