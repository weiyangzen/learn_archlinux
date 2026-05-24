# Research: sources/multimedia/gstreamer/ci/scripts/handle-subprojects-cache.py

Source group: `group-023707-f6ef63be5e34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/ci/scripts/abi-check.sh`
- **Purpose:** Build/install GStreamer to a temp prefix, snapshot ABI for produced `libgst*.so.*`, then compare against cached baseline ABIs.
- **Important symbols/configuration:** `MESON_ARGS`, `FDO_CI_CONCURRENT`, `ABI_CHECK_CACHE`, `ABI_CHECK_DIR`, `CI_PROJECT_DIR`, `GST_UPSTREAM_BRANCH` (used downstream in comparator).
- **Dependencies:** `./ci/scripts/build.sh`, `save-abi.sh`, `compare-abi.sh`, `ninja`, `find`, `xargs`, `abidw/abidiff` via child scripts.
- **Integration role:** ABI regression gate in CI; fails pipeline when symbol/type compatibility breaks.
- **Risks:** Assumes install libs in `${install_prefix}/lib64`; unquoted expansions and `xargs` can mis-handle unusual paths; `jobs` computed but unused locally; cleanup only at end.
- **Study notes:** Follow call chain into `save-abi.sh`/`compare-abi.sh` for exact ABI policy (`--drop-private-types`, branch-based options).

## FILE: `sources/multimedia/gstreamer/ci/scripts/ban-wrap-git.sh`
- **Purpose:** Prevent introduction of non-approved Meson wrap sources.
- **Important symbols/configuration:** Hardcoded exceptions removed first: `gtk-sharp.wrap`, `libvmaf.wrap`; accepted host: `https://gitlab.freedesktop.org`.
- **Dependencies:** `grep`, `wc`, shell glob `subprojects/*.wrap`.
- **Integration role:** Policy check to keep dependency fetching reproducible/controlled.
- **Risks:** `rm` without `-f` can fail if files absent; URL-based heuristic may miss edge cases (e.g., multiline wrap fields, alternate trusted mirrors).
- **Study notes:** Enforcement is coarse but effective for blocking new external git wraps.

## FILE: `sources/multimedia/gstreamer/ci/scripts/build-docs.sh`
- **Purpose:** Configure docs build, generate GIR/doc caches, build Hotdoc HTML, validate generated docs are committed.
- **Important symbols/configuration:** Defaults `MESON_ARGS=-Ddoc=enabled -Drs=enabled -Dgst-docs:fatal_warnings=true`; `GST_V4L2_CODEC_GEN_DOC=1`; `GI_TYPELIB_PATH=$PWD/girs`.
- **Dependencies:** `source_image_env.sh`, `meson`, `ninja`, `gst-env.py`, `check-diff.py`, `hotdoc`, `pip3`, `bs4`, `rust_doc_unifier.py`, GES doc script.
- **Integration role:** Documentation correctness/consistency gate; emits actionable diffs as CI artifacts.
- **Risks:** Mutates workspace (wrap files, generated markdown) and relies on `git checkout` resets; network/package install (`pip3 install bs4`) during run can be flaky.
- **Study notes:** Two diff checkpoints exist: GIR/caches and GES children-props markdown freshness.

## FILE: `sources/multimedia/gstreamer/ci/scripts/build-linux.sh`
- **Purpose:** Clone/fetch Linux kernel, apply project patches, tune config for VM testing, build and export kernel image/config.
- **Important symbols/configuration:** Inputs `[REPO] [BRANCH_OR_TAG] [IMAGE] [...CONFIGS]`; `get-subarch()` mapping; disables many subsystems; optional extra `--enable CONFIG_*`.
- **Dependencies:** `git`, `make`, kernel `scripts/config`, `sudo`, patch files at `ci/docker/fedora/patches/*.patch`.
- **Integration role:** Produces custom kernel artifact for CI VM/test scenarios.
- **Risks:** Uses `sudo` and destructive `rm -rf linux`; fixed `-j8`; assumes `bzImage` path and x86-like output naming; patch apply may break on kernel updates.
- **Study notes:** Distinguish `ARCH` (`uname -m`) from `SUBARCH` mapping used in output path.

## FILE: `sources/multimedia/gstreamer/ci/scripts/build-toolbox-image.sh`
- **Purpose:** Rebuild base CI container image with toolbox-friendly packages/labels and push to registry.
- **Important symbols/configuration:** `BASE_CI_IMAGE` arg; registry creds env (`CI_REGISTRY_*`); optional publish alias on `main` + `gstreamer` namespace (`gst-toolbox-main`).
- **Dependencies:** `buildah`, `podman`, `dnf`, registry access.
- **Integration role:** Maintains developer toolbox image aligned with CI base plus interactive tooling.
- **Risks:** Large mutable package list; root/container runtime assumptions; tag overwrite of base image; network/registry failure sensitivity.
- **Study notes:** Explicitly removes inherited `HOME` env and adds toolbox OCI labels for compatibility detection.

## FILE: `sources/multimedia/gstreamer/ci/scripts/build.sh`
- **Purpose:** Main Meson build entrypoint for CI/local builds, with optional warnings-as-errors and test execution.
- **Important symbols/configuration:** `BUILD_TYPE`, `BUILD_GST_DEBUG`, `GST_WERROR`, `MESON_ARGS`, `GTK_ARGS`, `MESON_TEST_ARGS`, `FDO_CI_CONCURRENT`.
- **Dependencies:** `source_image_env.sh`, `meson`, `ccache` (optional), native files `gst-ci-cflags.ini` and `gst-werror.ini`.
- **Integration role:** Central build driver reused by specialized scripts (including ABI check).
- **Risks:** Unquoted arg concatenation can split unexpectedly; behavior strongly env-driven; test stage only runs if `MESON_TEST_ARGS` non-empty.
- **Study notes:** Timestamps (`date -R`) are used for coarse phase timing in logs.

## FILE: `sources/multimedia/gstreamer/ci/scripts/check-diff.py`
- **Purpose:** Detect dirty git tree and produce downloadable diff artifact with CI apply instructions.
- **Important symbols/configuration:** Optional positional `name` (default `"documentation cache"`); uses `CI_ARTIFACTS_URL`; output dir `diffs/`.
- **Dependencies:** `git`, Python stdlib (`argparse`, `subprocess`, `os`).
- **Integration role:** Generic post-generation guard used by docs workflows.
- **Risks:** Checks whole repo diff (`git diff --quiet`) not path-scoped; artifact URL placeholder when not in CI.
- **Study notes:** Exit code reflects diff presence (`1`), making it a CI gating helper.

## FILE: `sources/multimedia/gstreamer/ci/scripts/check-video-formats.sh`
- **Purpose:** Verify/sort video format definitions through project tooling.
- **Important symbols/configuration:** `VIDEO_TOKEN`, `VIDEO_HEADER`, `WL_TOKEN`, `WL_HEADER`; second invocation uses `-b`.
- **Dependencies:** `meson devenv`, `./scripts/sort_video_formats.py`.
- **Integration role:** Formatting/consistency check for video format header/token lists.
- **Risks:** Assumes build dir `build` exists; required env vars must be set; strict `set -eux` causes fast fail.
- **Study notes:** Runs inside Meson dev environment, so runtime deps are expected from build config.

## FILE: `sources/multimedia/gstreamer/ci/scripts/compare-abi.sh`
- **Purpose:** Compare one saved ABI file against new module ABI and record failures.
- **Important symbols/configuration:** Args: `old_abi`, `output_dir`, `output_fail_file`; option baseline `--drop-private-types`; adds `--no-added-syms` on `GST_UPSTREAM_BRANCH=main`.
- **Dependencies:** `abidiff`, shell utilities.
- **Integration role:** Per-module comparator called by `abi-check.sh`.
- **Risks:** Branch-sensitive policy means stricter/non-stricter behavior varies by pipeline context.
- **Study notes:** On mismatch, appends module name to fail list, enabling aggregated reporting upstream.

## FILE: `sources/multimedia/gstreamer/ci/scripts/create-ci-identifier.sh`
- **Purpose:** Create marker file `/.gstreamer-ci-linux-image` to identify official CI image at runtime.
- **Important symbols/configuration:** Fixed path and perms (`644`).
- **Dependencies:** basic shell tools (`touch`, `chmod`).
- **Integration role:** Consumed by `source_image_env.sh` to enable CI-image-specific assertions/setup.
- **Risks:** Requires root filesystem write during image build.
- **Study notes:** Marker-based detection avoids fragile heuristics.

## FILE: `sources/multimedia/gstreamer/ci/scripts/create-container-user.sh`
- **Purpose:** Provision standard non-root CI user (`containeruser`, UID/GID `10043`) with passwordless sudo.
- **Important symbols/configuration:** hardcoded uid/name; wheel-or-sudo group fallback.
- **Dependencies:** `groupadd`, `useradd`, `usermod`, sudoers file writes.
- **Integration role:** Establishes expected execution identity later enforced in `source_image_env.sh`.
- **Risks:** Broad `NOPASSWD:ALL` is high privilege; id collisions possible if base image already uses UID.
- **Study notes:** Fallback `wheel || sudo` improves distro portability.

## FILE: `sources/multimedia/gstreamer/ci/scripts/create-pip-config.sh`
- **Purpose:** Set global pip config for shared install path and disable cache.
- **Important symbols/configuration:** `global.user-base=/usr/local/`; `global.no-cache-dir=true`.
- **Dependencies:** `python3 -m pip config`.
- **Integration role:** Normalizes pip behavior across users in image builds.
- **Risks:** Comment says “running pip as root” but user-base choice can affect package resolution expectations.
- **Study notes:** Designed for image-build context where persistence/caching is intentionally minimized.

## FILE: `sources/multimedia/gstreamer/ci/scripts/create-subprojects-cache.sh`
- **Purpose:** Build reusable Meson subprojects cache inside image.
- **Important symbols/configuration:** cache path `/var/cache/subprojects/`; operates from `/tmp/clone/`; invokes `handle-subprojects-cache.py --build`.
- **Dependencies:** `git submodule`, `meson subprojects download`, `sudo`, Python helper.
- **Integration role:** Pre-warms dependency sources to reduce CI download cost and variance.
- **Risks:** Assumes specific checkout path `/tmp/clone`; aggressive recursive chmod/chown; requires network during cache creation.
- **Study notes:** Includes special handling path for integration-tests media via helper script.

## FILE: `sources/multimedia/gstreamer/ci/scripts/handle-subprojects-cache.py`
- **Purpose:** Two-mode utility: build cache from current subprojects, or restore/update subprojects from cache before build.
- **Important symbols/configuration:** `--build`; `--cache-dir` (default `/var/cache/subprojects/`); optional `MESON_COMMIT` for Meson upgrade from git.
- **Dependencies:** Python stdlib (`os`, `shutil`, `subprocess`), `meson`, `pip3`, `git`.
- **Integration role:** Core cache orchestration used by image prep and runtime env init.
- **Risks:** `copytree` skips existing dirs entirely; assumes directory naming conventions (`medias.git` special case); `meson subprojects update --reset` can reset local edits.
- **Study notes:** Includes workaround to unshallow cached git remotes by expanding tracked branches.

## FILE: `sources/multimedia/gstreamer/ci/scripts/install-rust.sh`
- **Purpose:** Install pinned Rust toolchain and `cargo-c` into shared system locations for CI image.
- **Important symbols/configuration:** `RUSTUP_VERSION=1.28.1`, `RUST_VERSION=1.94.0`, `RUST_ARCH=x86_64-unknown-linux-gnu`; sets `RUSTUP_HOME`, `CARGO_HOME`, PATH.
- **Dependencies:** `curl`, `rustup-init`, `sudo`, `cargo`, `rustup`.
- **Integration role:** Provides consistent Rust toolchain consumed by Rust-enabled builds/docs.
- **Risks:** Architecture is hardcoded (not multi-arch); writable perms `a+w` on toolchain dirs are permissive; network dependency.
- **Study notes:** Removes `rust-docs` and Cargo registry to shrink CI image footprint.

## FILE: `sources/multimedia/gstreamer/ci/scripts/media-check-diff.py`
- **Purpose:** After validate/media failures, regenerate `.media_info`, emit diff artifact, and write JUnit failure report for MR visibility.
- **Important symbols/configuration:** `TESTSUITES_DIR=subprojects/gst-integration-testsuites`; uses `CI_PROJECT_DIR`, `CI_ARTIFACTS_URL`; forces software GL/Vulkan (`LIBGL_ALWAYS_SOFTWARE`, `VK_ICD_FILENAMES`).
- **Dependencies:** `gst-env.py`, `gst-validate-launcher`, `git`, Python `xml.etree.ElementTree`.
- **Integration role:** Enhances failure diagnostics and contributor workflow for media metadata updates.
- **Risks:** Mutates test suite working tree; artifacts URL may be empty outside CI; regeneration may mask root-cause if used uncritically.
- **Study notes:** If no media diff appears, script explicitly classifies failure as “genuine test failure.”

## FILE: `sources/multimedia/gstreamer/ci/scripts/save-abi.sh`
- **Purpose:** Extract ABI XML dump for one library artifact.
- **Important symbols/configuration:** Args: `filename`, `output_dir`, `header_dir`; module naming from first two dot-separated fields of basename.
- **Dependencies:** `abidw`.
- **Integration role:** Producer half of ABI gate, feeding `compare-abi.sh`.
- **Risks:** Module name truncation convention may collide for unusual library naming.
- **Study notes:** Uses `--drop-private-types` and headers dir to stabilize ABI snapshots.

## FILE: `sources/multimedia/gstreamer/ci/scripts/source_image_env.sh`
- **Purpose:** Shared CI/local environment bootstrap: diagnostics, CI-image checks, Rust env setup, ownership fixes, subprojects cache restore.
- **Important symbols/configuration:** `SUBPROJECTS_CACHE_DIR`, marker `/.gstreamer-ci-linux-image`, `CI`, `CCACHE_DIR`; exports Rust env when marker exists.
- **Dependencies:** `handle-subprojects-cache.py`, `sudo`, `rustup/cargo` (on CI image).
- **Integration role:** Foundational pre-step sourced by build/doc scripts to ensure reproducible environment.
- **Risks:** Recursive chown of project and ccache can be expensive; strict CI assertions can fail misconfigured runners; comments contain typos but logic is clear.
- **Study notes:** Cache copy is conditional only on `SUBPROJECTS_CACHE_DIR` presence, not strictly on CI.

## FILE: `sources/multimedia/gstreamer/ci/scripts/test.sh`
- **Purpose:** Run `gst-validate-launcher` test suites with CI-oriented defaults, collect logs/xUnit, and trigger media-info diff analysis on relevant failures.
- **Important symbols/configuration:** Args `builddir`, `tests`; env `FDO_CI_CONCURRENT`, `TIMEOUT_FACTOR` (default `2`), `EXTRA_VALIDATE_ARGS`, `FORCE_MEDIA_INFO_UPDATE`; sets `XDG_RUNTIME_DIR`, software rendering vars.
- **Dependencies:** `gst-env.py`, `gst-validate-launcher`, `python3 media-check-diff.py`, `grep`, system Vulkan llvmpipe JSON path.
- **Integration role:** Primary test execution harness for validate jobs and media-check tail node behavior.
- **Risks:** Runtime dir temp cleanup is implicit (not explicit); hardcoded Vulkan ICD path may vary by distro/image; conditional media check tied to node index logic.
- **Study notes:** Captures test return code without immediate exit, enabling post-failure artifact/report generation.

