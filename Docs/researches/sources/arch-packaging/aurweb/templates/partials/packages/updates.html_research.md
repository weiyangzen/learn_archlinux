# Research: `updates.html`

## Purpose
Renders recent package updates widget with RSS links for latest and modified package feeds.

## Important Symbols / Config
- Title links to expanded listing: `/packages/?SB=l&SO=d`.
- Feed endpoints:
  - `/rss` (latest packages)
  - `/rss/modified` (modified packages)
- Iterates `package_updates`, displaying `pkg.Name`, `pkg.Version`, and `pkg.PackageBase.ModifiedTS`.

## Dependencies
- Route and feed availability; static icon `/static/images/rss.svg`.
- Date formatting helper `datetime_display`.

## Integration Role
Homepage/sidebar freshness widget directing users to recent activity and machine-consumable feeds.

## Risks
- Accessibility text for feed links is generic (“RSS Feed”); both links share same alt text, reducing differentiation.
- If `package_updates` query is heavy and uncached, widget can add page latency.

## Study Notes
- Dual feed links are useful split between newly added and updated package tracking.
