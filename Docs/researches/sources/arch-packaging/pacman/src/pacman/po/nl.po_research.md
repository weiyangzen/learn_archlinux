# Research: sources/arch-packaging/pacman/src/pacman/po/nl.po

## Purpose
Dutch (`nl`) GNU gettext translation catalog for Pacman CLI and helper tooling messages. It localizes user-facing runtime output and prompts emitted across Pacman modules.

## Important symbols/config
- Catalog metadata header:
  - `Language: nl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Entry structure:
  - `msgid` count: 360
  - `msgid_plural` count: 8
  - `msgstr`/`msgstr[n]` lines: 368
- Formatting markers:
  - `#, c-format` on 359 entries (high placeholder-safety sensitivity)
- Untranslated coverage snapshot:
  - 24 entries with empty translation strings.

## Dependencies
- Depends on GNU gettext PO workflow (`xgettext`/`msgmerge`/`msgfmt`) and Pacman build/install i18n steps.
- String references (`#:`) bind this file to source emitters in `src/pacman/*.c` and `src/util/testpkg.c`.

## Integration role
- Loaded at runtime via locale selection (`LANG`/`LC_MESSAGES`) and used by Pacman to display Dutch text.
- Scope spans transaction hooks, dependency/conflict handling, config parsing diagnostics, and command help text.

## Risks
- Incomplete translation set (24 missing) causes mixed Dutch/English UX; missing entries cluster mainly in `src/pacman/pacman.c` and `src/pacman/conf.c`.
- `c-format` entries require exact placeholder compatibility (`%s`, `%d`, ordering); translation edits can introduce runtime formatting defects if not checked with `msgfmt --check-format`.
- Header’s old `PO-Revision-Date`/translator staleness may reduce provenance confidence for current completeness.

## Study notes
- Module reference density is led by: `pacman.c`, `util.c`, `callback.c`, `sync.c`, `package.c`, `conf.c`.
- Missing examples are mostly config/validation and server URL diagnostics, indicating likely drift after newer template updates.
- Good candidate for targeted fill-pass in config parser and top-level command-path messages first.
