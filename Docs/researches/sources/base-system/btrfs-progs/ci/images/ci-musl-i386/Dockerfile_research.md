# Research: sources/base-system/btrfs-progs/ci/images/ci-musl-i386/Dockerfile

## Purpose
Defines a CI container image (`alpine:edge`, i386-targeted at build time by helper scripts) for compiling and running btrfs-progs build tests in a musl-based environment.

## Important symbols/config
- `FROM alpine:edge`: rolling Alpine base; package set is time-variant.
- `WORKDIR /tmp`: all subsequent file operations and test execution happen under `/tmp`.
- Multiple `RUN apk add ...` lines install compile toolchain and libs:
  - Core build tools: `autoconf`, `automake`, `make`, `gcc`, `clang`, `tar`, `gzip`, `pahole`.
  - Kernel/userspace headers/libs: `linux-headers`, `musl-dev`, `util-linux-dev`.
  - btrfs-progs deps: `attr-dev`, `acl-dev`, `e2fsprogs-dev`, `zlib-dev`, `lzo-dev`, `zstd-dev`, `libgcrypt-dev`, `libsodium-dev`, `libkcapi-dev`.
  - Python tooling: `python3`, `py3-setuptools`, `python3-dev`.
  - Fetching utility: `wget`.
- `COPY ./test-build .` and `COPY ./devel.tar.gz .`: seeds runtime script and optional cached source tarball.
- `CMD ["./test-build", "devel", "--disable-documentation", "--disable-backtrace", "--disable-libudev"]`: default test invocation against `devel` branch with reduced feature set.

## Dependencies
- Local build context files: `test-build`, `devel.tar.gz`.
- Alpine repositories for all APK packages.
- Runtime dependency on `ci/build-default` inside extracted btrfs-progs source (indirect via `test-build`).

## Integration role
- Forms the base execution environment for companion scripts `docker-build` and `docker-run`.
- Ensures CI validates btrfs-progs buildability in musl+i386 constraints and with specific configure flags.

## Risks
- `alpine:edge` can introduce non-reproducible breakage as packages update.
- No package version pinning; dependency drift may affect build/test stability.
- `COPY ./devel.tar.gz` requires placeholder presence in context (handled by `docker-build` script).
- Disabling docs/backtrace/libudev in default CMD may hide failures in those optional paths.

## Study notes
- Image is intentionally minimal but privileged runtime assumptions are handled externally in `docker-run`.
- `pahole` presence suggests coverage of features relying on BTF/struct layout tooling during builds.
