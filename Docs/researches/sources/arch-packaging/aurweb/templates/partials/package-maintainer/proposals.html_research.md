# Research: `proposals.html`

## Source
- Path: `sources/arch-packaging/aurweb/templates/partials/package-maintainer/proposals.html`
- Size: 4357 bytes
- Type: HTML/Jinja2 template fragment

## Purpose
Renders proposal/vote listings for Package Maintainer governance, covering both current and historical vote tables with conditional columns, permissions-based actions, and pager controls.

## Important Symbols And Template Inputs
- `title`: controls heading and multiple behavior branches (notably `"Current Votes"`).
- `request.user.has_credential(creds.PM_ADD_VOTE)`: gates "Add Proposal" admin action.
- `results`: iterable of proposal records; expected fields include:
  - `result.ID`, `result.Agenda`, `result.Submitted`, `result.End`, `result.User`, `result.Yes`, `result.No`
- `table_class`: appended to table class list.
- Sorting/query/pagination params:
  - `q`, `off`, `off_param`, `by_param`, `by`, `by_next`, `pp`, `total_votes`
- Utility filters/functions:
  - `date_display(...)`
  - `quote_plus`, `urlencode`, `extend_query(...)`
  - `get_vote(request)`

## Rendering/Behavior Notes
- Shows "Add Proposal" link only for current votes and credentialed users.
- Empty-state branch prints localized "No results found." paragraph.
- Table columns:
  - Always: Proposal, Start (sortable link), End, User, Voted
  - Historical only (`title != "Current Votes"`): Yes, No tallies
- Proposal title truncation uses `result.Agenda[:prev_len]` before linking to `/package-maintainer/{{ result.ID }}`.
- User column links to package search filtered by maintainer (`/packages/?K={{ result.User }}&SeB=m`), or `N/A` if absent.
- "Voted" column displays green Yes / red No based on `result | get_vote(request)` truthiness.
- Pager shows back/next anchors when `total_votes > pp`; offset changes in steps of 10 / `pp` depending on branch.

## Dependencies
- Jinja2 runtime plus AUR custom filters/functions (`tr`, `extend_query`, `get_vote`, etc.).
- Auth/credential subsystem exposing `creds.PM_ADD_VOTE` and `request.user`.
- Backend query builder contract for pagination/sorting parameters.
- Route structure for `/addvote`, `/package-maintainer/<id>`, and `/packages/`.

## Integration Role
Primary UI partial for PM proposal lifecycle visibility, combining governance state (open vs closed votes), operator actions, and member-specific vote indication.

## Risks / Observations
- Behavior keyed on literal `title == "Current Votes"`; string coupling can break logic if copy/title text changes.
- Inline style attributes for Yes/No colors bypass theme/CSS system and may hurt maintainability.
- Dual offset logic (`off - 10` in one calc, `off + pp` in next link) deserves consistency review.
- Truncation by slicing `Agenda` may cut grapheme clusters or important context.
- Hardcoded paths couple template to current routing conventions.

## Study Notes
- Central contract is between backend pagination/sort vars and template link generation; investigate these together during bug analysis.
- `get_vote(request)` determines per-user highlighting; correctness depends on backend vote membership resolution.
