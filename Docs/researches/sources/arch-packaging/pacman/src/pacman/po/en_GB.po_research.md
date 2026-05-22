# Research: sources/arch-packaging/pacman/src/pacman/po/en_GB.po

## Purpose
English (United Kingdom) gettext catalog (`en_GB`) for pacman. This file customizes wording/spelling for UK English while remaining close to upstream English msgids.

## Important Symbols / Config
- File type: GNU gettext catalog (ASCII text), 52,020 bytes, 1,992 lines.
- Header keys:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Language: en_GB`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Last-Translator: Allan McRae ... 2013-2019,2021,2024-2025`
- Entry structure:
  - 359 runtime message entries (plus header entry).
  - 8 pluralized entries.
  - 359 `c-format` entries.
- Validation snapshot:
  - `msgfmt --statistics`: 359 translated, 0 untranslated.
  - `msgfmt --check --check-format`: no errors.

## Dependencies
- GNU gettext tooling and pacman localization pipeline.
- Runtime dependency on locale selection and `libintl` message lookup.
- Same source anchor set as other catalogs, dominated by:
  - `src/pacman/pacman.c`
  - `src/pacman/util.c`
  - `src/pacman/callback.c`
  - `src/pacman/sync.c`
  - `src/pacman/package.c`

## Integration Role
Acts as a near-default language variant for users preferring UK spelling and conventions. Because it is complete, it can function as a stable reference catalog for reviewing msgid changes and placeholder behavior.

## Risks
- Even with same-language mapping, untranslated gaps would be highly visible; currently none were detected.
- High `c-format` coverage requires continuous format-check enforcement when msgids evolve.
- As a variant locale, subtle wording drift from canonical English can affect consistency across docs/support scripts if not maintained.

## Study Notes
- Catalog completeness and clean format checks make this file useful as a baseline during l10n QA.
- Being ASCII-only reduces encoding risk compared with non-Latin catalogs.
