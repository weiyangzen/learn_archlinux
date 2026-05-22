# File Research: sources/base-system/bash/lib/sh/strscpy.c

## Purpose
Provides bounded copy that reports success/failure via signed return value.

## Important Symbols/Config
- `strscpy(char *d, const char *s, size_t len)`
- Returns copied index on success; `-1` on truncation; forces NUL termination when possible.

## Dependencies
- Portable headers (`config.h`, `bashansi.h`)

## Integration Role
Useful in callsites that need a compact truncation signal without separate length compare.

## Risks
- Return contract differs from `strlcpy`; misuse can cause logic bugs.

## Study Notes
If `len==0`, it returns `-1` and writes nothing.
