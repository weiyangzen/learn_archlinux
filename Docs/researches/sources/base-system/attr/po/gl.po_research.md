# Research: sources/base-system/attr/po/gl.po

## Purpose
Galician translation catalog for attr utility messages.

## Important symbols/config
- Header: `Language: gl`, `charset=utf-8`.
- Timeline: `POT-Creation-Date 2021-03-11`, `PO-Revision-Date 2007-03-16`.
- Fuzzy markers present (3).
- Mirrors structure/content scope of Spanish catalog with Galician strings.

## Dependencies
- Message references are tied to `tools/*` and `libattr/*` source files.
- Included in build through `LINGUAS` and gettext rules.

## Integration role
Provides Galician-language UX for xattr command operations and failures.

## Risks
- Old revision plus fuzzy entries indicate stale help-text alignment with modern options.

## Study notes
- Contains broad coverage; targeted refresh around fuzzy messages should stabilize quality.
