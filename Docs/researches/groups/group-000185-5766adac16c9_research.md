# Group Research Trace: group-000185-5766adac16c9

## Scope Summary
This group covers eight aurweb Jinja templates focused on entrypoint pages and account/request workflows: home/index composition, authentication/recovery/registration, maintainer vote proposal submission, dashboard summaries, and the request triage console.

## Cross-File Observations
- Common framework pattern: almost all files extend `partials/layout.html` and rely on shared includes to centralize reusable UI.
- Strong i18n posture: templates consistently use `tr`/`trans` and occasionally `tn` pluralization.
- Authorization-sensitive surfaces are present (`/addvote`, request acceptance/closure), but most enforcement is assumed in backend route guards.
- Some templates embed notable logic or defects:
- `requests.html` holds policy-heavy conditional logic.
- `addvote.html` and `passreset.html` have HTML structure quality issues.
- `home.html` includes an intentional failing inline JS snippet likely used for CSP/testing.

## Per-File Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/templates/addvote.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/dashboard.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/home.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/index.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/login.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/passreset.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/register.html_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/requests.html_research.md`
