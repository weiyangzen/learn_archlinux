# Research: sources/arch-packaging/aurweb/po/ar.po

## Purpose
Arabic GNU gettext catalog for AURWeb UI/server messages. Provides localized strings mapped from the `aurweb.pot` template to Arabic translations used at runtime.

## Important Symbols / Config
- Header metadata:
  - `Language: ar`
  - `Plural-Forms: nplurals=6; ...` (Arabic-specific plural logic)
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - Transifex-oriented `Language-Team` and translator entries.
- Structure follows standard gettext:
  - `#: ...` source references
  - `msgid` / `msgstr`
  - plural blocks (`msgid_plural`, `msgstr[0..]`)
  - `#, php-format` flags for format placeholder safety.
- Observed content metrics:
  - ~469 `msgid` entries
  - `msgfmt --statistics`: 387 translated, 139 untranslated
  - 5 pluralized entries
  - 66 `php-format`-flagged entries.

## Dependencies
- Produced/updated from `aurweb.pot` via `msgmerge`.
- Validated/compiled with `msgfmt` into `ar.mo`.
- Consumes gettext runtime in AURWeb stack.

## Integration Role
This catalog feeds Arabic locale delivery in deployment path `/web/locale/ar/LC_MESSAGES/aurweb.mo` (via Makefile `install`). It localizes user flows across account management, package views, voting, request workflows, and server error pages.

## Risks
- Coverage is partial (139 untranslated), so Arabic UX is mixed-language in uncovered flows.
- Format-string safety depends on maintaining `%` placeholders exactly for `php-format` entries.
- Catalog inherits old template date baseline (2020); drift risk if source strings changed in code and merge cadence is low.
- Found reference anomaly: `templaets/partials/packages/package_metadata.html` (typo in source reference), indicating extraction/reference quality issue upstream.

## Study Notes
- High-reference hotspots match core app surfaces (`lib/pkgbasefuncs.inc.php`, `template/account_edit_form.php`, `html/home.php`).
- Arabic plural complexity (`nplurals=6`) makes plural entry correctness especially important during updates.
