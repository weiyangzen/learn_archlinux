# Research: sources/arch-packaging/aurweb/po/es.po

## Purpose
Spanish (`es`) gettext catalog for aurweb, localizing UI copy across package browsing, account/admin flows, request handling, and operational notifications.

## Important Symbols/Config
- Header metadata:
  - `Language: es`
  - `Plural-Forms: nplurals=3; plural=n == 1 ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
- Catalog shape:
  - `527` `msgid`, `5` plural message groups.
  - `66` `php-format` flagged entries.
  - `0` fuzzy and `0` obsolete entries.
- Completion snapshot: `434 translated`, `92 untranslated`.

## Dependencies
- gettext runtime/build tooling.
- aurweb locale routing for `es`.
- Placeholder format fidelity for `%s`/`%d` messages marked `php-format`.

## Integration Role
Serves as the primary Spanish localization with high but incomplete coverage. It spans both legacy PHP references and newer backend/frontend template paths, supporting most user-facing workflows.

## Risks
- Remaining untranslated entries are concentrated in policy/help and recently added strings, causing occasional English fallback.
- High volume of placeholder-sensitive strings means regression risk if translators alter token ordering without preserving placeholders.
- As with sibling catalogs, mixed reference roots (`template` and `templates`) and typo path (`templaets`) suggest historical extraction artifacts.

## Study Notes
- Translation maturity is strong (roughly five-sixths complete).
- Untranslated tail entries overlap with newer routers/templates, implying incremental updates are needed after upstream string additions.
