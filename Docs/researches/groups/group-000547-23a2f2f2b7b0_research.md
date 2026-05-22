# Group Research Trace: `group-000547-23a2f2f2b7b0`

## Scope
Processed manifest files under `sources/arch-packaging/pacman/scripts/po/`:
1. `ko.po`
2. `lt.po`
3. `meson.build`
4. `nb.po`

## Group Summary
- The three `.po` files are locale catalogs for the `pacman-scripts` gettext domain and share a common source-reference graph dominated by `makepkg`, `pacman-key`, and `repo-add` script strings.
- `meson.build` defines the extraction contract (`_`, `_n`, shell language, c-format flags) used to generate/validate these catalogs.
- Translation completeness varies:
  - `ko.po`: 361 translated / 16 untranslated
  - `lt.po`: 364 translated / 13 untranslated
  - `nb.po`: 376 translated / 1 untranslated
- All catalogs pass `msgfmt -c` format validation; no fuzzy or obsolete entries were observed.

## Per-File Research Docs Written
1. `Docs/researches/sources/arch-packaging/pacman/scripts/po/ko.po_research.md`
2. `Docs/researches/sources/arch-packaging/pacman/scripts/po/lt.po_research.md`
3. `Docs/researches/sources/arch-packaging/pacman/scripts/po/meson.build_research.md`
4. `Docs/researches/sources/arch-packaging/pacman/scripts/po/nb.po_research.md`

