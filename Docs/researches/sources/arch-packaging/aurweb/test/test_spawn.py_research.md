# Research: sources/arch-packaging/aurweb/test/test_spawn.py

## Purpose
Validates process orchestration utilities for local server spawning and nginx config generation.

## Important symbols/config
- Fake process abstractions: `FakeProcess`, `MockFakeProcess`.
- Env override: `FASTAPI_NGINX_PORT`.
- Tests:
- `generate_nginx_config` content includes expected `listen` and `proxy_pass`.
- `start/stop` nominal path.
- `start` no-op when children already exist.
- `stop` raises `ProcessExceptions` on terminate/wait failures.

## Dependencies
- `aurweb.spawn` globals (`children`, `workers`, `verbosity`, `asgi_backend`).
- temp directory patching for generated config and pid/runtime files.

## Integration role
Covers tooling/support script behavior for developer/runtime process management.

## Risks and gaps
- Heavy monkeypatching of module globals may diverge from production launch environment.
- Not validating child command-line arguments directly.

## Study notes
- Reference when adjusting local deployment wrapper behavior.
