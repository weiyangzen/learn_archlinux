# Research: sources/base-system/btrfs-progs/ci/ci-build-centos8

## Purpose
Containerized build wrapper for CentOS 8 compatibility checks from a selected git branch (default `HEAD`).

## Important Symbols / Config
- Source directory detection using `configure.ac` in current or parent directory.
- `CIIMAGEDIR=ci/images/ci-centos-8-x86_64`.
- Shared tarball/provenance flow (`git archive`, `GITCOMMIT`, `gzip`).
- Build invocation:
  - `./docker-run -- ./test-build devel --disable-documentation --disable-libudev --disable-zoned "$@"`
- Distinctive config disables:
  - `--disable-libudev`
  - `--disable-zoned`

## Dependencies
- Git, tar/gzip, Docker.
- Container helper scripts in CentOS 8 image directory.
- `test-build` logic inside image.

## Integration Role
Extends the common CI wrapper pattern with CentOS 8-specific feature disables to maintain build coverage against older/limited dependency sets.

## Risks
- Missing `set -e` can obscure early failures.
- Disabled features may hide regressions in `libudev`/zoned support for this target.
- Writes transient artifacts (`devel.tar.gz`, `GITCOMMIT`) in source tree context.

## Study Notes
- Useful signal for backward compatibility boundaries; compare successful CentOS 8 build with richer distro targets to isolate dependency-sensitive changes.
