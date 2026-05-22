# Group Research: group-000174-933c4d24b934

## Scope Summary
This group covers four `aurweb` gettext locale catalogs under `sources/arch-packaging/aurweb/po/`:
- Portuguese (`pt`)
- Brazilian Portuguese (`pt_BR`)
- European Portuguese (`pt_PT`)
- Romanian (`ro`)

All four files are UTF-8 text `.po` catalogs with aligned source references and similar flag patterns (`php-format`, `python-brace-format`).

## Cross-File Findings
- Message footprint is consistent across files: 527 `msgid` blocks (including header), 5 pluralized message groups.
- Integration surface is broad and consistent: mainly `template/`, `html/`, `lib/`, then `scripts/` and `aurweb/`.
- Translation coverage differs significantly:
  - `pt`: 119 translated / 407 untranslated
  - `pt_BR`: 526 translated / 0 untranslated (non-header)
  - `pt_PT`: 368 translated / 158 untranslated
  - `ro`: 322 translated / 204 untranslated
- All catalogs pass `msgfmt --check` syntax/format validation.
- Shared maintenance signal: stale `PO-Revision-Date` headers and a recurring `templaets/` reference typo.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/po/pt.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/pt_BR.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/pt_PT.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/ro.po_research.md`

## Suggested Follow-up for Maintainers
- Use `pt_BR` as a quality baseline when closing gaps in `pt`, `pt_PT`, and `ro`.
- Add CI checks for both gettext syntax (`msgfmt --check`) and locale coverage thresholds.
- Investigate and correct upstream extraction path typo (`templaets/`) to improve translator traceability.
