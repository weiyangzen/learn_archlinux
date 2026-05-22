# Research: sources/arch-packaging/pacman/lib/libalpm/po/az_AZ.po

## Purpose
Azerbaijani (Azerbaijan) gettext catalog for libalpm.

## Important symbols/config
- Header: `Language: az_AZ`.
- Plural rule: `nplurals=2; plural=(n != 1);`.
- `POT-Creation-Date: 2025-11-01 17:34+1000`.
- `PO-Revision-Date: 2010-11-29 23:17+0000` (metadata stale vs active content updates).
- Metrics: 234 msgids, 243 reference blocks, 0 fuzzy entries, ~20 untranslated entries.

## Dependencies
- gettext build flow (`msgfmt`) in `libalpm` domain.
- Extracted msgids from all listed libalpm sources, including security/sandbox/signing messages.

## Integration role
- High-coverage locale for Azerbaijani users across package lifecycle and validation/network/security diagnostics.

## Risks
- Non-zero untranslated set remains (mostly newer/edge-path strings).
- Some phrasing quality appears inconsistent; linguistic QA may be needed for operational clarity.

## Study notes
- Compared to other sampled locales, this file shows strong maintenance and low translation debt.
