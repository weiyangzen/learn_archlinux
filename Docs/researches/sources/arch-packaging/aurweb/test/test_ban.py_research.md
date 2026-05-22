# Research: sources/arch-packaging/aurweb/test/test_ban.py

## Purpose
Tests `Ban` model and `is_banned` lookup behavior for current and expired bans.

## Important Symbols / Config
- Fixture `ban()` inserts ban with explicit `IPAddress` and `BanTS`.
- `test_invalid_ban` captures SQLAlchemy warning/error patterns for malformed insert.
- Uses `Request` wrapper to validate ban checks tied to request IP context.
- Verifies both banned and not-banned outcomes.

## Dependencies
- `aurweb.db` create helper.
- `aurweb.models.ban` (`Ban`, `is_banned`).
- SQLAlchemy warning/error types.

## Integration Role
Supports abuse-prevention and access-control logic used by auth/serve/register flows.

## Risks
- Timestamp-based logic can be timezone/clock sensitive if assumptions change.

## Study Notes
- Includes validation-oriented warning capture, not only positive path checks.
