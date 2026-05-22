# Research: `sources/arch-packaging/aurweb/docker/scripts/run-pytests.sh`

## Purpose
Runs Python test suite in container context, manages Prometheus multiprocess temp state, optionally generates and exports coverage artifacts.

## Important symbols and config
- `set -eou pipefail`: strict failure behavior.
- Option parsing supports:
  - `--no-coverage`: skip coverage reporting/copy.
  - `clean`: remove existing `.coverage`.
- `PROMETHEUS_MULTIPROC_DIR` lifecycle:
  - `rm -rf $PROMETHEUS_MULTIPROC_DIR`
  - `mkdir -p $PROMETHEUS_MULTIPROC_DIR`
- Test execution:
  - `pytest --junitxml="/data/pytest-report.xml"`
- Coverage path when enabled:
  - `make -C test coverage || /bin/true`
  - Copy `.coverage` to `/data/.coverage` and `chmod 666`.

## Dependencies
- External commands: `pytest`, `make`, `rm`, `cp`, `chmod`.
- Environment variable: `PROMETHEUS_MULTIPROC_DIR` must be set.
- Mounted volume `/data` for report export.
- Test Makefile target `test/coverage`.

## Integration role
- Dedicated Python-test runner used directly or by umbrella `run-tests.sh`.
- Produces CI-consumable JUnit XML and coverage artifacts shared out of container.

## Risks
- Argument parser currently rejects arbitrary pytest targets despite usage string claiming `targets ...`; `PARAMS` is unused.
- Unquoted `$PROMETHEUS_MULTIPROC_DIR` is unsafe if empty/whitespace; with strict mode, unset var aborts but empty string still dangerous.
- `coverage` failures are swallowed (`|| /bin/true`), potentially masking instrumentation issues.

## Study notes
- JUnit report is always emitted; coverage is intentionally optional for split workflows.
- The mismatch between documented and implemented CLI behavior is a likely maintenance bug.
