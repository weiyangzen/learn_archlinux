# Research: `details.html`

## Source
- Path: `sources/arch-packaging/aurweb/templates/partials/package-maintainer/proposal/details.html`
- Size: 3342 bytes
- Type: HTML/Jinja2 template fragment

## Purpose
Renders the detailed view of a Package Maintainer proposal: proposal metadata, agenda text, vote state/result, and aggregate vote/participation status for the current viewer.

## Important Symbols And Template Inputs
- `voteinfo`: primary proposal object; expected members/methods include:
  - `is_running()`, `User`, `ActiveUsers`, `Submitted`, `Submitter.Username`, `End`
  - `Yes`, `No`, `Abstain`, `total_votes()`, `Agenda`
- `accepted`: boolean indicating final outcome once voting is closed.
- `has_voted`: boolean for current user participation display.
- `participation`: numeric ratio used for percentage formatting.
- Filters/functions: `tr`, `trans`, `datetime_display(...)`, `number_format(...)`, `format(...)`, `safe`, `e`.

## Rendering/Behavior Notes
- Shows a red “vote still running” warning when `voteinfo.is_running()` is true.
- Displays candidate user link to `/packages/?K=<user>&SeB=m`; falls back to `N/A` if no user is attached.
- Builds submitter account link using temporary Jinja variables and injects it into localized “Submitted” text.
- Final result block is rendered only after vote closure:
  - `unknown` when `ActiveUsers` is empty,
  - otherwise green `Accepted` or red `Rejected`.
- Agenda block transforms newlines to `<br />` for multiline rendering.
- Vote-status table conditionally hides Yes/No/Abstain columns during active voting, while always showing total, personal voted status, and participation.

## Dependencies
- AUR web template environment with i18n (`trans`, `tr`) and date/number helpers.
- Backend proposal controller supplying `voteinfo`, `accepted`, `has_voted`, `participation` with consistent semantics.
- Existing route conventions for package search and account profile links.

## Integration Role
Core governance detail partial for proposal pages; it communicates both procedural state (running/ended) and quantified outcomes, and supports transparency for voters and maintainers.

## Risks / Observations
- Inline color/style attributes reduce theme flexibility and duplicate presentation logic.
- Literal query-string path composition in template couples rendering to route format.
- Agenda rendering chain `| safe | e` is unusual and can be confusing to maintainers during security review.
- Result/participation behavior depends on `ActiveUsers`; zero-assignee edge cases surface as `unknown`.

## Study Notes
- Verify backend guarantees around `participation` (ratio vs percent) to avoid double-scaling mistakes.
- Review agenda escaping policy together with server-side sanitization expectations.
