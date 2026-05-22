# Research: sources/arch-packaging/pacman/lib/libalpm/po/eu_ES.po

## Purpose
Basque (Spain) (`eu_ES`) gettext catalog for `libalpm`, covering the same backend diagnostics and transaction messages as other pacman localization files.

## Important symbols/config
- File type: gettext PO text catalog, 32,101 bytes, 1,241 lines.
- Header fields:
  - `Language: eu_ES`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Language-Team` points to Transifex `eu_ES` team.
- Status (`msgfmt --statistics`): 155 translated, 4 fuzzy, 75 untranslated.
- Parse-level counts: 235 `msgid`, 0 `msgid_plural`, 0 obsolete entries.

## Dependencies
- Runtime dependency on gettext/libintl lookup and locale negotiation.
- Same source coupling breadth as peer catalogs across 19 `libalpm` modules (`add.c` through `util.c`).

## Integration role
Regional Basque variant used when environment locale resolves specifically to `eu_ES`. It is almost identical to `eu.po`, functioning as a locale alias variant with minor divergence.

## Risks
- Content drift from `eu.po`: only small deltas detected, but this file has two additional untranslated core errors (`cannot allocate disk archive object`, `could not read db '%s' (%s)`) versus `eu.po`.
- 75 untranslated entries and 4 fuzzy entries produce broad English fallback during failures.
- Tail `util.c` download-user and temporary-directory ownership messages are untranslated.
- Near-duplicate maintenance model (`eu` + `eu_ES`) increases sync overhead and drift probability.

## Study notes
- Consider either strict synchronization workflow with `eu.po` or explicit variant policy documenting intentional differences.
- Fix highest-frequency untranslated infrastructure errors first (DB read/allocation/download-user path).
- Preserve `c-format` placeholder structure while updating fuzzy entries.
