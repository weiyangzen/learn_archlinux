# Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-16.0-x86_64/Dockerfile

## Purpose
Defines a CI container image (`opensuse/leap:16.0`) for building and testing `btrfs-progs` branches in a reproducible openSUSE Leap 16.0 environment.

## Important Symbols / Config
- `FROM opensuse/leap:16.0`: base distro/version for CI parity.
- `WORKDIR /tmp`: build/test workspace inside container.
- Multiple `zypper install -y --no-recommends ...` lines: explicit dependency layering for build, runtime tests, debugging, and crypto libs.
- `COPY ./test-build .`, `COPY ./run-tests .`, `COPY ./devel.tar.gz .`: injects helper scripts and optional source tarball.
- `CMD ["./test-build", "devel", "--disable-documentation", "--disable-zoned"]`: default execution path builds branch `devel` and forces zoned mode off due to kernel/userspace header mismatch noted in comments.

## Dependencies
- Package manager: `zypper`.
- Build toolchain: `autoconf`, `automake`, `pkg-config`, `make`, `gcc`, `clang`, `dwarves`.
- Libraries: `libattr-devel`, `libblkid-devel`, `libuuid-devel`, `libext2fs-devel`, `zlib-devel`, `lzo-devel`, `libzstd-devel`, `libudev-devel`, `libgcrypt-devel`, `libsodium-devel`.
- Test/runtime utilities: `coreutils`, `util-linux`, `e2fsprogs`, `findutils`, `grep`, `udev`, `device-mapper`, `acl`, `attr`, `xz`.
- Network fetch utility: `wget`.

## Integration Role
Primary artifact for this CI image directory. It standardizes the environment expected by sibling scripts:
- `docker-build` builds this Dockerfile.
- `docker-run` launches the resulting image with privileged `/dev` access.
- `test-build` and `run-tests` are copied in and invoked as workflow entry points.

## Risks
- Floating base tag (`opensuse/leap:16.0`) can change over time; package set drift may alter CI behavior.
- No `zypper refresh`/pinning/version locks; upstream repo changes may break reproducibility.
- Default `CMD` disables zoned support; zoned regressions can be masked unless separate coverage exists.
- Image expects `devel.tar.gz` to exist at build context root (can be empty); missing workflow conventions may surprise new contributors.

## Study Notes
- Comment documents an important compatibility workaround: header file exists but `blk_zone.capacity` member missing, so `--disable-zoned` is defensive.
- Package groups are arranged by use case (build/test/debug), which helps when pruning or porting to other distro images.
