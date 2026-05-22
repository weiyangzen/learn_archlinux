# Research: sources/arch-packaging/pacman/scripts/libmakepkg/tidy/10-libtool.sh.in

## Purpose
Defines `tidy_libtool`, a tidy step that removes generated libtool archive files (`*.la`) from package payloads when disabled via packaging options.

## Important symbols and config
- Guard variable: `LIBMAKEPKG_TIDY_LIBTOOL_SH`.
- Shared library root: `MAKEPKG_LIBRARY=${MAKEPKG_LIBRARY:-'@libmakepkgdir@'}`.
- Required helper modules:
  - `util/message.sh`
  - `util/option.sh`
- Option/hook registration:
  - `packaging_options+=('libtool')`
  - `tidy_remove+=('tidy_libtool')`
- Main function:
  - `tidy_libtool()` checks `check_option "libtool" "n"`.
  - Logs status and executes: `find . ! -type d -name "*.la" -exec rm -f -- '{}' +`.

## Dependencies
- GNU/POSIX shell utilities: `find`, `rm`.
- makepkg global arrays and option-checking helper.
- gettext-enabled message formatting.

## Integration role
A lightweight early tidy pass (`10-` prefix) that removes libtool metadata files from staged package trees to reduce clutter and avoid downstream dependency artifacts.

## Risks
- Global filesystem traversal under current directory can remove intentional `.la` files in niche packages.
- Depends on consistent current working directory being package root.

## Study notes
- This module removes by filename pattern only; no ELF or package-type introspection.
- Consistent structure with other tidy modules makes ordering and registration predictable.
