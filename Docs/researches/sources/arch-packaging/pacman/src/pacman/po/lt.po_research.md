# Research: `sources/arch-packaging/pacman/src/pacman/po/lt.po`

## Purpose
Lithuanian gettext localization catalog for Pacman user-visible strings across transaction lifecycle, package checks, prompts, and command help.

## Important Symbols / Config
- File type: GNU gettext `.po` (UTF-8), 55,057 bytes, 2,043 lines.
- Header keys:
- `Project-Id-Version: Arch Linux Pacman package manager`
- `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/pacman/pacman/-/issues`
- `POT-Creation-Date: 2025-11-01 17:34+1000`
- `Language: lt`
- `Plural-Forms: nplurals=4; plural=(...)`
- Coverage and validation:
- `msgfmt --statistics`: 355 translated, 4 untranslated.
- `msgfmt -c -v`: parses successfully.
- Structure indicators:
- ~360 `msgid` entries.
- 8 pluralized entry groups.
- 359 `c-format` entries.

## Dependencies
- GNU gettext plural-rules engine, especially relevant due to 4-form Lithuanian plural expression.
- Meson i18n/gettext extraction and compilation pipeline in `po/meson.build`.
- Same source reference set as sibling locale files, dominated by `pacman.c`, `util.c`, `callback.c`, `sync.c`, and `package.c`.

## Integration Role
Provides localized strings for the `pacman` gettext domain. Correct plural handling here is critical for quantity-sensitive output (`provider`, package count, skip prompts) in Lithuanian.

## Risks
- 1 non-empty untranslated msgid remains (`DownloadUser` user-not-found path), leaving one notable English fallback in an admin/security-relevant code path.
- Complex plural formula is correct syntactically now, but fragile if edited manually.
- `PO-Revision-Date` is not maintained as a live timestamp.

## Study Notes
- No fuzzy markers found.
- Coverage is high and near-complete.
- Review focus should be on pluralized entries whenever upstream msgids change.
