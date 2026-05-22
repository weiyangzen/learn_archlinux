# Research: `sources/arch-packaging/aurweb/aurweb/asgi.py`

## Purpose
Primary FastAPI application bootstrap and middleware hub for aurweb. It configures startup behavior, tracing, metrics instrumentation, exception handling, response security headers, TOS gating, and ID-based redirect behavior.

## Important Symbols / Config
- `app = FastAPI(lifespan=lifespan)`: exported ASGI app entrypoint.
- `app_startup()`: validates DB backend, checks session secret, mounts static files, registers routers, initializes DB engine.
- `internal_server_error(...)`: central uncaught exception handler; hashes tracebacks, de-duplicates in Redis, optionally creates GitLab issue, renders `errors/500.html`.
- `http_exception_handler(...)`: custom HTTP exception rendering with path-aware 404 package context.
- Middleware:
- `add_security_headers`: CSP, `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options`.
- `check_terms_of_service`: redirects authenticated users with unaccepted terms to `/tos`.
- `id_redirect_middleware`: rewrites `?id=` style links to path-segment URLs.
- Config keys used heavily:
- `[fastapi] session_secret`, `bind_address`
- `[database] backend`
- `[notifications] gitlab-instance`, `error-project`, `error-token`
- `[options] git_clone_uri_anon`, `git_clone_uri_priv`
- `[tracing] otlp_endpoint`
- Env: `TEST_RECURSION_LIMIT`, `PROMETHEUS_MULTIPROC_DIR`

## Dependencies
- Web stack: `fastapi`, `starlette`, `jinja2`, `requests`.
- App internals: `aurweb.config`, `aurweb.db`, `aurweb.prometheus`, `aurweb.templates`, `aurweb.aur_redis`, auth backend, routers, package utilities.
- Optional observability: OpenTelemetry FastAPI exporter.

## Integration Role
Top-level composition root for request lifecycle. It ties routing, auth/session middleware, templating, DB access, redis-backed traceback de-duplication, and telemetry together. This module is effectively the runtime boundary where all subsystem wiring is finalized.

## Risks
- `internal_server_error` sends traceback and selected user/request data to external GitLab; potential confidentiality leakage if sanitization expectations fail.
- CSP currently allows `'unsafe-inline'` for script/style for Swagger compatibility; weakens strict CSP posture.
- Traceback reporting makes outbound network calls during exception handling, which can add latency/failure paths under incident load.
- Startup enforces backend in `aurweb.db.DRIVERS`; mismatch causes hard startup failure.
- Recursion-limit workaround is operationally pragmatic but indicates unresolved upstream test/runtime behavior.

## Study Notes
- Read alongside `aurweb/prometheus.py`, `aurweb/templates.py`, `aurweb/db.py`, and router modules to map full request path behavior.
- The TOS middleware query logic is a key policy gate worth validating in integration tests.
