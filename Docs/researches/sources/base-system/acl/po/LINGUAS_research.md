# Research: sources/base-system/acl/po/LINGUAS

## Purpose
Declares which translation locales are built/distributed for ACL’s gettext catalogs.

## Important Symbols / Config
- Active language catalogs: `de es fr gl ka pl sv`.
- Special gettext quote catalogs: `en@boldquot`, `en@quot`.

## Dependencies
- Consumed by gettext/autotools `po/Makefile` logic when compiling/installing catalogs.

## Integration Role
Acts as the canonical locale inclusion gate for `po/*.po` compilation and packaging.

## Risks
- Missing locale in this file means an existing `.po` may never be built.
- Stale locale list can ship outdated or partial i18n coverage.

## Study Notes
The presence of both language locales and `en@...` pseudo-locales indicates standard gettext quote-domain handling is enabled in this package.
