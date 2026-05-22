# Research: sources/base-system/bash/lib/sh/mbschr.c

## Purpose
Multibyte-safe `strchr` replacement that avoids false hits inside multibyte code units.

## Important symbols/config
- `mbschr(const char *s, int c)`.
- Fast special path for UTF-8 ASCII search via `utf8_mbschr`.
- For specific problematic multibyte encodings and `c >= '0'`, iterates character boundaries using `mbrlen` before comparing single-byte candidates.
- Falls back to plain `strchr` when safe.

## Dependencies
- Locale globals (`locale_mb_cur_max`, `locale_utf8locale`) and utf8 helper.

## Integration role
Used in parsing/tokenization paths where bytewise strchr could split multibyte characters incorrectly.

## Risks
- Heuristic gate (`c >= '0'`) balances performance with correctness and may be locale-edge fragile.

## Study notes
Targets known problematic encodings explicitly (BIG5, GBK, SHIFT_JIS, etc.) per comments.
