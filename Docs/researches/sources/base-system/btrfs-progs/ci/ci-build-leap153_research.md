# Research: sources/base-system/btrfs-progs/ci/ci-build-leap153

## Purpose
Build validation wrapper targeting openSUSE Leap 15.3 container image, packaging a specified branch and running in-image build checks.

## Important Symbols / Config
- `CIIMAGEDIR=ci/images/ci-openSUSE-Leap-15.3-x86_64`.
- Branch/archive/provenance flow mirrors other CI wrappers (`BRANCH`, `HASH`, `GITCOMMIT`, `devel.tar.gz`).
- Build command:
  - `./docker-run -- ./test-build devel --disable-documentation --disable-zoned "$@"`
- Distro-specific feature toggle: `--disable-zoned`.

## Dependencies
- Git metadata for selected branch.
- Docker and image-local `docker-build`/`docker-run`/`test-build` scripts.
- Tar/gzip tooling.

## Integration Role
Provides a pinned old-Leap build target for compatibility regression detection against a specific SUSE generation.

## Risks
- Pinned distro age can accumulate package ecosystem drift versus modern code paths.
- No strict shell error mode (`set -e` absent).
- Artifact staging in working tree can conflict with parallel invocations.

## Study Notes
- Compare with `ci-build-leap160` to track distro-major transition impact while retaining similar wrapper logic.
