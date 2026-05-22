# Research: sources/base-system/bash/lib/sh/strchrnul.c

## Purpose
Fallback for GNU `strchrnul`: returns pointer to first matching char or terminal NUL.

## Important symbols/config
- `strchrnul(const char *s, int c_in)` linear scan.

## Dependencies
- standard C string model only.

## Integration role
Convenience primitive for parser/string code that benefits from always-valid returned pointer.

## Risks
- None beyond usual linear-scan cost.

## Study notes
Small imported compatibility routine (GNU-style semantics).
