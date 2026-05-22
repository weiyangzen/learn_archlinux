# Research: sources/base-system/btrfs-progs/ci/images/docker-build

## Purpose
Builds a Docker image for the current CI image directory. It is intended to be run from a `ci-*` image folder that contains a `Dockerfile`.

## Important symbols/config
- `prefix=kdave`: Docker Hub/user namespace prefix used for local image tag naming.
- `image=$(basename \`pwd\` | tr '[A-Z]' '[a-z]')`: derives image name from current directory and lowercases it.
- `touch devel.tar.gz`: ensures required archive placeholder exists, even if empty.
- `docker build -t "$prefix/$image" .`: performs the actual build.

## Dependencies
- Shell: POSIX `sh`.
- Tools: `basename`, `pwd`, `tr`, `touch`, Docker CLI.
- File/layout assumptions: runs inside a directory with `Dockerfile`; expects local workflows around `devel.tar.gz`.

## Integration role
Used by `images-build-all` to rebuild each `ci-*` image in batch. It standardizes tag naming (`kdave/<ci-dir-name>`) across CI image builds.

## Risks
- Directory-coupled behavior: incorrect working directory produces wrong tag or build failure.
- Uses legacy backtick command substitution; less robust/readable than `$(...)`.
- No `set -e`: partial failures in surrounding scripts may be less strictly handled.

## Study notes
`devel.tar.gz` is treated as an optional local source snapshot cache placeholder; `test-build` can later populate it when running branch build tests.
