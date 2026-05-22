# Research: `comment_form.html`

## Purpose
Provides both create and edit comment forms for pkgbase pages, switching action URL and button labels based on presence of `comment`.

## Important Symbols / Config
- `action` route selection:
  - New: `/pkgbase/<name>/comments`
  - Edit: `/pkgbase/<name>/comments/<id>`
- Inputs: hidden `next`, textarea `comment`, optional `enable_notifications` checkbox.
- Constraint variable: `max_chars_comment` used in UI text and `maxlength`.
- Markdown/linking notice text explains auto-link behavior for commit IDs and URLs.

## Dependencies
- Requires `pkgbase.Name`, `next`, optionally `comment` object.
- Uses `request.user.notified(pkgbase)` to conditionally show notification opt-in.
- Expects backend handlers for save/cancel semantics (`cancel=true` on edit).

## Integration Role
Shared form partial consumed by comment creation section and comment edit workflows, ensuring consistent limits and UX copy.

## Risks
- CSRF token not present in template; depends on global framework protection.
- Hardcoded external Markdown syntax documentation URL may become stale/unreachable.

## Study Notes
- Route-switch pattern is concise and avoids duplicated templates.
- Notification opt-in is only offered when user is currently unsubscribed.
