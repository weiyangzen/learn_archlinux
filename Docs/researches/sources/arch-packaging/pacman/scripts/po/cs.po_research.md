# Research: sources/arch-packaging/pacman/scripts/po/cs.po

## Purpose
Czech (`cs`) GNU gettext catalog for `pacman-scripts` output strings. It localizes script messaging for package build, key management, repository database operations, and libmakepkg checks.

## Important symbols and config
- Catalog type: PO file (`UTF-8`), 1940 lines.
- Header keys:
- `Project-Id-Version: Arch Linux Pacman package manager`
- `POT-Creation-Date: 2025-11-01 20:25+1000`
- `Language: cs`
- `Plural-Forms: nplurals=4; plural=(n == 1 && n % 1 == 0) ? 0 : (n >= 2 && n <= 4 && n % 1 == 0) ? 1: (n % 1 != 0 ) ? 2 : 3;`
- Entry volume:
- 378 PO entries total including header (377 translatable messages).
- `msgfmt --statistics`: 376 translated, 1 untranslated, 0 fuzzy.
- Formatting contracts:
- 202 entries with `#, sh-printf-format` require exact placeholder retention.
- 2 pluralized message groups.
- Main referenced producers:
- `scripts/makepkg.sh.in` (119)
- `scripts/pacman-key.sh.in` (77)
- `scripts/repo-add.sh.in` (63)

## Dependencies
- GNU gettext tooling for lifecycle operations and validation.
- Locale-aware runtime in pacman shell scripts.
- Synchronization with evolving string templates in `scripts/*.sh.in` and `scripts/libmakepkg/**`.

## Integration role
Acts as the Czech translation layer in pacman script UX. It is built/installed alongside other locales and selected automatically by process locale at execution time.

## Risks
- Header freshness mismatch: very old `PO-Revision-Date` (`2011-08-08`) and an old `Last-Translator` stamp despite newer contributor comments.
- One untranslated diagnostic remains (same as `ca`):
- `Overriden %s in package_%s() contains value not in global directive: '%s'`
- Czech plural rule is complex (`nplurals=4`); any future manual change can introduce subtle grammar or index mapping issues.

## Study notes
- Coverage spans command help text plus operational failures/success logs, so this file affects both usability and debugging quality.
- No fuzzy or obsolete entries were found; catalog is structurally clean.
