# Research: sources/base-system/bash/lib/sh/fmtullong.c

## Purpose
Type-specialized unsigned long long formatter built by macro-instantiating `fmtulong.c`.

## Important symbols/config
- Macro remapping:
  - `LONG -> long long`
  - `UNSIGNED_LONG -> unsigned long long`
  - `fmtulong -> fmtullong`
- Includes shared implementation file directly.

## Dependencies
- `fmtulong.c` implementation body.

## Integration role
Provides `fmtullong` without duplicating logic; used by formatting paths requiring wider integers.

## Risks
- Include-based code generation can confuse tooling and debugging symbol mapping.

## Study notes
Classic C portability pattern: compile one algorithm multiple times with type macros.
