# Research: `sources/arch-packaging/pacman/src/pacman/po/it.po`

## Purpose
Italian GNU gettext translation catalog for pacman command-line messages, including transactional status, prompts, and diagnostics.

## Important symbols/config
- Gettext catalog constructs: `msgid`, `msgstr`, plural forms (`msgid_plural`, `msgstr[n]`), and file references `#:`.
- Format-sensitive inventory: 359 `c-format` entries.
- Header metadata:
  - `Language: it`
  - `Plural-Forms: nplurals=3; plural=n == 1 ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Last-Translator: Giovanni Scafora <scafora.giovanni@gmail.com>, 2022-2025`
- Structure observed: 360 entries, 8 plural entries, no fuzzy/obsolete entries.

## Dependencies
- Compiled by gettext (`msgfmt`) for locale runtime usage.
- Source references largely target pacman front-end modules (`pacman.c`, `util.c`, `callback.c`, `sync.c`, `package.c`) with additional references to config/query/check and `testpkg` utility.

## Integration role
Provides Italian-language interaction surface for pacman operators, including potentially high-stakes prompts (conflicts/removals, integrity/signature/config errors).

## Risks
- Coverage is effectively complete: `msgfmt --statistics` shows `359 translated messages`.
- Residual risk is upstream string evolution after `POT-Creation-Date`; untranslated newcomers would fall back to English unless this file is regularly refreshed.

## Study notes
- File type: GNU gettext message catalog, UTF-8 text.
- Size: 56,743 bytes.
- Validation: `msgfmt -c --check-format` passes.
