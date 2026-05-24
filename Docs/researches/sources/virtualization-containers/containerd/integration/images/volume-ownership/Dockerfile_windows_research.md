# Research: sources/virtualization-containers/containerd/integration/images/volume-ownership/Dockerfile_windows

Source group: `group-028452-984cdadf9208`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/integration/images/volume-ownership/Dockerfile`

**Purpose**
- Builds a Linux test image that pre-creates `/test_dir`, sets ownership to `nobody:nogroup`, and declares it as a `VOLUME`.
- Explicitly noted as required for `container_volume_linux_test.go#TestRunContainerWithVolatileOption`.

**Important symbols/config**
- `FROM ubuntu`
- `RUN mkdir -p /test_dir && chown -R nobody:nogroup /test_dir`
- `VOLUME /test_dir`

**Dependencies**
- Ubuntu base image availability.
- Runtime/test harness behavior around Dockerfile `VOLUME` semantics and ownership propagation.

**Integration role**
- Acts as fixture image for containerd integration tests validating Linux volume ownership/behavior, especially with volatile container options.

**Risks**
- Implicit Ubuntu tag (`latest`) can drift and change behavior.
- Ownership assumptions depend on standard `nobody:nogroup` existing as expected in base image.

**Study notes**
- The key test lever is the combination of pre-owned directory + `VOLUME`; that combination is likely what exercises snapshot/volume mount ownership handling.

---

## `sources/virtualization-containers/containerd/integration/images/volume-ownership/Dockerfile_windows`

**Purpose**
- Builds a Windows test image for volume ownership/ACL behavior, including explicit ACL setup for `CREATOR OWNER` and a declared volume path.

**Important symbols/config**
- `ARG BASE` / `FROM $BASE` (OS-version-specific NanoServer base supplied by Makefile).
- Adds external BusyBox binary and symlinked command wrappers (`BUSYBOX_EXES` + `mklink` loop).
- Adds local helper: `tools/get_owner_windows.exe` as `C:/bin/get_owner.exe`.
- Switches users:
  - `USER ContainerAdministrator` for setup/symlink creation.
  - `USER ContainerUser` for volume/ACL-related test state.
- ACL setup:
  - `icacls C:\volumes /grant "CREATOR OWNER":(OI)(CI)(IO)F /T`
- Seeds test content under `C:\volumes\test_dir`.
- `VOLUME "C:/volumes/test_dir"`.

**Dependencies**
- Remote download from `kubernetes-sigs/windows-testing` commit-pinned BusyBox URL.
- Locally built `tools/get_owner_windows.exe`.
- Windows container features: `icacls`, `mklink`, user model, path translation (`/bin/sh.exe` usage).

**Integration role**
- Windows counterpart fixture for integration tests that verify volume ownership/permission semantics across Windows versions (notably Server 2019 vs 2022 behavior called out in comments).

**Risks**
- External `ADD` URL is network-dependent and could become unavailable.
- Large `BUSYBOX_EXES` command list is brittle if link creation fails partially.
- ACL behavior differences across Windows versions are explicitly acknowledged; regressions likely surface here first.

**Study notes**
- The explicit `CREATOR OWNER` grant is the critical behavioral control for cross-version consistency.
- Image intentionally prepares both ownership-inspection tooling (`get_owner.exe`) and file content for assertions.

---

## `sources/virtualization-containers/containerd/integration/images/volume-ownership/Makefile`

**Purpose**
- Orchestrates building and publishing multi-arch Linux + optionally Windows test images for `volume-ownership`, including manifest list assembly.

**Important symbols/config**
- Image identity:
  - `PROJ=ghcr.io/containerd`
  - `VERSION=2.1`
  - `IMAGE=$(PROJ)/volume-ownership:$(VERSION)`
- Build routing knobs:
  - `REMOTE_DOCKER_URL` enables remote Windows Docker daemon flow.
  - `OS`, `ARCH`, `OSVERSION`, `OUTPUT_TYPE`.
- Platform matrix:
  - Linux arches: `amd64 arm64 ppc64le s390x`.
  - Windows versions (`if REMOTE_DOCKER_URL set`): `1809 20H2 ltsc2022`.
- Base image mapping:
  - Linux per-arch busybox variants.
  - Windows `mcr.microsoft.com/windows/nanoserver:<OSVERSION>`.
- Targets:
  - `build-local` (Linux only, local output).
  - `build-registry` (all enabled OS targets; includes Windows and pushes).
  - `push-manifest` creates/annotates/pushes multi-platform manifest.
- Helper build:
  - `build-tools` compiles `tools/get_owner_windows.go` -> `tools/get_owner_windows.exe`.

**Dependencies**
- Docker with `buildx`.
- `gcloud` for registry auth in `configure-docker`.
- Go toolchain (for Windows helper binary).
- For Windows builds: remote Docker host with TLS certs and Hyper-V isolation support.

**Integration role**
- Primary automation entrypoint for producing reproducible integration-test fixture images and publishing an index image that resolves correctly on Linux/Windows nodes.

**Risks**
- Windows support is conditional on `REMOTE_DOCKER_URL`; local runs may silently omit Windows coverage.
- `--no-cache` on Windows builds increases build time and network sensitivity.
- Manifest `os.version` extraction via `grep|awk` is shell-fragile.
- Fixed `VERSION=2.1` requires manual bump discipline; tag collisions/overwrites are possible if reused.

**Study notes**
- Design intentionally separates Linux buildx flow from Windows remote-daemon flow.
- `push-manifest` Windows annotation step is essential: without correct `--os-version`, Windows nodes may pull incompatible images.

