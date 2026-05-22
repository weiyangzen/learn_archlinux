# Research: `sources/arch-packaging/aurweb/aurweb/filters.py`

## Purpose
Registers Jinja2 filters/functions for pagination, i18n, datetime formatting, query manipulation, and presentation utilities.

## Important Symbols / Config
- Pagination:
- `pager_nav(...)` builds HTML pager using `paginate.Page` and query params (`PP`, `SeB`, `SB`).
- Translation filters:
- `tr`, `tn` using `l10n` translators.
- Date/time helpers:
- `dt`, `as_timezone`, `date_strftime`, `date_display`, `datetime_display`.
- Query helpers:
- `extend_query`, `urlencode`.
- Format/safety helpers:
- `safe_format` guards Jinja `%` formatting when no placeholders exist.
- Misc filters/functions:
- `config_getint`, `round`, `number_format`, `account_url`, `quote_plus`, `ceil`, `get_vote`.

## Dependencies
- `jinja2`, `paginate`, `fastapi`, `zoneinfo`, stdlib URL/date helpers.
- Internal: `aurweb.templates` registration hooks, `aurweb.config`, `aurweb.l10n`, `aurweb.models`.

## Integration Role
Template rendering extension layer that translates backend state into localized, navigable UI output.

## Risks
- Filter behavior relies on context keys (`PP`, `q`, `timezone`, request object); missing keys can break rendering unexpectedly.
- `safe_format` avoids some translation-format errors but does not validate placeholder arity.

## Study Notes
Compare filter usage in template files to identify dead filters and high-coupling context assumptions.
