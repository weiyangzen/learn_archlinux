# Research: sources/arch-packaging/aurweb/test/README.md

## Purpose
Human-facing test handbook for aurweb, explaining how to configure environment, run legacy sharness and modern pytest suites, and write new tests.

## Important Symbols / Config
- Primary commands: `make -C test sh`, `poetry run pytest`, `coverage report`, `coverage html`.
- Required env vars: `AUR_CONFIG`, `LOG_CONFIG`.
- Recommends `conf/config.dev` copy to `conf/config` and replacement of `YOUR_AUR_ROOT`.
- Documents `db_test` fixture and `aurweb.testing.requests.Request` for Python tests.

## Dependencies
- Poetry-managed dependencies (`poetry install`).
- DB privileges for create/drop databases during pytest.
- Sharness/TAP expectations for shell tests.

## Integration Role
Bridges contributor onboarding to actual test harness behavior in `conftest.py`, `setup.sh`, and sharness scripts.

## Risks
- Mentions sqlite sharness path as transitional; guidance can become stale as migration progresses.
- Manual configuration steps are error-prone if local paths/env vars are inconsistent.

## Study Notes
- Strong project direction: new features should prefer pytest; sharness remains for legacy coverage.
- Includes explicit debugging advice for CI failures via verbose sharness execution.
