# Research: `sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/docker-build`

## Purpose
Build helper script to create the Docker image from the current directory, with naming derived from directory basename.

## Important Symbols / Config
- `prefix=kdave`: Docker image namespace prefix.
- `image=$(basename \`pwd\` | tr '[A-Z]' '[a-z]')`: image name inferred from folder name, lowercased.
- `touch devel.tar.gz`: ensures required build-context artifact exists even when empty.
- `docker build -t "$prefix/$image" .`: single build command.

## Dependencies
- Docker daemon/CLI availability.
- Must be run from the image directory that contains `Dockerfile` and helper scripts.
- Relies on `devel.tar.gz` convention used by `test-build` in-container workflow.

## Integration Role
Entry point to build the CI image consumed by `docker-run`; aligns image tag with directory naming conventions for CI scripts.

## Risks
- Directory-name-based tagging can produce unexpected names if run from wrong path.
- Backtick command substitution is legacy style and less robust than `$(...)` nesting-wise.
- No explicit error handling for missing Docker daemon or build failures beyond shell exit.

## Study Notes
- The `touch devel.tar.gz` detail is important: it keeps Docker build context stable while allowing lazy source download later in `test-build`.
