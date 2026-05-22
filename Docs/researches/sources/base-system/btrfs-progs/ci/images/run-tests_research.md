# Research: sources/base-system/btrfs-progs/ci/images/run-tests

## Purpose
Runs the core btrfs-progs test suites in a target source/build directory, emitting detailed logs.

## Important symbols/config
- Shebang: `#!/bin/sh -x` enables command tracing for diagnostics.
- Input: `where="$1"`; script `cd`s into the provided path.
- Error guard: exits with message if directory is not found.
- Test targets (all with `TEST_LOG=dump`):
  - `test-cli`
  - `test-mkfs`
  - `test-check`
  - `test-check-lowmem`
  - `test-misc`
  - `test-convert`
  - `test-fuzz`

## Dependencies
- Shell: POSIX `sh`.
- Build/test system: `make` with matching targets in project makefiles.
- Runtime dependencies are inherited from btrfs-progs test infra and host/container environment.

## Integration role
Reusable test runner likely invoked inside CI containers after source build/setup. It standardizes suite coverage and logging format.

## Risks
- No explicit `set -e`; behavior relies on make exit codes and shell defaults.
- Requires correct build/test directory context; bad path fails immediately.
- Full test matrix can be resource-intensive, especially low-memory/fuzz phases.

## Study notes
Using `TEST_LOG=dump` across all targets indicates emphasis on post-failure artifact visibility during CI debugging.
