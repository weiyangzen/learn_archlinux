# Research: sources/base-system/bash/lib/intl/printf-parse.h

## Purpose
Declares directive/format parse structures and parse API for libintl's portable `printf` implementation.

## Important Symbols / Config
- Flag bits: `FLAG_GROUP`, `FLAG_LEFT`, `FLAG_SHOWSIGN`, `FLAG_SPACE`, `FLAG_ALT`, `FLAG_ZERO`, optional `FLAG_LOCALIZED`.
- `ARG_NONE` sentinel for "no argument consumed".
- Directive structs: `char_directive`, `char_directives` with small-buffer optimization (`N_DIRECT_ALLOC_DIRECTIVES`).
- API: `int printf_parse(const char *format, char_directives *d, arguments *a);` (or macro-mapped variant).

## Dependencies
- Includes `printf-args.h` for shared argument type model.
- Depends on libc-feature macros (`__GLIBC__`, `__UCLIBC__`).

## Integration Role
Shared contract between format parser implementation and formatter/fetcher callers.

## Risks / Edge Cases
- Must stay ABI-compatible with `printf-parse.c` and consumers.
- Structure fields store source pointers into format string; caller must keep format alive during use.

## Study Notes
- Good quick reference for what parse metadata downstream formatting relies on.
