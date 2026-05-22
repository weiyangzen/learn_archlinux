# Research: sources/arch-packaging/aurweb/templates/package-maintainer/show.html

## Purpose
Renders the detail page for a single package-maintainer proposal/vote. It shows proposal details, conditionally exposes voter results after vote end, and renders either an error message or the voting action form.

## Important Symbols / Template Inputs
- `voteinfo.End`: vote end timestamp used in time gating.
- `utcnow`: current UTC timestamp compared against `voteinfo.End`.
- `error`: if set, the form is suppressed and the error text is shown.
- `tr` filter: used for localizing the error message.

## Dependencies
- Template inheritance: `partials/layout.html`.
- Included partials:
  - `partials/package-maintainer/proposal/details.html`
  - `partials/package-maintainer/proposal/voters.html` (conditional)
  - `partials/package-maintainer/proposal/form.html` (conditional)
- Depends on backend providing a consistent `voteinfo` object and time value (`utcnow`).

## Integration Role
Serves as the orchestrator for the proposal detail workflow: always render context/details, gate transparency data (`voters`) by vote completion, and gate user actions (`form`) by validation state (`error`).

## Risks / Maintenance Notes
- Time comparison correctness depends on timezone consistency between `utcnow` and `voteinfo.End`.
- Truthiness-based `error` handling can hide form on any non-empty value; error payload conventions must stay stable.
- Changing fields expected by included partials can break this page even if this wrapper template remains unchanged.

## Study Notes
- The template is intentionally thin and policy-focused: access to voter list is rule-gated (`utcnow >= End`).
- Rendering order emphasizes context first (`details`), then transparency (`voters`), then user action (`form`/error).
