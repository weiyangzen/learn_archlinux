# Group Research Trace: group-000062-1e1bfc9092bc

## Scope summary
This group covers Brazilian Portuguese localization artifacts for `archinstall` gettext domain `base`:
- Source translation catalog (`base.po`)
- Compiled runtime message catalog (`base.mo`)

Together they represent the editable i18n source (`.po`) and the runtime-delivered binary artifact (`.mo`) for the same locale path.

## Cross-file integration notes
- `base.po` is translator-maintained and includes full installer UI coverage for pt_BR.
- `base.mo` is generated from `base.po` through gettext tooling and consumed at runtime.
- Runtime loading is domain/path-sensitive (`base` in `.../pt_BR/LC_MESSAGES/`).
- Catalogs include recent installer capabilities (seat access choices, Wi-Fi flow, U2F/authentication, removable bootloader install mode).

## Risks at group level
- Regeneration drift: `.po` updates not followed by `.mo` rebuild lead to stale runtime localization.
- Placeholder and fuzzy-entry maintenance risk in `.po` can propagate broken/awkward strings into runtime.
- Binary reviewability gap: `.mo` provenance must be validated via metadata/checksums and reproducible generation.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/pt_BR/LC_MESSAGES/base.mo_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/pt_BR/LC_MESSAGES/base.po_research.md`
