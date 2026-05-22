# Group Research: group-000559-c7b8ccfc3411

## Scope Summary
This group covers four pacman locale catalogs in `sources/arch-packaging/pacman/src/pacman/po/`:
- Spanish (`es`)
- Spanish (Latin America) (`es_419`)
- Basque (`eu`)
- Basque (Spain) (`eu_ES`)

All four are GNU gettext PO files generated from the same `pacman`/`testpkg` source string set (14 referenced modules). They share identical entry topology (360 message IDs, 8 plural keys) and rely on `msgfmt`-validated `c-format` placeholder integrity.

## Group Findings
- Build/runtime role: these files drive localized pacman CLI UX (progress output, prompts, diagnostics, and command help).
- Validation status: all four pass `msgfmt -c` (no format syntax failures).
- Coverage varies materially:
  - `es`: 359 translated (near-complete)
  - `es_419`: 293 translated / 66 untranslated
  - `eu`: 286 translated / 73 untranslated
  - `eu_ES`: 285 translated / 74 untranslated
- Common untranslated hotspot modules across incomplete locales: `src/pacman/pacman-conf.c`, `src/pacman/sync.c`, `src/util/testpkg.c`, plus parts of `pacman.c` and `callback.c`.
- Quality anomaly detected: in `es_419`, the translation for `Running pre-transaction hooks...` conveys a failure message, creating potential misleading UX during normal operation.
- `eu_ES` is almost a clone of `eu` with locale header/team differences and one extra missing translation (`path too long...`).

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/es.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/es_419.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/eu.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/eu_ES.po_research.md`
