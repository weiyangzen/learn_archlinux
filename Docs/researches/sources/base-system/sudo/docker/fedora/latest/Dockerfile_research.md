# Research: sources/base-system/sudo/docker/fedora/latest/Dockerfile

Source group: `group-008233-ab5ab2207987`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/docker/fedora/latest/Dockerfile`

### Purpose
Defines a Fedora-based build container for compiling/testing `sudo` (or related base-system artifacts) with a broad set of development headers, toolchain utilities, and debugging tools.

### Important symbols / configuration
- `FROM docker.io/library/fedora:latest`
  - Tracks Fedora rolling `latest` tag (non-pinned base image).
- `ENV TZ=America/Denver`
  - Sets container timezone; can affect log timestamps and time-dependent test behavior.
- `RUN dnf -y install ...`
  - Installs build dependencies and toolchain packages in one layer.
- `RUN useradd -ms /bin/bash build`
  - Creates non-root `build` user with home directory and bash shell (user exists, but Dockerfile does not switch via `USER build`).

### Dependencies
- Package manager: `dnf`.
- Dev headers/libs: `audit-libs-devel`, `cyrus-sasl-devel`, `glibc-devel`, `krb5-devel`, `libselinux-devel`, `libsepol-devel`, `openldap-devel`, `openssl-devel`, `pam-devel`, `python3-devel`, `zlib-devel`.
- Build/debug tools: `gcc`, `make`, `binutils`, `gdb`, `rpm-build`, `pkg-config`.
- Runtime/sanitizers/utilities: `libasan`, `libubsan`, `git`, `openssh`, `procps`, `which`, `ed`.

### Integration role
Acts as a reusable CI/research build environment under `sources/base-system/sudo/docker/...`, likely one of multiple distro-specific images for reproducing `sudo` builds and dependency coverage across platforms.

### Risks / caveats
- `fedora:latest` is mutable, reducing reproducibility and potentially causing breakage over time.
- No package version pinning; dependency set may drift.
- `dnf -y install` without cleanup increases image size.
- `build` user is created but not activated; commands continue as root unless overridden elsewhere.
- Timezone hardcoding (`America/Denver`) may create subtle inconsistency with UTC-based CI assumptions.

### Study notes
- Verify whether companion scripts explicitly run as `build`; if not, consider `USER build` where appropriate.
- For reproducible research, pin Fedora image digest/tag and possibly critical package versions.
- Check whether sanitizer libs (`libasan`, `libubsan`) are required for test stages or just optional diagnostics.
- Compare with other distro Dockerfiles in the repo to identify intended common baseline vs distro-specific deltas.

