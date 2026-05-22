# Research: sources/base-system/bash/lib/intl/printf-args.h

## Purpose
Defines the decomposed variadic-argument model for portable positional `printf` implementation.

## Important Symbols / Config
- `arg_type` enum covers integer/float/string/pointer/count-pointer types plus optional unistdio extensions.
- `argument` union stores one typed payload.
- `arguments` container with small-buffer optimization: `N_DIRECT_ALLOC_ARGUMENTS` + heap fallback.
- Declares `PRINTF_FETCHARGS` (macro-customizable symbol/staticness).

## Dependencies
- Relies on portability feature macros for type availability.
- Included by parse/fetch/format components (`printf-parse.*`, `printf-args.c`, `printf.c`).

## Integration Role
Core ABI between format parsing and argument extraction.

## Risks / Edge Cases
- Any enum/union drift against consumers can corrupt argument reads.
- Feature-macro combinations alter enum members; callers must compile consistently.

## Study Notes
- This header is foundational for all libintl replacement printf paths.
