# Research: sources/arch-packaging/aurweb/test/test_asgi.py

## Purpose
Tests ASGI application startup/exception handling behavior, including session secret checks, backend compatibility, metrics toggles, and internal-server-error reporting flow.

## Important Symbols / Config
- Uses async tests for startup and handler paths.
- Mocks GitLab request/config behavior for error-reporting paths.
- `use_traceback` fixture and `FakeResponse` class support internal error report formatting tests.
- Validates:
  - startup exceptions when session secret missing
  - unsupported DB backend handling
  - HTTP exception handling
  - behavior when metrics disabled
  - internal error routes under GET/POST and token/project edge cases

## Dependencies
- `fastapi`, `TestClient`, `HTTPException`.
- `aurweb.asgi`, `aurweb.aur_redis`, `aurweb.config`.
- `handle_form_exceptions` and request helpers.

## Integration Role
Regression net for service bootstrap reliability and production incident-reporting response paths.

## Risks
- Heavy mocking may diverge from live integrations.
- Async startup tests can be sensitive to framework lifecycle changes.

## Study Notes
- Good coverage of failure-mode ergonomics, not just happy-path request handling.
