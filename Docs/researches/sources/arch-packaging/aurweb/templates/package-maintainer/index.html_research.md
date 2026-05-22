# Research: sources/arch-packaging/aurweb/templates/package-maintainer/index.html

## Purpose
Renders the package maintainer voting overview page in aurweb. It presents high-level maintainer statistics and three vote-related sections: current votes, past votes, and a per-maintainer recent-vote summary.

## Important Symbols / Template Inputs
- `package_maintainer_count`, `active_package_maintainer_count`: displayed in the statistics table.
- Current-vote block context:
  - `current_votes_count`, `current_votes`
  - pagination/sort controls: `current_off`, `current_by`, `current_by_next`
  - query param names: `coff`, `cby`
- Past-vote block context:
  - `past_votes_count`, `past_votes`
  - pagination/sort controls: `past_off`, `past_by`, `past_by_next`
  - query param names: `poff`, `pby`
- `last_votes_by_pm`: input for the “Last Votes by Package Maintainer” section.
- `tr` filter: applied to user-facing strings for translation.

## Dependencies
- Template inheritance: `partials/layout.html`.
- Included partials:
  - `partials/package-maintainer/proposals.html` (used twice with different `with` contexts)
  - `partials/package-maintainer/last_votes.html`
- Relies on server-side route/controller populating all context variables above.

## Integration Role
Acts as a composition template for the package-maintainer index route. It standardizes how voting datasets are bound into reusable partials (`proposals.html`) by passing per-section context (title, data, sort keys, offsets), reducing duplicate presentation logic.

## Risks / Maintenance Notes
- Tight coupling to context key names; missing keys will break rendering or show empty sections.
- `off_param`/`by_param` are hardcoded strings; backend query parsing must stay aligned.
- Translation filter coverage is partial by design (labels are translated; dynamic values are not).
- If partial interfaces change (expected context names), this template can silently regress section behavior.

## Study Notes
- The two `{% with ... %}` blocks indicate the same table partial is intentionally parameterized for current vs past votes.
- Class names (`current-votes`, `past-votes`) are likely CSS/JS hooks and should be treated as contract points.
- The page appears data-heavy but logic-light: it delegates most table/form behavior to partials.
