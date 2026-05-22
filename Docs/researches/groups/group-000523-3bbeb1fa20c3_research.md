# Group Research Trace: group-000523-3bbeb1fa20c3

## Scope
Manifest slice covers seven gettext locale catalogs under `sources/arch-packaging/pacman/lib/libalpm/po`:
- Russian (`ru`)
- Slovak (`sk`)
- Slovenian (`sl`)
- Serbian Cyrillic (`sr`)
- Serbian Latin (`sr@latin`)
- Swedish (`sv`)
- Turkish (`tr`)

## Group-Level Findings
- All files are readable text GNU gettext catalogs and are locally detected as UTF-8.
- Structural parity is high across files: `235` entries each, with `234` `c-format` entries.
- Completion varies significantly: `sv` is fully translated, `tr` moderate gaps, `sr/sr@latin` medium gaps, `ru/sk/sl` larger gaps.
- Fuzzy markers appear only in `ru`, `sk`, and `sl` (2 each), specifically around download-initialization and move-failure strings.
- Source integration is shared: domain `libalpm`, sources listed in `POTFILES.in`, locales enabled via `LINGUAS`, and Meson gettext wiring.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/ru.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/sk.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/sl.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/sr.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/sr@latin.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/sv.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/po/tr.po_research.md`
