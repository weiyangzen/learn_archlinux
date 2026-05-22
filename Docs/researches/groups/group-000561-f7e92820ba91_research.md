# Group Research: `group-000561-f7e92820ba91`

## Scope summary
This group covers four pacman locale catalogs under `sources/arch-packaging/pacman/src/pacman/po/`: Croatian (`hr`), Hungarian (`hu`), Indonesian (`id`), and Italian (`it`). All are parseable GNU gettext `.po` sources used for pacman CLI localization.

Shared structural findings:
- 360 entries per file.
- 8 pluralized entry groups per file.
- 359 `c-format` entries per file.
- No fuzzy markers and no obsolete (`#~`) entries observed.
- Reference hotspots are consistent across files, mainly `src/pacman/pacman.c`, `src/pacman/util.c`, `src/pacman/callback.c`, `src/pacman/sync.c`, and `src/pacman/package.c`.
- `msgfmt -c --check-format` passes for all four files.

Coverage snapshot (`msgfmt --statistics`):
- `hr.po`: 309 translated, 50 untranslated.
- `hu.po`: 359 translated.
- `id.po`: 349 translated, 10 untranslated.
- `it.po`: 359 translated.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/hr.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/hu.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/id.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/it.po_research.md`

## Notes
No binary or unreadable files in this manifest; all four were text catalogs and were inspected/validated with gettext tooling.
