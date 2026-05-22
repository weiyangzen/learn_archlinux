# Group Research: group-000541-c34921fef592

## Scope summary
Reviewed three locale PO catalogs under `sources/arch-packaging/pacman/scripts/po/`:
- Catalan (`ca.po`)
- Czech (`cs.po`)
- Danish (`da.po`)

All are UTF-8 gettext message catalogs targeting the same pacman shell-script string set (makepkg, pacman-key, repo-add, pacman-db-upgrade, and libmakepkg submodules).

## Cross-file findings
- Shared structure:
- 378 entries including header (377 translatable messages).
- 202 `sh-printf-format` entries.
- 2 pluralized message groups.
- 0 fuzzy and 0 obsolete entries.
- Coverage status:
- `ca.po`: 376 translated, 1 untranslated.
- `cs.po`: 376 translated, 1 untranslated.
- `da.po`: 346 translated, 31 untranslated.
- Common freshness risk:
- Headers still carry `PO-Revision-Date: 2011-08-08`, so header metadata is not a reliable recency signal.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/pacman/scripts/po/ca.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/po/cs.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/po/da.po_research.md`
