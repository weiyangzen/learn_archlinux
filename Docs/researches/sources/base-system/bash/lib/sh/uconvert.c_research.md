# File Research: sources/base-system/bash/lib/sh/uconvert.c

## Purpose
Parses simple signed decimal strings into integer and fractional-millionth parts.

## Important Symbols/Config
- `uconvert(const char *s, long *ip, long *up, char **ep)`
- Fraction precision limited to 6 digits; rounding on 7th digit
- `DECIMAL` currently hardcoded as `'.'`

## Dependencies
- `chartypes.h` digit checks
- Shell headers for shared types/build context

## Integration Role
Feeds time/sleep/alarm-related parsing paths that accept fractional numeric inputs.

## Risks
- Locale decimal separator is not used (explicitly noted in source).
- Returns partial parse details; caller must check return and `ep` carefully.

## Study Notes
This is intentionally simplistic, not a general floating parser.
