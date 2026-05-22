# Research: `sources/arch-packaging/pacman/scripts/po/lt.po`

## Purpose
Lithuanian (`lt`) gettext catalog for pacman script tooling. It translates command help, progress logs, and failure diagnostics emitted by shell scripts in the pacman packaging stack.

## File Profile
- Type: UTF-8 GNU gettext `.po`
- Size: 66,613 bytes
- Length: 1,964 lines
- Domain context: `pacman-scripts`

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language: lt`
  - `Plural-Forms: nplurals=4; ...`
- Formatting-sensitive entries:
  - `#, sh-printf-format` appears 202 times.
- Message volume:
  - 377 translatable source entries (excluding header)
  - 2 pluralized msgids, each with 4 Lithuanian plural forms (`msgstr[0..3]`).

## Dependencies
- Generated from shell extraction rules (`_`, `_n`) defined in `scripts/po/meson.build`.
- Source-reference distribution mirrors the shared pacman scripts catalog, with largest linkage to:
  - `scripts/makepkg.sh.in` (119 refs)
  - `scripts/pacman-key.sh.in` (77 refs)
  - `scripts/repo-add.sh.in` (63 refs)
  - `scripts/libmakepkg/integrity/verify_signature.sh.in` (22 refs)

## Integration Role
Provides Lithuanian runtime localization for pacman script UX. Changes here affect build-time and package-management command readability for Lithuanian users, especially in option help and validation failures.

## Risks
- `msgfmt --statistics` reports `364 translated, 13 untranslated`.
- Remaining untranslated content is concentrated in validation/error messages (notably `lint_config`, `lint_pkgbuild`, and fossil source-check text), e.g. package suffix checks and `xdata` key/value format errors.
- Placeholder-heavy strings (`%s`) require strict ordering and count preservation to avoid malformed diagnostics.

## Study Notes
- `msgfmt -c -o /dev/null` succeeds (format-correct file).
- No fuzzy markers and no obsolete entries found.
- Translation debt is lower than `ko.po` but still in critical troubleshooting paths; resolving lint/config messages would improve failure-time usability.
