# Research: `sources/arch-packaging/aurweb/templates/partials/error.html`

## Purpose
Renders form or page error messages as a list, supporting both scalar messages and iterable groups.

## Important Symbols And Config
- Guard condition: `{% if errors %}`.
- Branching:
- If element is string: render one `<li>`.
- If iterable: render nested `<ul>` with per-item `<li>`.
- Message formatting: `tr | safe`.

## Dependencies
- Caller must provide `errors` in an expected iterable/string composition.
- Translation filter `tr` and HTML-safe policy assumptions.

## Integration Role
Reusable error-display partial for user-facing validation or operation feedback in forms and actions.

## Risks
- Uses nested `<ul>` directly under outer loop without wrapping `<li>`; HTML semantics are loose.
- `safe` permits embedded markup in translated error text; trust boundary should remain server-controlled.

## Study Notes
- Handles mixed error payload structures, likely for compatibility with differing backend validators.
