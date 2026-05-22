# Research: sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/run-tests

## Purpose
Executes the btrfs-progs test targets in sequence from a prepared source tree directory, with shell tracing enabled.

## Important symbols/config
- Shebang `#!/bin/sh -x`: enables command trace for debugging/logging.
- `where="$1"`; `cd "$where" || { ...; exit 1; }`: validates provided source/build directory.
- Sequential `make` targets (all with `TEST_LOG=dump`):
  - `test-cli`
  - `test-mkfs`
  - `test-check`
  - `test-check-lowmem`
  - `test-misc`
  - `test-convert`
  - `test-fuzz`

## Dependencies
- Built btrfs-progs tree with Makefile targets above available.
- `make` and required runtime/system capabilities for tests (often requiring privileged device operations in this CI design).

## Integration role
Post-build test runner intended to be invoked after `test-build` creates `/tmp/btrfs-progs-<branch>`; referenced in Dockerfile comments as next manual step.

## Risks
- No per-target failure handling beyond shell default; first failing `make` aborts remaining suite.
- Assumes target names remain stable across upstream branch changes.
- Test workload includes low-memory and fuzz targets, potentially long-running/flaky in constrained environments.

## Study notes
- Uniform `TEST_LOG=dump` suggests emphasis on verbose artifacts for CI diagnosis.
- Script deliberately excludes orchestration logic; single responsibility is deterministic test target ordering.
