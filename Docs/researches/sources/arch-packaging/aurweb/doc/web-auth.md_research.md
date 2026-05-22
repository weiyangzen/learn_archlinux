# Research: sources/arch-packaging/aurweb/doc/web-auth.md

## Purpose
Defines aurweb web-session authentication model: cookie attributes, login algorithm, session verification logic, and production-facing auth configuration assumptions.

## Important Symbols / Config
- Primary auth cookie: `AURSID`.
- Cookie policy conditional on `options.disable_http_login`:
- `0`: `SameSite=Lax`, Max-Age behavior.
- `1`: `SameSite=Lax`, plus `Secure` and `HttpOnly`, Max-Age behavior.
- Timeout controls:
- `options.login_timeout`
- `options.persistent_cookie_timeout`
- Auxiliary cookies set on login: `AURTZ`, `AURLANG`, `AURREMEMBER`.
- Login flow checks include:
- Referer must start with `{aurweb_url}/login`.
- User existence/suspension/password validation.
- Session row creation/rotation and user login metadata updates.
- Verification flow:
- Requires `AURSID`, derives timeout from `AURREMEMBER`, validates session existence and `LastUpdateTS` freshness, deletes expired sessions.
- Deployment assumptions for aur.archlinux.org:
- HTTPS, `options.disable_http_login: 1`, Let’s Encrypt cert.

## Dependencies
- HTTP cookie handling and middleware execution per request.
- DB tables for `Users` and `Sessions` with timestamp/session ID fields.
- Correct host/scheme behavior (secure cookies require HTTPS continuity).

## Integration Role
- Canonical reference for auth behavior across login UI, session middleware, and DB persistence.
- Critical for debugging authentication bugs, timeout complaints, and cookie-related regressions.

## Risks
- Referer-based gate can reject legitimate requests behind unusual proxy/header setups.
- If cookie/security flags and deployment scheme diverge, users can become unexpectedly unauthenticated.
- Timeout handling depends on accurate server time and consistent session update semantics.
- `AURREMEMBER` trust in timeout branching should be reviewed alongside server-side session policy.

## Study Notes
- This doc is algorithmic enough to map directly to tests: successful login path, invalid credentials, expired session deletion, and remember-me timeout branching.
