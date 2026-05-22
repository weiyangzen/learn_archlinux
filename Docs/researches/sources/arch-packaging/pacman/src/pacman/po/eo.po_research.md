# Research: sources/arch-packaging/pacman/src/pacman/po/eo.po

## Purpose
Esperanto (`eo`) gettext catalog for pacman UI/output localization. It maps pacman operational strings into Esperanto for CLI help, transaction reporting, and error handling.

## Important Symbols / Config
- File type: UTF-8 PO catalog, 51,990 bytes, 2,010 lines.
- Header keys:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Language: eo`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Last-Translator: Jakub Szafranek Fabijan ... 2025`
- Entry structure:
  - 359 runtime message entries (plus header entry).
  - 8 pluralized entries.
  - 359 `c-format` entries.
- Validation snapshot:
  - `msgfmt --statistics`: 333 translated, 26 untranslated.
  - `msgfmt --check --check-format`: no syntax/format failures.

## Dependencies
- gettext compilation and merge cycle in pacman source tree.
- Runtime locale resolution by pacman binaries through `libintl`.
- Message source references mostly from:
  - `src/pacman/pacman.c`, `util.c`, `callback.c`, `sync.c`, `package.c`
  - plus `conf.c`, `check.c`, `pacman-conf.c`, and utility/test modules.

## Integration Role
Provides Esperanto UI coverage for package transactions and diagnostics, with fallback to English for untranslated messages.

## Risks
- 26 untranslated entries increase mixed-language output probability in real workflows.
- Untranslated set includes technical/configuration paths (e.g., callback/event and sysroot/config messages), impacting troubleshooting clarity.
- `c-format` heavy catalog remains sensitive to placeholder mismatches when updating translations.

## Study Notes
- No fuzzy/obsolete entries were detected, indicating maintenance cleanup is happening even though completeness is not yet achieved.
- Untranslated entries skew toward less common operational branches, suggesting primary workflows were prioritized first.
