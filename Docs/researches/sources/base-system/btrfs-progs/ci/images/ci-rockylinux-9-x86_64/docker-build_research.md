# Research: sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/docker-build

## Purpose
Build wrapper for the local CI Docker image, deriving the image tag from the current directory name.

## Important Symbols / Config
- `prefix=kdave`: namespace for image tags.
- `image=$(basename \`pwd\` | tr '[A-Z]' '[a-z]')`: image name normalized from folder name.
- `touch devel.tar.gz`: ensures Docker build context contains required file.
- `docker build -t "$prefix/$image" .`: builds image from local Dockerfile.

## Dependencies
- POSIX shell (`/bin/sh`), `basename`, `tr`, Docker daemon/CLI.
- Relies on colocated `Dockerfile` and `devel.tar.gz` path assumptions.

## Integration Role
- Entry point to create image consumed by `docker-run`.
- Prepares placeholder tarball used by Docker `COPY` before `test-build` optionally downloads real source.

## Risks
- Directory-name-derived tag can be surprising if run outside intended folder.
- No strict mode (`set -e`), so partial failures could be less obvious in extended edits.
- No build-arg/proxy/custom registry handling; less flexible in constrained CI networks.

## Study Notes
- Script is intentionally minimal and expects operator discipline.
- Lowercasing image name prevents Docker tag case conflicts.
