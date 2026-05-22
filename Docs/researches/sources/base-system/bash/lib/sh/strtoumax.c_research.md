# File Research: sources/base-system/bash/lib/sh/strtoumax.c

## Purpose
Implements `strtoumax` by selecting `strtoul` or `strtoull` based on `uintmax_t` width.

## Important Symbols/Config
- `strtoumax(const char *ptr, char **endptr, int base)`
- Compile-time `verify(...)` type-size assertions
- Optional prototype fallbacks for `strtoul/strtoull`

## Dependencies
- `strtoul`, optional `strtoull`
- Integer-width headers (`inttypes.h`, `stdint.h`)

## Integration Role
Portable max-width unsigned parsing entry point for shell code using `uintmax_t`.

## Risks
- Assumes `uintmax_t` matches `unsigned long` or `unsigned long long` (validated by compile-time assertions).

## Study Notes
Simple dispatch layer; parsing corner cases are inherited from lower-level conversion routines.
