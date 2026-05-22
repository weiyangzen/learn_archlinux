# Research: sources/arch-packaging/aurweb/aurweb/testing/requests.py

## Purpose
Defines fake request-related classes (`User`, `Client`, `URL`, `Request`) to emulate minimal FastAPI request context in tests without requiring full framework objects.

## Important Symbols / Config
- `User`:
  - Fake columns: `LangPreference`, `Timezone` from `aurweb.config` defaults.
  - `authenticated` flag and `is_authenticated()` method.
- `Client.host = "127.0.0.1"`.
- `URL.path` wrapper.
- `Request(...)` constructor sets user auth status, method, headers, cookies, URL path, query params.

## Dependencies
- `aurweb.config` (`default_lang`, `default_timezone`).
- Designed to mimic FastAPI request shape consumed by application code.

## Integration Role
Supports unit tests of handlers/utilities that expect request-like objects, reducing coupling to full ASGI test client infrastructure.

## Risks
- Mutable default args in `Request.__init__` (`headers={}`, `cookies={}`, `query_params={}`) can leak state between instances.
- Default `user: User = User()` also shares one instance across calls.
- Only partial FastAPI interface is implemented; missing attributes may cause false confidence in tests.

## Study Notes
- Useful for narrow logic tests where transport and middleware behavior are out of scope.
- For more realistic integration coverage, pair with real test client in higher-level tests.
