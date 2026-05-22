# Research: sources/base-system/attr/po/ka.po

## Purpose
Georgian localization catalog for attr tools, recently added/maintained compared with older locale files.

## Important symbols/config
- Header: `Language: ka`, `charset=UTF-8`, plural forms configured.
- Timeline: `POT-Creation-Date 2022-09-22`, `PO-Revision-Date 2022-09-23`.
- No fuzzy markers detected.
- Contains complete sections for `attr`, `getfattr`, and `setfattr` usage/errors.

## Dependencies
- Anchored to msgids from `tools/*.c` and `libattr/*` references.
- Built and installed through gettext locale pipeline.

## Integration role
Delivers current-era non-Latin localization coverage and demonstrates modern translation maintenance in this directory.

## Risks
- Some phrasing appears machine-assisted and may need native-language QA for terminology consistency.

## Study notes
- Strong recency signal; useful reference for updating older catalogs.
