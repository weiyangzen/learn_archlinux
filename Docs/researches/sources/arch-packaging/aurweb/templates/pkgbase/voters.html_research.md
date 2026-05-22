# Research: sources/arch-packaging/aurweb/templates/pkgbase/voters.html

## Purpose
Shows the list of users who voted for a pkgbase and the timestamp of each vote.

## Important Symbols / Config
- `pkgbase.Name`: used for heading and backlink to package details.
- Iteration over `pkgbase.package_votes`.
- Per-item fields:
  - `pkg_vote.User.Username` (linked to `/account/<username>`)
  - `pkg_vote.VoteTS` rendered by `datetime_display(...)`.

## Dependencies
- Extends `partials/layout.html`.
- Depends on backend providing vote records in template-ready order.
- Uses shared datetime formatting helper for display consistency.

## Integration Role
Transparency/audit view for popularity signals associated with a package base.

## Risks
- Exposes voter identities; privacy expectations must align with project policy.
- No empty-state message if vote list is empty.
- Rendering performance could degrade for very large voter lists (simple unpaginated loop).

## Study Notes
Minimal template with straightforward list rendering; useful baseline for simple account-link list views.
