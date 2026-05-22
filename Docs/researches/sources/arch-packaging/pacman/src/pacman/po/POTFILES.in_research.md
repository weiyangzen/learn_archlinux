# Research: sources/arch-packaging/pacman/src/pacman/po/POTFILES.in

## Purpose
Declare the translatable pacman source files that feed POT template generation.

## Important Symbols / Config
- Includes 19 active source paths across frontend and utilities.
- Main frontend entries include: `callback.c`, `check.c`, `conf.c`, `package.c`, `pacman.c`, `query.c`, `remove.c`, `sync.c`, `upgrade.c`, `util.c`.
- Utility entries include: `pacman-conf.c`, `src/util/testpkg.c`, `src/util/vercmp.c`.
- Explicitly commented-out files (`ini.c`, `util-common.c`) marked as non-translatable/disabled.

## Dependencies
- Consumed by gettext extraction via `xgettext` configured in `Makevars`.
- Must align with real source tree paths and macro usage (`_`, `_n`).

## Integration Role
- Defines i18n coverage boundary for pacman CLI and helper tools; missing path means untranslated runtime strings.

## Risks
- New files with user-facing strings can be missed if not added, causing localization regressions.
- Commented paths can become stale if those files later gain translatable content.

## Study Notes
- Source-reference distribution in current `.po` catalogs strongly reflects this manifest (largest share from `src/pacman/pacman.c`).
