# Research: sources/virtualization-containers/qemu/.gitlab-ci.d/opensbi/Dockerfile

Source group: `group-036056-7dd2b3169e65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/.gitlab-ci.d/opensbi/Dockerfile`

### Purpose
Builds a pinned CI container for cross-compiling OpenSBI firmware targets (RISC-V 32/64) in QEMU’s GitLab pipeline context.

### Important symbols / configuration
- `FROM ubuntu:18.04`: fixed legacy base image.
- `MAINTAINER Bin Meng <...>`: metadata (deprecated Dockerfile directive, still informational).
- `apt install --no-install-recommends`: installs minimal build toolset.
- Installed packages: `build-essential`, `ca-certificates`, `git`, `make`, `python3`, `wget`.
- Two manual toolchain installs via `wget | tar` from kernel.org mirrors:
  - `x86_64-gcc-8.3.0-nolibc-riscv32-linux.tar.xz`
  - `x86_64-gcc-8.3.0-nolibc-riscv64-linux.tar.xz`
- `ENV PATH=...` exported twice to prepend both toolchain bin dirs.

### Dependencies
- Network access to Ubuntu apt repos and `mirrors.edge.kernel.org`.
- Availability of specific crosstool tarballs and path layout under `/opt/gcc-8.3.0-nolibc/...`.
- Host image tooling (`tar`, shell) from Ubuntu base.

### Integration role
- Provides reproducible-ish CI build environment for OpenSBI-related jobs under `.gitlab-ci.d/opensbi`.
- Encapsulates cross-compiler provisioning instead of relying on distro `gcc-riscv*` packages, likely to match expected OpenSBI compiler version (`gcc-8.3`).

### Risks / maintenance concerns
- `ubuntu:18.04` is old/EOL; security and package availability risk.
- `wget | tar` has no checksum/signature verification; supply-chain integrity risk.
- External mirror URL/version pin may break if artifacts move.
- PATH layering via two `ENV PATH=...` lines is order-sensitive (riscv64 ends up before riscv32).
- Mix of `build-essential` and explicit `make` is redundant but harmless.

### Study notes
- This file is a CI environment definition, not OpenSBI build logic itself.
- Follow-up context to inspect next: corresponding GitLab CI YAML job(s) that invoke this image and expected compiler prefixes/binaries (`riscv32-linux-gcc`, `riscv64-linux-gcc`).

