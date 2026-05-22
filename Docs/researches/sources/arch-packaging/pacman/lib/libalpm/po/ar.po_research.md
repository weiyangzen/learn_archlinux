# Research: sources/arch-packaging/pacman/lib/libalpm/po/ar.po

## Purpose
Arabic gettext catalog for libalpm runtime/user-facing diagnostics.

## Important symbols/config
- Header: `Language: ar`.
- Plural rule: `nplurals=6` (Arabic-specific plural complexity).
- `POT-Creation-Date: 2025-11-01 17:34+1000`.
- `PO-Revision-Date: 2021-05-20 02:25+0000`.
- Observed catalog metrics: 234 msgids, 243 reference blocks, 4 fuzzy entries, ~80 untranslated entries.

## Dependencies
- Built via gettext (`msgfmt`) under domain `libalpm`.
- Entries map to source references from `add.c`, `dload.c`, `hook.c`, `sandbox_*`, `signing.c`, `sync.c`, etc.

## Integration role
- Provides Arabic localization for libalpm and therefore pacman behavior/messages when locale selects Arabic.

## Risks
- High untranslated count leaves mixed Arabic/English UX.
- Fuzzy entries and stale revision date indicate maintenance lag relative to 2025 POT.
- Complex plural rules increase chance of translation/plural-form mistakes if not regularly validated.

## Study notes
- Newer security and signature strings (Landlock/seccomp/WKD/signing trust states) are notably under-translated.
