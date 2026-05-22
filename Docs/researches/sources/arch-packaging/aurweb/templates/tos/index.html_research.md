# Research: sources/arch-packaging/aurweb/templates/tos/index.html

## Purpose
This template renders the AUR Terms of Service gating page shown to authenticated users when one or more legal/terms documents were revised and not yet accepted. It blocks normal progression until the user explicitly acknowledges updated terms.

## Important Symbols / Config
- Template inheritance: `{% extends "partials/layout.html" %}` with content injected into `{% block pageContent %}`.
- Form endpoint and method: `<form method="post" action="/tos">` posts acceptance data to the ToS handler.
- User identity display:
  - Uses `request.user.Username`.
  - String pipeline: translation filter `| tr`, `format(...)`, then `| safe` after embedding `<strong>` HTML.
- Updated document loop:
  - Iterates `unaccepted_terms`.
  - Renders each term as `<a href="{{ term.URL }}">{{ term.Description }}</a> (revision {{ term.Revision }})`.
- Submission payload:
  - Hidden inputs generated per term: `name="rev[{{ loop.index }}]"` with `value="{{ term.Revision }}"`.
  - Acceptance checkbox: `name="accept"`.
  - Submit button: `name="submit"`, translated label `"Continue" | tr`.

## Dependencies
- Server-side template engine supporting Jinja-like syntax, `tr` filter, loops, and `safe` filter.
- Request context contract:
  - `request.user.Username` must exist.
  - `unaccepted_terms` must be iterable and provide `URL`, `Description`, `Revision`.
- Backend `/tos` POST handler must validate:
  - Presence/value of `accept`.
  - Revision list (`rev[...]`) against current required revisions.

## Integration Role
- Part of the authentication/legal compliance flow in aurweb.
- Acts as a compliance checkpoint before allowing normal application access.
- Bridges backend ToS revision state (`unaccepted_terms`) and user confirmation event (POST to `/tos`).

## Risks
- `| safe` usage around formatted username requires trusted/sanitized username policy to avoid HTML injection.
- Checkbox has no explicit `required` HTML attribute; enforcement must be server-side.
- Hidden revision indices are client-submitted and mutable; backend must not trust index/value pairs without verification.
- Term links (`term.URL`) should be constrained/validated upstream to prevent malformed or unexpected external destinations.

## Study Notes
- This page is intentionally minimal: identity, changed docs list, acceptance control, continue action.
- Revision capture design indicates backend tracks explicit document revisions, not just a generic "accepted once" state.
- Internationalization appears pervasive (`| tr`), implying locale-aware legal UX is expected.
