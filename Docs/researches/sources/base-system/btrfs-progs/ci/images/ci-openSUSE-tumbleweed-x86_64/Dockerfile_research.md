# Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-tumbleweed-x86_64/Dockerfile

## Purpose
Defines the openSUSE Tumbleweed CI container used to build and test `btrfs-progs` branches in a controlled environment.

## Important Symbols / Config
- `FROM opensuse/tumbleweed`: rolling distro base image.
- `WORKDIR /tmp`: staging/build directory inside container.
- Layered `zypper install` blocks:
  - Toolchain/build: `make gcc clang autoconf automake pkg-config`.
  - Libraries/dev headers: `libattr-devel`, `libblkid-devel`, `libuuid-devel`, `libext2fs-devel`, compression libs.
  - Python support: `python3`, `python3-devel`, `python3-setuptools`.
  - Test/runtime packages: `util-linux`, `e2fsprogs`, `udev`, `device-mapper`, `acl`, `attr`.
  - Static build deps: `glibc-devel-static` and several `*-devel-static` packages.
  - Crypto feature deps: `libgcrypt-devel`, `libsodium-devel`, `libkcapi-devel`, `libbotan-devel`, `libopenssl-3-devel`.
- Compiler pinning: installs `gcc16` explicitly.
- Copied artifacts/scripts: `test-build`, `run-tests`, `devel.tar.gz`.
- Default command: `CMD ["./test-build", "devel", "--disable-documentation"]`.

## Dependencies
- Local files in same directory: `test-build`, `run-tests`, `devel.tar.gz`.
- Docker engine for build/run lifecycle.
- openSUSE package repos reachable at build time.

## Integration Role
Acts as the base CI image for the companion helper scripts (`docker-build`, `docker-run`, `test-build`, `run-tests`). `CMD` triggers a branch build by default, then `run-tests` is intended to be executed in the resulting source tree.

## Risks
- Tumbleweed rolling updates can change package availability/behavior unexpectedly.
- Hard pin to `gcc16` requires matching symlink logic in `test-build`; drift between files can break builds.
- `devel.tar.gz` is copied at build time even if empty; stale local tarballs can silently affect reproducibility.
- Large privileged test surface due to requirements for `/dev` and device-mapper during runtime.

## Study Notes
- Comments in file document manual follow-up commands for dynamic and static test paths.
- Package selection indicates intent to cover both normal and static builds plus crypto backends.
