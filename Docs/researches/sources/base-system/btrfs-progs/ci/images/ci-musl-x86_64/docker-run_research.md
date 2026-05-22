# Research: sources/base-system/btrfs-progs/ci/images/ci-musl-x86_64/docker-run

## Purpose
Wrapper around `docker run` for this CI image, handling argument forwarding, optional interactive TTY, and device visibility requirements needed by btrfs-related tests.

## Important Symbols / Config
- Shebang `#!/bin/bash`: uses Bash arrays and `[[`/`declare`-style features.
- `prefix=kdave`, `image=$(basename \`pwd\` | tr '[A-Z]' '[a-z]')`: constructs image ref `kdave/<dir-name>`.
- Argument parser:
  - Collects docker-run args into `ARGS` until `--` sentinel.
  - Everything after `--` is container command and arguments.
- TTY handling:
  - `if [ -t 1 ]; then tty=-it; fi` enables interactive mode only when stdout is terminal.
- Run command:
  - `--mount type=bind,source=/dev,target=/dev`
  - `--privileged`
  - forwards `"${ARGS[@]}"` and command payload `"$@"`.

## Dependencies
- Bash shell.
- Docker engine with permission to run privileged containers and bind mount host `/dev`.
- Built image tag from `docker-build` convention.

## Integration Role
- Operational entrypoint used by developers/CI to execute default Dockerfile `CMD` or custom commands.
- Ensures low-level block/loop device behaviors are available inside container for filesystem test scenarios.

## Risks
- `--privileged` plus `/dev` bind mount is high-risk outside hardened CI hosts.
- No explicit validation that image exists before run.
- Logging `ARGS` and command helps debugging but may expose sensitive flags if used with secrets.

## Study Notes
- Script explicitly addresses known Docker `/dev` isolation issue (tmpfs vs devtmpfs visibility) for device-mapper-related tests.
- `--` split pattern is a practical way to separate docker flags from in-container command invocation.
