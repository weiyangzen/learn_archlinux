# File Research: sources/base-system/bash/lib/sh/strtoull.c

## Purpose
Build-time wrapper producing `strtoull` via `strtol.c` with unsigned+quad specialization.

## Important Symbols/Config
- `#define QUAD 1`
- `#define UNSIGNED 1`
- `#undef HAVE_STRTOL`
- Active when `HAVE_UNSIGNED_LONG_LONG_INT && !HAVE_STRTOULL`

## Dependencies
- Shared parser core (`strtol.c`)

## Integration Role
Supplies unsigned long long conversion on systems lacking libc `strtoull`.

## Risks
- Macro-specialized include model can obscure symbol flow to new contributors.

## Study Notes
Keeps behavior consistent with other `strto*` fallbacks in this folder.
