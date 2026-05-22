# Group Research Trace: `group-000058-8afc046f9142`

## Scope Summary
This group covers Nepali (`ne`) localization artifacts for `archinstall` under `LC_MESSAGES`, including one human-editable source catalog (`base.po`) and one compiled runtime catalog (`base.mo`).

## Files Reviewed (Manifest Order)
1. `sources/arch-packaging/archinstall/archinstall/locales/ne/LC_MESSAGES/base.mo`
2. `sources/arch-packaging/archinstall/archinstall/locales/ne/LC_MESSAGES/base.po`

## Group Findings
- Localization pipeline shape is intact: source `.po` plus compiled `.mo` in canonical gettext path.
- Translation coverage is partial in source catalog (substantial untranslated set), implying likely English fallback for many newer prompts.
- Runtime binary catalog exists and is structurally valid gettext, but message-count discrepancy vs `.po` suggests potential build staleness or differing extraction scope.
- Placeholder-bearing strings and fuzzy markers are present; these are the main quality/safety hotspots for localization maintenance.

## Per-File Research Docs Written
- [base.mo_research.md](/Users/wangweiyang/GitHub/learn_archlinux/Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/ne/LC_MESSAGES/base.mo_research.md)
- [base.po_research.md](/Users/wangweiyang/GitHub/learn_archlinux/Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/ne/LC_MESSAGES/base.po_research.md)
