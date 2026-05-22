# Research: `sources/arch-packaging/pacman/src/pacman/po/id.po`

## Purpose
Indonesian gettext catalog for pacman CLI localization. It maps canonical English pacman strings to Indonesian translations.

## Important symbols/config
- Standard gettext fields: `msgid`, `msgstr`, `msgid_plural`, `msgstr[n]`, and `#:` source locations.
- `c-format` usage: 359 formatted messages requiring placeholder integrity.
- Header metadata:
  - `Language: id`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Last-Translator: Ibnu Daru Aji, 2013,2016`
- Structure observed: 360 entries, 8 pluralized entries, no fuzzy/obsolete entries.

## Dependencies
- Used by gettext (`msgfmt`) to build Indonesian MO catalogs.
- Integrated against translatable strings from pacman code paths (`src/pacman/*.c`, plus `src/util/testpkg.c`).

## Integration role
Delivers Indonesian localization across pacman lifecycle steps (sync, install, conflict handling, config/signature diagnostics), directly affecting day-to-day CLI comprehension.

## Risks
- Coverage gap: `msgfmt --statistics` reports `349 translated messages, 10 untranslated messages`.
- Untranslated prompts/errors can create mixed-language output in decision points, which may reduce confidence during package maintenance.
- Translator metadata is older than the template timestamp; periodic review is advisable to avoid long-tail string staleness.

## Study notes
- File type: GNU gettext message catalog, ASCII text (valid for UTF-8-compatible gettext processing).
- Size: 51,342 bytes.
- Validation: `msgfmt -c --check-format` passes.
