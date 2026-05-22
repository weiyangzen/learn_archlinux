# Research: sources/arch-packaging/aurweb/conf/config.dev

## Purpose
Development override config layered on top of `config.defaults` for local/container testing and debugging.

## Important Symbols and Config
- `[database]`: uses `mysql`, local DB name `aurweb`, user `root`, socket-based localhost connectivity.
- `[options]` development toggles:
  - `aurwebdir = YOUR_AUR_ROOT`
  - `aur_location = http://127.0.0.1:8080`
  - `disable_http_login = 0` (enable HTTP login in dev)
  - `enable-maintenance = 0`
  - `localedir = YOUR_AUR_ROOT/web/locale`
  - `salt_rounds = 4` (weaker/cheaper hashing for tests)
  - `traceback = 1` (debug error output)
- `[notifications]`: local sendmail shim path and localhost sender addresses.
- `[sso]`: local OIDC discovery endpoint and client ID.
- `[fastapi]`: dev bind address `127.0.0.1:8082`, static `session_secret = secret`.
- Archive and git-archive paths simplified for local execution.
- `[tracing]`: OTLP endpoint pointed to `tempo` container.

## Dependencies
- Inherited defaults from `conf/config.defaults`.
- Local MySQL socket/service and optional local OIDC provider.
- Local helper script at `YOUR_AUR_ROOT/util/sendmail`.
- Optional observability stack exposing `tempo:4318`.

## Integration Role
Provides a minimal, explicit delta from production-like defaults so developers can run aurweb stack locally without touching deploy configs.

## Risks
- Placeholder `YOUR_AUR_ROOT` must be replaced; unresolved values break paths.
- `session_secret = secret` and `salt_rounds = 4` are intentionally insecure; must never leak into production.
- `traceback = 1` can expose internals if accidentally used in shared/staging environments.

## Study Notes
- Keep this file as override-only; avoid duplicating defaults to reduce drift.
- Good reference for which knobs are commonly changed during local development.
