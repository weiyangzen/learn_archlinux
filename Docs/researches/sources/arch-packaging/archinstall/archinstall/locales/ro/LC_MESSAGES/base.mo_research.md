# Research: `sources/arch-packaging/archinstall/archinstall/locales/ro/LC_MESSAGES/base.mo`

## Purpose
Compiled GNU gettext catalog for Romanian (`ro`) UI text in `archinstall` (domain `base`). This is the runtime artifact read by gettext during installer execution.

## Important Symbols / Config
- Binary type: GNU message catalog (little endian), revision `0.0`.
- Catalog payload (from `file`): `352 messages`.
- Path contract: locale tree `locales/ro/LC_MESSAGES/base.mo` matches gettext lookup conventions.
- File metadata: `40055` bytes, regular file.

## Dependencies
- Produced from the sibling source catalog: `base.po` (same directory) via gettext tooling (`msgfmt`).
- Consumed by Python gettext integration inside `archinstall` when Romanian language is selected.
- Implicitly depends on string keys (`msgid`) used in installer code paths (disk setup, networking, profiles, bootloader, etc.).

## Integration Role
- Primary localization payload for Romanian interactive prompts and status text.
- Enables language switching without changing installer business logic.
- Serves as packaged artifact in distribution outputs where runtime gettext reads compiled catalogs rather than `.po` sources.

## Risks
- Opaque binary: review diffs are hard; semantic mistakes are easy to miss without source-level checks.
- Can drift from `base.po` if not regenerated during packaging updates.
- Placeholder/format issues inherited from source translations can surface at runtime (e.g., missing `{}` parameters) even when binary compiles.
- Catalog count (`352`) differs from total source entries in `base.po`; this is expected with fuzzy/untranslated handling but should be monitored in release QA.

## Study Notes
- Provenance context: sibling files are only `base.po` and this compiled `base.mo`, indicating a standard gettext source->compiled pair.
- For validation, compare against fresh compile output from current `base.po` and run installer smoke tests in Romanian language mode.
