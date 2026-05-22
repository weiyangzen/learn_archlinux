# Research: `sources/arch-packaging/aurweb/templates/partials/statistics.html`

## Purpose
Shows user-specific maintenance statistics widget (maintained package count and out-of-date subset).

## Important Symbols And Config
- Data source: `bases = request.user.maintained_bases`.
- Out-of-date derivation: `out_of_date_packages = bases | out_of_date`.
- Links use package search query parameters:
- Maintained: `/packages/?SeB=m&K=<username>`
- Outdated maintained: `/packages/?SeB=m&outdated=on&K=<username>`
- Count calls: `bases.count()` and `out_of_date_packages.count()`.

## Dependencies
- Authenticated user object with `Username` and `maintained_bases`.
- `out_of_date` filter and query object `.count()` behavior.

## Integration Role
Dashboard/profile summary element surfacing maintainer workload and stale package signal.

## Risks
- Direct `.count()` calls in template may trigger repeated DB hits depending on ORM evaluation strategy.
- Assumes `maintained_bases` always available; guest rendering must be prevented upstream.

## Study Notes
- Widget uses compact table layout and links metrics directly to actionable filtered lists.
