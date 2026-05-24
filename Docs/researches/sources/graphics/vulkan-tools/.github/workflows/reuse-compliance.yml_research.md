# Research: sources/graphics/vulkan-tools/.github/workflows/reuse-compliance.yml

Source group: `group-021957-1c0e8b6bb40b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-tools/.github/workflows/reuse-compliance.yml`

**Purpose**
- Runs a license/compliance gate using REUSE tooling on every `push` and `pull_request`.

**Important symbols/config**
- Workflow name: `REUSE Compliance Check`.
- Trigger: `on: [push, pull_request]`.
- Minimal permission scope: `contents: read`.
- Single job `reuse-compliance-check` with:
  - `actions/checkout@v6`
  - `fsfe/reuse-action@v6`

**Dependencies**
- GitHub Actions runners (`ubuntu-latest`).
- External actions: checkout and FSFE REUSE action.

**Integration role**
- Repository policy/quality control step for SPDX and licensing hygiene, separate from build/test CI.
- Likely intended as a fast, always-on compliance signal for all contributions.

**Risks**
- Uses floating major tags (`@v6`) rather than immutable SHAs (supply-chain/reproducibility tradeoff).
- `ubuntu-latest` can shift over time and subtly change behavior.

**Study notes**
- Good example of least-privilege `permissions`.
- If auditing CI hardening, compare with other workflows for action pinning consistency.

---

### `sources/graphics/vulkan-tools/.github/workflows/tools.yml`

**Purpose**
- Main multi-platform CI for Vulkan tools: codegen verification, build/test/install across Linux/Windows/macOS/Android/MinGW, plus Chromium/GN script check.

**Important symbols/config**
- Triggers:
  - `push` (all branches)
  - `pull_request` only when target branch is `main`
- Concurrency:
  - Group key: `${{ github.workflow }}-${{ github.head_ref || github.run_id }}`
  - `cancel-in-progress: true` to avoid stale duplicate runs.
- Fork-vs-internal PR gate used on most jobs:
  - `if: github.event_name != 'pull_request' || head.repo.full_name != base.repo.full_name`
  - Effect: many heavy jobs skip same-repo PRs, run on push and fork PRs.
- Job graph highlights:
  - `codegen` runs dependency/source generation verification.
  - `tools_codegen` depends on `codegen`, builds `tools_codegen` target, then enforces clean tree via `git diff --exit-code`.
  - Platform jobs (`linux`, `windows`, `android`, `mingw`, `chromium`) depend on `tools_codegen`.
  - `mac` depends on `chromium` (explicit cost-control gate).
- Build/test config patterns:
  - CMake + Ninja everywhere.
  - `UPDATE_DEPS=ON`, `BUILD_TESTS=ON`, often `BUILD_WERROR=ON`.
  - Linux/mac enable ASan; Linux also applies `sysctl vm.mmap_rnd_bits=28` workaround for sanitizer/kernel issue.
  - `ccache` used on Linux/mac/MinGW.
  - Android matrix on `armeabi-v7a` and `arm64-v8a`.

**Dependencies**
- Actions: `actions/checkout`, `actions/setup-python`, `lukka/get-cmake`, `hendrikmuhs/ccache-action`, `ilammy/msvc-dev-cmd`.
- System packages (Linux): `libwayland-dev`, `xorg-dev`, `wayland-protocols`.
- Scripts/tooling: `scripts/update_deps.py`, `scripts/generate_source.py`, `scripts/gn/gn.py`, `pip install pyparsing`.
- Environment/toolchains: MSVC, MinGW, Android NDK (`$ANDROID_NDK_ROOT`), CMake/Ninja, ctest.

**Integration role**
- Acts as the central quality gate for portability and generated-source integrity.
- `tools_codegen` + `git diff --exit-code` ensures committed generated artifacts stay synchronized.
- `chromium`/`mac` sequencing reduces expensive macOS runtime unless upstream checks pass.

**Risks**
- Heavy reliance on `latest` runners/actions and unpinned third-party actions can affect reproducibility/supply-chain posture.
- Internal PR skip condition may reduce pre-merge coverage for same-repo PR events (coverage depends on push-trigger runs).
- Version asymmetry (e.g., pinned CMake only on Linux) can create platform-specific CI drift.
- ASan and platform package/toolchain variability may cause intermittent failures.
- Android assumes valid NDK environment on runner; fragile if image changes.

**Study notes**
- Understand why `codegen` and `tools_codegen` are split: lightweight verification first, then full generated-target check with clean-tree assertion.
- The PR gating expression is a key policy lever; verify if intended behavior matches contributor workflow.
- For CI hardening research, this file is a strong candidate for action SHA pinning and runner version stabilization.

