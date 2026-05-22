# Research: sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/run-tests

## Purpose
Executes the key `btrfs-progs` test targets from a given build directory, with shell tracing enabled for diagnostics.

## Important Symbols / Config
- Shebang `#!/bin/sh -x`: enables command echo tracing.
- `where="$1"` then `cd "$where" || { ...; exit 1; }`: required positional path argument with explicit failure message.
- Invoked make targets (all with `TEST_LOG=dump`):
- `test-cli`
- `test-mkfs`
- `test-check`
- `test-check-lowmem`
- `test-misc`
- `test-convert`
- `test-fuzz`

## Dependencies
- POSIX shell, GNU `make`, and a prepared `btrfs-progs` build tree containing these test targets.
- Runtime utilities/kernel features expected by individual tests (provided by container image + privileged run mode).

## Integration Role
- Called after successful `test-build` inside CI container to perform functional validation.
- Uses `TEST_LOG=dump` to maximize debuggability in CI output artifacts.

## Risks
- No preflight checks for target availability; failures are deferred to make errors.
- Runs sequentially and may be slow; no batching/parallelization controls here.
- Test behavior can be host-kernel sensitive due to filesystem/device interactions.

## Study Notes
- Script is intentionally explicit; target list acts as CI contract for expected test coverage areas.
