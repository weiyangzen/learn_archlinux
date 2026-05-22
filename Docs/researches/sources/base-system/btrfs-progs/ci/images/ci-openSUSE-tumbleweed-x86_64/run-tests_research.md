# Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-tumbleweed-x86_64/run-tests

## Purpose
Executes a defined sequence of btrfs-progs test targets from an already-built source tree.

## Important Symbols / Config
- Shebang `#!/bin/sh -x`: shell trace enabled for verbose command logging.
- `where="$1"` then `cd "$where" || ...`: requires explicit source directory argument.
- Runs test make targets with `TEST_LOG=dump`:
  - `test-cli`
  - `test-mkfs`
  - `test-check`
  - `test-check-lowmem`
  - `test-misc`
  - `test-convert`
  - `test-fuzz`

## Dependencies
- Functional `Makefile` with listed targets in the provided source directory.
- Runtime environment expected by tests (tools/devices configured by container setup).

## Integration Role
Post-build validation stage paired with `test-build`; typically executed in the Docker container after source extraction/build configuration.

## Risks
- Script does not guard/continue on individual target failures; failure halts sequence at first error.
- Requires correct path argument; missing path exits early.
- Test coverage is fixed list; new upstream targets are not auto-included.

## Study Notes
- `TEST_LOG=dump` suggests this script is intended for CI diagnostics where full logs are preferred over concise summaries.
