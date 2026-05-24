# Research: sources/base-system/sudo/docker/fedora/rawhide/Dockerfile

Source group: `group-008234-fa90b42f65d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/docker/fedora/rawhide/Dockerfile`

### Purpose
Defines a Fedora Rawhide-based build container for compiling/testing `sudo` with a broad set of development headers, toolchain packages, and debugging tools.

### Important Symbols / Configuration
- `FROM docker.io/library/fedora:rawhide`
  - Uses Fedora’s rolling-development image; prioritizes newest toolchain/libs over stability.
- `ENV TZ=America/Denver`
  - Sets container timezone for build/test logs and time-dependent behavior.
- `RUN dnf -y install ...`
  - Installs compile/link dependencies and utilities in a single layer.
- `RUN useradd -ms /bin/bash build`
  - Creates a non-root `build` user with home directory and Bash shell.

### Key Dependencies
- Build and packaging: `gcc`, `make`, `rpm-build`, `binutils`, `pkg-config`
- Security/auth stack headers: `pam-devel`, `openssl-devel`, `krb5-devel`, `openldap-devel`, `cyrus-sasl-devel`
- SELinux: `libselinux-devel`, `libsepol-devel`
- Runtime/tooling: `git`, `gdb`, `openssh`, `procps`, `which`, `ed`
- Sanitizer runtimes: `libasan`, `libubsan`
- Core development libs: `glibc-devel`, `python3-devel`, `zlib-devel`, `audit-libs-devel`

### Integration Role
Likely one target in a matrix of distro/container build environments under `sources/base-system/sudo/docker/...`, providing a “latest Fedora” lane for compatibility and regression detection against upstream library/toolchain changes.

### Risks
- Rawhide volatility can break reproducibility and introduce transient CI failures.
- No package version pinning; image behavior changes over time.
- Timezone fixed to `America/Denver` may affect tests that assume UTC/local defaults.
- Uses root during install; if later steps forget to switch user, builds may run as root unintentionally.

### Study Notes
- Compare with sibling distro Dockerfiles to identify minimum common dependency set vs distro-specific additions.
- Check whether downstream build scripts explicitly `USER build`; this file only creates the user.
- If reproducibility is a goal, consider documenting snapshot/tag strategy for Rawhide base and package locking.

