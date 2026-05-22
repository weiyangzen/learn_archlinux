# Research: sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/Dockerfile

## Purpose
Defines a CI container image (`almalinux:10`) used to build and test `btrfs-progs` branches in a controlled AlmaLinux 10 x86_64 environment.

## Important symbols/config
- `FROM almalinux:10`: base OS and package ecosystem.
- `WORKDIR /tmp`: all fetched/extracted build inputs and test execution happen under `/tmp`.
- `RUN yum -y install ...`: layered dependency install for toolchain, libraries, test/runtime tools, and debugging tools.
- `COPY ./test-build .`, `COPY ./run-tests .`, `COPY ./devel.tar.gz .`: injects helper scripts and optional pre-fetched source tarball.
- `CMD ["./test-build", "devel", "--disable-documentation"]`: default action builds branch `devel` with docs disabled.
- Commented hints at bottom document manual follow-up execution (`./run-tests /tmp/btrfs-progs-devel`).

## Dependencies
- External: AlmaLinux repositories reachable by `yum`; optional GitHub tarball download triggered by `test-build`.
- Local file dependencies in image build context: `test-build`, `run-tests`, `devel.tar.gz`.
- Toolchain/runtime packages: `autoconf`, `automake`, `pkg-config`, `gcc`, `make`, `clang`, `python3*`, compression/libs (`zlib`, `lzo`, `zstd`), block/filesystem libs (`libblkid`, `libuuid`, `e2fsprogs*`), and test tools (`util-linux`, `udev`, `device-mapper`, etc.).

## Integration role
Serves as the base runtime for adjacent helper scripts:
- `docker-build` builds this image.
- `docker-run` launches it with `/dev` bind mount and privilege.
- Container entrypoint (`test-build`) prepares and builds branch sources.
- `run-tests` is expected to be invoked manually or via `docker-run -- ...` after build.

## Risks
- Heavy use of `--privileged` workflow and `/dev` bind requirements imply high host coupling for test execution.
- `yum` package names/repo availability can drift over time, causing non-reproducible builds.
- Branch tarball provenance defaults to network download if `devel.tar.gz` is empty.
- Default command only builds; test execution is a separate step and can be forgotten in CI wiring.

## Study notes
- The file intentionally separates build prerequisites from test/runtime prerequisites.
- Debug packages (`less`, `vim`) indicate this image is used interactively in addition to automation.
- Commented ELRepo/EPEL setup suggests earlier or optional repo extension paths were considered.
