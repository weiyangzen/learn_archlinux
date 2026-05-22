# File Research: sources/base-system/bash/lib/sh/strtol.c

## Purpose
Core fallback implementation for signed/unsigned integer parsing across multiple widths via macro specialization.

## Important Symbols/Config
- Main parser: `INT strtol(const char *nptr, char **endptr, int base)` under `!HAVE_STRTOL`
- Specialization macros: `UNSIGNED`, `QUAD`, `LONG`, and symbol remapping to `strtoul/strtoll/strtoull`
- Overflow handling with `cutoff/cutlim` and `errno` (`EINVAL`, `ERANGE`)

## Dependencies
- `chartypes.h` character classification
- Limits from `typemax.h`/`limits.h`

## Integration Role
Fundamental numeric conversion backend reused by wrapper files (`strtoul.c`, `strtoll.c`, `strtoull.c`).

## Risks
- Complex macro-driven code paths increase cognitive load and regression risk.
- Edge-case behavior around prefixes/base detection must stay aligned with expectations.

## Study Notes
When debugging numeric conversion issues in this directory, start here before wrappers.
