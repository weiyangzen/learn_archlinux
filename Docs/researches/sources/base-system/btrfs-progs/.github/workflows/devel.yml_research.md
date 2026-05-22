# Research: sources/base-system/btrfs-progs/.github/workflows/devel.yml

## Purpose
Main development CI for `devel` and `ci/**`: multi-compiler/multi-arch builds, documentation checks, and segmented runtime test suites.

## Important Symbols/Config
- Workflow name: `Devel build and tests`.
- Trigger: `push` on `devel`, `ci/**`.
- Key jobs:
- `build-simple`: matrix over `compiler: [gcc, clang]` and `os: [ubuntu-24.04, ubuntu-24.04-arm]`; docs build, manual page previews, selective static builds.
- `build-musl`: dockerized musl build check.
- `test-quick`: fast internal/library/hash/ioctl tests across compiler+arch matrix.
- `test-mkfs`, `test-check`, `test-misc`, `test-convert`, `test-other`: domain-split runtime suites, each with failure artifact upload.
- Uses `tj-actions/changed-files@v46` to generate doc previews for changed files and append to `$GITHUB_STEP_SUMMARY`.
- Configure generally uses `--disable-documentation --enable-experimental` except doc-focused job.

## Dependencies
- Actions: checkout, changed-files, upload-artifact.
- APT: build/test deps plus sphinx themes for docs.
- Docker image: `kdave/ci-musl-x86_64`.
- Kernel support: `sudo modprobe btrfs`.

## Integration Role
Central CI orchestrator for active development branch, balancing breadth (many jobs) and debuggability (test partitioning + per-suite logs).

## Risks
- Large matrix and many jobs increase CI time/cost and potential flake exposure.
- Experimental features always enabled in tests may diverge from conservative release behavior.
- Job partitioning can hide cross-suite interactions unless combined failures are reviewed together.

## Study Notes
- Strong workflow design: test segmentation improves failure triage.
- Documentation preview automation directly improves PR review ergonomics.
