# Group Research: group-000173-0e8870a6c748 (Worker slot 23)

## Group summary
This group contains four `aurweb` gettext localization catalogs under `sources/arch-packaging/aurweb/po/` for Norwegian Bokmål variants (`nb`, `nb_NO`), Dutch (`nl`), and Polish (`pl`). All files are text PO catalogs with consistent upstream template date (`2020-01-31`) and no `msgctxt` usage.

Cross-file findings:
- Entry volume is uniform (~527 entries each), indicating same POT baseline.
- Translation completeness varies strongly:
  - `nl`: high coverage (499 translated / 27 untranslated).
  - `nb`: moderate coverage (449 / 77).
  - `pl`: moderate-lower coverage (430 / 96).
  - `nb_NO`: low coverage (144 / 382).
- Top integration touchpoints are shared across locales (`lib/pkgbasefuncs.inc.php`, `template/account_edit_form.php`, `lib/acctfuncs.inc.php`, `html/home.php`, package templates, `scripts/notify.py`).
- Primary systemic risk is mixed-language UX from untranslated strings, with extra consistency risk between `nb` and `nb_NO` due to overlap but divergent completion.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/aurweb/po/nb.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/nb_NO.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/nl.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/pl.po_research.md`

## Notes
All manifest-listed files were read from local workspace and analyzed directly; no web resources were used.
