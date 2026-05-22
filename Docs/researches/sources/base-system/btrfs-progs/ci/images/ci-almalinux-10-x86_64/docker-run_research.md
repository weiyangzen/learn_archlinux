# Research: sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/docker-run

## Purpose
Runs the previously built CI image with optional Docker runtime flags and optional command override, while preserving host device visibility needed by filesystem tests.

## Important symbols/config
- `prefix=kdave`, `image=$(basename \`pwd\` | tr '[A-Z]' '[a-z]')`: computes target image tag.
- Argument parser splits `docker` args from in-container command at `--`.
- `ARGS` array captures pre-`--` docker options.
- TTY detection: if stdout is terminal (`[ -t 1 ]`), sets `tty=-it` for interactive mode.
- Final run command:
  - `--mount type=bind,source=/dev,target=/dev`
  - `--privileged`
  - appends caller-provided Docker args and command args.

## Dependencies
- Bash-specific features (`declare -a`, arrays), so interpreter must be Bash.
- Docker engine with permission to run privileged containers.
- Expects matching image tag already built via `docker-build`.

## Integration role
Operational wrapper that makes test container usable for block-device-sensitive tests by exposing real `/dev` and elevated privileges; bridges manual/local CI invocation with scripts copied into the image.

## Risks
- `--privileged` plus direct `/dev` bind is high trust and unsafe for untrusted workloads.
- If invoked from wrong directory, tag derivation can target wrong/nonexistent image.
- TTY auto-detection may alter behavior between CI (non-interactive) and local terminal runs.

## Study notes
- The `--` split pattern allows clear separation of Docker engine flags vs command passed into container.
- Echoed diagnostics (`ARGS`, `RUN`) help troubleshoot argument-routing issues.
