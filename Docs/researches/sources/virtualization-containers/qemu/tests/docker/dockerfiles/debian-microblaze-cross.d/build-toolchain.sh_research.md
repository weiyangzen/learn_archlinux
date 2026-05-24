# Research: sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-microblaze-cross.d/build-toolchain.sh

Source group: `group-036823-bc9fb89d3057`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-microblaze-cross.d/build-toolchain.sh`

### Purpose
Builds a **MicroBlaze cross-compilation toolchain** (binutils + GCC + musl + Linux headers) targeting `microblaze-linux-musl`, installed under `/usr/local`, likely for QEMU test/container workflows that need cross-built binaries.

### Important symbols / configuration
- `TARGET=microblaze-linux-musl`: target triple used across binutils/GCC/musl.
- `LINUX_ARCH=microblaze`: passed to kernel `headers_install`.
- `J=$(expr $(nproc) / 2)`: parallelism level (half CPU count).
- `TOOLCHAIN_INSTALL=/usr/local`, `TOOLCHAIN_BIN`, `CROSS_SYSROOT`: install and sysroot layout.
- `GCC_PATCH0_URL=...meta-xilinx...0009-Patch-microblaze...`: applies a MicroBlaze-specific GCC patch before build.
- `PATH` prepends `${TOOLCHAIN_BIN}` so newly built tools are found.

### Dependency inputs
- Downloads fixed upstream tarballs:
  - `binutils-2.37`
  - `gcc-11.2.0`
  - `musl-1.2.2`
  - `linux-5.10.70`
- Requires host tools: `wget`, `tar`, `patch`, `make`, compiler toolchain, and permissions to write `/usr/local`.
- Network and source URL availability are hard requirements.

### Integration role
- Located under QEMU test dockerfiles, so this script appears to provision a deterministic cross toolchain in container images used by test jobs.
- Chooses static-oriented musl (`--disable-shared`) and minimal GCC language/runtime set (C only, many libs disabled), matching lean CI/test image needs rather than full distro-grade toolchains.

### Risks / issues
- **Likely bug:** uses `make -j${j}` twice (musl build and final GCC build) but variable defined is `J` (uppercase). This can result in empty `-j` argument and build failure or unintended behavior.
- `set -e` stops on first failing step; good for fail-fast, but no cleanup/retry logic.
- No checksum/signature verification for downloads; supply-chain/integrity risk.
- Versions are pinned but old; possible security/compatibility drift.
- Installing to `/usr/local` may conflict with existing toolchains in mutable environments.

### Study notes
- Build order follows classic cross-bootstrap flow:
  1. kernel headers → sysroot
  2. binutils
  3. stage GCC (`all-gcc`/`install-gcc`)
  4. libc (musl) into sysroot
  5. full GCC runtime
- GCC patch source from Xilinx metadata suggests upstream GCC 11.2.0 needs MicroBlaze fix for this target.
- The script intentionally avoids shared musl libraries, explicitly aligned with QEMU docker testing scope.

