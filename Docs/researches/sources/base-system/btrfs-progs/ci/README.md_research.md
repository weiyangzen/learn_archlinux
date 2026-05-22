# Research: sources/base-system/btrfs-progs/ci/README.md

## Purpose
This file documents the `btrfs-progs` CI strategy: local container-based build/test workflows and hosted GitHub Actions usage. It serves as operator guidance for building CI images, running build-only checks, and running functional tests with privileged container requirements.

## Important Symbols / Config
- CI branches called out: `devel`, `release-test`, `coverage-test`, `devel-ci`, and PR-triggered workflows.
- Local helper entry points: `ci/images/images-base-update`, `ci/images/images-build-all`, `ci/ci-build-*`, `ci/images/run-tests`, `ci/images/docker-run-tests`.
- Key runtime/container knobs:
  - Docker storage suggestion: `"storage-driver": "btrfs"`.
  - Build toggles via env/options: e.g., `D=asan`, `--disable-documentation`.
  - Privileged test constraints: loop devices, mount/umount, block-device visibility.
- Hosted infra minimums include recent kernel (minimum stated `5.15`) and root-capable filesystem test operations.

## Dependencies
- Docker engine and image build scripts in `ci/images/*`.
- Project build system (`autogen.sh`, `configure`, `make`).
- Kernel features and privileges for functional tests.
- External services referenced operationally: GitHub Actions and Codecov.

## Integration Role
Acts as the top-level CI operational contract: how per-distro `ci-build-*` scripts are expected to be used, why some features are disabled in constrained environments, and where build-only versus full-tests fit into release validation.

## Risks
- Documentation and implementation can drift (README mentions broader workflow while scripts may evolve independently).
- Privileged-container assumptions may fail on hardened hosts/CI runners.
- 32-bit coverage is explicitly incomplete, leaving architecture-specific regressions possible.
- Heavy reliance on helper scripts means failures can be opaque if wrappers are stale.

## Study Notes
- Treat this as policy-level guidance, then verify specifics in each `ci/ci-build-*` wrapper and image-local `docker-build`/`docker-run` scripts.
- Distinguish build compatibility checks from functional filesystem tests; the latter have stricter host capability requirements.
