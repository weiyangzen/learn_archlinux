# Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/docker-run

## Purpose
Runtime wrapper for launching the CI image with host-device access and optional forwarded Docker flags/command.

## Important Symbols / Config
- `prefix=kdave`, dynamic `image` from current directory.
- Argument parser:
  - Accumulates Docker run args into `ARGS` until `--` separator.
  - Remaining args become container command/arguments.
- TTY detection: `if [ -t 1 ]; then tty=-it; fi` to avoid interactive flag on non-interactive runs.
- Core run command:
  - `--mount type=bind,source=/dev,target=/dev`
  - `--privileged`
  - optional `-it`
  - extra user-provided args

## Dependencies
- Docker runtime.
- Bash (uses `declare -a`, array syntax).

## Integration Role
Operational entrypoint for engineers/CI jobs to run build/test commands in the built image while preserving access to `/dev` and privileged operations required by filesystem/device-mapper tests.

## Risks
- `--privileged` and host `/dev` bind are high-risk from a container isolation/security perspective.
- Running from incorrect directory yields wrong image reference.
- Printed `ARGS`/`RUN` lines may leak sensitive CLI arguments in logs.

## Study Notes
- Comments explicitly tie `/dev` bind to device-mapper visibility constraints, indicating test suite reliance on low-level block-device operations.
