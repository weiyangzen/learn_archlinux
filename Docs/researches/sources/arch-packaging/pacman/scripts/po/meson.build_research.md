# Research: `sources/arch-packaging/pacman/scripts/po/meson.build`

## Purpose
Meson build snippet that defines gettext extraction/build behavior for pacman shell script translations under the `pacman-scripts` text domain.

## File Profile
- Type: ASCII Meson build script
- Size: 428 bytes
- Length: 15 lines

## Important Symbols / Config
- Core call: `i18n.gettext('pacman-scripts', args: [...])`
- Key extraction/build arguments:
  - `--directory=@0@` with `meson.current_source_dir()`
  - `--msgid-bugs-address=https://gitlab.archlinux.org/pacman/pacman/-/issues`
  - `--copyright-holder="Pacman Development Team <pacman-dev@lists.archlinux.org>"`
  - `--language shell`
- Extraction keywords and format flags:
  - `--keyword=_` with `--flag=_:1:c-format`
  - `--keyword=_n:1,2` with `--flag=_n:1:c-format` and `--flag=_n:2:c-format`

## Dependencies
- Depends on Meson `i18n` module and gettext toolchain during build.
- Drives how strings are extracted from shell sources and mapped into `.po` catalogs (`ko.po`, `lt.po`, `nb.po`, and peers).

## Integration Role
Acts as the translation pipeline contract between shell script source annotations and locale files. If keywords/flags change here, extraction and format validation behavior across all locale catalogs changes.

## Risks
- Misconfigured keywords would silently drop translatable strings from catalogs.
- Incorrect `c-format` flags could allow placeholder mismatches to pass extraction but fail at runtime clarity/usability.
- Tight coupling to shell gettext conventions means refactors in script localization helpers must keep this file in sync.

## Study Notes
- The file is intentionally minimal and stable; most translation quality issues originate in locale catalog completeness, not this build definition.
- Current config matches shell-based plural/non-plural gettext usage (`_`, `_n`) used across pacman scripts.
