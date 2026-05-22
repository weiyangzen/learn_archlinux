# Group Research Trace: `group-000194-308df9d2117e` (worker slot 31)

## Group Summary
This group covers AUR web UI template partials for package discovery and package detail workflows. Collectively, the files implement:
- Search input surfaces (`search_widget`, `search`, `search_results`, `search_actions`, `results`).
- Package detail metadata and action controls (`details`, `actions`, `package_metadata`, `pkgbase_metadata`).
- Community interaction layers (`comments`, `comment`, `comment_form`, `requests`).
- Sidebar ecosystem widgets (`statistics`, `updates`).

Primary architectural traits observed:
- Heavy reliance on context-injected state and permission checks in templates.
- Reusable partial composition for comments and statistics.
- Query-string state propagation (`q | extend_query`) as the central listing navigation pattern.
- RBAC-sensitive UI rendering mirrors maintainer/developer/community operations.

## Per-file Research Docs Written
1. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/actions.html_research.md`
2. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/comment.html_research.md`
3. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/comment_form.html_research.md`
4. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/comments.html_research.md`
5. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/details.html_research.md`
6. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/package_metadata.html_research.md`
7. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/pkgbase_metadata.html_research.md`
8. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/requests.html_research.md`
9. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/results.html_research.md`
10. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/search.html_research.md`
11. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/search_actions.html_research.md`
12. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/search_results.html_research.md`
13. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/search_widget.html_research.md`
14. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/statistics.html_research.md`
15. `Docs/researches/sources/arch-packaging/aurweb/templates/partials/packages/updates.html_research.md`
