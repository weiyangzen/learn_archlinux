# Research: `sources/arch-packaging/aurweb/templates/partials/archdev-navbar.html`

## Purpose
Defines the AUR application-level navigation bar (inside the site body), with entries varying by authentication and credential level.

## Important Symbols And Config
- Auth/role gates:
- `request.user.is_authenticated()`
- `request.user.has_credential(creds.ACCOUNT_SEARCH)`
- `request.user.has_credential(creds.PM_LIST_VOTES)`
- Context usage: `next`, `request.user.Username`.
- POST logout form sends `next` to `/logout`.

## Dependencies
- Requires `request.user` identity methods and credential constants in `creds`.
- Assumes server-side routes exist for `/`, `/packages`, `/requests`, `/accounts`, `/account/<user>/edit`, `/package-maintainer`, `/register`, `/login`, `/logout`.

## Integration Role
Primary user-task switcher for authenticated and guest users. Encodes product policy directly in template by hiding privileged pages from users lacking specific credentials.

## Risks
- UI-driven visibility can drift from backend authorization rules if permissions evolve.
- `next` propagation for login/logout influences redirect behavior and should be validated server-side to avoid open redirect issues.

## Study Notes
- Template intentionally distinguishes Dashboard vs Home label based on session state.
- Privileged links are omitted completely rather than disabled, reducing accidental disclosure of internal navigation.
