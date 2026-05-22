# Research: sources/arch-packaging/pacman/src/pacman/po/el.po

## Purpose
Greek (`el`) GNU gettext catalog for pacman user-facing output. It localizes command descriptions, warnings/errors, prompts, and status text emitted by pacman-related executables.

## Important Symbols / Config
- File type: UTF-8 PO catalog, 63,382 bytes, 2,032 lines.
- Header keys:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Language: el`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Last-Translator: carmik, 2025`
- Entry structure:
  - 359 runtime message entries (plus header entry).
  - 8 pluralized entries.
  - 359 `c-format` entries.
- Validation snapshot:
  - `msgfmt --statistics`: 359 translated, 0 untranslated.
  - `msgfmt --check --check-format`: clean (no reported issues).

## Dependencies
- GNU gettext ecosystem for extraction/merge/validation.
- Pacman runtime locale loading (`libintl`).
- Heavily tied to source message references in:
  - `src/pacman/pacman.c`, `util.c`, `callback.c`, `sync.c`, `package.c`
  - plus support paths like `conf.c`, `check.c`, `pacman-conf.c`, `query.c`.

## Integration Role
Serves as complete Greek localization for current POT snapshot, covering transaction flow messaging, package/database operations, and command-line help text.

## Risks
- `c-format` density means every upstream msgid change requires strict placeholder validation to avoid runtime formatting bugs.
- Header `PO-Revision-Date` remains old despite recent translator attribution; workflow metadata may be inconsistent.
- Localization quality is syntactically valid, but semantic quality still depends on translator review for technical terminology.

## Study Notes
- No untranslated, fuzzy, or obsolete entries observed, indicating high catalog completeness.
- Catalog includes both end-user informational text and low-level error surfaces (config parsing and callback events), so it directly affects debuggability for Greek-speaking users.
