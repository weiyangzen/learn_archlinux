# File Research: sources/base-system/bash/lib/sh/strtoul.c

## Purpose
Build-time wrapper that derives `strtoul` from `strtol.c` unsigned specialization.

## Important Symbols/Config
- `#define UNSIGNED 1`
- `#undef HAVE_STRTOL`
- Includes `<strtol.c>` under `!HAVE_STRTOUL`

## Dependencies
- Parser core in `strtol.c`

## Integration Role
Portable unsigned long parser without duplicating parser internals.

## Risks
- Same macro/include coupling risks as other wrapper variants.

## Study Notes
Behavior parity depends entirely on shared implementation.
