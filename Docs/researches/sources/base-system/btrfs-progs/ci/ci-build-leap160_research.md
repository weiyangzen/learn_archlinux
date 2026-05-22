# Research: sources/base-system/btrfs-progs/ci/ci-build-leap160

## Purpose
Containerized CI build wrapper for openSUSE Leap 16.0, using a branch-generated tarball and image-local build scripts.

## Important Symbols / Config
- `CIIMAGEDIR=ci/images/ci-openSUSE-Leap-16.0-x86_64`.
- Standard source-root detection and branch arg handling.
- Provenance capture (`HASH`, `GITCOMMIT`) embedded into tar archive.
- Build command:
  - `./docker-run -- ./test-build devel --disable-documentation --disable-zoned "$@"`

## Dependencies
- Git archive/log commands.
- Docker runtime and Leap 16.0 image helper scripts.
- Tar/gzip utilities.

## Integration Role
Represents newer Leap-family coverage in the CI matrix while preserving the same execution contract as other distro wrappers.

## Risks
- Same reliability caveat as peers: no `set -e`.
- `--disable-zoned` suppresses zoned-storage codepath validation in this target.
- Shared transient artifact names may collide in concurrent local runs.

## Study Notes
- Functionally near-identical to Leap 15.3 variant except image target; useful for controlled A/B compatibility comparisons.
