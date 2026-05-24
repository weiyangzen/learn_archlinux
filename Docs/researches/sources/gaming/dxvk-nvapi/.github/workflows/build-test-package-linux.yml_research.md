# Research: sources/gaming/dxvk-nvapi/.github/workflows/build-test-package-linux.yml

Source group: `group-017769-ad7daa173b0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk-nvapi/.github/workflows/build-llvm.yml`
**Purpose**
Builds `dxvk-nvapi` in Linux containerized CI using LLVM toolchain, targeting Windows (x86/x64) plus vkreflex layer packaging artifacts.

**Important symbols / config**
- Triggered on `push` to `master`, tags `v*`, PRs to `master`, and manual dispatch.
- Job runs in `docker.io/archlinux/archlinux:base`.
- Installs build deps via `pacman`: `clang`, `lld`, `llvm`, `meson`, `ninja`, `curl`, `jq`, `git`.
- Fetches latest `xwin` release dynamically from GitHub API, then splats SDK+MSVCRT into `./winsysroot`.
- Normalizes Windows SDK directory case (`Include`/`Lib`) for downstream tooling compatibility.
- Builds:
  - 32-bit: `--cross-file ./build-win32-llvm.txt`
  - 64-bit: `--cross-file ./build-win64-llvm.txt -Denable_tests=true`
  - Layer: meson options for relative manifest/library paths (`absolute_library_path=false`, `library_path_prefix=./`, `manifest_install_dir=.`)
- Uploads `install/bin/*` as artifact `dxvk-nvapi-llvm`.

**Dependencies**
- External: `xwin` release API/assets, Arch package repos, GitHub Actions marketplace actions.
- Internal: Meson cross files, `layer/` project, install layout assumptions.

**Integration role**
Provides a Linux-hosted LLVM-based Windows build path distinct from Proton/MSVC jobs; likely validates cross-toolchain portability and emits distributable binaries/layer assets.

**Risks**
- Uses floating container tag (`archlinux:base`) and latest `xwin` release: reproducibility drift.
- `actions/checkout@v6` and `upload-artifact@v7` are version-tag based, not commit-pinned.
- SDK case-fix logic assumes specific extracted layout.
- Network dependence for live release lookup can fail CI intermittently.

**Study notes**
- Compare outputs against Proton/MSVC workflows to identify ABI/runtime differences.
- Inspect `build-win32-llvm.txt`/`build-win64-llvm.txt` for CRT/SDK path wiring and linker behavior.

---

### `sources/gaming/dxvk-nvapi/.github/workflows/build-proton.yml`
**Purpose**
Builds project with Proton SDK container, likely representing a Steam/Proton-aligned build environment.

**Important symbols / config**
- Same trigger pattern as other workflows (`master`, `v*`, PR, manual).
- Container: `registry.gitlab.steamos.cloud/proton/steamrt4/sdk:latest`.
- Container option `--user 1001` aligns with GitHub runner UID.
- Single build step: `./package-release.sh master build --enable-tests`.

**Dependencies**
- Proton SDK image availability from GitLab registry.
- `package-release.sh` script contract and submodules checkout.
- Meson/Ninja/toolchain preinstalled in SDK image.

**Integration role**
Serves as canonical “Proton SDK” build lane; likely closest to target runtime ecosystem for Linux/Proton users.

**Risks**
- `sdk:latest` is floating and can introduce silent toolchain/environment changes.
- No explicit test execution in workflow despite `--enable-tests` build flag.
- No artifact upload here; CI signal is pass/fail build only.

**Study notes**
- Review `package-release.sh` to confirm what “master build” entails and whether tests are compiled only.
- Contrast with Linux MinGW workflow, which actually runs tests under Wine.

---

### `sources/gaming/dxvk-nvapi/.github/workflows/build-test-package-linux.yml`
**Purpose**
End-to-end Linux CI lane: lint, build, run tests (Wine), and package tarball for MinGW cross-compiled outputs.

**Important symbols / config**
- Dynamic versioning:
  - Non-tag: `${branch}-${shortsha}` via `GITHUB_REF`/`GITHUB_SHA`.
  - Tag: `git describe --always --tags --dirty=+`.
- Uses `Joshua-Ashton/arch-mingw-github-action` pinned by commit SHA for lint/build/test environment.
- Lint setup: Meson with `./build-win64.txt`, target `clang-format-check`.
- Build/tests:
  - `./package-release.sh "${VERSION}" build --enable-tests`
  - Sets isolated Wine prefix and `WINEDEBUG=-all`.
  - Executes unit-test subsets for `nvapi64-tests.exe` and `nvofapi64-tests.exe`.
- Always prints test logs when present (`if: success() || failure()`).
- Packages build dir into `dxvk-nvapi-${VERSION}.tar.gz`, uploads artifact.

**Dependencies**
- Internal scripts: `package-release.sh`, Meson files (`build-win64.txt`), expected output tree.
- External action runner image/tooling via pinned third-party action.
- Wine runtime in action environment.

**Integration role**
Primary Linux validation + packaging pipeline; produces versioned tarball and enforces code format/tests.

**Risks**
- Version derivation differs between tags and non-tags; downstream consumers must handle both forms.
- Only x64 tests shown; no x86 test execution in this workflow.
- `checkout@v6` and `upload-artifact@v7` are not commit-pinned.
- Test logs are conditional on file existence; missing logs may hide early failures.

**Study notes**
- Check whether `package-release.sh` also builds x86 artifacts and whether they are validated elsewhere.
- Confirm artifact naming expectations for release automation.

---

### `sources/gaming/dxvk-nvapi/.github/workflows/build-test-windows.yml`
**Purpose**
Native Windows CI lane using MSVC/Visual Studio: builds x86/x64, runs x64 tests, builds vkreflex layer, uploads binaries/tests.

**Important symbols / config**
- Runner: `windows-2022`.
- Installs Meson via `pip`.
- Detects Visual Studio installation dynamically using `Get-VSSetupInstance`, stores `VSDEVCMD` in env.
- For each architecture, invokes `VsDevCmd.bat`, imports resulting env vars into PowerShell process, then Meson+MSBuild:
  - x86: `build-msvc-x86 -Denable_tests=true`
  - x64: `build-msvc-x64 -Denable_tests=true`
- Executes x64 unit tests directly:
  - `nvapi64-tests.exe [@unit-tests]`
  - `nvofapi64-tests.exe [@unit-tests]`
- Layer build adds Meson definitions for relative manifest/library path behavior and `/Zc:preprocessor`.
- Uploads layer JSON/DLLs, src DLLs, and test EXEs as artifact `dxvk-nvapi-msvc`.

**Dependencies**
- Visual Studio workload `Microsoft.VisualStudio.Workload.NativeDesktop`.
- PowerShell VSSetup module availability on runner.
- Meson support for `vs2022` backend and project Meson definitions.

**Integration role**
Provides authoritative native MSVC compatibility/build validation and generates Windows artifacts including layer components.

**Risks**
- x86 binaries are built but not tested in this workflow.
- Uses action tags (`checkout@v6`, `upload-artifact@v7`) rather than immutable SHAs.
- Environment import from `VsDevCmd` is complex; subtle quoting/env parsing failures can break builds.

**Study notes**
- Compare layer build flags here with LLVM workflow to ensure consistent runtime manifest behavior.
- Validate whether test EXEs in uploaded artifact are intended for downstream smoke/regression pipelines.

