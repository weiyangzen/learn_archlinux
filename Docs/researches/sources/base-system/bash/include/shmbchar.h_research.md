# Research: sources/base-system/bash/include/shmbchar.h

## Purpose
Defines multibyte-aware character “basic set” detection primitives for Bash when multibyte handling is enabled.

## Important Symbols / Config
- Include guard: `_SHMBCHAR_H`.
- Active only under `HANDLE_MULTIBYTE`.
- Includes multibyte/wide headers (`<wchar.h>`, `<wctype.h>`) with ordering workarounds (`<stdio.h>`, `<time.h>` first on affected systems).
- Main API: `is_basic(char c)` inline.
- ASCII-fast path:
  - `IS_BASIC_ASCII` defined if compile-time character literal values match ISO-646/ASCII layout.
  - Uses external bitset table: `is_basic_table[]`.
- Non-ASCII fallback: large `switch`-based `is_basic` implementation.

## Dependencies
- Build flag `HANDLE_MULTIBYTE`.
- External symbol `is_basic_table` (defined elsewhere).

## Integration Role
Provides low-cost gate for fast-path handling of single-byte safe characters in multibyte parsing/expansion code.

## Risks
- Correctness depends on runtime locale assumptions and maintenance of `is_basic_table` consistency.
- Edge encodings with non-ASCII behavior are explicitly acknowledged as problematic/legacy.

## Study Notes
- Comments tie behavior to ISO C basic character set and POSIX portable character set guarantees.
