# Research: sources/base-system/btrfs-progs/ci/ci-build-musl

## Purpose
CI wrapper for building `btrfs-progs` against musl libc on x86_64, primarily to validate non-glibc portability.

## Important Symbols / Config
- `CIIMAGEDIR=ci/images/ci-musl-x86_64`.
- Common branch-to-tarball workflow with embedded `GITCOMMIT` provenance.
- Build invocation includes musl-oriented disables:
  - `--disable-documentation`
  - `--disable-backtrace`
  - `--disable-libudev`

## Dependencies
- Git, tar/gzip, Docker.
- Musl image-local helper scripts and `test-build` runner.

## Integration Role
Covers libc portability edges and feature subsets not universally available outside glibc-based distros.

## Risks
- Disabled backtrace and libudev features reduce functional surface exercised.
- Script does not enforce strict shell error mode.
- Workspace artifacts (`devel.tar.gz`, `GITCOMMIT`) are reused across runs.

## Study Notes
- Important target for detecting hidden glibc assumptions.
- Pair with glibc distro builds to separate libc portability failures from general build failures.
