# Research: `statistics.html`

## Purpose
Displays platform/package aggregate statistics and optionally includes personalized “My Statistics” for authenticated users.

## Important Symbols / Config
- Metrics rendered: `package_count`, `orphan_count`, `seven_days_old_added`, `seven_days_old_updated`, `year_old_updated`, `never_updated`, `user_count`, `package_maintainer_count`.
- Conditional include: `partials/statistics.html` when user is authenticated.

## Dependencies
- Translation filter `tr`.
- Upstream statistics provider must precompute all counters.

## Integration Role
Dashboard widget supplying ecosystem health signals on package landing/index pages.

## Risks
- Depends on freshness of aggregated counters; stale jobs would mislead users.
- Included `partials/statistics.html` can create naming confusion with this file (`packages/statistics.html`) during maintenance.

## Study Notes
- Simple table structure makes this partial stable and low-risk structurally.
