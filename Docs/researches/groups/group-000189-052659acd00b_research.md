# Group Research Trace: `group-000189-052659acd00b`

## Scope
Worker slot `53` processed 2 manifest files under `sources/arch-packaging/aurweb/templates/packages/`:
- `index.html`
- `show.html`

Both files are server-side templates for AUR package browsing flows:
- `index.html` orchestrates search/list/results, pagination, sort defaults, and authenticated bulk actions.
- `show.html` composes single-package details, metadata, actions, and comments with inline comment-edit JS.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/templates/packages/index.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/packages/show.html_research.md`

## Notes
- All manifest files were readable text templates; no binary/unreadable provenance reports were needed.
- Output paths preserve source tree shape under `Docs/researches/` as required.
