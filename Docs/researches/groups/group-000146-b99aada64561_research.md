# Group Research Trace: group-000146-b99aada64561

## Scope Summary
This group covers FastAPI router modules for AUR web application surfaces in `aurweb/routers`, including account/auth, homepage HTML, package and package-base maintenance flows, package requests, RPC API, RSS feeds, and SSO.

## Cross-File Observations
- Router composition is centralized in `routers/__init__.py` via `APP_ROUTES`.
- Most mutating form handlers pair `handle_form_exceptions` with DB deadlock retry decorators.
- Credential checks are distributed and fine-grained (`creds.*`) across package moderation and account management actions.
- Caching appears in search and feed routes (query/result cache and RSS lambda cache), while RPC and RSS also use ETag-based conditional responses.
- `pkgbase.py` is the largest behavioral hub and carries most maintenance and moderation complexity.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/routers/__init__.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/routers/accounts.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/routers/auth.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/routers/html.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/routers/package_maintainer.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/routers/packages.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/routers/pkgbase.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/routers/requests.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/routers/rpc.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/routers/rss.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/routers/sso.py_research.md`
