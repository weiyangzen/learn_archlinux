# Research: `sources/arch-packaging/pacman/src/pacman/po/eu_ES.po`

## Purpose
Basque (Spain) (`eu_ES`) gettext catalog variant for pacman localization.

## Important symbols/config
- Same gettext schema as other pacman locale catalogs (`msgid`, `msgstr`, plural blocks, `#:` references).
- Header metadata:
  - `Language: eu_ES`
  - `Language-Team: Basque (Spain)`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- `#, c-format` on 359 entries; no fuzzy markers.
- Full-file structure: 360 entries, 8 plural entries, 16 plural `msgstr[n]` lines.

## Dependencies
- Consumed by gettext toolchain for validation/compilation.
- Integrates against the same 14 upstream source files as `eu.po`.

## Integration role
Provides locale-specific Basque strings for pacman in environments resolving `eu_ES` first, covering transaction progress, config diagnostics, package querying, sync operations, and testpkg text.

## Risks
- Lowest completion in this group: `285 translated messages, 74 untranslated messages`.
- Compared to `eu.po`, one additional missing translation exists (`path too long: %slocal/%s-%s/%s\n` has empty `msgstr`).
- Untranslated concentration is operationally relevant (`pacman-conf.c`, `sync.c`, `testpkg.c`, `callback.c`, `pacman.c`).
- Metadata age (`PO-Revision-Date: 2010-11-29`) and reduced translator history suggest limited active maintenance.

## Study notes
- File type/size: gettext catalog (ASCII classification), 50,351 bytes.
- Validation: `msgfmt -c` passes despite untranslated coverage.
- `eu_ES` and `eu` are near-identical except locale headers, translator comment differences, and the additional missing `path too long` translation.
