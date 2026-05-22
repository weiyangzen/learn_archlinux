# Research: sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/Dockerfile

## Purpose
Defines a Rocky Linux 9 CI container image used to build and test `btrfs-progs` branches in a reproducible environment.

## Important Symbols / Config
- `FROM rockylinux:9`: base OS for CI parity.
- `WORKDIR /tmp`: runtime/build working directory.
- Installs ELRepo + EPEL repositories, then build/test toolchain packages.
- `COPY ./test-build .`, `COPY ./run-tests .`, `COPY ./devel.tar.gz .`: injects helper scripts and optional cached source tarball.
- `CMD ["./test-build", "devel", "--disable-documentation"]`: default action is branch build of `devel` without docs.

## Dependencies
- External repos: ELRepo GPG key + `elrepo-release`, EPEL.
- Toolchain/libs: `autoconf`, `automake`, `pkg-config`, `gcc`, `clang`, `make`, compression/libs (`zlib`, `lzo`, `zstd`), filesystem libs (`libattr`, `libblkid`, `libuuid`, `e2fsprogs`), Python 3.
- Runtime/test utilities: `util-linux`, `udev`, `device-mapper`, `acl`, `attr`, `findutils`, `grep`, `xz`.
- Network tool: `wget` for source tar downloads.

## Integration Role
- Base artifact for sibling scripts:
- `docker-build` builds this image.
- `docker-run` launches it with privileged `/dev` bind.
- `test-build` and `run-tests` execute inside container to compile and validate `btrfs-progs`.

## Risks
- Uses floating package state (`yum -y install` without version pinning), so reproducibility can drift.
- Imports external repo metadata at build time; outages or key/repo changes can break CI.
- Privileged test workflow depends on host kernel/device behavior, reducing portability.

## Study Notes
- Container is intentionally broad: includes build, test, and debugging tools in one image.
- `devel.tar.gz` is required by `COPY`, even if empty; this is handled by `docker-build` via `touch`.
- Comment at file end documents manual sequence for post-build test execution.
