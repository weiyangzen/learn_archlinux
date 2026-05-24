# Research: sources/base-system/sudo/docker/ubuntu/devel/Dockerfile

Source group: `group-008235-06a20250d4ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/docker/ubuntu/devel/Dockerfile`

### Purpose
Defines a development/build container for `sudo` on Ubuntu `devel`, with a broad set of compiler, packaging, authentication, and crypto-related headers/libs needed to compile and test feature-complete builds.

### Important symbols and configuration
- `FROM docker.io/library/ubuntu:devel`
  - Tracks Ubuntu rolling development base (not a stable release).
- `DEBIAN_FRONTEND=noninteractive`
  - Prevents interactive prompts during `apt-get` in Docker build context.
- `TZ=America/Denver`
  - Sets timezone during package install step to avoid tzdata prompts.
- `apt-get install -y ...`
  - Installs build toolchain and many optional sudo integration deps (PAM/LDAP/Kerberos/SELinux/AppArmor/etc.).
- `useradd -ms /bin/bash build`
  - Creates non-root `build` user for safer build/test workflows.

### Dependencies
- Core build: `build-essential`, `dpkg-dev`, `fakeroot`, `pkg-config`, `python3-dev`, `libpython3-dev`.
- Source/control tooling: `git`, `curl`, `file`, `ed`.
- Security/auth ecosystem:  
  `libpam0g-dev`, `libldap2-dev`, `libsasl2-dev`, `libkrb5-dev`,  
  `libssl-dev`, `libwolfssl-dev`, `libapparmor-dev`, `libaudit-dev`,  
  `libselinux1-dev`, `libsepol-dev`.
- Runtime/utilities: `openssh-client`, `ssh`, `procps`, `lsb-release`, `ncurses-term`, `zlib1g-dev`.

### Integration role
This Dockerfile is an environment definition under `sudo/docker/ubuntu/devel`, likely used by CI or maintainers to validate sudo against the latest Ubuntu toolchain and libraries, especially optional security backends.

### Risks
- `ubuntu:devel` is volatile; package availability/API/ABI can change and break reproducibility.
- No version pinning for packages; rebuilds may produce different outcomes over time.
- `apt-get update` and install are in one layer (good), but package cache cleanup is absent (larger image).
- Installing both `libssl-dev` and `libwolfssl-dev` may expose multi-crypto backend build complexity depending on configure logic.
- Timezone hardcoded to `America/Denver` may be surprising for globally distributed contributors.

### Study notes
- Compare this image’s dependency set with other distro Dockerfiles in the repo to infer feature-matrix expectations.
- Check downstream build scripts/CI configs to see whether builds run as `root` or switch to `build`.
- Verify whether sudo’s configure flags explicitly enable/disable AppArmor/SELinux/LDAP/Kerberos/wolfSSL to understand why this superset is installed.

