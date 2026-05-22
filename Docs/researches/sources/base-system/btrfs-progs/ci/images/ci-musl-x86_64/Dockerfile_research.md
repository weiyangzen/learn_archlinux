# Research: sources/base-system/btrfs-progs/ci/images/ci-musl-x86_64/Dockerfile

## Purpose
Defines a CI container image (`alpine:edge`, musl-based) for building and running `btrfs-progs` build tests. It is intentionally tuned for test-only CI builds rather than packaging/runtime distribution.

## Important Symbols / Config
- `FROM alpine:edge`: rolling Alpine base; gives newest musl/toolchain packages at cost of reproducibility drift.
- `WORKDIR /tmp`: build/test flow runs in temporary workspace.
- `RUN apk add ...`: installs build toolchain and btrfs-progs-related development headers/libs:
  - Core compile tools: `autoconf`, `automake`, `make`, `gcc`, `clang`, `pahole`, `tar`, `gzip`
  - System/dev deps: `linux-headers`, `musl-dev`, `util-linux-dev`
  - FS/compression/security deps: `attr-dev`, `acl-dev`, `e2fsprogs-dev`, `zlib-dev`, `lzo-dev`, `zstd-dev`, `libgcrypt-dev`, `libsodium-dev`, `libkcapi-dev`
  - Python tooling: `python3`, `py3-setuptools`, `python3-dev`
  - Fetch utility: `wget`
- `COPY ./test-build .` and `COPY ./devel.tar.gz .`: injects local helper script and optional cached source tarball.
- `CMD ["./test-build", "devel", "--disable-documentation", "--disable-backtrace", "--disable-libudev"]`: default command runs branch `devel` build with docs/backtrace/libudev disabled.

## Dependencies
- External package repo: Alpine `apk` repositories.
- Local companion files in same directory: `test-build`, `devel.tar.gz`.
- Runtime expects Docker engine and privilege configuration provided by wrapper scripts.

## Integration Role
- Base artifact built by `docker-build`.
- Executed by `docker-run`, which mounts `/dev` and enables privileged mode to support test cases involving loop/device operations.
- Delegates actual source fetch/build logic to `test-build` script.

## Risks
- `alpine:edge` and `apk update` introduce non-determinism over time (package/API changes can break CI unexpectedly).
- Multiple `RUN` layers increase image churn and build time compared with consolidated installs.
- Pulling from branch tarball (`devel`) by default may test moving target rather than pinned revision.
- Privileged runtime requirement broadens host exposure if misused outside CI isolation.

## Study Notes
- This image is purpose-built for compatibility/stress of build matrix on musl libc, not for minimal footprint.
- Disabled features in `CMD` imply this lane is focused on compile/test signal, not full feature parity with main glibc environments.
