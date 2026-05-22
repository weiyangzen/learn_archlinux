# Group Research Trace: `group-000545-55acfc446544`

## Scope summary
This group covers three locale PO catalogs under `sources/arch-packaging/pacman/scripts/po/` for pacman script internationalization:
- Galician (`gl.po`)
- Hindi (`hi.po`)
- Hungarian (`hu.po`)

All three files are UTF-8 gettext catalogs with the same message skeleton (377 translatable entries, 202 `sh-printf-format` entries, 2 plural forms, no fuzzy/obsolete entries), but different translation completion levels.

## Cross-file findings
- Template lineage is current (`POT-Creation-Date: 2025-11-01`), while `PO-Revision-Date` metadata is old in all three catalogs.
- Coverage comparison:
  - `gl.po`: 319/377 translated (84.62%)
  - `hi.po`: 337/377 translated (89.39%)
  - `hu.po`: 376/377 translated (99.73%)
- Main integration touchpoints are shared across catalogs: `makepkg.sh.in`, `pacman-key.sh.in`, `repo-add.sh.in`, and `libmakepkg` submodules.
- Common operational risk is format-string safety (`sh-printf-format`) and locale fallback to English where untranslated entries remain.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/pacman/scripts/po/gl.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/po/hi.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/po/hu.po_research.md`
