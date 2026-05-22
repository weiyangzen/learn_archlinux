# Research: sources/arch-packaging/pacman/scripts/po/POTFILES.in

## Purpose
Enumerates source templates scanned for translatable strings when generating `pacman-scripts.pot`.

## Important symbols/config
- Tracks 103 shell/perl template inputs under `scripts/*.in`.
- Covers major user-facing script surfaces:
  - top-level tools (`makepkg.sh.in`, `pacman-key.sh.in`, `repo-add.sh.in`, `pacman-db-upgrade.sh.in`)
  - libmakepkg subsystems (`autodep`, `buildenv`, `executable`, `integrity`, `lint_*`, `source`, `tidy`, `util`, `reproducible`, `srcinfo`).
- Uses relative paths rooted at project top; comments distinguish translation-bearing scripts.

## Dependencies
- `xgettext`/gettext update routines consume this manifest.
- Presence and paths must stay synchronized with actual script/template tree.

## Integration role
Primary extraction manifest connecting implementation scripts to localization catalogs (`.po`) and eventually runtime messages.

## Risks
- New script files with translatable output can be missed if not added here, causing untranslated runtime strings.
- Removed/renamed files left in this list can break extraction jobs or create stale references.

## Study notes
- Acts as a high-signal map of where user-facing text lives in pacman script stack.
- Good maintenance checkpoint after script refactors.
