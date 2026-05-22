# File Research: sources/base-system/bash/lib/sh/strlcpy.c

## Purpose
Portable `strlcpy` implementation for bounded, NUL-terminated string copy.

## Important Symbols/Config
- `strlcpy(char *dest, const char *src, size_t size)`
- Returns source length (`strlen(src)`), not copied bytes.

## Dependencies
- `strlen`, `memcpy`
- `bashansi.h`/`config.h` portability headers

## Integration Role
Compatibility shim when platform libc lacks `strlcpy`.

## Risks
- Caller must check return value to detect truncation (`ret >= size`).

## Study Notes
Behavior matches common `strlcpy` contract: always NUL-terminate when `size > 0`.
