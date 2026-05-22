# Research: sources/base-system/btrfs-progs/ci/ci-build-rockylinux9

## Purpose
Packages selected source state and executes a build check in the Rocky Linux 9 CI image.

## Important Symbols And Config
- `CIIMAGEDIR=ci/images/ci-rockylinux-9-x86_64`.
- Standard branch/shift/hash/archive pipeline.
- Docker run invokes `./test-build devel --disable-documentation "$@"`.

## Dependencies
- Git/tar/gzip toolchain.
- Docker runtime and Rocky 9 image scripts.

## Integration Role
Adds modern Enterprise Linux compatibility coverage with near-default feature set (only docs disabled by default).

## Risks
- Same template-level maintenance risks as sibling wrappers.
- If image dependencies drift, wrapper does not preflight required tool availability.

## Study Notes
- Compared to CentOS 8 wrapper, this script enables more features, suggesting improved dependency support on newer EL base.
