# Research: sources/base-system/lvm2/nix/default.nix

Source group: `group-003856-6a851bd96475`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/lvm2/nix/README`

- **Purpose**: High-level description of LVM2’s Nix-based CI/test integration for VM-matrix builds.
- **Important symbols/configuration**:
  - Mentions two workflows: Hydra CI matrix and local reproduction via `build.sh`.
  - Points to `default.nix` as the source of configuration coverage.
- **Dependencies**:
  - Nix/Nixpkgs ecosystem.
  - Hydra instance for automated post-push validation.
- **Integration role**:
  - Serves as operator-facing entry note tying together `build.sh` and `default.nix`.
  - Documents expected parity between CI scenarios and local runs.
- **Risks**:
  - Document is incomplete (`TODO`), so operational details are missing.
  - External URLs may be stale; onboarding depends on tribal knowledge.
- **Study notes**:
  - Treat as orientation only; use `build.sh` and `default.nix` as authoritative behavior sources.

### FILE: `sources/base-system/lvm2/nix/build.sh`

- **Purpose**: Snapshot current git tree into a tarball and invoke `nix-build` on `nix/` with that snapshot.
- **Important symbols/configuration**:
  - `set -ex`: fail-fast + command echo.
  - Recreates `lvm-snapshot/` from `git ls-tree -r HEAD --name-only`.
  - Calls:
    - `--arg lvm2Src "$(pwd)/lvm-snapshot.tar.gz"`
    - `--arg lvm2Nix $(pwd)`
    - `-A "$@"` to select target attribute(s) (jobs in `default.nix`).
- **Dependencies**:
  - `git`, `tar`, `xargs`, shell utils, and `nix-build`.
  - Requires repo at a valid `HEAD`.
- **Integration role**:
  - Local entrypoint to reproduce Hydra-like matrix jobs from a clean source snapshot.
- **Risks**:
  - Uses `cp` on paths from `git ls-tree`; unusual filenames could be fragile.
  - Removes local artifacts (`result`, snapshots) unconditionally.
  - `-A "$@"` behavior depends on correct attr names from `default.nix`.
- **Study notes**:
  - Snapshotting via git tree excludes untracked files; this improves reproducibility but can hide local changes not committed.

### FILE: `sources/base-system/lvm2/nix/default.nix`

- **Purpose**: Full Nix job graph for LVM2 source tarball creation, RPM builds across distro/arch images, and VM-based test execution across test flavours.
- **Important symbols/configuration**:
  - **Top-level args**: `lvm2Src` (required), `nixpkgs`, `release`, repodata inputs (`rawhide*`, `fc*_*_updates`), test filtering (`T`), env injection (`ENV`), `timeout`, and `overrides`.
  - **Core constructors**:
    - `mkTarball profiling`: prepares release-style source tarballs, patches spec/version/changelog.
    - `mkBuild`: builds RPMs in VM image; publishes RPM/SRPM artifacts for Hydra.
    - `runTest`: guest-side install + `lvm2-testsuite` execution with watchdog/heartbeat handling.
    - `mkTest`: aggregates 6 flavours: `ndev-*` and `udev-*` with `vanilla/lvmetad/cluster`.
  - **Matrix assembly**:
    - `distros` defines Fedora/CentOS/rawhide sources and update overlays.
    - `install_rpms` defines per-distro dependency sets.
    - `configs` defines arch/image combinations.
    - `rpms`, `tests`, `jobs` derive final build/test attributes.
  - **Extensibility**:
    - `overrides` hook can inject/replace `install_rpms`, `distros`, `configs`.
- **Dependencies**:
  - Nixpkgs VM/build tooling (`vmTools`, `releaseTools`, `stdenv`).
  - QEMU (`qemu-img`, VM run command), kernel/initramfs generation from RPM distros.
  - External repo metadata and package mirrors (`centos_url`, `fedora_url`, updates).
  - Guest runtime tools (`rpm`, udev/systemd bits, lcov RPM, lvm2-testsuite).
- **Integration role**:
  - Central orchestration layer feeding Hydra jobset and local `nix-build -A <job>`.
  - Connects source tarball -> RPM build artifacts -> per-image/flavour test results with failure signaling (`$out/nix-support/failed`).
- **Risks**:
  - Heavy reliance on legacy distro versions/mirrors and hardcoded checksums; breakage likely as mirrors/metadata evolve.
  - Fetches `lcov` over plain HTTP archive URL.
  - Watchdog logic may kill long-running but valid tests if journal/heartbeat patterns are atypical.
  - Large combinatorial matrix can be slow/costly and brittle.
  - Guest-side assumptions (`udevd` path probing, package names, kernel modules) are distro-version sensitive.
- **Study notes**:
  - Start from `jobs` output to understand callable attributes.
  - Trace `wrapper -> mkBuild/mkTest -> vm/distros/install_rpms` for end-to-end flow.
  - For focused debugging, use `T` (single test filter) and `ENV` for targeted in-guest behavior changes.

