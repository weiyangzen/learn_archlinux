# Research: sources/arch-packaging/aurweb/aurweb/auth/__init__.py

## Purpose
This module provides FastAPI/Starlette authentication plumbing for aurweb web requests. It defines:
- anonymous-user stubs used when no valid session exists,
- the `BasicAuthBackend` session-cookie authentication backend,
- route decorators for auth-state gating (`requires_auth`, `requires_guest`),
- account-type authorization gating (`account_type_required`).

## Important Symbols And Config
- `StubQuery`: minimal query-like object returning zero-ish results for anonymous relationship stubs.
- `AnonymousUser`: fake user object with default identity, permissions, preferences, and helper methods all evaluating to unauthenticated/unauthorized.
  - Uses config defaults:
    - `options.default_lang`
    - `options.default_timezone`
  - Generates per-request `nonce` via `util.make_nonce()`.
- `BasicAuthBackend.authenticate(conn)`:
  - Reads `AURSID` cookie for session ID.
  - Reads `AURREMEMBER` cookie; chooses timeout from:
    - `options.login_timeout`
    - `options.persistent_cookie_timeout`
  - Loads `Session` by `Session.SessionID`; expires old sessions based on `LastUpdateTS` and current UTC from `time.utcnow()`.
  - Resolves authenticated `User` via `UsersID`, sets `user.nonce`, sets `user.authenticated = True`, returns `AuthCredentials(["authenticated"])`.
- `_auth_required(auth_goal=True)`: core decorator factory enforcing required auth state.
  - Redirect target is `/` when guest-only route is accessed by authenticated user.
  - For auth-required routes, builds `/login?next=...`.
  - For unsafe methods, validates `Referer` starts with configured `options.aur_location + "/"`; otherwise raises `HTTP 400` with localized message.
- `requires_auth` / `requires_guest`: wrappers over `_auth_required`.
- `account_type_required(one_of: set)`:
  - Accepts account type names, maps with `ACCOUNT_TYPE_ID`, compares with `request.user.AccountTypeID`, redirects to `/` on mismatch.

## Dependencies
- Web/framework: `fastapi`, `starlette.authentication`, `starlette.requests`, `fastapi.responses.RedirectResponse`.
- Internal modules: `aurweb.config`, `aurweb.db`, `aurweb.filters`, `aurweb.l10n`, `aurweb.time`, `aurweb.util`.
- Models/constants: `Session`, `User`, `ACCOUNT_TYPE_ID`.
- DB behavior: `@db.async_retry_deadlock` on authentication backend method.

## Integration Role
- Sits at request boundary as authentication backend and decorator layer.
- Bridges cookie/session state from persistence into runtime `request.user` identity.
- Enforces route-level access before business handlers execute.
- Supplies anonymous-safe attributes to templates/handlers that expect user-like objects.

## Risks / Edge Cases
- `record.LastUpdateTS < (now_ts - timeout)` relies on synchronized clock and correct timeout units.
- Session expiry deletes record immediately; any race with concurrent requests can cause abrupt guest fallback.
- `Referer`-based redirect derivation depends on exact `aur_location` prefix and may reject some proxy/front-end setups if misconfigured.
- `account_type_required` silently drops non-string entries when converting `one_of`; malformed input can unintentionally create empty allow-set.
- `user.authenticated = True` is runtime attribute assignment; code elsewhere must not assume persisted field.

## Study Notes
- The anonymous stubs are intentionally broad to reduce `None` checks in downstream code.
- Auth decorators separate auth-state checks from account-type checks; expected usage order is auth first, then account type.
- `next` redirect logic distinguishes direct navigation (`GET`/`HEAD`) from form/action flow (`Referer`) to improve post-login return path behavior.
