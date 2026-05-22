# Research: sources/base-system/btrfs-progs/ci/images/ci-musl-i386/docker-run

## Purpose
Runtime wrapper that launches the previously built CI image with optional Docker flags and optional container command override, while preserving capabilities needed for storage-related tests.

## Important symbols/config
- Shebang: `#!/bin/bash` (requires Bash features).
- `prefix=kdave`, `image=$(basename \`pwd\` | tr '[A-Z]' '[a-z]')`: image tag derivation matches `docker-build`.
- Argument split logic:
  - Collects Docker args into `ARGS` until `--` sentinel.
  - Remaining args after `--` become container command/args.
- TTY detection: if stdout is a terminal (`[ -t 1 ]`), sets `tty=-it`.
- Final run command:
  - `docker run --mount type=bind,source=/dev,target=/dev ... --privileged ...`.
  - Passes user-supplied docker args and command.

## Dependencies
- Bash shell (not just POSIX sh).
- Docker daemon and permission to launch privileged containers.
- Host `/dev` available for bind mount.

## Integration role
- Executes CI/test workflows inside the musl-i386 image built by `docker-build` and defined by `Dockerfile`.
- Enables device and mount operations required by low-level btrfs tests.

## Risks
- `--privileged` plus full `/dev` bind is high-privilege and can affect host safety if untrusted code runs.
- Host/container device namespace coupling may produce host-specific behavior, reducing portability.
- Implicit image tag derivation can misfire if script run from unexpected directory.

## Study notes
- Script intentionally optimizes for correctness of storage tests over isolation hardening.
- `echo` logging of parsed arguments helps diagnose invocation mistakes in CI/manual runs.
