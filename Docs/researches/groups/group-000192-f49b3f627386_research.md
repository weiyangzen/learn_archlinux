# Group Research Trace: `group-000192-f49b3f627386`

## Scope Summary
This group covers two AURWeb Package Maintainer Jinja2 partials that drive vote participation and proposal listing UI. Together they implement governance-facing table rendering, localization hooks, route linkouts, and pagination/sorting controls.

## Key Cross-File Observations
- Both templates rely on shared custom i18n/template extensions (`trans`, `tr`, and additional custom filters).
- Both contain hardcoded route paths under `/package-maintainer` and related pages.
- Data-shape correctness from backend controllers is critical; template logic assumes specific record attributes.
- Current-vs-history behavior in proposals is title-string driven and therefore structurally brittle.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/templates/partials/package-maintainer/last_votes.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/partials/package-maintainer/proposals.html_research.md`
