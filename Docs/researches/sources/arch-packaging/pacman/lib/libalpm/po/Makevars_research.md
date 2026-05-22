# Research: sources/arch-packaging/pacman/lib/libalpm/po/Makevars

## Purpose
`Makevars` configures gettext extraction/build behavior for the libalpm PO subtree.

## Important symbols/config
- `DOMAIN = libalpm`: gettext domain for produced catalogs.
- `subdir = lib/libalpm/po`, `top_builddir = ../../../`: directory topology for autotools/gettext integration.
- `XGETTEXT_OPTIONS`:
  - `--keyword=_` with `c-format` flag.
  - `--keyword=_n:1,2` with `c-format` flags on both plural arguments.
- `COPYRIGHT_HOLDER = Pacman Development Team <pacman-dev@lists.archlinux.org>`.
- `MSGID_BUGS_ADDRESS = https://gitlab.archlinux.org/pacman/pacman/-/issues`.
- `EXTRA_LOCALE_CATEGORIES` left empty (only `LC_MESSAGES` effectively used).

## Dependencies
- GNU gettext (`xgettext`) and autotools gettext make templates.
- Source files listed in `POTFILES.in` must use `_`/`_n` consistently for extraction.

## Integration role
- Governs canonical message extraction and POT metadata for libalpm.
- Ensures format-string aware extraction (`c-format`) to catch placeholder issues.

## Risks
- Incorrect keyword/flag configuration would miss strings or validate placeholders incorrectly.
- `subdir`/`top_builddir` drift after tree refactors can break translation regeneration.

## Study notes
- This file is the central contract between libalpm C sources and gettext tooling behavior.
