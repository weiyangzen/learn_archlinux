# Research: sources/arch-packaging/aurweb/test/test_routes.py

## Purpose
Core route-level regression tests for shared/public endpoints and security header behavior.

## Important symbols/config
- Tests index, favicon redirect parity, language setting endpoint, invalid `next` rejection.
- Verifies security headers: CSP, `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options`.
- CSP nonce test validates response header nonce and matching inline script attributes.
- `id` query param redirect rewriting behavior tested.

## Dependencies
- FastAPI app (`aurweb.asgi.app`) and `TestClient`.
- `lxml` for HTML script attribute inspection.
- User auth via `Request` + `AURSID` cookie.

## Integration role
Protects baseline web security posture and generic routing UX across the application shell.

## Risks and gaps
- CSP nonce regex is format-specific; policy refactors may require synchronized updates.
- Limited to selected routes; deeper functional routes covered elsewhere.

## Study notes
- Useful starter file for understanding global middleware/security expectations.
