# File Research: sources/base-system/bash/lib/sh/wcsnwidth.c

## Purpose
Computes how many wide characters fit in a maximum display column width.

## Important Symbols/Config
- `wcsnwidth(const wchar_t *pwcs, size_t n, size_t max)`
- Uses `wcwidth` for per-character screen width

## Dependencies
- Wide-char width APIs
- Built when `HANDLE_MULTIBYTE` is enabled

## Integration Role
Supports display truncation logic where column width, not byte count, matters.

## Risks
- `wcwidth` locale behavior can vary; negative widths propagate as `-1`.

## Study Notes
Return value is character count consumed, not column width consumed.
