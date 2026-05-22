# Group Research Trace: `group-000048-094cda4735c7`

## Scope
Worker slot: `20`

Manifest files processed in order:
1. `sources/arch-packaging/archinstall/archinstall/locales/he/LC_MESSAGES/base.mo` (binary)
2. `sources/arch-packaging/archinstall/archinstall/locales/he/LC_MESSAGES/base.po` (text)

## Group Summary
This group captures Hebrew localization assets for `archinstall` under gettext conventions:
- `base.po` is the human-editable translation source.
- `base.mo` is the compiled runtime catalog consumed by the installer.

Key cross-file findings:
- Runtime coverage is constrained by PO completion level: 454 translated, 95 fuzzy, 125 untranslated.
- Formatting integrity checks passed (`msgfmt --check --check-format`), reducing placeholder-format failure risk.
- Localization risk is mainly completeness/consistency, not catalog structural validity.

## Per-File Research Outputs
1. `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/he/LC_MESSAGES/base.mo_research.md`
2. `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/he/LC_MESSAGES/base.po_research.md`
