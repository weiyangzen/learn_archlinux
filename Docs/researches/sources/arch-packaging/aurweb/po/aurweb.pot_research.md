# Research: sources/arch-packaging/aurweb/po/aurweb.pot

## Purpose
Master gettext template (POT) for AURWeb. It is the canonical source of translatable message IDs used to seed/update all language `.po` catalogs.

## Important Symbols / Config
- Header template metadata:
  - `Project-Id-Version: AURWEB v4.8.0`
  - `Report-Msgid-Bugs-To: .../aurweb/-/issues`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - Placeholder fields for translator/team/language/plural forms.
  - Marked `#, fuzzy` in header.
- Catalog structure:
  - `msgid` entries with empty `msgstr`
  - source references (`#:`)
  - format flags (`#, php-format`)
  - plural forms (`msgid_plural` + indexed `msgstr[]` stubs).
- Observed metrics:
  - ~475 `msgid` entries
  - 5 pluralized entries
  - 66 `php-format` entries
  - references span PHP pages/libs/templates plus Python modules and scripts.

## Dependencies
- Generated/updated by `po/Makefile` target `update-pot` using `xgettext` over `../aurweb/**/*.py` and package version from `../pyproject.toml`.
- Consumed by `msgmerge` into each locale `.po`.

## Integration Role
Acts as schema contract for localization: any `msgid` changes here propagate through merge/translation/build pipeline and determine what appears in `.mo` runtime catalogs.

## Risks
- Extraction command in Makefile targets Python files only, but POT references include PHP/template paths; this implies multi-step or legacy generation paths not fully encoded in this Makefile and may create reproducibility gaps.
- Stale POT date/version suggests potential mismatch with current source tree if not regularly regenerated.
- Reference anomaly exists: `templaets/partials/packages/package_metadata.html` (path typo), which can hinder traceability during translator QA.
- Header `fuzzy` marker may indicate template metadata not fully normalized.

## Study Notes
- Reference distribution indicates mixed stack localization surface (legacy PHP + newer Python/ASGI/templates).
- Tail entries include modern paths (e.g., `aurweb/routers/accounts.py`, `templates/errors/500.html`), showing incremental stack evolution captured in a single translation domain.
