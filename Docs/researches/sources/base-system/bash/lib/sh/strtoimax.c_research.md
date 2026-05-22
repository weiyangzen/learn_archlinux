# File Research: sources/base-system/bash/lib/sh/strtoimax.c

## Purpose
Implements `strtoimax` by dispatching to `strtol` or `strtoll` based on `intmax_t` width.

## Important Symbols/Config
- `strtoimax(const char *ptr, char **endptr, int base)`
- Compile-time `verify(...)` struct assertion pattern
- Macro guards around declaration availability

## Dependencies
- `strtol`, optional `strtoll`
- `<inttypes.h>/<stdint.h>` type model

## Integration Role
Type-width portability shim for integer parsing in code using `intmax_t`.

## Risks
- Assumes `intmax_t` matches either `long` or `long long`; enforced at compile time.

## Study Notes
Logic is intentionally tiny; real parsing semantics live in underlying `strto*` functions.
