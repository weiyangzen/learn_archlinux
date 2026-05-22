# Group Research: `group-000175-f07b4e929e67`

## Scope summary
This group covers four `aurweb` gettext catalogs under `sources/arch-packaging/aurweb/po/` for Russian, Slovak, Serbian, and Serbian (Serbia regional) locales.

## Cross-file findings
- All four files target the same upstream template vintage (`POT-Creation-Date: 2020-01-31`) and contain 526 effective messages.
- Shared structural characteristics:
  - 66 `php-format` entries per file.
  - 5 pluralized entries per file.
  - 0 fuzzy entries in all files.
  - identical cross-component reference footprint (`html`, `template`, `lib`, `aurweb`, `scripts`, `templates`).
- Completion levels differ materially:
  - `ru.po`: 433/526 translated.
  - `sk.po`: 425/526 translated.
  - `sr.po`: 428/526 translated.
  - `sr_RS.po`: 4/526 translated.
- Shared low-severity data hygiene issue: a source reference comment typo (`templaets/...`) appears in each file.

## Integration implications
- `ru`, `sk`, and `sr` are usable but partially incomplete locales with English fallback segments.
- `sr_RS` is effectively nonfunctional as a full localization and behaves like an almost-empty catalog.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/aurweb/po/ru.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/sk.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/sr.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/sr_RS.po_research.md`
