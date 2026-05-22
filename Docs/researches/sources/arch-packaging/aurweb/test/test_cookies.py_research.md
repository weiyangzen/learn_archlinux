# Research: sources/arch-packaging/aurweb/test/test_cookies.py

## Purpose
Integration tests for auth/language cookie behavior and attributes during login and localization workflows.

## Important Symbols / Config
- Fixtures: `client()` (referer preset, no redirects), `user()` seeded login account.
- `test_cookies_login` checks cookie issuance/update semantics around authentication.
- `test_cookie_language` verifies language cookie persistence/selection behavior.
- Validates status codes and cookie data tied to route interactions.

## Dependencies
- FastAPI `TestClient`.
- Modules: `aurweb.config`, `aurweb.db`.
- Models/helpers: `User`, `Request`.

## Integration Role
Ensures browser-session compatibility for login state and localization selection.

## Risks
- Cookie policy defaults (secure/samesite/path) may change with framework upgrades, causing brittle assertions.

## Study Notes
- Complements `test_auth_routes.py` with cookie-specific focus.
