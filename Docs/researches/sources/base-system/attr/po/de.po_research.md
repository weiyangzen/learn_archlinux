# Research: sources/base-system/attr/po/de.po

## Purpose
German translation catalog for attr tooling and supporting library diagnostics.

## Important symbols/config
- Header: `Language: de`, `charset=UTF-8`.
- Timeline: `POT-Creation-Date 2021-03-11`, `PO-Revision-Date 2003-01-23`.
- No fuzzy markers detected.
- Includes full command usage/help/error strings for `attr`, `getfattr`, `setfattr`.

## Dependencies
- String references map to `tools/attr.c`, `tools/getfattr.c`, `tools/setfattr.c`, and libattr copy modules.
- Consumed by gettext catalog generation.

## Integration role
Enables German-language CLI interaction and diagnostics in attr package flows.

## Risks
- Revision age is very old despite non-fuzzy state; semantic drift can still exist.
- Potential typo in one translated help line (`wiederhestellen`) indicates editorial debt.

## Study notes
- Appears structurally complete and consistent with expected msgid set.
