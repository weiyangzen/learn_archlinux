# Research: sources/base-system/bash/lib/sh/mbsncmp.c

## Purpose
Multibyte-aware prefix comparison for up to N multibyte characters.

## Important symbols/config
- Built when `!HAVE_MBSNCMP && HANDLE_MULTIBYTE`.
- `mbsncmp(const char *mbs1, const char *mbs2, size_t n)`:
  - decodes char-by-char using `mbrtowc`.
  - stops after `n` character units or first mismatch.

## Dependencies
- Standard multibyte/wchar APIs.

## Integration role
Used where shell logic needs bounded compare in character units rather than bytes.

## Risks
- Invalid sequence fallback is bytewise and can blur character boundary semantics.

## Study notes
Returns `0` immediately when `n == 0`, matching bounded-compare expectations.
