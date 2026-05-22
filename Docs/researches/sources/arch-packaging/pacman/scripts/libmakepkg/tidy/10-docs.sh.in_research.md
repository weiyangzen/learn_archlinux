# Research: sources/arch-packaging/pacman/scripts/libmakepkg/tidy/10-docs.sh.in

## Purpose
Implements the `tidy_docs` cleanup step in makepkg’s tidy pipeline. It removes documentation directories from package contents when the `docs` packaging option is disabled.

## Important symbols and config
- Guard: `LIBMAKEPKG_TIDY_DOCS_SH` prevents double sourcing.
- `MAKEPKG_LIBRARY` defaults to `@libmakepkgdir@` and is used to source shared helpers.
- Imports:
  - `util/message.sh` for `msg2` logging.
  - `util/option.sh` for `check_option`.
- Registers behavior:
  - `packaging_options+=('docs')`
  - `tidy_remove+=('tidy_docs')`
- Core logic:
  - `tidy_docs()` runs when `check_option "docs" "n"` is true and `DOC_DIRS` is non-empty.
  - Removes all configured doc targets via `rm -rf -- ${DOC_DIRS[@]}`.

## Dependencies
- Runtime environment from makepkg (`DOC_DIRS`, `packaging_options`, `tidy_remove`).
- POSIX tooling: `rm`.
- i18n helper `gettext` expected in surrounding environment.

## Integration role
Early stage tidy rule (`10-` prefix) focused on size reduction by dropping docs. It integrates by appending a removal function to the `tidy_remove` hook list.

## Risks
- Uses unquoted array expansion in `rm -rf -- ${DOC_DIRS[@]}`; path entries with spaces are fragile.
- If `DOC_DIRS` is misconfigured, broad deletions are possible.
- Behavior is opt-out via packaging option; packagers must deliberately keep docs.

## Study notes
- The option gate is inverted relative to user expectation: removal occurs when `docs` is set to `n`.
- Uses direct directory removal rather than file-by-file filtering, keeping implementation simple but blunt.
