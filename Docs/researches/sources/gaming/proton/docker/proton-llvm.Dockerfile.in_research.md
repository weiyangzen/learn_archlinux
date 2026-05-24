# Research: sources/gaming/proton/docker/proton-llvm.Dockerfile.in

Source group: `group-017917-c3ebb4039128`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/docker/Makefile`

- **Purpose**
  - Parameterizes and generates Dockerfiles from `*.Dockerfile.in`, then builds/pulls/pushes Proton SDK-related images (`proton`, `llvm-mingw`, `proton-llvm`).
  - Encodes architecture-specific image naming and source artifact pinning/checksums.

- **Important symbols/configuration**
  - Core version pins: `STEAMRT_VERSION`, `PROTONSDK_VERSION`, `BASE_IMAGE`, `MINGW_VERSION`, `RUST_VERSION`, `NINJA_VERSION`, `LLVM_VERSION`, `LLVM_MINGW_VERSION`.
  - Arch routing: `BUILD_ARCH` (default `x86_64`), `HOST_ARCH`, `STEAMRT_INFIX`, `PROTON_INFIX`.
  - Registry paths: `STEAMRT_URLBASE`, `PROTONSDK_URLBASE`.
  - Source provenance and integrity: `*_URLBASE`, `*_SOURCE`, `*_SHA256`.
  - Templating rule: `%.Dockerfile: %.Dockerfile.in Makefile` uses `sed` substitutions for all pinned values plus `@J@` (`nproc`).

- **Dependencies**
  - Tooling: `make`, `sed`, `docker` (or override `DOCKER=podman`), `wget`, `sha256sum`, `uname`, `nproc`.
  - External services: `registry.gitlab.steamos.cloud`, `https://repo.steampowered.com/proton-sdk`.

- **Integration role**
  - Produces three image tracks:
    - `proton` (main SDK image),
    - `llvm-mingw` (custom toolchain image),
    - `proton-llvm` (SDK image consuming `llvm-mingw`).
  - `proton-llvm` depends on `llvm-mingw` build (`| llvm-mingw` order-only prerequisite).
  - `sources` target refreshes local tarballs/zips and verifies checksums, aligning with source-compliance workflow.

- **Risks**
  - Cross-arch builds are only warned on host mismatch, not blocked; accidental wrong-arch builds are possible.
  - Heavy reliance on fixed artifact URLs/checksums; upstream relocation/removal breaks reproducibility.
  - `latest` tags are pushed alongside version tags, increasing accidental drift risk in downstream consumers.

- **Study notes**
  - The `define ... $(eval $(call ...))` pattern centralizes repeated build/pull/push logic.
  - `BASE_IMAGE` defaults differ by target (`proton` vs `llvm-mingw`/`proton-llvm`), which affects cache behavior and runtime contents.

---

## `sources/gaming/proton/docker/README.md`

- **Purpose**
  - Operator guide for local testing and official publication flow for Proton steamrt4 SDK images.

- **Important symbols/configuration**
  - Local build commands: `make proton`, optional `DOCKER=podman`.
  - ARM64 workflow: `make BUILD_ARCH=aarch64 proton-llvm` and corresponding `configure.sh --proton-sdk-image=.../arm64:latest`.
  - Release process references `STEAMRT_VERSION` and top-level `STEAMRT_IMAGE` updates.

- **Dependencies**
  - Requires compatible container engine (Docker/Podman); CI side references Kaniko conversion in upstream Proton SDK repo.

- **Integration role**
  - Documents handoff between this directory and upstream CI repo (`proton/steamrt4/sdk`) for official image publication.
  - Connects built images to Proton source tree via `configure.sh --proton-sdk-image=...`.

- **Risks**
  - Multi-repo/manual release procedure (this repo + Proton SDK CI repo + tagging) is error-prone without automation.
  - Emphasis on cache optimization implies changes to templating/build args can degrade CI times if not carefully managed.

- **Study notes**
  - Explicitly states GPL source handling requirement: sources must be mirrored to `repo.steampowered.com/proton-sdk` and checksum-validated.

---

## `sources/gaming/proton/docker/llvm-mingw.Dockerfile.in`

- **Purpose**
  - Builds a custom LLVM/MinGW toolchain image (`/opt/llvm-mingw`) from pinned source tarballs plus local LLVM patches.

- **Important symbols/configuration**
  - Template placeholders injected by Makefile: `@BASE_IMAGE@`, `@LLVM_*@`, `@MINGW_*@`.
  - Applies two local patches before toolchain build.
  - Executes llvm-mingw scripts (`build-llvm.sh`, `build-mingw-w64.sh`, `build-compiler-rt.sh`, `build-libcxx.sh`, etc.).
  - Uses `--disable-cfguard` and `--with-default-msvcrt=ucrt`; installs wrappers with `TOOLCHAIN_TARGET_OSES=mingw32`.

- **Dependencies**
  - Build-time: `wget`, `sha256sum`, `tar`, `patch`, shell tooling in base image, and scripts included in `llvm-mingw` source bundle.

- **Integration role**
  - Produces the base toolchain consumed by `proton-llvm.Dockerfile.in` via `FROM ...-llvm-mingw:@LLVM_MINGW_VERSION@`.

- **Risks**
  - Patch applicability is version-sensitive; LLVM version bumps may break patch application.
  - Monolithic `RUN` chain makes failures late and logs dense; rebuild cost can be high despite cache.
  - Toolchain behavior is tightly coupled to upstream llvm-mingw script semantics.

- **Study notes**
  - Symlink strategy (`llvm-project` + `mingw-w64` into llvm-mingw tree) indicates expected directory contract for build scripts.

---

## `sources/gaming/proton/docker/proton-llvm.Dockerfile.in`

- **Purpose**
  - Assembles a Proton SDK image that uses the prebuilt custom `llvm-mingw` toolchain and installs arch-conditional Rust.

- **Important symbols/configuration**
  - Multi-stage import: `COPY --from=llvm-mingw /opt/llvm-mingw`.
  - `ARG BUILD_ARCH` gates Rust installer steps (`x86_64` + `i686` std component, or `aarch64`).
  - Sets compiler indirection:
    - ccache symlink farm in `/usr/lib/ccache`,
    - clang symlink farm in `/opt/llvm-mingw/bin`,
    - `PATH=/usr/lib/ccache:/opt/llvm-mingw/bin:$PATH`.
  - Installs Proton build deps via `apt-get` and rebuilds Ninja from source zip.

- **Dependencies**
  - Base image package manager (`apt-get`), downloaded Rust/Ninja artifacts, and prior `llvm-mingw` image availability.

- **Integration role**
  - Intended as the LLVM-based SDK variant (`...-llvm`) built by Makefile target `proton-llvm`; likely used for newer toolchain paths and ARM64 scenario.

- **Risks**
  - Arch-conditional Rust install can silently omit expected toolchains if `BUILD_ARCH` is mis-set.
  - Symlink generation via shell globs over `/usr/bin` may be fragile if package set/layout changes.
  - Replacing system Ninja with locally built binary can diverge from distro security/patch cadence.

- **Study notes**
  - Keeps runtime entrypoint stable (`tini-static` + `bash`), matching `proton.Dockerfile.in` behavior for operational parity.

---

## `sources/gaming/proton/docker/proton.Dockerfile.in`

- **Purpose**
  - Builds the main Proton SDK image using distro MinGW cross-compilers (not custom llvm-mingw).

- **Important symbols/configuration**
  - Always installs Rust for `x86_64` and `i686` (including `rust-std-i686-unknown-linux-gnu`).
  - Sets up ccache path precedence (`/usr/lib/ccache`).
  - Installs extensive build dependencies including dual-arch (`:i386`) libs and MinGW GCC/binutils toolchains.
  - Rebuilds Ninja from pinned source and replaces system `ninja`.

- **Dependencies**
  - Debian/Ubuntu-style package ecosystem in base image; source downloads for Rust and Ninja with SHA256 checks.

- **Integration role**
  - Primary image behind `make proton`; tagged as `.../sdk:<version>-0-dev` and `latest` per Makefile/README flow.

- **Risks**
  - Large apt dependency surface and multiarch packages increase breakage potential on base image updates.
  - Mixing distro MinGW with pinned Rust/Ninja can create subtle toolchain compatibility drift over time.
  - No explicit `ARG BUILD_ARCH` path here; image is effectively x86_64+i686 oriented.

- **Study notes**
  - Contrasts with `proton-llvm`: this path relies on distro MinGW packages, while `proton-llvm` centralizes toolchain control in custom LLVM/MinGW image.

