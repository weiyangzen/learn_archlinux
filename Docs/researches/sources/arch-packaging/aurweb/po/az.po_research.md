# Research: sources/arch-packaging/aurweb/po/az.po

## Purpose
Azerbaijani GNU gettext catalog for AURWeb locale support.

## Important Symbols / Config
- Header metadata:
  - `Language: az`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Last-Translator: FULL NAME <EMAIL@ADDRESS>` (placeholder, not curated).
- Standard gettext body with source refs and translation slots.
- Observed metrics:
  - ~469 `msgid` entries
  - `msgfmt --statistics`: 0 translated, 526 untranslated
  - 5 pluralized entries
  - 66 `php-format` entries.

## Dependencies
- Updated from `aurweb.pot` via merge flow.
- Compiled by `msgfmt` to `az.mo` for deployment.
- Runtime consumed by gettext locale loading.

## Integration Role
Nominally provides Azerbaijani localization at `/web/locale/az/LC_MESSAGES/aurweb.mo`; functionally currently acts as untranslated scaffold mirroring template coverage.

## Risks
- Zero translated messages means no effective localization for Azerbaijani users.
- Placeholder/fmt integrity still relevant because future translators will edit `php-format` entries.
- Old POT baseline and placeholder translator metadata indicate maintenance inactivity.
- Includes the same reference typo anomaly (`templaets/...`) inherited from template chain.

## Study Notes
- Best treated as bootstrap catalog; requires full translation pass before user-visible value.
- Because it is empty, it is low-risk for regression but high-risk for product expectation mismatch if locale is selectable.
