# Research: sources/base-system/exfatprogs/.github/workflows/container-buildtests.yml

Source group: `group-002017-bce1c4101f75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/exfatprogs/.github/workflows/c-cpp.yml`

### Purpose
Primary CI pipeline for `exfatprogs` on GitHub-hosted Ubuntu: native build/install, cross-build (MIPS static), fsck repair regression tests, and high-volume filesystem operation stress checks on a loopback exFAT image.

### Important Symbols / Configuration
- Workflow triggers:
  - `push` and `pull_request` on branches `master`, `exfat-next`.
- Single job: `build` on `ubuntu-latest`.
- Key env/test toggles:
  - `FSCK1` / `FSCK2` swapped between native and `qemu-mips` execution to compare behavior across architectures.
- Build phases:
  - `./autogen.sh`, `./configure`, `make`, `sudo make install`, `make distclean`.
  - Cross configure: `--host=mips-linux-gnu CFLAGS=--static`.
- Stress test logic:
  - Creates 10GB `test.img`, binds `/dev/loop22`, formats/mounts exFAT, performs repeated 10k file/dir create-delete cycles, runs `fsck.exfat` integrity checks.

### Dependencies
- System packages: kernel headers/modules, `xz-utils`, `gcc-mips-linux-gnu`, `qemu-system-mips`, `qemu-user`.
- Runtime/kernel integration: `modprobe exfat`, loop device tooling (`losetup`), mount support.
- Project scripts/tools: `tests/test_fsck.sh`, `fsck.exfat`, `mkfs.exfat`.

### Integration Role
Acts as the “full-path” validation job:
- Verifies autotools build/install flow.
- Guards cross-architecture compatibility via QEMU.
- Validates fsck repair behavior and practical filesystem operations against Linux exFAT kernel module.

### Risks / Fragility
- Hardcoded `/dev/loop22` can conflict if occupied.
- `export` in one step does not persist to later steps in GitHub Actions shell model (current usage may be ineffective outside the same `run` block).
- Heavy privileged operations (`sudo`, module load, mount) increase runner-environment sensitivity.
- `ubuntu-latest` drift may change kernel/module/package behavior over time.

### Study Notes
- Compare this job with container workflows to understand coverage split: this file focuses on kernel/loop/fs behavior and cross-arch runtime, not just compile success.
- If reproducing locally, mirror package set and privileged loop/mount sequence first; most failures likely environment-driven before code-driven.

---

## FILE: `sources/base-system/exfatprogs/.github/workflows/container-buildtests.yml`

### Purpose
Containerized CI matrix to validate `exfatprogs` build/install and fsck tests across distinct userlands/toolchains:
- Alpine (musl ecosystem)
- Debian unstable with `clang` + `lld`.

### Important Symbols / Configuration
- Workflow triggers:
  - `push` and `pull_request` on `master`, `exfat-next`.
- Jobs:
  - `container-build-alpine` (`image: alpine:latest`)
  - `container-build-clang-lld` (`image: debian:unstable`)
- Build flow in both jobs:
  - `actions/checkout@v4` → dependency install → `./autogen.sh && ./configure` → `make` → `make install` → `tests/test_fsck.sh`.
- Toolchain override:
  - Debian job exports `LDFLAGS="-fuse-ld=lld"` to force lld at link time.

### Dependencies
- Alpine: `alpine-sdk`, autotools stack, `linux-headers`, `bash`, `xxd`, `xz`.
- Debian unstable: `clang`, `lld`, `pkgconf`, autotools stack, `make`, `xz-utils`, `xxd`.
- Shared project dependency: `tests/test_fsck.sh`.

### Integration Role
Provides portability and compiler/linker diversity checks independent of host kernel-module operations:
- Catches distro/toolchain-specific build or link issues.
- Complements `c-cpp.yml` by focusing on userspace build/test reproducibility in containers.

### Risks / Fragility
- Floating tags (`alpine:latest`, `debian:unstable`) can introduce nondeterministic failures.
- Missing explicit package for some implicit tools could break if base image assumptions change.
- `test_fsck.sh` behavior may vary across container environments if it assumes host utilities not installed.

### Study Notes
- This workflow is a compatibility canary: useful for spotting ABI/toolchain portability regressions early.
- Pinning image digests/versions would improve reproducibility if CI flakiness appears.

