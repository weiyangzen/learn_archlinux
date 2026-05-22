# Research: sources/arch-packaging/aurweb/templates/passreset.html

## Purpose
Renders multi-step password reset workflow: initial identifier submission, confirmation prompt, reset-key completion form, and final success message.

## Important Symbols / Config
- State driver variables: `step`, `resetkey`, `user`, `password`, `confirm`.
- Step values seen: `confirm`, `complete`, and implicit default/reset-key states.
- Error rendering via shared include: `partials/error.html`.
- User-help fallback link points to `aur-general` mailing list for account recovery.

## Dependencies
- Extends `partials/layout.html`.
- Includes `partials/error.html`.
- Backend contract: POST in two modes (request reset and submit new password with `resetkey`).

## Integration Role
Provides all UI states for credential recovery in one template, reducing route-level view fragmentation while preserving translation coverage and consistent error display.

## Risks
- Wraps substantial mixed block content inside a single `<p>` and conditionally opens/closes tags across branches; malformed HTML is possible and could affect accessibility/rendering.
- Prefills password inputs with `value="{{ password or '' }}"`; echoing password-like fields is generally discouraged even if sourced from failed post data.

## Study Notes
- `autocomplete="new-password"` is set on new password fields, which aligns with password manager behavior for reset flows.
- The reset form asks users to reconfirm username/email together with reset key, adding a second identity check layer.
