# Research: sources/base-system/bash/lib/sh/mbscasecmp.c

## Purpose
Case-insensitive multibyte string comparison fallback.

## Important symbols/config
- Built when `!HAVE_MBSCASECMP && HANDLE_MULTIBYTE`.
- `mbscasecmp(const char *mbs1, const char *mbs2)`:
  - decodes with `mbrtowc`, compares `towlower` values.
  - handles decode failures by bytewise fallback using `memcmp`/length logic.

## Dependencies
- `wchar.h`, `wctype.h`, multibyte state machines.

## Integration role
Locale-aware comparison primitive for shell features requiring multibyte-safe caseless compare.

## Risks
- Invalid sequences trigger fallback semantics that may differ from locale expectations.

## Study notes
Uses explicit state objects per string (`state1`, `state2`) to avoid cross-stream contamination.
