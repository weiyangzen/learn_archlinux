# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/file_names.sh.in

## Purpose
Implements `lint_file_names`, a package lint check that detects newline characters in packaged paths, which are incompatible with ALPM local database format.

## Important symbols and config
- `LIBMAKEPKG_LINT_PACKAGE_FILE_NAMES_SH`: source-once sentinel.
- `MAKEPKG_LIBRARY` fallback and `source "$MAKEPKG_LIBRARY/util/message.sh"`.
- `lint_package_functions+=('lint_file_names')`: module registration.
- `lint_file_names()`:
  - Executes `find "$pkgdir" -name \*$'\n'\*` to locate problematic paths.
  - Stores results via `mapfile -t paths`.
  - Emits one aggregate error plus path list to stderr.
  - Sets `ret=1` when any offending path is found.

## Dependencies
- Bash features: ANSI-C quoting `$'\n'`, arrays, `mapfile`.
- External `find` command.
- Shared message layer functions (`error`, `gettext`).

## Integration role
Provides filename validation within the `lint_package` stage to prevent creation of packages whose metadata cannot be safely represented/managed by pacman’s ALPM database tooling.

## Risks and edge cases
- Check is specific to newline characters; other problematic control characters are out of scope.
- Printing raw offending paths to stderr may make logs hard to parse if control chars are present.
- Depends on `find -name` behavior with embedded newlines (works in GNU find; portability assumptions are implicit).

## Study notes
- The comment documents a direct contract with ALPM DB constraints, making this a correctness rather than style lint.
- Returns non-zero on violations, so it can block package acceptance in strict lint flows.
