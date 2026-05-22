# Group Research: `group-000161-80040c990b5b`

## Scope summary
This group covers aurweb example integration artifacts: three shell wrappers for Git-related aurweb commands, one `systemd` service template for ASGI hosting, and one HTML page for JSONP RPC testing.

## Cross-file observations
- Wrapper scripts share a common pattern (`cd $HOME` + `poetry run <command>`) and represent external-entry adapters into the Python app environment.
- The service file shows intended production runtime stack (Poetry, Gunicorn, Uvicorn, ASGI app), but includes a likely section-name defect (`[Description]` vs `[Service]`).
- `jsonp.html` indicates ongoing compatibility/testing support for legacy JSONP RPC usage.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/aurweb/examples/aurweb-git-auth.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/examples/aurweb-git-serve.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/examples/aurweb-git-update.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/examples/aurweb.service_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/examples/jsonp.html_research.md`
