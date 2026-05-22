# Group Research Trace: group-000051-7675cdf5f369

## Scope summary
This group covers Indonesian locale artifacts for `archinstall` under `LC_MESSAGES`:
- one compiled binary catalog (`base.mo`)
- one editable gettext source catalog (`base.po`)

Primary integration concern is localization quality and synchronization between source (`.po`) and compiled runtime payload (`.mo`).

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/id/LC_MESSAGES/base.mo_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/id/LC_MESSAGES/base.po_research.md`

## Group-level findings
- The `.po` file shows partial translation coverage (`240 translated, 156 fuzzy, 175 untranslated` by `msgfmt --statistics`).
- The `.mo` file is valid and loadable as a gettext catalog, but as a derived artifact it may lag if recompilation is not kept in pipeline.
- Highest risk areas are interpolation-safe translations and high-impact installer decision prompts.
