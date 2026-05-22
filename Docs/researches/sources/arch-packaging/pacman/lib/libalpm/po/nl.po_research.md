# Research: sources/arch-packaging/pacman/lib/libalpm/po/nl.po

## Purpose
Dutch (`nl`) gettext catalog translating libalpm status/error outputs.

## Important Symbols / Config
- File type: GNU gettext `.po` (UTF-8), 1254 lines, 34771 bytes.
- Header highlights:
  - `Language: nl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Full-file metrics:
  - `entries=235`
  - `c-format flags=234`
  - `fuzzy=0`
  - `empty msgstr entries=32`
- Source references cover broad libalpm module set; strongest counts in `error.c`, `util.c`, `hook.c`, `signing.c`.

## Dependencies
- Tied to gettext extraction from C `msgid` strings.
- Consumed via locale-aware gettext at runtime after compilation to `.mo`.

## Integration Role
- Provides Dutch localization for package transaction, sync, download, db and filesystem/sandbox diagnostics.
- Built and installed through the same Meson i18n target as other locales.

## Risks
- 32 untranslated entries imply frequent mixed Dutch/English output in edge/error paths.
- Untranslated examples include download-user and directory ownership failures near file tail, often relevant in constrained/system contexts.

## Study Notes
- Catalog has no fuzzy entries (clean state) but incomplete translation coverage.
- Good candidate for QA focused on recently added system-level error strings.
