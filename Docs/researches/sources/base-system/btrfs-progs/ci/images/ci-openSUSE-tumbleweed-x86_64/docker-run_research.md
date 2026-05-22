# Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-tumbleweed-x86_64/docker-run

## Purpose
Runtime wrapper for launching the CI image with optional Docker args and command passthrough.

## Important Symbols / Config
- `prefix=kdave` and dynamic `image` naming mirror `docker-build`.
- Argument splitter:
  - Collects Docker args into `ARGS` until `--`.
  - Remaining args become container command/arguments.
- TTY detection: sets `tty=-it` only when stdout is a terminal (`[ -t 1 ]`).
- Run invocation:
  - `--mount type=bind,source=/dev,target=/dev`
  - `--privileged`
  - Passes user Docker args and command.

## Dependencies
- Bash (uses arrays/`declare -a`).
- Docker engine with privileges to run `--privileged` container and bind-mount `/dev`.

## Integration Role
Primary execution entrypoint for interactive/non-interactive CI runs. Enables low-level device visibility needed by btrfs/device-mapper-oriented tests started via `test-build` and `run-tests`.

## Risks
- `--privileged` and host `/dev` bind mount are high-risk from a host isolation/security perspective.
- Image name is directory-derived; mismatched CWD can run wrong image.
- Limited input validation; malformed Docker args may fail late at runtime.

## Study Notes
- Script intentionally supports CI automation (no TTY) and local debugging (interactive TTY) with a single wrapper.
