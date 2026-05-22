# File Research: sources/base-system/bash/lib/sh/strtod.c

## Purpose
Fallback parser converting decimal text to `double` with exponent support.

## Important Symbols/Config
- `strtod(const char *nptr, char **endptr)` under `!HAVE_STRTOD`
- Uses `locale_decpoint()` for radix character
- Range logic via `DBL_MAX/DBL_MIN`, `pow`, `errno=ERANGE`

## Dependencies
- `chartypes.h` digit/space macros
- `strtol` for exponent parse
- Math library (`pow`)

## Integration Role
Ensures numeric parsing for shell features even on limited libc targets.

## Risks
- Only handles conventional decimal form; special tokens (`nan`, `inf`) are not parsed here.
- Overflow/underflow checks are approximate and tied to `pow` behavior.

## Study Notes
Best read as portability fallback, not a full IEEE parser replacement.
