# Research: sources/base-system/sudo/docker/ubuntu/latest/Dockerfile

Source group: `group-008236-17e6c8d85c76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/docker/ubuntu/latest/Dockerfile`

### Purpose
Defines an Ubuntu-based build environment image with a broad set of development headers/tools, then creates a non-root `build` user. This looks tailored for compiling/testing `sudo` with many optional auth/security backends enabled.

### Important symbols/configuration
- `FROM docker.io/library/ubuntu:latest`
  - Tracks latest Ubuntu tag, not a pinned release/digest.
- `DEBIAN_FRONTEND=noninteractive`
  - Suppresses interactive apt prompts during image build.
- `TZ=America/Denver`
  - Sets timezone env only for the `apt-get` commands.
- Single large `apt-get install -y` package set
  - Includes toolchain (`build-essential`, `dpkg-dev`, `fakeroot`, `pkg-config`) and many feature libs.
- `useradd -ms /bin/bash build`
  - Adds a dedicated unprivileged user for later build steps.

### Dependencies
- Base image: `docker.io/library/ubuntu:latest`.
- APT packages:
  - Build/core tools: `build-essential`, `curl`, `git`, `file`, `procps`, `lsb-release`, `ncurses-term`, `openssh-client`, `ssh`.
  - Packaging/build infra: `dpkg-dev`, `fakeroot`, `ed`, `pkg-config`.
  - Dev headers for feature coverage: `libapparmor-dev`, `libaudit-dev`, `libkrb5-dev`, `libldap2-dev`, `libpam0g-dev`, `libpython3-dev`/`python3-dev`, `libsasl2-dev`, `libselinux1-dev`, `libsepol-dev`, `libssl-dev`, `libwolfssl-dev`, `zlib1g-dev`.

### Integration role
Acts as a reusable containerized build base for the repo’s `sudo` source workflow under `sources/base-system/sudo/docker/ubuntu/latest/`, likely enabling CI/reproducible builds across optional `sudo` plugin/auth integrations.

### Risks
- `ubuntu:latest` makes builds non-reproducible over time and may introduce breakage silently.
- No cleanup (`apt-get clean`/remove lists), so image may be larger than necessary.
- Duplicate intent in python dev deps (`libpython3-dev` and `python3-dev`) may be redundant.
- Installs both `libssl-dev` and `libwolfssl-dev`; if build scripts auto-detect, backend selection ambiguity is possible.
- No explicit version pinning for packages, so dependency drift risk remains.

### Study notes
- Check downstream Dockerfiles/scripts for whether builds switch to `USER build`; this file only creates the user.
- Verify which installed libs are actually consumed by `sudo` configure flags to trim unnecessary dependencies.
- For reproducibility research, prioritize comparing this with pinned-tag or digest-based variants in sibling paths.

