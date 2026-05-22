# Research: sources/arch-packaging/pacman/scripts/libmakepkg/tidy/50-zipman.sh.in

## Purpose
Defines `tidy_zipman`, which compresses man/info pages and preserves correct hardlink/symlink relationships after compression.

## Important symbols and config
- Guard variable: `LIBMAKEPKG_TIDY_ZIPMAN_SH`.
- Imports: `util/message.sh`, `util/option.sh`.
- Registers:
  - `packaging_options+=('zipman')`
  - `tidy_modify+=('tidy_zipman')`
- Main logic in `tidy_zipman()`:
  - Runs when `check_option "zipman" "y"` and `MAN_DIRS` is non-empty.
  - Iterates non-compressed man/info files and groups by inode using `@INODECMD@` output.
  - For symlinks referencing a target file, recreates links to `.gz` location.
  - First file per inode: `gzip -9 -n -f`.
  - Additional hardlinked peers: replace with hardlink to first compressed file, set mode `644`.

## Dependencies
- Environment inputs: `MAN_DIRS`, packaging option arrays.
- Tools: `find`, `gzip`, `ln`, `chmod`, `rm`, inode command substitution (`@INODECMD@`).

## Integration role
Mid-stage tidy modifier that normalizes manual/info compression in packaged filesystem trees, reducing size while preserving linkage semantics.

## Risks
- Inode parsing assumes specific `@INODECMD@` output format (`inode` then path split by first space).
- Uses array-like `files[$inode]` without explicit declaration; relies on bash behavior.
- Symlink rewrite uses absolute path in cross-directory case (`/${file}.gz`), depending on package root-relative correctness.

## Study notes
- This module is careful about link topology; not just bulk gzip.
- It explicitly avoids recompressing existing `.gz`/`.bz2` files.
