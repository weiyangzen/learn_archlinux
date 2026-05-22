# Research: sources/arch-packaging/aurweb/test/test_filters.py

## Purpose
Validates common presentation/query helper filters used by templates and route utilities.

## Important Symbols / Config
- Time conversions: `timestamp_to_datetime`, `as_timezone`.
- Numeric formatting: `number_format` rounding behavior.
- Query helpers: `extend_query`, `to_qs` list-flattening semantics.
- `safe_format` tested via parameterized cases for placeholder handling.

## Dependencies
- Modules: `aurweb.filters`, `aurweb.time`.
- `ZoneInfo` for timezone conversion assertions.

## Integration Role
Protects deterministic rendering and URL-query composition logic across web UI.

## Risks
- Locale/i18n nuances beyond tested cases may still diverge in templates.

## Study Notes
- Broad utility coverage despite compact test file.
