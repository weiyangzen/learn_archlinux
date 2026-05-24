# Research: sources/multimedia/gstreamer/ci/docker/fedora/virtme-fluster-setup.sh

Source group: `group-023696-bea90a49f498`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/ci/docker/fedora/deps.txt`

- **Purpose**: Declarative package manifest for Fedora CI container provisioning used by GStreamer builds/tests/docs.
- **Important symbols/configuration**:
  - Plain RPM package names (`gcc`, `cmake`, `ffmpeg-devel`, `qt6-*`, `xorg-x11-server-Xvfb`, etc.).
  - Extensive `pkgconfig(...)` virtual provides to guarantee development headers/APIs are available to Meson feature detection.
  - Includes both runtime/tooling (`gdb`, `valgrind`, `qemu-system-x86`, `npm`) and codec/media ecosystem libs (VAAPI, Vulkan, FFmpeg, x264/x265, WebRTC, GTK/Qt stacks).
- **Dependencies**:
  - Consumed by `install-deps.sh` via `dnf install ... $(<./ci/docker/fedora/deps.txt)`.
  - Implicitly depends on enabled repos (notably RPM Fusion) for some multimedia components.
- **Integration role**:
  - Core source of truth for Fedora Docker dependency closure in CI.
  - Supports broad plugin/test matrix coverage across graphics/audio/video/network/protocol backends.
- **Risks**:
  - Very large surface area increases breakage risk from Fedora repo churn, ABI transitions, or renamed `pkgconfig` providers.
  - Version-unpinned system packages reduce reproducibility across Fedora release changes.
  - Mixed Qt5+Qt6 and many optional codecs can hide accidental dependency coupling.
- **Study notes**:
  - Cluster packages by domain (toolchain, graphics, codecs, UI, test infra) before modifying.
  - When adding/removing features, adjust this file alongside CI test expectations and Meson options.

---

### `sources/multimedia/gstreamer/ci/docker/fedora/install-deps.sh`

- **Purpose**: End-to-end Fedora dependency/bootstrap script for CI image content.
- **Important symbols/configuration**:
  - `set -eux` for strict/verbose execution.
  - Removes `tsflags=nodocs` to allow documentation builds.
  - Swaps base-image minimal packages (`coreutils-single`→`coreutils-full`, `glibc-minimal-langpack`→`glibc-all-langpacks`).
  - Enables RPM Fusion repos and `*-debuginfo` repos.
  - Installs deps from `deps.txt` with `install_weak_deps=false`.
  - Installs doc packages for `hotdoc`.
  - Explicitly removes potentially conflicting toolchains/packages (`gstreamer1*-devel`, `meson`, `rust`, `cargo`, `fdk-aac-free*`) before pip-based Meson install.
  - Pins Python tools: `meson==1.9.0`, `hotdoc==0.18.2`.
  - Builds filtered package list and bulk installs debuginfo (`dnf debuginfo-install ...`), then cleans caches.
- **Dependencies**:
  - Local scripts: `./ci/scripts/create-pip-config.sh`.
  - Local manifest: `./ci/docker/fedora/deps.txt`.
  - External repos/services: Fedora mirrors, RPM Fusion, PyPI.
- **Integration role**:
  - Main provisioning phase invoked by `prepare.sh` as non-root CI user.
  - Defines build/debug toolchain behavior and doc-generation capability for later CI jobs.
- **Risks**:
  - Network-heavy and repo-dependent; failures likely when mirror metadata changes.
  - Pip-installed Meson overrides distro Meson; potential mismatch with distro Python/site-packages.
  - Regex-based debuginfo exclusion list is brittle and may over/under-match packages.
  - Aggressive package removal may mask missing transitive requirements until later stages.
- **Study notes**:
  - Treat as reproducibility-critical CI contract; test edits against fresh Fedora base.
  - Keep `deps.txt`, removal list, and pip pins synchronized with CI templates and Meson minimums.

---

### `sources/multimedia/gstreamer/ci/docker/fedora/prepare.sh`

- **Purpose**: Top-level Fedora container preparation entrypoint orchestrating system/user setup and dependency installation.
- **Important symbols/configuration**:
  - `set -eux`.
  - Installs `sudo` and `shadow-utils`, then runs:
    - `create-ci-identifier.sh`
    - `create-container-user.sh`
  - Executes as `containeruser`:
    - `ci/docker/fedora/install-deps.sh`
    - `ci/scripts/install-rust.sh`
    - Git global config (`user.email`, `user.name`, `safe.directory /tmp/clone`)
    - `create-subprojects-cache.sh`
  - Cleanup of root/home caches at end.
- **Dependencies**:
  - Local helper scripts under `ci/scripts/`.
  - Assumes a `containeruser` account from earlier script.
- **Integration role**:
  - Orchestration layer that sequences privileged bootstrapping and unprivileged build-user setup for CI container images.
- **Risks**:
  - Hardcoded `safe.directory /tmp/clone` assumes CI checkout path stability.
  - Cache deletion (`/root/`, user caches) can remove useful debug artifacts and may be risky if path assumptions drift.
  - Sequential script chain means one script contract change can break full image prep.
- **Study notes**:
  - Use this file to understand high-level order-of-operations; inspect referenced scripts for policy details.
  - Validate ownership/permissions after any user-management edits.

---

### `sources/multimedia/gstreamer/ci/docker/fedora/virtme-fluster-setup.sh`

- **Purpose**: Adds kernel-virtualized media test tooling (virtme-ng + fluster) and builds a dedicated Linux kernel image for fluster-based tests.
- **Important symbols/configuration**:
  - Installs `bc` and `openssl-devel-engine`.
  - Clones and installs `virtme-ng` pinned to tag `v1.8`.
  - Clones `fluendo/fluster` into `/opt/fluster`, pinned to commit `303a6edf...`, then runs `./fluster.py download` (test assets).
  - Calls `ci/scripts/build-linux.sh` with:
    - Kernel repo: stable Linux
    - Version: `v6.6.93`
    - Output image: `/opt/linux/bzImage`
    - Config toggles: `MEDIA_SUPPORT`, `MEDIA_TEST_SUPPORT`, `V4L_TEST_DRIVERS`, `CONFIG_VIDEO_VISL`
- **Dependencies**:
  - External GitHub/kernel.org repos.
  - Local builder script: `./ci/scripts/build-linux.sh`.
  - `containeruser` ownership assumptions for `/opt/fluster`.
- **Integration role**:
  - Optional/extended CI setup for codec/media conformance workflows that require bootable test kernels and fluster vectors.
- **Risks**:
  - Long-running, network-sensitive downloads; pinned revisions may disappear or change host availability.
  - `setup.py install` path for virtme-ng is legacy packaging flow and may break with tooling shifts.
  - Kernel build inputs are pinned, but toolchain/environment drift can still affect reproducibility.
- **Study notes**:
  - Good example of deterministic pinning (tag/commit/kernel version) for test infrastructure.
  - If failures occur, separate diagnosis into: repo fetch, fluster assets download, kernel config/build stage.

