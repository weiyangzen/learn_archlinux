# Research: sources/base-system/attr/po/nl.po

## Purpose
Dutch message catalog for attr package command interactions.

## Important symbols/config
- Header: `Language: nl`, `charset=UTF-8`, plural forms defined.
- Timeline: `POT-Creation-Date 2022-11-16`, `PO-Revision-Date 2019-07-17`.
- Fuzzy markers present (1), in `getfattr` extended help block.
- Includes both classic and newer option help coverage.

## Dependencies
- Maps to `tools/attr.c`, `tools/getfattr.c`, `tools/setfattr.c`, and libattr copy code references.
- Enabled by `LINGUAS` and gettext toolchain.

## Integration role
Provides Dutch-localized CLI messages for xattr read/write/list/restore workflows.

## Risks
- One fuzzy entry can produce partially outdated wording for newer flags.

## Study notes
- Metadata indicates relatively modern POT synchronization versus many peer locales.
