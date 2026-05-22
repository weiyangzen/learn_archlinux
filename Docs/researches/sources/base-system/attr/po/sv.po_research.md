# Research: sources/base-system/attr/po/sv.po

## Purpose
Swedish localization catalog for attr command-line text.

## Important symbols/config
- Header: `Language: sv`, `charset=iso-8859-1` (legacy encoding).
- Timeline: `POT-Creation-Date 2021-03-11`, `PO-Revision-Date 2006-01-21`.
- Fuzzy markers present (8), highest among listed locales.
- Several help lines remain untranslated English in msgstr blocks.

## Dependencies
- References bound to `tools/*` and `libattr/*` msgid origins.
- Processed by gettext into compiled catalogs.

## Integration role
Provides Swedish locale coverage, but quality appears legacy and partially stale.

## Risks
- Legacy encoding increases tooling/display risk (mojibake if treated as UTF-8).
- High fuzzy count and stale revision date likely produce inconsistent UX.

## Study notes
- Priority candidate for modernization: convert encoding to UTF-8 and refresh against current POT.
