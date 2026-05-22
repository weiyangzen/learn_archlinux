# Research: sources/base-system/bash/lib/sh/strdup.c

## Purpose
Fallback `strdup` implementation.

## Important symbols/config
- `strdup(const char *s)` allocates `strlen(s)+1`, `memcpy`s content, returns `NULL` on allocation failure.

## Dependencies
- `malloc`, `strlen`, `memcpy`.

## Integration role
Provides standard duplication helper on older targets lacking libc `strdup`.

## Risks
- None unusual; caller must free and handle `NULL`.

## Study notes
Canonical minimal implementation.
