# Research: `sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/run-tests`

## Purpose
Runs a defined sequence of `btrfs-progs` test targets from a specified source/build directory.

## Important Symbols / Config
- `#!/bin/sh -x`: enables command tracing for easier CI diagnostics.
- `where="$1"`: required target directory argument.
- `cd "$where" || { ...; exit 1; }`: fail-fast when path is invalid.
- Sequential test targets (all with `TEST_LOG=dump`):
  - `test-cli`
  - `test-mkfs`
  - `test-check`
  - `test-check-lowmem`
  - `test-misc`
  - `test-convert`
  - `test-fuzz`

## Dependencies
- Built `btrfs-progs` tree with Makefile targets above.
- Required runtime tools/devices as provisioned by Docker image and run mode.

## Integration Role
Post-build test executor typically called after `test-build` has unpacked and configured the branch in `/tmp/btrfs-progs-<branch>`.

## Risks
- No target-level failure recovery; first failing `make` stops pipeline.
- Assumes every listed target exists and is stable across branch variants.
- `-x` logging may expose verbose internals in shared CI logs.

## Study Notes
- `TEST_LOG=dump` standardizes richer logs for triage; useful when reproducing CI regressions locally.
