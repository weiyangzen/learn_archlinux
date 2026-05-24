# Research: sources/base-system/sudo/docker/ubuntu/rolling/Dockerfile

Source group: `group-008237-bad7ac91139b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/docker/ubuntu/rolling/Dockerfile`

**Purpose**
- Defines a build container based on `ubuntu:rolling` for compiling/testing `sudo` with broad optional feature support.
- Installs toolchain + many development headers so `sudo` can be built against PAM, LDAP, Kerberos, SELinux, AppArmor, SSL, Python, etc.
- Creates a non-root `build` user for safer build execution.

**Important symbols / configuration**
- `FROM docker.io/library/ubuntu:rolling`: tracks latest rolling Ubuntu image (not version-pinned).
- `DEBIAN_FRONTEND=noninteractive`: suppresses interactive apt prompts.
- `TZ=America/Denver`: sets timezone during package operations.
- `apt-get install -y ...`: installs build and integration dependencies.
- `useradd -ms /bin/bash build`: adds `build` account with home dir and bash shell.

**Dependencies**
- Core build tooling: `build-essential`, `dpkg-dev`, `fakeroot`, `pkg-config`, `python3-dev`.
- VCS/utilities: `git`, `curl`, `file`, `procps`, `openssh-client`, `ssh`.
- Security/auth integration libs:
  - PAM: `libpam0g-dev`
  - LDAP/SASL/Kerberos: `libldap2-dev`, `libsasl2-dev`, `libkrb5-dev`
  - SELinux/AppArmor/audit: `libselinux1-dev`, `libsepol-dev`, `libapparmor-dev`, `libaudit-dev`
  - Crypto/TLS: `libssl-dev`, `libwolfssl-dev`
- Other headers: `zlib1g-dev`, `libpython3-dev`.

**Integration role**
- Serves as the Ubuntu rolling variant in a matrix of distro/container build environments for source research/CI-style reproducible builds.
- Likely used to validate `sudo` portability and feature toggles against newest Ubuntu userspace.

**Risks**
- `ubuntu:rolling` is mutable; behavior may drift over time and break reproducibility.
- Unpinned package versions can introduce non-deterministic build outcomes.
- No apt cache cleanup increases image size.
- Setting `TZ` only inline in `RUN` means timezone is not persisted as environment config for later layers.

**Study notes**
- Good signal that upstream build/testing targets many optional security backends.
- Presence of both `libssl-dev` and `libwolfssl-dev` suggests TLS backend flexibility worth checking in build flags/configure scripts.
- Follow-up file targets: CI scripts or build docs that invoke this image and define configure options.

