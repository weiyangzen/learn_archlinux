# Research: sources/arch-packaging/pacman/src/pacman/po/Makevars

## Purpose
Configure GNU gettext extraction/build behavior for pacman’s `po/` directory.

## Important Symbols / Config
- `DOMAIN = pacman`: translation domain for message catalogs.
- `subdir = src/pacman/po`, `top_builddir = ../../../`: path mapping for build system.
- `XGETTEXT_OPTIONS` defines extracted macros and format checks:
- `--keyword=_ --flag=_:1:c-format`
- `--keyword=_n:1,2 --flag=_n:1:c-format --flag=_n:2:c-format`
- `COPYRIGHT_HOLDER = Pacman Development Team <pacman-dev@lists.archlinux.org>`.
- `MSGID_BUGS_ADDRESS = https://gitlab.archlinux.org/pacman/pacman/-/issues`.
- `EXTRA_LOCALE_CATEGORIES` intentionally empty.

## Dependencies
- Depends on gettext tooling (`xgettext`, `msgfmt`) and source-file list from `POTFILES.in`.
- Coupled to pacman C code using `_()` and `_n()` macros.

## Integration Role
- Core i18n extraction policy file: determines which calls become translatable strings and enforces `c-format` checks for safety.

## Risks
- Missing keyword/flag updates when new translation macros are introduced would silently drop messages from POT generation.
- `subdir`/`top_builddir` are brittle to directory moves and must track tree refactors.

## Study Notes
- The explicit `_n` dual-argument flags show deliberate plural-message handling quality control.
