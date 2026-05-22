# Group Research Trace: group-000558-f4e40c0c992c

## Scope
Manifest subset covers four pacman localization catalogs under `sources/arch-packaging/pacman/src/pacman/po/`:
- `de.po` (German)
- `el.po` (Greek)
- `en_GB.po` (English UK)
- `eo.po` (Esperanto)

All files were read from local workspace and validated with gettext checks (`msgfmt --statistics` and `msgfmt --check --check-format`).

## Group-Level Findings
- All four catalogs target the same POT snapshot (`POT-Creation-Date: 2025-11-01 17:34+1000`) and share plural rule shape (`nplurals=2; plural=(n != 1);`).
- Each file carries 359 `c-format` message entries, so placeholder integrity is a central maintenance concern.
- Completeness differs by locale:
  - `el.po`: complete (359 translated)
  - `en_GB.po`: complete (359 translated)
  - `de.po`: partial (344 translated, 15 untranslated)
  - `eo.po`: partial (333 translated, 26 untranslated)
- Integration references are consistent across files, dominated by `src/pacman/pacman.c` and adjacent pacman modules (`util.c`, `callback.c`, `sync.c`, `package.c`).

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/de.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/el.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/en_GB.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/eo.po_research.md`

## Notes
- No binary/unreadable files were present in this manifest subset.
- Outputs were limited to `Docs/researches` paths for this group.
