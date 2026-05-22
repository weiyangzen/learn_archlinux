# Research: sources/arch-packaging/aurweb/test/scripts/cover

## Purpose
`cover` is a tiny POSIX shell wrapper used by aurweb sharness tests to force Python coverage collection when test cases execute aurweb-related scripts. It centralizes coverage invocation so tests can call commands through `env` without losing coverage instrumentation.

## Important Symbols and Configuration
- `TOPLEVEL=$(dirname "$0")/../..`
- Resolves a repository-root-relative path from the script location (`test/scripts` -> project root).
- `COVERAGE_FILE="$TOPLEVEL/.coverage"`
- Pins output coverage database to a deterministic file at repo root.
- `coverage run -L --source="$TOPLEVEL/aurweb" --append "$@"`
- `-L`: follows subprocess handling semantics expected by the coverage toolchain in test runs.
- `--source`: limits measured code to the `aurweb` Python package path.
- `--append`: accumulates multiple test invocations into a single `.coverage` data file.
- `"$@"`: forwards the caller command and arguments transparently.

## Dependencies
- Runtime shell: `/bin/sh` compatible environment.
- External command: `coverage` CLI from Python coverage tooling.
- Repository layout assumption: script remains under `sources/arch-packaging/aurweb/test/scripts` and Python package under `.../aurweb` relative to computed `TOPLEVEL`.

## Integration Role
- Sits in the sharness test support layer.
- Invoked by tests in `test/` that wrap executable calls (often via `env`) and need coverage accounting.
- Produces/updates root `.coverage` artifact consumed by later coverage report/CI steps.

## Risks and Caveats
- Relative-path coupling: moving this script or the `aurweb` package directory breaks `TOPLEVEL`/`--source` assumptions.
- Tool availability: failures are immediate if `coverage` is absent in PATH.
- Shared output file: concurrent test execution can contend on `.coverage` append behavior.
- CLI compatibility: semantics of `coverage run -L` may vary across coverage.py versions.

## Study Notes
- Script is intentionally minimal and acts as a stable indirection point for test harnesses.
- Design choice favors deterministic artifact location and cumulative coverage across many small script calls.
