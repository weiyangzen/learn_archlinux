# File Research: sources/base-system/bash/lib/sh/strtoll.c

## Purpose
Build-time wrapper that defines `strtoll` by reusing `strtol.c` with `QUAD` mode.

## Important Symbols/Config
- `#define QUAD 1`
- `#undef HAVE_STRTOL`
- Includes `"strtol.c"` when `HAVE_LONG_LONG_INT && !HAVE_STRTOLL`

## Dependencies
- Direct inclusion of parser implementation file

## Integration Role
Avoids code duplication while providing long-long conversion portability.

## Risks
- Include-driven compilation can be surprising for tooling/static analysis.

## Study Notes
No standalone logic; behavior is inherited from `strtol.c` specialization.
