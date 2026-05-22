# Group Research: `group-000560-6c69ba276c5d`

## Scope summary
This group covers four pacman locale catalogs (`fi`, `fr`, `gl`, `hi`) under `sources/arch-packaging/pacman/src/pacman/po/`. All are UTF-8 gettext `.po` sources for runtime CLI localization.

Shared structural findings across all four files:
- 360 catalog entries each.
- 8 pluralized entry groups each.
- 359 `c-format`-flagged messages each.
- Source references map to 14 upstream files (dominant: `src/pacman/pacman.c`, `src/pacman/util.c`, `src/pacman/callback.c`, `src/pacman/sync.c`, `src/pacman/package.c`).
- `msgfmt -c` validation passes for each file.

Coverage comparison from `msgfmt --statistics`:
- `fi.po`: 286 translated, 73 untranslated.
- `fr.po`: 351 translated, 8 untranslated.
- `gl.po`: 318 translated, 41 untranslated.
- `hi.po`: 344 translated, 15 untranslated.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/fi.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/fr.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/gl.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/src/pacman/po/hi.po_research.md`

## Notes
No binary/unreadable files were present in this manifest; all four files were parseable text catalogs.
