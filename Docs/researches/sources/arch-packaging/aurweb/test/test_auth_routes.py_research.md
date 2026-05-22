# Research: sources/arch-packaging/aurweb/test/test_auth_routes.py

## Purpose
Integration tests for login/logout HTTP routes and session behavior, including secure cookies, remember-me, redirect/referrer controls, and SID generation edge cases.

## Important Symbols / Config
- Fixtures: `client()` with referer header and no auto-redirect, `user()` seeded account.
- Exercises `/login` and `/logout` GET/POST interactions.
- `mock_getboolean()` helper drives secure/insecure config branches.
- Validates:
  - successful login/logout cycle
  - suspended user rejection
  - login via username/email
  - remember-me cookie behavior
  - bad credentials and missing fields
  - bad referer protection
  - exhausted `generate_unique_sid` collision path

## Dependencies
- FastAPI TestClient.
- Models: `User`, `Session`.
- Utilities: `get_errors`, config/time modules.

## Integration Role
Behavior contract for authentication web surface and session cookie policy.

## Risks
- Cookie-security assertions can become brittle when defaults/framework behavior changes.

## Study Notes
- Route tests intentionally cover both UX-facing errors and security controls.
