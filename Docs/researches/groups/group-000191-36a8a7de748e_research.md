# Group Research Trace: group-000191-36a8a7de748e

## Scope
Processed manifest entries for worker slot `70` in repository `learn_archlinux`, covering two AURWeb account partial templates.

## Group Summary
- Both files are Jinja2 UI partials within AURWeb account surfaces.
- `comment.html` centers on permission-aware display of comment records, deleted-state policy, and integration with shared comment sub-partials.
- `results.html` provides user-list table rendering and parameter-preserving pagination controls with per-row edit authorization checks.
- Key cross-cutting concerns identified: authorization in templates, i18n consistency, output escaping/safe usage, and pagination/request parameter propagation.

## Per-file Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/templates/partials/account/comment.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/partials/account/results.html_research.md`
