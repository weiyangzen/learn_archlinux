# Research: sources/desktop/qtbase/mkspecs/features/unsupported/testserver.prf

Source group: `group-013798-aced14e5db71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/features/unsupported/testserver.prf`

### Purpose
Adds a qmake feature that wraps Qt autotest execution with Docker-based test server lifecycle:
1. Preflight checks (`testserver_pretest`)
2. `docker-compose up` for required services
3. Run renamed network test target (`check_network`)
4. `docker-compose down`
5. Optional cleanup target (`testserver_clean`)

If Docker setup is unavailable, it intentionally falls back to non-Docker behavior (regular `check` path from testcase feature).

### Important Symbols and Configuration
- `DOCKER_ENABLED`: gate for Docker integration (forced off on macOS here).
- `TESTSERVER_VERSION`: set from `docker-compose --version`; emptiness decides Docker path vs fallback path.
- `TESTSERVER_COMPOSE_FILE`: compose file path, with OS-specific defaults and final fallback to `tests/testserver/docker-compose.yml`.
- `QT_TEST_SERVER_LIST`: service subset passed to `docker-compose up`.
- `DNSDOMAIN`: `test-net.qt.local` on Linux bridge mode, `local` otherwise.
- `DEFINES` additions:
  - `QT_TEST_SERVER`
  - `QT_TEST_SERVER_DOMAIN="..."`
  - `QT_TEST_SERVER_NAME` (Linux branch)
- `MACHINE_CONFIG`: docker-machine config fragment for macOS/Windows-style VM networking.
- `TEST_ENV`/`TEST_CMD`: per-platform env injection wrapper (`env` vs PowerShell).
- Target rewiring:
  - `check.target = check_network`
  - `testserver_test.target = check`
  - `QMAKE_EXTRA_TARGETS += testserver_pretest testserver_test testserver_clean`

### Dependencies
- Build system: qmake feature processing, Makefile targets, existing testcase feature.
- Runtime tools: `docker-compose`, `docker`, optionally `docker-machine`, `PowerShell` (Windows branch), `make`.
- External artifacts: compose YAML files under `tests/testserver/`, prebuilt `qt-test-server-*` Docker images (from provisioning scripts).

### Integration Role
This file is an orchestration layer between Qt Test (`check`) and containerized infra:
- injects compile-time test defines,
- validates infra readiness before tests,
- ensures start/stop of infra around test execution,
- keeps core test target shape (`check`) by mapping original testcase target to `check_network`.

### Risks / Fragility
- Uses `docker-compose` CLI explicitly; environments with only `docker compose` may fail.
- macOS path currently disabled (`DOCKER_ENABLED=0`), so macOS-specific Docker-machine branch below is effectively dormant/legacy.
- Heavy reliance on shell snippets and quoting (`PowerShell` vs POSIX) is error-prone.
- `--timeout 1` for compose up/down is aggressive and may cause flaky teardown/startup.
- Pretest requires prebuilt images (`qt-test-server-*`); missing provisioning step hard-fails.
- Target renaming assumes compatibility with testcase feature internals; upstream changes could break this wiring.

### Study Notes
- Read alongside testcase feature that defines original `check` behavior to understand target override contract.
- Verify whether project still standardizes on `docker-compose` v1 tooling; if not, migration to `docker compose` wrapper is likely needed.
- Confirm current CI platforms: this file encodes distinct Linux bridge vs host-network VM assumptions that may be historical.

