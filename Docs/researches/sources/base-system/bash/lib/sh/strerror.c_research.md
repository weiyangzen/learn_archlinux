# Research: sources/base-system/bash/lib/sh/strerror.c

## Purpose
Fallback conversion from errno value to human-readable message.

## Important symbols/config
- Built when `!HAVE_STRERROR`.
- `strerror(int e)`:
  - uses `sys_errlist/sys_nerr` when available.
  - else formats `"Unknown system error <n>"` using `itos` into static buffer.

## Dependencies
- optional legacy `sys_errlist`, shell `itos` helper.

## Integration role
Ensures error-reporting paths can stringify errno on very old systems.

## Risks
- Static output buffer is overwritten on each call (not thread-safe/reentrant).

## Study notes
Legacy compatibility pattern; modern systems rarely exercise this path.
