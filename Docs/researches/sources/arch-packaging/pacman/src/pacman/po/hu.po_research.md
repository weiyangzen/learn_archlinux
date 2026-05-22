# Research: `sources/arch-packaging/pacman/src/pacman/po/hu.po`

## Purpose
Hungarian GNU gettext catalog for `pacman` CLI output. It translates transaction messages, prompts, errors, and command help into Hungarian.

## Important symbols/config
- Gettext message primitives: `msgid`, `msgstr`, `msgid_plural`, `msgstr[n]`, `#:`.
- Format-tagged entries: 359 `c-format` messages.
- Header metadata:
  - `Language: hu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Last-Translator: summoner <summoner@disroot.org>, 2025`
- Structure observed: 360 entries, 8 plural entries, no fuzzy/obsolete entries.

## Dependencies
- Consumed by GNU gettext (`msgfmt`) for locale binary generation.
- Source reference graph aligns with pacman front-end modules, dominated by `src/pacman/pacman.c`, `util.c`, `callback.c`, `sync.c`, and `package.c`.

## Integration role
Acts as the Hungarian locale layer for pacman runtime behavior, improving usability for local operators when reading prompts, warnings, and failures.

## Risks
- Coverage level is high: `msgfmt --statistics` reports `359 translated messages` (effectively full translation except the header entry).
- Remaining risk is drift with upstream template changes; missing/future entries can silently reintroduce English strings unless periodic sync is maintained.

## Study notes
- File type: GNU gettext message catalog, UTF-8 text.
- Size: 57,828 bytes.
- Validation: `msgfmt -c --check-format` passes.
