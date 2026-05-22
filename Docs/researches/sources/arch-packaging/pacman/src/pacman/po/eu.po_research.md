# Research: `sources/arch-packaging/pacman/src/pacman/po/eu.po`

## Purpose
Basque (`eu`) gettext translation catalog for pacman front-end and test utility output.

## Important symbols/config
- Core gettext structures with source links (`#:`) to pacman C sources.
- Header metadata:
  - `Language: eu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- `#, c-format` tagging on 359 entries.
- Full-file structure: 360 entries, 8 plural keys, 16 plural `msgstr[n]` lines (2-form language).

## Dependencies
- Depends on GNU gettext compile/validation path.
- Bound to text extraction from 14 modules (`src/pacman/*.c` plus `src/util/testpkg.c`), with highest reference density in `pacman.c`, `util.c`, and `callback.c`.

## Integration role
Delivers Basque runtime localization for pacman status output, prompts, conflict handling, and CLI help text.

## Risks
- Translation completeness gap: `286 translated messages, 73 untranslated messages`.
- Highest untranslated concentration mirrors other less-maintained locales: `pacman-conf.c` (21), `sync.c` (10), `testpkg.c` (9), `pacman.c`/`callback.c`.
- Security/operations UX risk from untranslated prompts (e.g., key import and conflict removal confirmations) that may fall back to English during sensitive actions.
- Stale revision metadata (`PO-Revision-Date: 2010-11-29`).

## Study notes
- File type/size: gettext catalog (ASCII classification), 50,420 bytes.
- Validation: `msgfmt -c` passes.
- Compared with `eu_ES.po`, this file has one additional translated entry (`path too long ...`) and broader translator history metadata.
