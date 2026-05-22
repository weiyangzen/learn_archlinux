# Research: sources/arch-packaging/aurweb/aurweb/routers/auth.py

## Purpose
Implements classic login/logout endpoints and cookie session setup for AUR local authentication.

## Important Symbols / Config
- Routes:
- `GET /login`, `POST /login`
- `POST /logout`
- Helpers:
- `login_template(...)`: prepares login page context and base URL.
- `_retry_login(...)` / `_retry_logout(...)`: deadlock-retry wrappers around model session actions.
- Security-relevant config:
- `options.aur_location` (Referer validation)
- `options.persistent_cookie_timeout`
- `options.permanent_cookie_timeout`
- `options.disable_http_login` (drives `secure` + `httponly` cookie behavior)

## Dependencies
- `User.login(...)` and `request.user.logout(...)` model/session behavior.
- SQL query by username or email.
- Form exception wrapper and auth guards (`requires_guest`, `requires_auth`).
- Cookie helper `cookies.samesite()`.

## Integration Role
Provides browser-facing auth entry/exit for non-SSO sessions and sets `AURSID` plus remember-me cookie (`AURREMEMBER`) used by subsequent middleware/session resolution.

## Risks
- Referer-based CSRF mitigation can fail in uncommon proxy/header setups and may block valid logins.
- Cookie flags tie to `disable_http_login`; misconfiguration can weaken transport security.
- Error messages differentiate suspended vs bad credentials, which may leak account status.

## Study Notes
- Logout always returns HTTP 303 and clears both auth-related cookies.
- `remember_me` only changes session cookie max-age, not session creation logic itself.
