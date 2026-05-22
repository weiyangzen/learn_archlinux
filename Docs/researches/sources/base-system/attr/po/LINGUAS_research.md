# Research: sources/base-system/attr/po/LINGUAS

## Purpose
Declares enabled translation locales for gettext catalog build/install.

## Important symbols/config
- Primary locales: `cs de es fr gl ka nl pl sv`.
- Quote helper locales: `en@boldquot`, `en@quot`.

## Dependencies
- Consumed by gettext/autotools make rules in `po/`.
- Should align with actual `.po` files present.

## Integration role
Acts as the catalog inclusion switchboard for package localization outputs.

## Risks
- Missing locale entries prevent `.po` files from being built.
- Extra entries without backing files can break or warn in i18n tasks.

## Study notes
- Locale set mixes old and recently updated translations (for example `ka`).
