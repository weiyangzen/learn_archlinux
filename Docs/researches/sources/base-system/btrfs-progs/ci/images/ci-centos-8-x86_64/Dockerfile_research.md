# Research: `sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/Dockerfile`

## Purpose
Defines a CentOS 8-based CI container image for building and testing `btrfs-progs` branches, including toolchain, build dependencies, and test/runtime utilities.

## Important Symbols / Config
- `FROM centos:8`: pinned major platform baseline for compatibility testing.
- CentOS repo rewrites:
  - disables `mirrorlist=`
  - switches to `vault.centos.org`
  This compensates for CentOS 8 mirror retirement.
- Installs `elrepo-release` and `epel-release` to widen package availability.
- Build toolchain packages: `autoconf`, `automake`, `pkg-config`, `make`, `gcc`, `clang`, Python 3 stack.
- btrfs-related libs: `libattr-devel`, `libblkid-devel`, `libuuid-devel`, `e2fsprogs-devel`, `zlib-devel`, `lzo-devel`, `libzstd-devel`, `libsodium-devel`.
- Test/runtime packages: `util-linux`, `e2fsprogs`, `udev`, `device-mapper`, `acl`, `attr`, `xz`, plus helpers (`findutils`, `grep`).
- `COPY` inputs: `test-build`, `run-tests`, `devel.tar.gz` into `/tmp`.
- `CMD`: `./test-build devel --disable-documentation --disable-libudev --disable-zoned`.

## Dependencies
- External repos and network fetch path to ELRepo/EPEL.
- Local build context files: `test-build`, `run-tests`, `devel.tar.gz`.
- Runtime expects Docker privileged execution with `/dev` bind for full test capability (implemented by sibling `docker-run`).

## Integration Role
Acts as the base environment for this CI image directory. `docker-build` builds this image, `docker-run` executes containers from it, and `test-build`/`run-tests` provide in-container build/test workflows.

## Risks
- Uses aging `centos:8`; package ecosystem and security updates are limited.
- Multiple `yum install` layers increase build time and image size.
- External URLs and repo keys are single points of failure.
- Default `CMD` disables some features (`libudev`, zoned), so it may not reflect full-feature builds.

## Study Notes
- The repo rewrite is critical historical context; removing it will break package installation.
- This image is tuned for repeatable CI bring-up rather than minimal footprint.
