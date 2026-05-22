# Research: sources/arch-packaging/pacman/lib/libalpm/po/ast.po

## Purpose
Asturian gettext catalog for libalpm messages.

## Important symbols/config
- Header: `Language: ast`.
- Plural rule: `nplurals=2; plural=(n != 1);`.
- `POT-Creation-Date: 2025-11-01 17:34+1000`.
- `PO-Revision-Date: 2010-11-29 23:17+0000` (very stale metadata).
- Metrics: 234 msgids, 243 reference blocks, 4 fuzzy entries, ~77 untranslated entries.

## Dependencies
- Same gettext pipeline/domain as other locales (`libalpm`).
- Source coverage includes newer libalpm modules through shared msgid set.

## Integration role
- Supplies Asturian translations for package operations, dependency errors, signature checks, hook/sandbox diagnostics, etc.

## Risks
- Significant untranslated surface and fuzzy entries.
- Stale revision metadata likely means incomplete synchronization with latest POT despite some translated newer lines.
- Mixed language output possible during troubleshooting workflows.

## Study notes
- Contains translated core transaction/error paths, but many hook/signing/sandbox additions remain empty.
