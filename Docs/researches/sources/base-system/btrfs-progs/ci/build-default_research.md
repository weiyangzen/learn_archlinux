# Research: sources/base-system/btrfs-progs/ci/build-default

## Purpose
Minimal local CI build driver executed from repository top-level. It regenerates build system files, configures, compiles in parallel, and builds selected test/helper binaries.

## Important Symbols / Config
- Guard clause: requires `./autogen.sh` in current directory.
- `set -e`: immediate failure on any command error.
- Parallelism: `jobs` derived from `/proc/cpuinfo` processor count.
- Build sequence:
  - `./autogen.sh`
  - `./configure "$@"` (passes caller options)
  - `make -j $jobs`
  - `make -j $jobs btrfs.box`
  - `make hash-speedtest hash-vectest ioctl-test json-formatter-test string-table-test`
- Diagnostic echo: `D=$D` (surfacing sanitizer/debug flavor variable).

## Dependencies
- Autotools pipeline and generated `configure` script.
- GNU `make` and Linux `/proc/cpuinfo` availability.
- Repository Makefile targets listed above.

## Integration Role
Provides a common baseline build used by CI and developers, ensuring the main binary plus selected benchmarking/test tools are built consistently.

## Risks
- Linux-specific CPU detection (`/proc/cpuinfo`) reduces portability.
- No explicit fallback if CPU count discovery fails.
- Assumes all named make targets exist in current checkout.

## Study Notes
- Good reference for required minimum build targets when evaluating new CI images.
- Compare with container wrappers that add distro-specific configure disables.
