# Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-16.0-x86_64/docker-run

## Purpose
Wrapper for running the CI image with optional docker arguments and command override, including host `/dev` passthrough for storage-related tests.

## Important Symbols / Config
- `prefix=kdave`, directory-derived `image`: must match `docker-build` tagging logic.
- Argument parser:
  - Consumes Docker args until `--`.
  - Remaining args are container command/arguments.
- TTY handling:
  - `if [ -t 1 ]; then tty=-it; fi` enables interactive mode only when stdout is a terminal.
- Run command:
  - `--mount type=bind,source=/dev,target=/dev`
  - `--privileged`
  - forwards parsed docker args and container command.

## Dependencies
- Bash (`#!/bin/bash`) and bash arrays (`declare -a ARGS`).
- Docker daemon/CLI.
- Host privileges sufficient for privileged containers.

## Integration Role
Operational launcher for this CI image family. It enables low-level device visibility required by `btrfs-progs` test suites that manipulate loop/device-mapper components.

## Risks
- `--privileged` and `/dev` bind mount significantly increase host attack surface.
- Printing `ARGS` and `RUN` can leak sensitive runtime flags if used in shared logs.
- Behavior differs between TTY and non-TTY execution, which can impact script automation expectations.

## Study Notes
- Inline comments explain why default Docker `/dev` setup is insufficient for this test workload.
- `--` delimiter contract is important for distinguishing docker engine options from in-container command arguments.
