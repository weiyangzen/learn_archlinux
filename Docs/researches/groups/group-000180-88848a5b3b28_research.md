# Group Research: group-000180-88848a5b3b28

## Scope Summary
This group covers three text CSS sources in `sources/arch-packaging/aurweb/static/css/`:
- `archweb.css`: shared Arch web foundation (global navbar, layout, components, and broad page-specific modules).
- `aurweb.css`: AUR-specific override layer for branding and interaction details, especially package and comment workflows.
- `cgit.css`: cgit integration stylesheet combining Arch shell styling with extensive repository/log/blob/diff/stat view rules.

## Cross-File Integration Notes
- Layering model is clear: base (`archweb.css`) -> AUR overrides (`aurweb.css`), with `cgit.css` serving a parallel specialized integration surface.
- All files rely on stable server-rendered IDs/classes and image assets under `archnavbar/`.
- RTL support is substantial in base and partially echoed in AUR overrides; preserving directional parity is important during changes.
- Primary maintenance risk is coupling to template markup and legacy layout patterns.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/aurweb/static/css/archweb.css_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/static/css/aurweb.css_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/static/css/cgit.css_research.md`
