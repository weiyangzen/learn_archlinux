# Group Research: group-000044-85c06eabf955

## Scope Summary
This group covers Finnish localization assets for `archinstall` base messages:
- one compiled gettext catalog (`base.mo`, binary artifact),
- one editable gettext source catalog (`base.po`, translation source).

The pair forms a standard gettext pipeline: translator-maintained `.po` source compiled to `.mo` runtime catalog at `locales/fi/LC_MESSAGES`.

## Cross-File Integration
- `base.po` is the authoritative editable source.
- `base.mo` is deployable runtime output consumed by gettext during installer execution.
- Message count alignment observed at `687` entries.
- Format-sensitive strings (`python-brace-format`) and uncertain translations are primary quality-control hotspots.

## Key Group Risks
- `.po` to `.mo` synchronization drift.
- Runtime formatting breakage if placeholders diverge during translation edits.
- Terminology and grammar inconsistencies impacting installer clarity in Finnish.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/fi/LC_MESSAGES/base.mo_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/fi/LC_MESSAGES/base.po_research.md`
