# Research: sources/gaming/dxvk/.github/workflows/test-build-windows.yml

Source group: `group-017789-edb07cc0a045`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk/.github/workflows/artifacts.yml`

- **Purpose:** CI packaging workflow that builds DXVK release artifacts for two targets (`mingw-w64` Windows binaries and Steam Runtime native tarball), then merges uploaded artifacts into one combined artifact set.
- **Important symbols/config:**
  - Trigger: `on: [push, pull_request, workflow_dispatch]`.
  - Jobs: `artifacts-mingw-w64`, `artifacts-steamrt-sniper`, `merge-artifacts`.
  - Shared versioning pattern: `VERSION_NAME="${GITHUB_REF##*/}-${GITHUB_SHA##*/}"` written to `GITHUB_ENV`.
  - Upload names:
    - `dxvk-win-${{ env.VERSION_NAME }}`
    - `dxvk-native-${{ env.VERSION_NAME }}`
    - merged: `dxvk-${{ env.VERSION_NAME }}`
  - Merge behavior: `actions/upload-artifact/merge@v4` with `pattern: dxvk*` and `delete-merged: true`.
- **Dependencies:**
  - GitHub Actions: `actions/checkout@v4`, `actions/upload-artifact@v4`, `actions/upload-artifact/merge@v4`.
  - Third-party actions: `Joshua-Ashton/gcc-problem-matcher@v3`, `Joshua-Ashton/arch-mingw-github-action@v8`.
  - Build scripts in repo: `./package-release.sh`, `./package-native.sh`.
  - Containerized native build image: `registry.gitlab.steamos.cloud/steamrt/sniper/sdk:beta`.
- **Integration role:** Produces distributable outputs used by downstream release/testing/manual download flows; `merge-artifacts` depends on both build jobs via `needs`.
- **Risks/fragility:**
  - Uses floating refs/tags and a `:beta` container tag, so toolchain behavior may change over time.
  - `pattern: dxvk*` could unintentionally merge unrelated artifacts if naming overlaps.
  - Version name uses branch/tag basename + short SHA suffix pattern logic; collisions are unlikely but possible in edge branch naming.
- **Study notes:**
  - Verify expected output paths from packaging scripts (`build/dxvk-*`) match upload paths exactly.
  - Check whether merged artifact naming aligns with release automation conventions elsewhere in repo.

## `sources/gaming/dxvk/.github/workflows/test-build-windows.yml`

- **Purpose:** Windows CI build-validation workflow for MSVC targets (x86 and x64), then uploads compiled `.dll`/`.pdb` outputs as artifacts.
- **Important symbols/config:**
  - Trigger: `on: [push, pull_request, workflow_dispatch]`.
  - Single job: `build-set-windows` on `windows-latest`.
  - Tool setup:
    - Downloads `glslangValidator.exe` and appends working dir to `GITHUB_PATH`.
    - Installs Meson via `pip install meson`.
    - Detects Visual Studio path and exports `VSDEVCMD`.
  - SDK header bootstrap: downloads `d3d8.h`, `d3d8types.h`, `d3d8caps.h` into `include/`.
  - Builds:
    - `meson --backend vs2022 build-msvc-x86` + `msbuild -m ...`
    - `meson --backend vs2022 build-msvc-x64` + `msbuild -m ...`
  - Artifact name: `dxvk-${{ env.VERSION_NAME }}-msvc-output`.
- **Dependencies:**
  - `actions/checkout@v4`, `actions/upload-artifact@v4`.
  - Runner-provided PowerShell modules/cmdlets (`Get-VSSetupInstance`, `Select-VSSetupInstance`).
  - External raw GitHub-hosted binaries/headers (no pinned commit/checksum in workflow).
- **Integration role:** Acts as a build-health gate for native Windows/MSVC compilation, complementing packaging workflows that focus on release artifacts.
- **Risks/fragility:**
  - Supply-chain and reproducibility risk from downloading executable/header files from moving `main`/repo HEAD URLs.
  - `windows-latest` image drift can break VS discovery or tool compatibility.
  - Pipeline verifies compile/link but does not run tests in this file.
- **Study notes:**
  - Confirm whether fetched D3D8 headers should be vendored or pinned by commit for stability.
  - Check Meson project expectations for `include/` header injection and whether CI matches developer setup.


