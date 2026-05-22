# Research: sources/base-system/bash/lib/sh/strcasecmp.c

## Purpose
Fallback case-insensitive byte-string comparison (`strcasecmp`/`strncasecmp`).

## Important symbols/config
- Enabled when `!HAVE_STRCASECMP`.
- `strncasecmp`: bounded compare with lowercase normalization via `TOLOWER`.
- `strcasecmp`: unbounded compare until mismatch or NUL.

## Dependencies
- `chartypes.h` macros for portable case folding.

## Integration role
Used by modules needing caseless compares on systems missing libc implementations.

## Risks
- Byte-oriented only; not locale/multibyte aware.

## Study notes
Straightforward compatibility code with standard return semantics.
