# Research: sources/gaming/vkd3d-proton/.github/workflows/test-build-windows.yml

Source group: `group-018299-be06e07898d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/.github/workflows/artifacts.yml`

- **Purpose:** CI packaging workflow that builds a release artifact and uploads it for each `push`, `pull_request`, and manual dispatch.
- **Important symbols/config:**
  - Job: `build-artifacts` on `ubuntu-24.04`.
  - `actions/checkout@v4` with `submodules: recursive`.
  - `Joshua-Ashton/arch-mingw-github-action@v8` runs:
    - `VERSION_NAME="${GITHUB_REF##*/}-${GITHUB_SHA##*/}"`
    - `./package-release.sh ${VERSION_NAME} build --no-package`
    - Exports `VERSION_NAME` to `$GITHUB_ENV`.
  - `actions/upload-artifact@v4` uploads `build/vkd3d-proton-${{ env.VERSION_NAME }}` with strict `if-no-files-found: error`.
- **Dependencies:** GitHub-hosted Ubuntu runner, submodule availability, `package-release.sh`, and the custom Arch/MinGW action environment.
- **Integration role:** Produces distributable build outputs consumable by downstream manual testing/release validation.
- **Risks:** Path/version naming must match package script output exactly; submodule or packaging script breakage causes hard failure; external action version pinning (`@v8`) still trusts upstream tag movement.
- **Study notes:** Verify how `package-release.sh` lays out `build/` and whether artifact naming should include tags vs branch names for traceability.

## `sources/gaming/vkd3d-proton/.github/workflows/test-build-linux.yml`

- **Purpose:** Linux-hosted matrix-style build validation across toolchains/architectures (MinGW cross and native GCC/Clang, x86/x64).
- **Important symbols/config:**
  - Job: `build-set-linux` on `ubuntu-24.04`, triggers on `push`/`pull_request`/manual.
  - Problem matcher: `Joshua-Ashton/gcc-problem-matcher@v3`.
  - All builds use `meson setup ... -Denable_tests=True -Denable_extras=True --buildtype release` then `ninja`.
  - MinGW builds use cross files: `build-win32.txt`, `build-win64.txt`.
  - Native x86 builds set `CC/CXX` with `-m32`, install `lib32-gcc-libs`, and adjust `PKG_CONFIG_PATH`.
  - Native GCC adds strict-ish format flags with selective suppressions (`-Wformat=2`, `-Wno-format-truncation`, `-Wno-format-nonliteral`).
- **Dependencies:** Meson/Ninja toolchain in Arch-MingW action container, valid cross files, 32-bit libs/package repos, project Meson definitions.
- **Integration role:** Early compatibility gate to catch compile/toolchain regressions before packaging or Windows-native CI.
- **Risks:** 32-bit dependency drift and pkg-config path fragility; warning suppressions may hide real formatting issues; no explicit test execution despite `enable_tests=True` (build-only signal).
- **Study notes:** Check whether CI should run test binaries, and whether duplicated setup steps could be refactored into a strategy matrix for maintainability.

## `sources/gaming/vkd3d-proton/.github/workflows/test-build-windows.yml`

- **Purpose:** Native Windows CI build validation for MSVC x86/x64 using Meson-generated VS2022 solutions.
- **Important symbols/config:**
  - Job: `build-set-windows` on `windows-2022`.
  - Checkout includes recursive submodules.
  - Bootstraps tools:
    - Installs Strawberry Perl via Chocolatey.
    - Downloads `glslangValidator.exe` into `C:\Strawberry\c\bin` and appends to `GITHUB_PATH`.
    - Installs Meson via `pip`.
  - Discovers VS install path via `Get-VSSetupInstance` and exports `VSDEVCMD`.
  - For each arch, runs `VsDevCmd.bat`, imports env vars into PowerShell session, then:
    - `meson setup ... --backend vs2022 build-msvc-{x86|x64}`
    - `msbuild -m .../vkd3d-proton.sln`.
- **Dependencies:** Visual Studio workload presence, PowerShell VS setup modules/cmdlets, network access for raw GitHub binary download, Meson/MSBuild.
- **Integration role:** Confirms project builds in official Windows/MSVC environment, complementing Linux-based cross/native checks.
- **Risks:** Pulling `glslangValidator.exe` from a raw URL is supply-chain sensitive and potentially brittle; implicit reliance on VSSetup cmdlets availability; no checksum/signature verification for downloaded binary.
- **Study notes:** Consider pinning/verifying downloaded tools and aligning tool bootstrap with a reproducible artifact source.

