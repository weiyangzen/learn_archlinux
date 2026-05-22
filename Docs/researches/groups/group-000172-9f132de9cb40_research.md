# Group Research Trace: group-000172-9f132de9cb40

## Scope Summary
This group covers four `aurweb` gettext locale catalogs under `sources/arch-packaging/aurweb/po/`: Italian (`it`), Japanese (`ja`), Korean (`ko`), and Lithuanian (`lt`).

Cross-file observations:
- All four files target the same message universe: 526 translatable entries plus header, with 5 pluralized units and 66 `php-format` units.
- Shared extraction footprint is dominated by `lib/pkgbasefuncs.inc.php`, `template/account_edit_form.php`, `lib/acctfuncs.inc.php`, and `html/home.php`, so package-base operations and account UX drive localization surface area.
- Coverage maturity differs sharply:
  - `it.po`: fully translated (0 untranslated).
  - `ja.po`: mostly complete (27 untranslated).
  - `ko.po` and `lt.po`: untranslated scaffolds (526 untranslated each).
- Placeholder integrity checks surfaced mismatch counts of 5 (`it`), 9 (`ja`), 71 (`ko`), 71 (`lt`), with large counts in `ko`/`lt` largely attributable to empty `msgstr` values.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/aurweb/po/it.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/ja.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/ko.po_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/po/lt.po_research.md`
