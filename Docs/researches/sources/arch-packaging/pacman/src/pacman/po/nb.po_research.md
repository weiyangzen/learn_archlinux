# Research: `sources/arch-packaging/pacman/src/pacman/po/nb.po`

## Purpose
Norwegian Bokmål gettext catalog for Pacman CLI output and prompts.

## Important Symbols / Config
- File type: GNU gettext `.po` (UTF-8), 52,743 bytes, 2,007 lines.
- Header keys:
- `Project-Id-Version: Arch Linux Pacman package manager`
- `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/pacman/pacman/-/issues`
- `POT-Creation-Date: 2025-11-01 17:34+1000`
- `Language: nb`
- `Plural-Forms: nplurals=2; plural=(n != 1);`
- Coverage and validation:
- `msgfmt --statistics`: 359 translated messages (complete set).
- `msgfmt -c -v`: parses successfully.
- Structure indicators:
- ~360 `msgid` entries, 8 plural groups, 359 `c-format` flags.

## Dependencies
- GNU gettext catalog processing and Meson i18n wiring.
- Runtime consumption by Pacman gettext domain from C source references (`pacman.c`, `util.c`, `callback.c`, `sync.c`, `package.c`, etc.).

## Integration Role
Acts as complete Norwegian localization payload for both routine transaction output and edge-condition diagnostics, plus utility text (`testpkg`).

## Risks
- No untranslated messages currently, but placeholder-sensitive entries still depend on strict sync with upstream msgid format changes.
- Header `PO-Revision-Date` remains historical and not a dependable freshness indicator.

## Study Notes
- No fuzzy entries detected.
- Among the reviewed locale files in this group, this is the only fully translated catalog.
