# Research: `sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/docker-run`

## Purpose
Wrapper to run the CI container with optional Docker flags and command passthrough, while enabling privileged device access required by filesystem tests.

## Important Symbols / Config
- `prefix=kdave` and inferred `image` naming mirror `docker-build`.
- Argument splitter:
  - collects Docker run args into `ARGS` until `--`
  - remaining args become container command/args.
- TTY detection:
  - `if [ -t 1 ]; then tty=-it; fi`
  - prevents forcing interactive mode in non-interactive environments.
- Core run invocation:
  - `--mount type=bind,source=/dev,target=/dev`
  - `--privileged`
  - optional `$tty`
  - prepended user-provided Docker args.

## Dependencies
- Bash (`#!/bin/bash`) and array support.
- Docker engine with permission to run privileged containers.
- Availability of image tagged as `kdave/<directory-name-lowercase>`.

## Integration Role
Operational runner for this CI image; bridges host/CI invocation style to in-container scripts like `test-build` and `run-tests`, and enables device-level operations needed by low-level btrfs tests.

## Risks
- `--privileged` + `/dev` bind is high trust and expands attack surface.
- Using host `/dev` can cause host-side side effects if tests misbehave.
- Minimal validation of passed Docker args and command structure.

## Study Notes
- The explicit `/dev` bind solves a subtle issue: default container `/dev` (tmpfs) can hide device-mapper visibility required by test scenarios.
