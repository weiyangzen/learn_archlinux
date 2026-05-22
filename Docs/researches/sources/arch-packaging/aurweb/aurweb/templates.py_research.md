# Research: `sources/arch-packaging/aurweb/aurweb/templates.py`

## Purpose
Jinja2 templating infrastructure: environment setup, filter/function registration, request context assembly, and HTML rendering.

## Important Symbols / Config
- Global Jinja environment `_env` with `FileSystemLoader(<aurwebdir>/templates)`, `autoescape=True`, i18n extension.
- Decorators:
- `register_filter(name)` adds filter into `_env.filters`.
- `register_function(name)` adds global function into `_env.globals` with duplicate-name guard.
- Context builders:
- `make_context(request, title, next=None)` adds request/user/l10n/time/config/version metadata.
- `make_variable_context(...)` merges query/form inputs while preserving existing context keys.
- Render functions:
- `base_template(path)`
- `render_raw_template(request, path, context)` with per-render translator installation on copied env.
- `render_template(...)` returns `HTMLResponse`.
- Config keys used:
- `[options] aurwebdir`, `default_timezone`, `max_chars_comment`
- `[devel] commit_url`, `commit_hash` (fallback-aware)
- version fallback to env `COMMIT_HASH` or `config.AURWEB_VERSION`.

## Dependencies
- `jinja2`, `fastapi.responses.HTMLResponse`.
- Internal: `aurweb.config`, `aurweb.l10n`, `aurweb.time`, `aurweb.auth.creds`.

## Integration Role
Primary view-rendering layer for server-side HTML responses and template extensibility across the app.

## Risks
- Context includes broad objects (`config`, `creds`, `request`) which increases template coupling and accidental overuse.
- `make_variable_context` injects user-provided values into context namespace (with key conflict guard only), requiring careful template escaping assumptions.

## Study Notes
Inspect template files to map which context keys are truly required and to prune unnecessary exposure.
