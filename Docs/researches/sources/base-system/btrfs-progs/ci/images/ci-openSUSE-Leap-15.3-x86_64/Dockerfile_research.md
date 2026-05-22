# Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/Dockerfile

## Purpose
Defines a CI container image (`opensuse/leap:15.3`) for building and testing `btrfs-progs` branches in a controlled openSUSE Leap 15.3 environment.

## Important Symbols / Config
- `FROM opensuse/leap:15.3`: pins distro baseline.
- `WORKDIR /tmp`: all helper scripts run in `/tmp`.
- Package installation is split into multiple `zypper install -y --no-recommends` layers:
  - Build toolchain: `autoconf`, `automake`, `pkg-config`, `make`, `gcc`, `clang`, `dwarves`, compression utilities.
  - Dev libs: `libattr-devel`, `libblkid-devel`, `libuuid-devel`, `libext2fs-devel`, `libreiserfscore-devel`, `zlib-devel`, `lzo-devel`, `libzstd-devel`, `libudev-devel`, `libsodium-devel`.
  - Python support: `python3`, `python3-devel`, `python3-setuptools`.
  - Test/runtime tooling: `coreutils`, `util-linux`, `e2fsprogs`, `findutils`, `grep`, `udev`, `device-mapper`, `acl`, `attr`, `xz`.
  - Download helper: `wget`.
  - Debugging tools: `less`, `vim`.
- `COPY ./test-build .`, `COPY ./run-tests .`, `COPY ./devel.tar.gz .`: injects local scripts and optional local source tarball.
- `CMD ["./test-build", "devel", "--disable-documentation", "--disable-zoned"]`: default entrypoint behavior builds branch `devel` with zoned mode/docs disabled due to Leap kernel/userspace header mismatch noted in comment.

## Dependencies
- Local sibling files: `test-build`, `run-tests`, `devel.tar.gz`.
- External package repos via `zypper` and GitHub download path used by `test-build`.
- Docker runtime to execute this image.

## Integration Role
Acts as the base artifact for `docker-build` and `docker-run` scripts in the same directory. It encapsulates prerequisites so CI-like build and test flows can run reproducibly across hosts.

## Risks
- Distro EOL or mirror churn can break `zypper install` steps.
- Multiple `RUN` layers increase build time and cache invalidation surface.
- `CMD` hardcodes `--disable-zoned`; zoned feature coverage is intentionally missing here.
- Unpinned package versions may introduce nondeterministic build/test behavior over time.

## Study Notes
- The explicit zoned disable comment is the key rationale for this image variant.
- Presence of both build and runtime test packages suggests container is used for end-to-end branch compile + test, not just compilation.
