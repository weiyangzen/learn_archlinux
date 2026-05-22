# File Research: sources/base-system/bash/lib/sh/strpbrk.c

## Purpose
Fallback `strpbrk` implementation (find first char from a set).

## Important Symbols/Config
- `strpbrk(const char *s, const char *accept)`
- Active under `!HAVE_STRPBRK`.

## Dependencies
- No special dependencies beyond basic C headers.

## Integration Role
Portable string primitive for environments with incomplete libc.

## Risks
- O(n*m) scan complexity (acceptable for short token-oriented shell strings).

## Study Notes
Implements classic nested-loop behavior; returns pointer into `s` or `0`.
