# Research: sources/base-system/bash/lib/sh/shmbchar.c

## Purpose
Core multibyte character utility functions used across shell parsing/string modules.

## Important symbols/config
- Built under `HANDLE_MULTIBYTE`.
- `mbstrlen(const char *s)`: character count (not byte count), resilient to invalid bytes.
- `mbsmbchar(const char *s)`: returns first multibyte character pointer or NULL.
- `sh_mbsnlen(const char *src, size_t srclen, int maxlen)`: bounded multibyte character count using `ADVANCE_CHAR`.
- Includes static portable-basic-char bit table when `IS_BASIC_ASCII`.

## Dependencies
- `shmbutil.h`, `shmbchar.h`, `mbrlen`, UTF-8 helpers.

## Integration role
Shared foundation for quote handling, comparisons, and case conversion modules requiring multibyte-safe traversal.

## Risks
- Invalid sequence handling is permissive (assumes 1-byte advance), which may mask malformed input.

## Study notes
Heavily reused low-level utility; changes here ripple through many higher-level string paths.
