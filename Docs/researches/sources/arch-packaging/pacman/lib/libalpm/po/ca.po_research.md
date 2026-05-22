# Research: sources/arch-packaging/pacman/lib/libalpm/po/ca.po

## Purpose
Catalan gettext catalog for libalpm.

## Important symbols/config
- Header: `Language: ca`.
- Plural rule: `nplurals=2; plural=(n != 1);`.
- `POT-Creation-Date: 2025-11-01 17:34+1000`.
- `PO-Revision-Date: 2010-11-29 23:17+0000` (header date stale, but content appears maintained).
- Metrics: 234 msgids, 243 reference blocks, 0 fuzzy entries, 0 untranslated entries.

## Dependencies
- gettext (`msgfmt`) in `libalpm` domain.
- Full alignment with source extraction set from `POTFILES.in`.

## Integration role
- Near-gold locale for Catalan users: complete translation coverage across legacy and newer libalpm message areas.

## Risks
- Primary risk is metadata drift (old PO revision date) potentially obscuring actual maintenance recency.
- Terminology consistency should still be periodically reviewed as msgids evolve.

## Study notes
- Includes translations for modern security/sandbox/signature diagnostics, indicating active practical upkeep despite stale header date.
