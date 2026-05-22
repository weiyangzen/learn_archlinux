# Research: sources/arch-packaging/aurweb/po/da.po

## Purpose
Danish (`Language: da`) GNU gettext catalog for `aurweb`. Provides localized strings for frontend pages/templates and backend-generated messages.

## Important Symbols / Config
- Catalog metadata:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - UTF-8 text catalog
- Formatting-sensitive entries:
  - `66` entries marked `#, php-format`
  - Source placeholders include `%s`, `%d`, `{id}`
- Structural/coverage counts:
  - `msgid_total=527`, `msgid_plural=5`, `msgctxt=0`, `obsolete=0`
  - `262 translated`, `264 untranslated` (roughly half complete)
  - `fuzzy=0`

## Dependencies
- GNU gettext validation/compilation (`msgfmt`).
- Uses extraction references spanning:
  - PHP frontend/backend (`html/`, `template/`, `lib/`)
  - Python/Jinja/backend (`aurweb/`, `templates/`, `scripts/notify.py`)

## Integration Role
- Acts as Danish locale payload for the full AUR user journey: login/account management, package actions (flag/disown/merge/delete), request workflows, and system errors/notifications.
- Serves as a partial locale: translated core legacy strings exist, while many newer and advanced workflow strings remain in English fallback.

## Risks
- Large untranslated surface (`264` strings) creates inconsistent UX and mixed-language pages.
- Untranslated plural blocks include key operational messages (`%d pending request`, `%d package request found`, `~%d day left`), reducing linguistic correctness in high-visibility counters/statuses.
- Placeholder-heavy entries require careful translation QA before completion to avoid format-token mismatches.
- Same extraction-path typo appears once (`templaets/...`), which can confuse maintenance tracing.

## Study Notes
- One pluralized entry (`~%d hour(s) left`) is translated; others are still blank, indicating uneven localization progress.
- Top source-reference concentration matches other locale files, centered on package/account form and package-base logic modules.
- File is syntactically valid: `msgfmt -c` reports no compile errors.
