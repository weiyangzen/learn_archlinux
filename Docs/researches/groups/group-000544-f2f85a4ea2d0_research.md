# Group Research: group-000544-f2f85a4ea2d0

## Scope summary
This group covers four pacman script localization catalogs under `sources/arch-packaging/pacman/scripts/po/` for Basque (`eu`), Basque Spain (`eu_ES`), Finnish (`fi`), and French (`fr`). All are text PO files and were fully readable in local workspace.

## Group findings
- All four files target the same core script surface and reference 69 script/module files each.
- Reference concentration is stable across locales: `makepkg.sh.in`, `pacman-key.sh.in`, `repo-add.sh.in`, then `libmakepkg/*` modules.
- All files pass `msgfmt -c --check-format`, reducing placeholder-format regression risk.
- Translation completion varies significantly:
  - `eu`: 318 translated / 59 untranslated
  - `eu_ES`: 316 translated / 61 untranslated
  - `fi`: 295 translated / 82 untranslated
  - `fr`: 352 translated / 25 untranslated
- Locale-specific plural rules are present and valid (`fr` uses 3-form plural logic, others 2-form).

## Risks across the group
- Uneven completion means user experience quality differs materially by locale.
- `eu` and `eu_ES` duplication increases drift/maintenance risk.
- Untranslated messages are concentrated in operational/security-adjacent flows (`pacman-key`, `repo-add`, selected `libmakepkg` checks).

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/pacman/scripts/po/eu.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/po/eu_ES.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/po/fi.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/po/fr.po_research.md`
