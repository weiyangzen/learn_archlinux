# Research: `sources/arch-packaging/aurweb/aurweb/time.py`

## Purpose
Time and timezone helper module for request-specific timezone selection and display support.

## Important Symbols / Config
- `tz_offset(name)`: computes textual UTC offset (`+HH:MM`/`-HH:MM`).
- `SUPPORTED_TIMEZONES`: ordered mapping of all available zoneinfo names to display labels `(UTC±HH:MM) Zone`.
- `get_request_timezone(request)`: precedence:
- query `timezone`
- authenticated user `Timezone`
- fallback config `[options] default_timezone` or `UTC`.
- `now(timezone)`: timezone-aware current datetime.
- `utcnow()`: integer UTC epoch timestamp.

## Dependencies
- `zoneinfo`, `datetime`, `fastapi.Request`.
- Internal config.

## Integration Role
Provides canonical timezone list and conversion helpers consumed by templates/filters and context builders.

## Risks
- Building `SUPPORTED_TIMEZONES` at import-time iterates all zones and repeatedly computes offsets; acceptable but non-trivial startup cost.
- Offset display can vary with DST at runtime date, which may surprise users expecting fixed standard offsets.

## Study Notes
Consider whether UI should present current-offset ordering (current behavior) or canonical zone ordering.
