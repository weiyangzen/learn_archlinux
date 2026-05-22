# Research: sources/arch-packaging/pacman/scripts/po/Makevars

## Purpose
Provides gettext build variables for the pacman scripts PO directory.

## Important symbols/config
- `DOMAIN = pacman-scripts`: translation domain name.
- `subdir = scripts/po`, `top_builddir = ../../`: path wiring for build system.
- `XGETTEXT_OPTIONS =` left empty (default extraction behavior).
- `COPYRIGHT_HOLDER = Pacman Development Team <pacman-dev@lists.archlinux.org>`.
- `MSGID_BUGS_ADDRESS = https://gitlab.archlinux.org/pacman/pacman/-/issues` for translation string bug routing.
- `EXTRA_LOCALE_CATEGORIES =` empty, so only normal message catalog usage is expected.

## Dependencies
- GNU gettext make templates consume these variables when generating/updating POT/PO files.
- Project build tooling in `sources/arch-packaging/pacman` expects this layout.

## Integration role
Acts as localization build metadata tying translation assets to project identity, issue tracker, and filesystem layout.

## Risks
- Wrong `DOMAIN` or path variables would decouple catalogs from runtime message lookups.
- Empty `XGETTEXT_OPTIONS` may miss custom extraction edge-cases unless source uses standard gettext patterns.

## Study notes
- Configuration is standard and conservative; low complexity but high leverage.
- Bug-report URL and copyright holder are consistent with modern Arch pacman project hosting.
