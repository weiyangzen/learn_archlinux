# Research: sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/docker-run

## Purpose
Runs the CI image with optional Docker flags and an optional in-container command, while preserving interactive TTY behavior when available.

## Important Symbols / Config
- `prefix=kdave`, `image=<cwd basename lowercased>`: resolves container image tag.
- Argument parser splits Docker-run options from container command via `--` sentinel.
- `tty=-it` only when stdout is a terminal (`[ -t 1 ]`).
- Runtime launch:
- `--mount type=bind,source=/dev,target=/dev`
- `--privileged`
- `"${ARGS[@]}"` forwarded as docker args
- `"$@"` forwarded as container command

## Dependencies
- Bash (`#!/bin/bash`) for arrays.
- Docker CLI/daemon with permissions for privileged containers and bind mounts.

## Integration Role
- Operational launcher for the image created by `docker-build`.
- Enables CI test scripts requiring loop/device-mapper visibility by binding host `/dev` and using privileged mode.

## Risks
- `--privileged` + `/dev` bind grants high host access; unsafe on untrusted code.
- Assumes Linux-like device semantics; behavior may vary on non-Linux Docker hosts.
- Echoes arguments to stdout, which may leak sensitive CLI parameters if misused.

## Study Notes
- Designed for local/CI debugging flexibility: pass docker flags before `--`, command after.
- Non-interactive mode avoids forcing `-it`, preventing failures in headless CI logs.
