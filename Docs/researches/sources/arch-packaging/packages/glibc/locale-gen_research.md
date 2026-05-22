# Research: sources/arch-packaging/packages/glibc/locale-gen

## Purpose
Shell utility to generate locales listed in `/etc/locale.gen` into `/usr/lib/locale`.

## Important symbols/config
- Key paths:
  - `LOCALEGEN=/etc/locale.gen`
  - `LOCALES=/usr/share/i18n/locales`
  - `LOCALES_OVERRIDES=/usr/local/share/i18n/locales`
- Behavior:
  - exits early if locale config missing/empty.
  - removes existing `locale-archive` before regeneration.
  - parses uncommented lines as `<locale> <charset>`.
  - derives `locale_base` and optional `@modifier` for fallback matching.
  - priority lookup: full override -> full vendor locale -> partial override/fallback.
  - invokes `localedef ... || :` (continues on per-locale failure).

## Dependencies
- External commands: `localedef`, standard POSIX shell utilities.
- Locale alias file: `/usr/share/locale/locale.alias`.

## Integration role
- Called from `glibc.install` hooks to produce configured locale data after upgrades.

## Risks
- Deletes archive before regeneration; interrupted execution can temporarily remove locale availability.
- Tolerating localedef failures (`|| :`) may hide broken locale entries.

## Study notes
- Explicitly unsets `POSIXLY_CORRECT` to avoid parsing/behavior differences.
