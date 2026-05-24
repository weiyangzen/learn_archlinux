# Research: sources/graphics/vulkan-loader/.github/workflows/reuse-compliance.yml

Source group: `group-021900-d4097cea776c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/.github/workflows/build.yml`

**Purpose**
- Main CI build-and-test matrix for Vulkan Loader across Linux, Windows (MSVC/clang/MinGW), macOS, Apple cross-targets, Chromium GN path, and codegen verification.

**Important symbols/configuration**
- `concurrency.group: ${{ github.workflow }}-${{ github.head_ref || github.run_id }}` with `cancel-in-progress: true` to collapse redundant runs.
- `permissions: read-all` (broad read-only default).
- `codegen` job gates many jobs (`needs: codegen`) and runs:
  - `scripts/update_deps.py --dir ext --no-build`
  - `scripts/generate_source.py --verify ...`
- CMake flags repeatedly used: `BUILD_TESTS=ON`, `UPDATE_DEPS=ON`, `BUILD_WERROR=ON`.
- Sanitizer variants:
  - ASan: `LOADER_ENABLE_ADDRESS_SANITIZER=ON`
  - TSan: `LOADER_ENABLE_THREAD_SANITIZER=ON`
- Assembly toggles:
  - `USE_GAS=OFF/ON`
  - `USE_MASM=OFF`
- 32-bit coverage via `-m32` and `i386` packages.
- macOS universal binary checks via `vtool` for both `x86_64` and `arm64`.

**Dependencies**
- GitHub Actions: `actions/checkout@v6`, `actions/setup-python@v6`, `lukka/get-cmake@latest`, `ilammy/msvc-dev-cmd@v1`.
- System packages: `libwayland-dev`, `libxrandr-dev`, multilib/i386 packages, MSYS2 `uasm`.
- Build tools: CMake, Ninja/Xcode/VS generators, ctest.

**Integration role**
- Central quality gate for portability and regression detection across toolchains/architectures.
- Cost-aware chaining (`windows_*` depends on `linux-no-asm`; mac jobs depend on `windows_clang`) limits expensive runner usage until cheaper checks pass.
- Ensures generated sources/deps are consistent before heavy matrix execution.

**Risks**
- Large matrix can increase queue time and flaky-surface area.
- Several `@latest` action pins (e.g., `get-cmake`) reduce reproducibility vs commit SHA pinning.
- `mac-univeral` job name appears misspelled; harmless but can confuse maintainers/search.
- Test exclusions like `-E UnknownFunction` may hide specific failures by design.

**Study notes**
- This workflow encodes platform policy (what must compile/test where), not just build mechanics.
- Compare with CMake options in project files to understand why each variant exists (ASM/no-ASM, static loader, sanitizers, universal binaries).


## `sources/graphics/vulkan-loader/.github/workflows/codeql.yml`

**Purpose**
- Security/static analysis pipeline using GitHub CodeQL for `cpp` and `python`.

**Important symbols/configuration**
- Triggers: push/pull_request on `main`, plus weekly cron (`26 7 * * 1`).
- Tight permissions model at workflow level (`permissions: {}`), then job-level scoped rights including `security-events: write`.
- Matrix: `language: ['cpp', 'python']`.
- CodeQL actions are pinned to commit SHAs (`init`, `autobuild`, `analyze`) for supply-chain stability.
- `cpp` path performs explicit configure/build (`cmake ...`, `cmake --build`); `python` path uses `autobuild`.

**Dependencies**
- `github/codeql-action/*` actions.
- `actions/checkout` (pinned SHA) and `actions/setup-python@v6` for C++ path tooling support.
- Ubuntu packages for native build: `libwayland-dev`, `libxrandr-dev`.

**Integration role**
- Complements functional CI by adding vulnerability/error query analysis and uploading SARIF results to GitHub Security tab.

**Risks**
- `python` autobuild may provide limited value if Python content is mostly scripts without packaging/build metadata.
- `cpp` analysis quality depends on build completeness; only one release config/toolchain is analyzed.
- 360-minute timeout is high; protects completion but can consume runner time heavily on regressions.

**Study notes**
- Good example of least-privilege + pinned security tooling.
- If findings quality is noisy, next step is custom query packs/config (commented hints already present).


## `sources/graphics/vulkan-loader/.github/workflows/format.yml`

**Purpose**
- Enforces clang-format style compliance for C/C++ source headers/implementation files.

**Important symbols/configuration**
- Env:
  - `CLANG_FORMAT_VERSION: 16`
  - `CLANG_FORMAT_FILES: "*.c *.h *.cpp *.hpp"`
- Iterates tracked files via `git ls-files -- ${CLANG_FORMAT_FILES}`.
- Runs `clang-format-16 -i --Werror` and then `git diff --exit-code`.

**Dependencies**
- `actions/checkout@v6`.
- Runner must provide `clang-format-16` binary (assumed on `ubuntu-latest` image).

**Integration role**
- Fast formatting gate on push/PR to prevent style drift before deeper CI stages.

**Risks**
- Uses in-place formatting (`-i`) during CI; correctness relies on final `git diff --exit-code` check.
- If `clang-format-16` disappears/changes on runner image, workflow fails until tool is installed/pinned explicitly.

**Study notes**
- This is a pure check workflow (no auto-commit), so local developer tooling alignment is important to avoid CI churn.


## `sources/graphics/vulkan-loader/.github/workflows/reuse-compliance.yml`

**Purpose**
- Runs REUSE license-compliance validation for source licensing metadata.

**Important symbols/configuration**
- Minimal trigger: `[push, pull_request]`.
- Minimal permission: `contents: read`.
- Single job invoking `fsfe/reuse-action@v6`.

**Dependencies**
- `actions/checkout@v6`.
- `fsfe/reuse-action@v6` (external compliance action).

**Integration role**
- Legal/compliance gate ensuring SPDX headers and licensing metadata satisfy REUSE expectations.

**Risks**
- Version tag (`@v6`) not SHA-pinned; potential behavior drift over time.
- Compliance signal quality depends on repository-wide SPDX hygiene, not just changed files.

**Study notes**
- This workflow is intentionally small; policy is delegated to REUSE tool defaults.
- Pair with repository `LICENSE`/SPDX conventions when investigating failures.

