# Research: sources/arch-packaging/pacman/lib/libalpm/po/bg.po

## Purpose
Bulgarian gettext catalog for libalpm.

## Important symbols/config
- Header: `Language: bg`.
- Plural rule: `nplurals=2; plural=(n != 1);`.
- `POT-Creation-Date: 2025-11-01 17:34+1000`.
- `PO-Revision-Date: 2010-11-29 23:17+0000` (header stale).
- Metrics: 234 msgids, 243 reference blocks, 0 fuzzy entries, ~30 untranslated entries.

## Dependencies
- Built in same gettext pipeline/domain (`libalpm`).
- Shares source reference coverage with peer locale files.

## Integration role
- Provides Bulgarian localization for core pacman/libalpm status/error flows.

## Risks
- Untranslated entries remain, especially in newer subsystem diagnostics.
- Some translated strings show grammar/style inconsistencies that could reduce operator clarity.

## Study notes
- Overall coverage is moderate-to-good; no fuzzy flags is a positive maintenance signal.
