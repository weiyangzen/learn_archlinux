# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/missing_backup.sh.in

## Purpose
Adds a warning lint hook (`warn_missing_backup`) that verifies each declared `backup` array entry points to an existing file during package creation.

## Important symbols and config
- `LIBMAKEPKG_LINT_PACKAGE_MISSING_BACKUP_SH`: include guard.
- `MAKEPKG_LIBRARY` template-backed library directory fallback.
- `source "$MAKEPKG_LIBRARY/util/message.sh"`: imports warning/gettext helpers.
- `lint_package_functions+=('warn_missing_backup')`: registers module function.
- `warn_missing_backup()`:
  - Iterates `for file in "${backup[@]}"`.
  - Checks `[[ ! -f $file ]]` and warns if missing.
  - Uses localized format: `"%s entry file not in package : %s"`, with label `backup`.

## Dependencies
- Bash arrays and conditionals.
- `backup` array expected from PKGBUILD/package metadata context.
- Message utility layer (`warning`, `gettext`).

## Integration role
Supports package metadata consistency checking by flagging stale or incorrect backup declarations that would not map to actual packaged files.

## Risks and edge cases
- Uses `-f` (regular files only); backup entries that are symlinks or non-regular nodes may be warned even if intentionally packaged.
- Assumes entries are checked in current working context; correctness depends on how `backup` paths are represented at call time.
- Warning-only policy means broken backup metadata does not fail build by itself.

## Study notes
- Unlike dotfile/newline checks, this function always returns `0`, indicating advisory lint severity.
- The check helps reduce post-install configuration management surprises in pacman.
