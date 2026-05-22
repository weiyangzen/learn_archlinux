# Research: sources/arch-packaging/aurweb/templates/login.html

## Purpose
Implements login/logout UI with HTTP-to-HTTPS policy handling, credential form, sticky values, and optional remember-me behavior.

## Important Symbols / Config
- Auth checks: `request.user.is_authenticated()` controls logout state vs login form.
- Transport policy: `config.getboolean("options", "disable_http_login")` plus `request.url.scheme`.
- URL construction: `url_base` and `next` for redirection flow.
- Form fields:
- `user` (username or primary email)
- `passwd`
- `remember_me`
- hidden `referer` and `next`
- Error presentation: iterates `errors` list.

## Dependencies
- Extends `partials/layout.html`.
- Backend routes: POST `/login?next=...`, POST `/logout`.
- Config subsystem exposing `options.disable_http_login`.

## Integration Role
This template is the user entrypoint for session creation and session termination. It also surfaces security posture by explicitly blocking HTTP login when configured, nudging users to TLS.

## Risks
- Redundant branch: nested `elif request.user.is_authenticated()` inside an outer `else` of same condition is unreachable and likely dead code.
- If `next` is not strictly validated server-side, open redirect risk may exist (template forwards raw `next`).
- HTTP/HTTPS switch hint message has typo (“HTTPs”).

## Study Notes
- Uses POST for logout via form, which is safer than GET-style state changes.
- Login identity supports username or primary email, implying backend lookup logic must disambiguate and normalize.
