# Research: sources/base-system/bash/po/LINGUAS

## Purpose
Declares the set of translation locales maintained in Bash's `po/` directory for gettext workflows.

## Important Symbols / Config
- Locale tokens are space-separated on one line.
- Includes `en@quot` and `en@boldquot` synthetic English catalogs for quotation-style variants.
- Includes mainstream locales and region variants like `pt_BR`, `zh_CN`, `zh_TW`.

## Dependencies
- Consumed by gettext-driven make targets during distribution and translation maintenance.
- Aligns with generated/maintained `.po` and `.gmo` assets referenced by `Makefile.in.in` and `Makevars`.

## Integration Role
Acts as the authoritative language scope for localization packaging and update operations in the Bash build tree.

## Risks
- Adding a locale without matching `.po`/catalog support can break update or dist expectations.
- Removing a locale can silently drop language artifacts from shipped tarballs/install outputs.

## Study Notes
- File is tiny but high-impact for release completeness.
- Presence of `en@*` entries matches the custom rules in `Rules-quot`.
