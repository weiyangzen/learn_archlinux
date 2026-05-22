# Research: sources/arch-packaging/aurweb/aurweb/routers/sso.py

## Purpose
Implements OpenID Connect SSO login/authentication/logout flows and maps SSO identities to existing AUR user accounts.

## Important Symbols / Config
- OAuth client setup via `authlib`:
- `sso.openid_configuration`
- `sso.client_id`
- `sso.client_secret`
- Routes:
- `GET /sso/login`
- `GET /sso/authenticate`
- `GET /sso/logout`
- Key helpers:
- `is_account_suspended(...)`
- `open_session(...)`
- `is_ip_banned(...)`
- `is_aur_url(...)`
- Session cookies:
- `AURSID`
- `SSO_ID_TOKEN` (used for RP-initiated logout hint)

## Dependencies
- Schema tables via SQLAlchemy Core: `Users`, `Sessions`, `Bans`.
- Utility functions: `util.get_client_ip`, `util.add_samesite_fields`.
- Localization for user-facing auth errors.
- Redirect and OAuth metadata/token parsing from `authlib`.

## Integration Role
Alternative auth entrypoint for federated identity; on successful OIDC token validation it opens local AUR session rows and sets regular auth cookie, enabling the rest of the app to behave like standard login.

## Risks
- Unknown SSO subject currently returns a plain string response with account identifier context; this can leak identity mapping hints.
- Integrity violation path (`multiple accounts for one SSOAccountID`) raises generic exception, which may surface as 500 without graceful handling.
- Secure cookie behavior depends on `options.disable_http_login` setting; misconfiguration weakens cookie transport guarantees.

## Study Notes
- `/sso/login` forces `prompt=login` to avoid silent SSO reuse.
- Redirect target is restricted through `is_aur_url(...)` in authenticate flow to mitigate open redirects.
