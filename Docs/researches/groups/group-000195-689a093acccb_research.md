# Group Research Trace: group-000195-689a093acccb

## Scope Summary
This group covers nine `aurweb` Jinja templates under `templates/pkgbase/` focused on package-base operations and governance UX:
- ownership management (`comaintainers`, `disown`),
- destructive actions (`delete`, `merge`),
- staleness signaling (`flag`, `flag-comment`),
- request intake (`request`),
- read-only views (`index`, `voters`).

Common patterns observed:
- Extension of `partials/layout.html` and heavy use of `tr` translation filter.
- Server-authoritative forms with hidden `next` redirect fields.
- Repeated confirmation and warning copy for irreversible actions.
- JS enhancements through static assets (`comment-edit`, request/merge typeahead).

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/templates/pkgbase/comaintainers.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/pkgbase/delete.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/pkgbase/disown.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/pkgbase/flag-comment.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/pkgbase/flag.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/pkgbase/index.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/pkgbase/merge.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/pkgbase/request.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/pkgbase/voters.html_research.md`

## Notes
All manifest-listed files were readable text templates; no binary/unreadable files required metadata-only handling.
