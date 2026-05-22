# Research: sources/arch-packaging/aurweb/templates/account/delete.html

## Purpose
Provides the irreversible account deletion confirmation page and credential check form for deleting an AUR account.

## Important Symbols and Config
- Extends `partials/layout.html`; content emitted through `pageContent` block.
- Includes `partials/error.html` for server-side validation or authorization errors.
- Displays two translated warning paragraphs using `| tr`, `| format`, and `| safe`.
- Form posts to `/account/<name>/delete` using `method="post"`.
- Required form controls:
- `passwd` (`type=password`) for re-authentication.
- `confirm` (`type=checkbox`) for explicit user confirmation.
- Submit button labeled `Delete`.
- Expected context variable: `name`.

## Dependencies
- Template dependencies: `partials/layout.html`, `partials/error.html`.
- Runtime helpers: `tr`, `format`, `safe`.
- Backend endpoint dependency: POST `/account/<name>/delete`.

## Integration Role
Serves as the safety gate before destructive account removal in account administration flows.

## Risks
- No explicit CSRF token appears in template; CSRF defense must be injected globally by layout/middleware.
- Action URL is hardcoded string formatting, so route changes require template updates.
- Error visibility depends entirely on `partials/error.html` and controller-populated error state.

## Study Notes
- UX uses dual confirmation (password + checkbox), which reduces accidental deletion risk.
- Copy strongly communicates irreversibility but does not expose what account data will be retained/audited.
