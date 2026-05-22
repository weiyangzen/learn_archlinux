# Research: sources/base-system/bash/lib/sh/mbscmp.c

## Purpose
Multibyte-aware full-string comparison fallback.

## Important symbols/config
- Enabled when `!HAVE_MBSCMP && HANDLE_MULTIBYTE`.
- `mbscmp(const char *mbs1, const char *mbs2)` decodes per-character with `mbrtowc` and compares wide chars.
- Decode-failure branch falls back to bytewise compare semantics with length awareness.

## Dependencies
- `wchar.h`, multibyte conversion APIs.

## Integration role
General string comparison helper for multibyte-capable builds.

## Risks
- Error fallback may yield different ordering than strict locale collation.

## Study notes
`locale_utf8locale` extern declared but not actively used in this implementation path.
