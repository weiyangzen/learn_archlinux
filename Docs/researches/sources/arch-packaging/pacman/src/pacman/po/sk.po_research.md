# Research: `sources/arch-packaging/pacman/src/pacman/po/sk.po`

## Purpose
Slovak (`sk`) gettext catalog for pacman CLI localization. It translates user-facing text for package transactions, dependency/conflict handling, and selected `pacman-conf` command output.

## Important symbols/config
- PO syntax elements: `msgid`/`msgstr`, plural handling with `msgid_plural` and `msgstr[n]`, source references via `#:`.
- Header metadata:
  - `Language: sk`
  - `Plural-Forms: nplurals=4; plural=(n % 1 == 0 && n == 1 ? 0 : n % 1 == 0 && n >= 2 && n <= 4 ? 1 : n % 1 != 0 ? 2: 3);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `PO-Revision-Date: 2010-11-29 23:17+0000`
  - `Last-Translator: Martin Plávala <martinplavala@gmail.com>, 2023`
- Entry/format profile:
  - 360 `msgid` entries, 8 plural entries.
  - 359 `#, c-format` entries.
  - 0 fuzzy, 0 obsolete blocks.

## Dependencies
- GNU gettext tooling for syntax/format checks and MO generation.
- Catalog references strings from 13 `src/pacman/*.c` files, notably `callback.c`, `conf.c`, `sync.c`, `pacman.c`, `pacman-conf.c`, and `util.c`.

## Integration role
Acts as Slovak localization input in pacman runtime, controlling terminal prompts, state transitions, and error/help text for standard package management operations.

## Risks
- Moderate incompleteness: `339 translated messages, 20 untranslated messages`.
- Remaining untranslated items concentrate in newer/conflict-heavy paths (`sync.c`, sandbox options in `pacman.c`, and multiple `pacman-conf.c` strings), causing partial English fallback.
- One translated line quality issue appears in early content (`"riešim závislosti....."` with repeated periods), suggesting minor style cleanup debt.

## Study notes
- File type/size: UTF-8 gettext catalog, 54,536 bytes, 2,034 lines.
- Integrity fingerprint: `sha256 2ac659ef225b59e8ae4734de2e9760fdf1083d08d1979eda664ce0a3516cefa2`.
- Validation passes with no format/fuzzy/obsolete failures; primary improvement path is closing untranslated operational and `pacman-conf` strings.
