# Research: sources/arch-packaging/aurweb/test/test_usermaint.py

## Purpose
Tests user maintenance script that clears stale last-login and last-SSH-login IP metadata.

## Important symbols/config
- Script under test: `usermaint.main()`.
- `test_usermaint_noop` keeps recent login timestamps and asserts IPs remain.
- `test_usermaint` sets one stale and one fresh record, then both stale, asserting proper nulling behavior.
- Uses 7-day threshold math (`now - 86400 * 7`).

## Dependencies
- `User` model fields: `LastLogin`, `LastLoginIPAddress`, `LastSSHLogin`, `LastSSHLoginIPAddress`.
- DB/time helpers.

## Integration role
Protects data-retention/privacy maintenance behavior for authentication metadata.

## Risks and gaps
- Threshold boundary exactness (equal-to limit) not explicitly tested.
- No logging/output assertions.

## Study notes
- Check this when changing retention window or field-clearing policy.
