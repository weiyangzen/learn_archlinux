# Research: sources/graphics/vulkan-validation-layers/.github/workflows/sdk_android_build.yml

Source group: `group-021994-a17d0f2fb24b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/.github/workflows/reuse-compliance.yml`

**Purpose**
- Minimal CI gate to enforce REUSE licensing compliance on every `push` and `pull_request`.

**Important symbols/configuration**
- Workflow name: `REUSE Compliance Check`.
- Trigger: `on: [push, pull_request]`.
- Permissions: `contents: read` (least-privilege for repo read).
- Single job `reuse-compliance-check` on `ubuntu-latest`.
- Uses `actions/checkout@v6` then `fsfe/reuse-action@v6`.

**Dependencies**
- GitHub-hosted Ubuntu runner.
- External GitHub Actions: checkout + FSFE REUSE action.
- Repo must include SPDX/REUSE metadata expected by `reuse-action`.

**Integration role**
- Acts as a compliance gate independent from build/test jobs.
- Fits as a legal/licensing quality control layer in CI.

**Risks**
- `ubuntu-latest` can drift over time (runner image changes).
- External action major-version tags (`@v6`) are mutable across patch updates; behavior can change.
- No explicit caching/override config; failures may be opaque without deeper logs.

**Study notes**
- Good example of a dedicated compliance workflow with narrow permissions.
- If reproducibility is critical, consider pinning exact action SHAs and/or runner version.

---

## `sources/graphics/vulkan-validation-layers/.github/workflows/sdk_android_build.yml`

**Purpose**
- Release pipeline for Android Vulkan Validation Layer binaries when Vulkan SDK tags are pushed (`vulkan-sdk-*`), since SDK packaging does not include Android binaries.

**Important symbols/configuration**
- Trigger: `push.tags: vulkan-sdk-*`.
- Job `android`: matrix ABIs `armeabi-v7a`, `arm64-v8a`, `x86`, `x86_64`; runs `python scripts/android.py --config Release --app-abi ... --app-stl c++_static`; uploads per-ABI artifacts.
- Job `release`: depends on `android`; parses SDK version from `github.ref`; extracts NDK version from `$ANDROID_NDK`; creates GitHub release via `actions/create-release@v1`; stores release upload URL as artifact.
- Job `publish`: depends on `release`; matrix packs artifacts into both `tar.gz` and `zip`; uploads release assets via `actions/upload-release-asset@v1`.
- Uses broad `permissions: write-all` for release/publish jobs.

**Dependencies**
- Python 3.10.
- Repo script `scripts/android.py`.
- Android NDK env vars (`ANDROID_NDK` expected in `release`, likely `ANDROID_NDK_ROOT` elsewhere in ecosystem).
- Artifact handoff across jobs using `actions/upload-artifact@v7` and `download-artifact@v8`.
- Legacy GitHub release actions (`create-release`, `upload-release-asset`).

**Integration role**
- Connects CI build outputs to public release assets keyed to SDK tag versioning.
- Produces distributable Android binaries synchronized with Vulkan SDK source version.

**Risks**
- SDK version extraction uses `cut -d "-" -f 3`; brittle if tag format changes.
- NDK version extraction relies on `$ANDROID_NDK` being present and formatted `android-ndk-r*`.
- Uses older release actions (`@v1`) that may receive less maintenance.
- `write-all` permission is broader than least privilege.
- Multiple moving artifact names/patterns can break publish if naming conventions change.

**Study notes**
- Clear artifact choreography: build artifacts -> release URL artifact -> packaging matrix -> release upload.
- STL choice (`c++_static`) is intentionally aligned with middleware binary distribution constraints.

---

## `sources/graphics/vulkan-validation-layers/.github/workflows/vvl.yml`

**Purpose**
- Main multi-platform CI for Vulkan Validation Layers: formatting/codegen checks, sanitizer builds/tests, platform builds, upload artifacts from `main`, and final required-status aggregation.

**Important symbols/configuration**
- Concurrency control:
- `group: ${{ github.workflow }}-${{ github.head_ref || github.run_id }}`
- `cancel-in-progress: true` to avoid stale duplicate runs.
- Triggers: all pushes + PRs to `main`.
- Global env: `CMAKE_GENERATOR: Ninja`.
- `check_vvl` pre-gate:
- clang-format 22 install + format check script.
- codegen verification against checked-in generated sources.
- dependency subset optimization via `known_good.json` filtering.
- Linux jobs:
- `linux` uses ASan with `USE_CUSTOM_HASH_MAP` ON/OFF matrix.
- `linux-tsan` uses TSan with reduced test set for runtime cost.
- `linux-ubsan` debug UBSan via `-DVVL_ENABLE_UBSAN=ON`.
- `linux_back_compat` verifies minimum CMake 3.22.1 on Ubuntu 22.04.
- Platform/build coverage:
- `windows` and `windowsUpload`.
- `androidOnLinux`, `android`, `androidUpload`.
- `iOS` gated behind `androidOnLinux` success for cost control.
- `mingw` (Windows runner + bash).
- `chromium` GN integration checks for linux/android target args.
- Upload jobs gated to `refs/heads/main`.
- `all-tests-passed` collector job with `if: always()` checks required job results (`android`, `linux`, `windows`) and fails on failure/cancelled.

**Dependencies**
- Tooling/actions: checkout, setup-python, ccache-action, cache, get-cmake, MSVC env setup.
- System packages: `libwayland-dev`, `xorg-dev`, `xvfb` (Linux jobs).
- Repo scripts: `scripts/tests.py`, `scripts/check_code_format.py`, `scripts/update_deps.py`, `scripts/generate_source.py`, `scripts/gn/gn.py`.
- External toolchains: Android NDK, Apple toolchain (`nm`, `vtool`), MSVC, MinGW.
- CMake/CTest/Ninja ecosystem throughout.

**Integration role**
- Central quality gate for merges and cross-platform health.
- Enforces style/codegen consistency before expensive builds.
- Produces downloadable validation-layer binaries for Linux/Windows/Android from `main`.

**Risks**
- Heavy CI footprint; many jobs increase flake exposure and maintenance burden.
- `SKIP-CI` conditional can suppress many jobs; relies on collector design to still allow branch pass logic.
- Mixed runner versions (`ubuntu-latest`, `ubuntu-24.04`, `ubuntu-22.04`, `windows-latest`) can cause environment variability.
- Action version drift due to major tags rather than pinned SHAs.
- Collector job requires only subset of jobs; non-required jobs may regress without blocking merge.
- Some comments indicate temporary operational compromises (`chromium` note), which can hide integration regressions.

**Study notes**
- Strong example of staged CI architecture: cheap deterministic checks first, then broad platform matrix.
- Good use of explicit sanitizer jobs and profile-based test matrices.
- Artifact upload split from verification jobs keeps merge CI and distribution concerns partially decoupled.

