# Research: sources/arch-packaging/packages/glibc/locale.gen.txt

## Purpose
Template header for `/etc/locale.gen`, documenting locale generation format and data sources.

## Important symbols/config
- Describes required line format: `<locale> <charset>`.
- References source catalogs:
  - locales in `/usr/share/i18n/locales`
  - charmaps in `/usr/share/i18n/charmaps`
  - supported list in `/usr/share/i18n/SUPPORTED`
- Instructs users to uncomment desired locales.

## Dependencies
- Consumed by `package_glibc()` when generating `/etc/locale.gen` baseline.

## Integration role
- User-facing configuration scaffold for `locale-gen` workflow.

## Risks
- If documentation diverges from script behavior, users may configure invalid entries.

## Study notes
- File currently includes explanatory preamble only; actual supported entries are appended during packaging.
