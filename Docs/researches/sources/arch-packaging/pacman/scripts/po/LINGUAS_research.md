# Research: sources/arch-packaging/pacman/scripts/po/LINGUAS

## Purpose
Declares which language catalogs are part of the pacman scripts localization set.

## Important symbols/config
- 40 enabled language codes are listed (excluding the comment header).
- Includes regional variants (`az_AZ`, `en_GB`, `es_419`, `eu_ES`, `pt_BR`, `zh_CN`, `zh_TW`, `sr@latin`) in addition to base languages.
- Format is one locale tag per line, compatible with GNU gettext build logic.

## Dependencies
- `Makevars` domain/build settings and gettext make rules use this list to decide which `.po` files to process.
- Translation platform synchronization (header references indicate Transifex usage in catalogs).

## Integration role
Serves as the authoritative language inventory for packaging/export of translation catalogs in `scripts/po`.

## Risks
- Locale listed but missing/outdated `.po` file can break translation completeness expectations.
- Removing a locale here effectively drops it from build/install output even if a `.po` exists.

## Study notes
- This list matches the broader `scripts/po` directory language coverage for active locales.
- Useful entry point for auditing translation support policy.
