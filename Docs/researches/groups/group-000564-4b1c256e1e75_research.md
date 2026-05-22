# Group Research Trace: `group-000564-4b1c256e1e75`

## Scope summary
This group covers four pacman locale catalogs under `sources/arch-packaging/pacman/src/pacman/po/`: Romanian (`ro`), Russian (`ru`), Slovak (`sk`), and Slovenian (`sl`).

All four files are UTF-8 gettext text catalogs (not binary), share the same upstream template timestamp (`POT-Creation-Date: 2025-11-01 17:34+1000`), and reference the same 13 pacman source modules. Quality differences are primarily translation completeness and freshness of locale maintenance.

## Cross-file findings
- Structural consistency is strong across all files:
  - 360 `msgid` entries each.
  - 8 plural entries each.
  - 359 `c-format` entries each.
  - no fuzzy flags and no obsolete (`#~`) blocks.
- Translation coverage diverges:
  - `ro`: 344 translated / 15 untranslated.
  - `ru`: 295 translated / 64 untranslated.
  - `sk`: 339 translated / 20 untranslated.
  - `sl`: 300 translated / 59 untranslated.
- Recurrent untranslated hotspots involve newer/advanced paths:
  - sandbox and downloader options (`--disable-sandbox*`, `DownloadUser` errors),
  - path limit and sync conflict paths,
  - `pacman-conf` help/query text (especially in `ru` and `sl`).

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/ro.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/ru.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/sk.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/sl.po_research.md`

## Notes
The requested research outputs for worker slot 14 were limited to `Docs/researches` paths for this group and preserve source-tree-shaped doc naming (`<source_path>_research.md`).
