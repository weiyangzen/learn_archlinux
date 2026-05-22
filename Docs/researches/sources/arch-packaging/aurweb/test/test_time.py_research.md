# Research: sources/arch-packaging/aurweb/test/test_time.py

## Purpose
Small suite for timezone utility functions and timezone precedence resolution on requests.

## Important symbols/config
- `tz_offset("UTC") -> "+00:00"`, `tz_offset("MST") -> "-07:00"`.
- `get_request_timezone` precedence tested:
- default config timezone,
- query parameter timezone,
- authenticated user timezone,
- query parameter overriding user timezone.

## Dependencies
- `aurweb.time` utilities and `aurweb.testing.requests.Request`.
- Config option `options.default_timezone`.

## Integration role
Ensures consistent timezone selection in rendering and request-scoped date formatting.

## Risks and gaps
- Only two named timezone offset checks; broader timezone alias behavior untested here.

## Study notes
- Read with template timezone tests for full end-user date display path.
