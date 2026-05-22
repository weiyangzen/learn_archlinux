# Research: sources/arch-packaging/pacman/scripts/po/eu_ES.po

## Purpose
Basque (Spain) (`eu_ES`) gettext catalog for pacman script messages. Functionally mirrors the `eu` catalog but is locale-scoped for `eu_ES` environments.

## Important symbols/config
- File type: GNU gettext PO (ASCII text), size 63,350 bytes, 1,951 lines.
- Header highlights:
  - `Language: eu_ES`
  - `Language-Team: Basque (Spain)`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Formatting contract:
  - `202` entries marked `sh-printf-format`.
  - `msgfmt -c --check-format` passes.
- Coverage snapshot (`msgfmt --statistics`):
  - `316 translated`, `61 untranslated` (377 total).
- Plurals:
  - 2 pluralized message groups with indexed `msgstr[0..1]`.

## Dependencies
- Depends on gettext catalog tooling and pacman script string extraction.
- Consumed by the same script family as other pacman PO files (`makepkg`, `pacman-key`, `repo-add`, `libmakepkg`).

## Integration role
- Provides locale-specific Basque translations for shell-script diagnostics and CLI help text.
- Reference distribution matches sibling catalogs:
  - `makepkg.sh.in` dominant, then `pacman-key.sh.in`, `repo-add.sh.in`, and `libmakepkg/*`.
- References 69 distinct script/module files, indicating package-wide script coverage.

## Risks
- Slightly lower completion than `eu` (2 fewer translated messages in this snapshot), which can cause intra-language inconsistency between `eu` and `eu_ES` users.
- Untranslated strings remain in key-management/repository operations and helper diagnostics.
- Locale duplication (`eu` vs `eu_ES`) increases maintenance overhead and drift risk.

## Study notes
- Direct diff versus `eu` shows mostly header/locale identity changes plus a small number of missing translated entries.
- Useful consolidation exercise: decide whether both catalogs are intentionally distinct or should be synchronized.
