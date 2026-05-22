# Research: `sources/arch-packaging/pacman/src/pacman/po/es.po`

## Purpose
Spanish (`es`) GNU gettext catalog for the pacman CLI, providing localized user-facing output for transactions, package operations, configuration parsing, dependency/conflict handling, and `testpkg` utility messaging.

## Important symbols/config
- Catalog primitives: `msgid`, `msgstr`, `msgid_plural`, `msgstr[n]`, and source reference markers `#:`.
- Header metadata:
  - `Language: es`
  - `Plural-Forms: nplurals=3; plural=n == 1 ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Content-Type: text/plain; charset=UTF-8`
- Format-sensitive entries: `#, c-format` on 359 entries.
- Full-file counts: 360 `msgid` entries, 8 plural entries, 24 plural `msgstr[n]` lines.

## Dependencies
- Built/validated by GNU gettext tooling (notably `msgfmt`).
- Coupled to extracted strings from 14 pacman/testpkg source modules, including `src/pacman/pacman.c`, `util.c`, `callback.c`, `sync.c`, and `package.c`.

## Integration role
Acts as runtime localization input for Spanish users when pacman resolves gettext domain messages. It affects normal progress output, interactive prompts, and error diagnostics in package management flows.

## Risks
- Coverage is high but not complete: `msgfmt --statistics` reports `359 translated messages` (1 untranslated).
- Header `PO-Revision-Date` remains `2010-11-29`, which is stale as maintenance metadata even though content has newer translators.
- Style consistency risk: mixed lexical choices around "hooks" and directive phrasing can reduce UI uniformity.

## Study notes
- File type/size: UTF-8 text, 57,964 bytes.
- Validation: `msgfmt -c` passes without format/syntax errors.
- Notable quality signal: core operational strings (transaction phases, checksums, conflicts, and `pacman-conf` diagnostics) are broadly translated compared with other locale variants in this group.
