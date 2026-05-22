# Research: sources/arch-packaging/pacman/scripts/libmakepkg/tidy/90-emptydirs.sh.in

## Purpose
Provides final cleanup step `tidy_emptydirs` to remove empty directories from staged package content when configured.

## Important symbols and config
- Sourcing guard: `LIBMAKEPKG_TIDY_EMPTYDIRS_SH`.
- Imports from `MAKEPKG_LIBRARY`:
  - `util/message.sh`
  - `util/option.sh`
- Registration:
  - `packaging_options+=('emptydirs')`
  - `tidy_remove+=('tidy_emptydirs')`
- Function behavior:
  - Executes when `check_option "emptydirs" "n"`.
  - Uses depth-first traversal: `find . -depth -type d -exec rmdir '{}' \;`.
  - Suppresses non-empty errors via `2>/dev/null`.

## Dependencies
- Standard utilities: `find`, `rmdir`.
- makepkg option/check framework.

## Integration role
Late-stage (`90-`) remover that cleans residual empty directories after other tidy operations have deleted files.

## Risks
- Option default inversion (`n`) can surprise users expecting empties to remain.
- Blind recursive attempt across whole tree; if cwd is wrong, can affect unintended directories.

## Study notes
- Comment documents portability rationale: avoids non-POSIX `find -empty`.
- Depth-first order is necessary so parent dirs become removable after children are processed.
