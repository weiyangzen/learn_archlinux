# Research: sources/base-system/bash/lib/sh/memset.c

## Purpose
Minimal fallback implementation of `memset` for old targets.

## Important symbols/config
- `memset(char *str, int c, unsigned int len)` loops bytewise and returns original pointer.

## Dependencies
- None beyond C basics.

## Integration role
Compatibility shim used only when system libc lacks working `memset` symbol.

## Risks
- Non-standard signature (`char *`, `unsigned int`) compared to modern `void *`, `size_t`.

## Study notes
Tiny, straightforward legacy implementation.
