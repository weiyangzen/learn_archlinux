# Research: sources/base-system/btrfs-progs/ci/images/ci-musl-i386/docker-build

## Purpose
Build helper script that constructs the Docker image for this CI target and guarantees required context files exist before build.

## Important symbols/config
- Shebang: `#!/bin/sh` (POSIX shell).
- `prefix=kdave`: Docker image namespace.
- `image=$(basename \`pwd\` | tr '[A-Z]' '[a-z]')`: derives image name from current directory, normalized to lowercase.
- `touch devel.tar.gz`: ensures Docker build context contains required file even if empty.
- `docker build --platform linux/386 -t "$prefix/$image" .`: forces i386 image build and tags as `kdave/<dir-name>`.

## Dependencies
- Docker CLI with build capability and `--platform` support.
- Must be executed from directory containing the corresponding `Dockerfile` and support files.
- Assumes host has permission to run Docker daemon operations.

## Integration role
- Prepares and builds the image consumed by `docker-run`.
- Bridges local workspace artifacts (`devel.tar.gz`) and containerized test flow.

## Risks
- Directory-name-derived tagging is implicit; running from wrong directory produces unexpected image name.
- Backtick command substitution is legacy style; works but less robust/readable than `$(...)`.
- No strict mode (`set -e`), so intermediate failures (except docker build itself) may be less explicit.

## Study notes
- The placeholder `devel.tar.gz` is key for Docker `COPY`; actual content can be downloaded later by `test-build` if empty.
- i386 platform pinning is the main differentiator of this target versus generic CI image builds.
