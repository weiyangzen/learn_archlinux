# Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/docker-build

## Purpose
Build helper script that tags the local Docker image for this directory and ensures required build context files exist.

## Important Symbols / Config
- `prefix=kdave`: image namespace.
- `image=$(basename \`pwd\` | tr '[A-Z]' '[a-z]')`: image name derived from directory name, lowercased.
- `touch devel.tar.gz`: ensures Docker build context always includes this file, even empty.
- `docker build -t "$prefix/$image" .`: constructs image from current directory.

## Dependencies
- Docker daemon/CLI.
- `Dockerfile` in current directory.
- POSIX shell tools: `basename`, `tr`, `touch`.

## Integration Role
Prepares and builds the image consumed by `docker-run`. The forced `devel.tar.gz` placeholder aligns with `Dockerfile` `COPY` and `test-build` behavior (fallback download if empty).

## Risks
- Directory-name-based tag can mislabel image if script runs from wrong location.
- Uses backtick command substitution (legacy style) and depends on current working directory discipline.

## Study Notes
- The placeholder tarball strategy is deliberate: build context completeness is enforced while allowing dynamic source fetch at runtime.
