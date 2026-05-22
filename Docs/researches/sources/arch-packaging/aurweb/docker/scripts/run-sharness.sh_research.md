# Research: `sources/arch-packaging/aurweb/docker/scripts/run-sharness.sh`

## Purpose
Initializes database best-effort, then runs sharness-based shell test suite with `eatmydata` acceleration.

## Important symbols and config
- `set -eou pipefail`: strict shell.
- `python -m aurweb.initdb 2>/dev/null || /bin/true`: attempts DB init, ignores failures.
- `eatmydata -- make -C test sh`: executes sharness tests with fsync-relaxing wrapper for speed.

## Dependencies
- External commands: `python`, `eatmydata`, `make`.
- Python module: `aurweb.initdb`.
- Test Makefile target: `test/sh`.

## Integration role
- Shell/integration test stage used directly and by `run-tests.sh` composite runner.
- DB init step reduces test startup coupling with external provisioning.

## Risks
- Silent DB init failure can hide setup problems until later test assertions fail.
- Requires `eatmydata`; absent binary will hard-fail due to strict mode.

## Study notes
- The explicit choice to ignore initdb errors suggests idempotency and tolerance for pre-initialized DBs.
