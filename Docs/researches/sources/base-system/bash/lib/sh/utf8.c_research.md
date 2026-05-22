# File Research: sources/base-system/bash/lib/sh/utf8.c

## Purpose
UTF-8 specific helpers for character length, string length, and simple comparisons/search.

## Important Symbols/Config
- `utf8_mblen`, `utf8_mbstrlen`, `utf8_mbsnlen`
- `utf8_mbschr`, `utf8_mbscmp`, `utf8_mbsmbchar`
- Compiled under `HANDLE_MULTIBYTE`

## Dependencies
- Locale/multibyte globals and macros from `shmbutil.h`
- Basic string functions

## Integration Role
Supports shell multibyte logic where UTF-8-aware length/validation is needed.

## Risks
- `utf8_mbsnlen` bounds logic (`sind <= maxlen`) should be interpreted carefully by callers.
- Invalid sequences are often treated as single-byte units in higher-level code.

## Study Notes
`utf8_mblen` is adapted from gnulib and is the most correctness-critical routine here.
