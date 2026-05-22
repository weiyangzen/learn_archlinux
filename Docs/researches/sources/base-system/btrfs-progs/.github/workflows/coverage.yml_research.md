# Research: sources/base-system/btrfs-progs/.github/workflows/coverage.yml

## Purpose
Build with gcov instrumentation, run broad test suites, generate/upload lcov HTML and Codecov report.

## Important Symbols/Config
- Workflow name: `Code coverage tests`.
- Triggers:
- `push` on `coverage-test`, `master`.
- Scheduled weekly cron: `12 0 * * 1`.
- Instrumentation flag: `D=gcov` used across build/tests.
- Test scope: `test-cli`, `test-mkfs`, `test-check`, `test-check-lowmem`, `test-misc`, `test-fuzz`, `test-convert`, `test-api`, `test-libbtrfsutil`, `library-test`, `hash-vectest`.
- Coverage generation: `lcov -c -d . -o lcov-info`, `genhtml`.
- Artifacts/logs: uploads `lcov-out` and failure logs (`tests/*-results.txt`).
- Codecov upload uses `secrets.CODECOV_TOKEN`.

## Dependencies
- Actions: checkout/upload artifact/codecov action.
- Runtime prerequisites: kernel module `btrfs` via `modprobe`.
- APT: build deps + `attr`, `jq`, `lcov`.

## Integration Role
Provides quantitative test coverage tracking and detailed coverage artifacts for regression analysis and quality monitoring.

## Risks
- Requires privileged operations (`modprobe`, `sudo make test-*`) and stable test environment.
- Coverage may vary with nondeterministic test paths.
- Missing/invalid `CODECOV_TOKEN` can silently reduce external visibility.

## Study Notes
- This is one of the most complete CI executions and a strong baseline for release confidence.
