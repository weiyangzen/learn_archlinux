# Research: `sources/arch-packaging/aurweb/docker/scripts/run-tests.sh`

## Purpose
Top-level test orchestrator that runs cleanup, sharness tests, pytest suite, coverage generation, artifact export, and pre-commit checks in sequence.

## Important symbols and config
- `set -eou pipefail`: strict shell behavior.
- `dir=$(dirname $0)`: locates sibling helper scripts.
- Test flow:
  - `make -C test clean`
  - `bash $dir/run-sharness.sh`
  - `bash $dir/run-pytests.sh --no-coverage`
  - `make -C test coverage`
  - copy `.coverage` to `/data/.coverage` with mode `666`
  - `pre-commit run -a`

## Dependencies
- External commands: `make`, `bash`, `cp`, `chmod`, `pre-commit`.
- Sibling scripts: `run-sharness.sh`, `run-pytests.sh`.
- Test Makefile targets: `clean`, `coverage`.
- Mounted `/data` volume for exported coverage.

## Integration role
- CI/developer all-in-one validation entrypoint for containerized aurweb test pipeline.
- Aggregates heterogeneous test layers (shell integration + Python tests + style/lint hooks).

## Risks
- Unquoted `dir=$(dirname $0)` and script invocations can be fragile with unusual paths.
- `chmod 666` on coverage artifact is broad; acceptable for shared volume convenience but permissive.
- Sequential single-script orchestration means one stage failure aborts all subsequent checks (intentional but operationally notable).

## Study notes
- Coverage is intentionally computed once at end rather than during pytest sub-run, reducing duplicate work.
