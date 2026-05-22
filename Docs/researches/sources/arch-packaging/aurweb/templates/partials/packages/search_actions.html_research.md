# Research: `search_actions.html`

## Purpose
Renders bulk action controls for selected search results, including action dropdown, confirmation checkbox, and submit button.

## Important Symbols / Config
- Action values: `unflag`, `adopt`, `disown`, `delete` (privileged), `notify`, `unnotify`.
- Privileged visibility: `delete` only if user is package maintainer or developer.
- Confirmation gate is client-side form signal: `confirm` checkbox.

## Dependencies
- Must be embedded inside a form that provides selected package IDs (`IDs`) and server-side validation.
- Translation filter `tr`.

## Integration Role
Adds multi-package workflow execution to search pages, complementing per-package actions in details view.

## Risks
- `UnNotify` label capitalization is inconsistent with `Notify` and could affect UX polish/localization consistency.
- Confirmation is not security; backend must enforce permission and anti-CSRF checks.

## Study Notes
- Compact control surface optimized for maintainers triaging many packages.
