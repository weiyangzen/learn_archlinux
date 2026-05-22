# Research: sources/base-system/btrfs-progs/ci/images/docker-run

## Purpose
Runs a previously built CI Docker image with optional Docker runtime arguments and an optional command payload.

## Important symbols/config
- `prefix=kdave`, `image=$(basename \`pwd\` | tr '[A-Z]' '[a-z]')`: resolves image tag from current directory.
- Argument parsing:
  - Collects Docker run options into `ARGS` until `--`.
  - Everything after `--` becomes container command/arguments (`$@`).
- TTY detection:
  - `if [ -t 1 ]; then tty=-it; fi` adds interactive flags only when stdout is a terminal.
- Privileged runtime setup:
  - `--mount type=bind,source=/dev,target=/dev`
  - `--privileged`

## Dependencies
- Shell: Bash (uses `declare -a`).
- Tools: Docker CLI.
- Host requirements: access to `/dev`; permission to run privileged containers.

## Integration role
Primary wrapper to execute test/build commands inside CI image environments while preserving device visibility needed by btrfs/device-mapper related tests.

## Risks
- `--privileged` and `/dev` bind mount significantly increase container privilege exposure.
- Behavior depends on current directory naming convention.
- Debug output (`echo "ARGS..."`, `echo "RUN..."`) may leak command details in logs.

## Study notes
The script is deliberately environment-aware for non-interactive CI use; it avoids forcing `-it` when no TTY is available.
