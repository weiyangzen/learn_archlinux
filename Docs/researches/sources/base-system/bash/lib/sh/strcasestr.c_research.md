# Research: sources/base-system/bash/lib/sh/strcasestr.c

## Purpose
Case-insensitive substring search fallback.

## Important symbols/config
- `strcasestr(const char *s1, const char *s2)`:
  - precomputes lengths and first lowercase char of needle.
  - scans haystack and validates candidate with `strncasecmp`.

## Dependencies
- `strncasecmp` availability (local fallback or libc), `TOLOWER`.

## Integration role
Provides caseless containment checks for portability targets lacking libc `strcasestr`.

## Risks
- O(n*m) scan; no advanced search acceleration.

## Study notes
Byte-based and simple; correctness relies on underlying `strncasecmp` semantics.
