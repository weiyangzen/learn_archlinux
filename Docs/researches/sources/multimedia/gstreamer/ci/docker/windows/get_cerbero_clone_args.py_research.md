# Research: sources/multimedia/gstreamer/ci/docker/windows/get_cerbero_clone_args.py

Source group: `group-023698-a681d8b9640a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/ci/docker/windows/.dockerignore`
- **Purpose:** Excludes `build_image.ps1` from Docker build context.
- **Important symbols/config:** Single ignore entry: `build_image.ps1`.
- **Dependencies:** Docker context filtering behavior.
- **Integration role:** Keeps local helper script out of image build input, reducing context size and accidental cache invalidation.
- **Risks:** If Dockerfile ever needs this script, build will fail until ignore rule is adjusted.
- **Study notes:** Confirms `build_image.ps1` is host-side orchestration, not in-image setup.

## `sources/multimedia/gstreamer/ci/docker/windows/Dockerfile`
- **Purpose:** Builds a Windows Server 2022 CI image for GStreamer/Cerbero builds (MSVC + MSYS2/UCRT + Python/Meson + installer toolchains + Rust).
- **Important symbols/config:** `ErrorActionPreference=Stop`, `ProgressPreference=SilentlyContinue`, `SHELL` set to PowerShell; build args `DEFAULT_BRANCH`, `CI_PROJECT_NAMESPACE`, `CI_COMMIT_REF_NAME`; `CI=true`; pinned tools (`meson==1.9.0`, `setuptools==80.10.2`, `rust 1.89.0` via script).
- **Dependencies:** Microsoft base image; Visual Studio Build Tools installer/channel; Chocolatey packages (`cmake`, `git`, `git-lfs`, `7zip`, `python3`, `msys2`, `innosetup`); WiX MSI; MSYS2 `pacman`; Python/pip; GitLab Python API library; helper scripts copied from this directory.
- **Integration role:** Produces the canonical Windows CI runtime and prewarms caches (GStreamer subprojects, Cerbero sources/bootstrap artifacts) to speed downstream jobs.
- **Risks:** Heavy external URL dependency; version drift and URL rot; long build time; Windows-specific installer fragility; security/supply-chain exposure from unauthenticated downloads and broad package installs; cert-store modification side effects.
- **Study notes:** The image intentionally pre-fetches both MinGW and Visual Studio Cerbero dependencies and then wipes selected VS build artifacts to retain cache value while reducing residue.

## `sources/multimedia/gstreamer/ci/docker/windows/Install.cmd`
- **Purpose:** Wrapper to run installers and normalize VS installer reboot code handling.
- **Important symbols/config:** Treats exit code `3010` as success; on other nonzero codes runs `collect.exe` to zip diagnostics (`C:\vslogs.zip` or `%CI_PROJECT_PATH%\vslogs.zip`).
- **Dependencies:** `collect.exe` staged at `C:\TEMP`; `CI_PROJECT_PATH` env var optional.
- **Integration role:** Used by Dockerfile to install Visual Studio Build Tools robustly in non-rebootable container context.
- **Risks:** Assumes `collect.exe` exists; logging path behavior depends on `CI_PROJECT_PATH` semantics on Windows.
- **Study notes:** Adopted from Microsoft template; key behavior is converting reboot-required failure into CI-successful install step.

## `sources/multimedia/gstreamer/ci/docker/windows/build_image.ps1`
- **Purpose:** Local/manual script to build and tag the Windows CI image.
- **Important symbols/config:** Sets `DEFAULT_BRANCH=main`, `VERSION=test`, tag format `registry.freedesktop.org/gstreamer/gst-ci/amd64/windows:$VERSION-$DEFAULT_BRANCH`; uses `docker build --isolation=hyperv -m 12g`.
- **Dependencies:** Docker engine with Windows Hyper-V isolation support.
- **Integration role:** Developer/operator helper for building the image outside pipeline automation.
- **Risks:** Hardcoded defaults can produce unexpected tags; requires significant host resources; path assumes execution context where `./docker/windows/` exists.
- **Study notes:** Excluded by `.dockerignore`, reinforcing its host-only role.

## `sources/multimedia/gstreamer/ci/docker/windows/container.ps1`
- **Purpose:** Implements “build container if missing” flow for Windows CI using Docker directly.
- **Important symbols/config:** Positional args for registry creds/image refs/dockerfile; checks user image, then central image, then rebuilds with `$DOCKER_BUILD_ARGS --no-cache`.
- **Dependencies:** Docker CLI; registry availability; `windows-docker.conf`.
- **Integration role:** CI-side image promotion/reuse logic to avoid unnecessary rebuilds and copy central image into user namespace when possible.
- **Risks:** Uses password on CLI (`-p`); behavior depends on pull permissions and tag correctness; no-cache rebuild is expensive; limited retry/error handling.
- **Study notes:** Prioritizes cache reuse at registry level before local build, matching freedesktop CI patterns.

## `sources/multimedia/gstreamer/ci/docker/windows/get_cerbero_clone_args.py`
- **Purpose:** Chooses Cerbero clone source/branch dynamically based on CI branch namespace.
- **Important symbols/config:** Defaults to `-b main https://gitlab.freedesktop.org/gstreamer/cerbero`; if non-default branch and matching branch exists in `$CI_PROJECT_NAMESPACE/cerbero`, switches there.
- **Dependencies:** `python-gitlab`; env vars `DEFAULT_BRANCH`, `CI_COMMIT_REF_NAME`, `CI_PROJECT_NAMESPACE`; GitLab API access.
- **Integration role:** Enables branch-aligned Cerbero testing for forks while avoiding stale user upstream by default.
- **Risks:** Requires network/API availability; swallows `GitlabGetError` silently, which can hide auth/permission issues and fall back unexpectedly.
- **Study notes:** Output is plain clone args string consumed by shell script, not JSON.

## `sources/multimedia/gstreamer/ci/docker/windows/install_rust.ps1`
- **Purpose:** Installs pinned Rust toolchain in image.
- **Important symbols/config:** TLS1.2 enforced; `rust_version='1.89.0'`; downloads `rustup-init.exe` from `https://win.rustup.rs/x86_64`; installs with `--profile minimal`.
- **Dependencies:** Internet access to rustup endpoint; executable install in container.
- **Integration role:** Supplies Rust for components requiring Cargo/Rust during GStreamer ecosystem builds.
- **Risks:** External bootstrap binary trust and availability; pin may age vs ecosystem requirements.
- **Study notes:** Keeps install minimal to reduce image weight/time.

## `sources/multimedia/gstreamer/ci/docker/windows/prepare_cerbero_env.sh`
- **Purpose:** Prepares and prefetches Cerbero environment and package sources inside image.
- **Important symbols/config:** Uses `py -3 C:/get_cerbero_clone_args.py`; writes `localconf.cbc` with `local_sources`, `home_dir`, `vs_install_path`, `vs_install_version`; runs `fetch-bootstrap`, `fetch-package` (MinGW and Visual Studio), offline bootstrap fixup, then `wipe --build-tools`.
- **Dependencies:** Git, Python launcher (`py`), Cerbero scripts, MSYS2 shell environment.
- **Integration role:** Warms dependency caches for both toolchain variants and normalizes MSYS2/Cerbero state for later CI jobs.
- **Risks:** Network-heavy and time-consuming; assumes Cerbero command compatibility; aggressive cleanup (`rm -rf .../cargo-vendor`) may impact workflows if assumptions change.
- **Study notes:** Explicitly removes local config at end, so downstream jobs are expected to regenerate runtime config as needed.

## `sources/multimedia/gstreamer/ci/docker/windows/prepare_gst_env.ps1`
- **Purpose:** Prepares GStreamer source/subproject cache and works around Windows Python certificate issues.
- **Important symbols/config:** Installs `certifi`, converts PEM to PFX via MSYS2 `openssl`, imports into LocalMachine Root store; clones GStreamer from either `gstreamer` namespace or `$CI_PROJECT_NAMESPACE` for non-default branch; runs `meson subprojects download`; builds cache with `handle-subprojects-cache.py --build --cache-dir /subprojects`.
- **Dependencies:** Python/pip/certifi; MSYS2 OpenSSL; Git; Meson; GStreamer CI helper script.
- **Integration role:** Preloads subproject sources into shared cache layer to speed later builds and reduce network variability.
- **Risks:** Modifies system trust store; branch/namespace logic relies on env correctness; removal of cloned repo at end assumes cache creation succeeded.
- **Study notes:** Script directly documents the historical Windows schannel/Python SSL workaround motivation.

## `sources/multimedia/gstreamer/ci/docker/windows/upgrade_msys2.ps1`
- **Purpose:** Forces full MSYS2 system upgrade during image build, retrying until successful.
- **Important symbols/config:** Infinite loop around `pacman -Syuu --noconfirm`; `ErrorActionPreference='Continue'`; retries on failure with status message.
- **Dependencies:** `C:\msys64\msys2_shell.cmd`; pacman mirrors/network.
- **Integration role:** Stabilizes package base early so later MSYS2 installs/commands are less likely to fail mid-pipeline.
- **Risks:** Potentially unbounded loop if persistent failure; reproducibility impact from rolling updates.
- **Study notes:** Designed for known MSYS2 behavior where first upgrade may require process restart/retry.

