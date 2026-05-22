# Research: `sources/arch-packaging/pacman/scripts/po/nb.po`

## Purpose
Norwegian Bokmal (`nb`) gettext catalog for pacman shell tooling, translating command help text, status messages, and error diagnostics across pacman packaging scripts.

## File Profile
- Type: UTF-8 GNU gettext `.po`
- Size: 65,283 bytes
- Length: 1,934 lines
- Domain context: `pacman-scripts`

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language: nb`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Formatting-sensitive entries:
  - `#, sh-printf-format` appears 202 times.
- Message volume:
  - 377 translatable source entries (excluding header)
  - 2 pluralized msgids with `msgstr[0]` and `msgstr[1]`.

## Dependencies
- Built from shell gettext markers configured in `scripts/po/meson.build` (`_` and `_n`).
- Shares the same source-reference footprint as other pacman script locales, primarily:
  - `scripts/makepkg.sh.in` (119 refs)
  - `scripts/pacman-key.sh.in` (77 refs)
  - `scripts/repo-add.sh.in` (63 refs)
  - `scripts/libmakepkg/integrity/verify_signature.sh.in` (22 refs)

## Integration Role
Provides high-coverage Norwegian localization at runtime for pacman script interfaces. This is the most complete file among the three locale catalogs in this manifest.

## Risks
- `msgfmt --statistics` reports `376 translated, 1 untranslated`.
- Remaining untranslated entry:
  - `scripts/libmakepkg/lint_pkgbuild/arch.sh.in:91`
  - `msgid`: `Overriden %s in package_%s() contains value not in global directive: '%s'`
- Because many entries are format-strings, `%s` placeholder integrity remains the key maintenance risk.

## Study Notes
- `msgfmt -c -o /dev/null` passes.
- No fuzzy flags and no obsolete entries were found.
- This locale can likely reach full coverage with a single targeted translation fix in `lint_pkgbuild` diagnostics.
