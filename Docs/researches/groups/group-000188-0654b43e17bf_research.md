# Group Research Trace: group-000188-0654b43e17bf

## Scope Summary
This group covers two aurweb Jinja templates under `templates/package-maintainer/`:
- `index.html`: package-maintainer voting overview and statistics composition page.
- `show.html`: single proposal detail page with conditional voter visibility and voting form/error rendering.

Both files are text templates (ASCII) and were fully read from local workspace.

## Cross-File Integration Notes
- Both extend `partials/layout.html` and function as route-level composition templates.
- `index.html` delegates listing/pagination presentation to reusable partials with `with`-bound context contracts.
- `show.html` enforces vote lifecycle display rules (`utcnow` vs `voteinfo.End`) and action gating (`error` vs form).
- Shared risk theme: implicit template-context contracts with backend handlers and included partials.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/templates/package-maintainer/index.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/package-maintainer/show.html_research.md`
