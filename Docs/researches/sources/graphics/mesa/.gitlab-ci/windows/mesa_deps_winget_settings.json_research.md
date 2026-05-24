# Research: sources/graphics/mesa/.gitlab-ci/windows/mesa_deps_winget_settings.json

Source group: `group-020568-c7b60d4d2f44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/.gitlab-ci/windows/Dockerfile_build`
- **Purpose:** Builds a Windows CI image layer for Mesa compile-time dependencies.
- **Important symbols/configuration:** `ARG base_image`; runs `mesa_deps_vulkan_sdk.ps1`, `mesa_deps_libva.ps1`, `mesa_deps_build.ps1`; copies `mesa_init_msvc.ps1`.
- **Dependencies:** PowerShell scripts in same directory; Docker Windows base image compatible with process isolation.
- **Integration role:** Sits after the MSVC/base tooling image and before actual Mesa build jobs.
- **Risks:** Script ordering is strict; image build depends on network availability and external package sources.
- **Study notes:** Comment indicates local build performance improves with `--isolation=process`.

### `sources/graphics/mesa/.gitlab-ci/windows/Dockerfile_msvc`
- **Purpose:** Builds the foundational Windows image with PowerShell 7, MSVC, winget, and common packages.
- **Important symbols/configuration:** Installs PowerShell via `aka.ms/install-powershell.ps1`; sets `SHELL` to `pwsh` with fatal errors; runs `mesa_deps_msvc.ps1`, `mesa_deps_winget.ps1`, `mesa_deps_packages.ps1`.
- **Dependencies:** Microsoft install endpoints, winget bootstrap path, Windows container base image.
- **Integration role:** Base layer consumed by `Dockerfile_build`/`Dockerfile_test`.
- **Risks:** Local build isolation constraints (`hyperv` vs `process`) are called out; package installs are fragile to network/installer behavior.
- **Study notes:** Includes explicit example build/run commands documenting operational constraints.

### `sources/graphics/mesa/.gitlab-ci/windows/Dockerfile_test`
- **Purpose:** Builds a Windows CI image containing runtime/test dependencies for Mesa validation.
- **Important symbols/configuration:** Runs Vulkan SDK, D3D, Rust, libva, piglit, deqp, and generic test dependency scripts.
- **Dependencies:** Prior base image and all test setup scripts.
- **Integration role:** Test execution environment for graphics conformance/regression jobs.
- **Risks:** Large dependency surface and multiple external downloads increase failure probability.
- **Study notes:** Reuses `mesa_init_msvc.ps1` for consistent toolchain environment.

### `sources/graphics/mesa/.gitlab-ci/windows/README.md`
- **Purpose:** Documents why Windows CI is custom and how container/build flow works.
- **Important symbols/configuration:** Describes `mesa_container.ps1` image resolution logic and `mesa_build.ps1` usage.
- **Dependencies:** Docker on Windows host (not Docker-in-Docker), PowerShell 7.
- **Integration role:** Operational guide for maintainers and local reproduction.
- **Risks:** No artifact capture is noted; Windows-specific tooling limits reuse of freedesktop templates.
- **Study notes:** Clarifies three-stage strategy: find user image, copy central image, else rebuild.

### `sources/graphics/mesa/.gitlab-ci/windows/deqp_runner_run.ps1`
- **Purpose:** Executes dEQP suite and emits CI-consumable outputs.
- **Important symbols/configuration:** Writes Vulkan ICD path to `HKLM:\SOFTWARE\Khronos\Vulkan\Drivers`; uses `DEQP_FRACTION`, `FDO_CI_CONCURRENT`, `DZN_DEBUG=warp`; generates JUnit via `deqp-runner junit`.
- **Dependencies:** `deqp-runner`, built dEQP assets under `_install`, `testlog-to-xml.exe`.
- **Integration role:** Main dEQP runtime entrypoint in Windows CI test stage.
- **Risks:** Requires elevated registry write; hardcoded paths; exits on suite failure.
- **Study notes:** Cleans shader cache and copies stylesheet assets for artifact browsing.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_build.ps1`
- **Purpose:** Configures, builds, tests, and stages Mesa plus CI helper scripts.
- **Important symbols/configuration:** Meson options enable LLVM, D3D12/Dozen-related stacks, VA/mediafoundation features, tests, `-Dwerror=true`; uses `EXTRA_MESON_ARGS`.
- **Dependencies:** MSVC dev shell (`mesa_init_msvc.ps1`), Meson/Ninja/Python, prebuilt deps in `C:\mesa-deps`.
- **Integration role:** Core compile job inside prepared container.
- **Risks:** Highly strict build (`werror`), hardcoded parallelism (`meson test --num-processes 32`), extensive feature matrix can regress from dep drift.
- **Study notes:** Copies run/check scripts and CI `.txt/.toml` test configs into `_install`.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_container.ps1`
- **Purpose:** Implements “container-if-not-exists” behavior with Docker on Windows.
- **Important symbols/configuration:** Inputs are registry and image args; tries pull user image, then central image copy/tag/push, else `docker build --no-cache`.
- **Dependencies:** Docker CLI and `windows-docker.conf`; registry credentials.
- **Integration role:** Base image lifecycle manager for CI.
- **Risks:** Credential/registry failures halt pipeline; `--no-cache` rebuild path is expensive.
- **Study notes:** Explicit logout paths reduce lingering auth state.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_deps_build.ps1`
- **Purpose:** Builds source-based dependency stack (DirectX-Headers, zlib, LLVM/Clang/libclc, SPIRV tools).
- **Important symbols/configuration:** Pins versions/tags; installs into `C:\mesa-deps`; forces static CRT (`MultiThreaded`/`-Db_vscrt=mt`); uses `VULKAN_SDK_VERSION` for SPIRV repos.
- **Dependencies:** Git, Meson, Ninja, CMake, MSVC toolchain, network access.
- **Integration role:** Supplies core compiler/runtime libraries required by Mesa Windows build.
- **Risks:** Heavy compile time; multiple git/network points; SourceForge/SSL quirks handled elsewhere; partial cleanup could leave state.
- **Study notes:** Includes symlink cleanup helper to avoid Windows deletion issues.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_deps_d3d.ps1`
- **Purpose:** Installs D3D runtime pieces used for D3D12/Dozen-related testing.
- **Important symbols/configuration:** Downloads Agility SDK `1.619.1`, WARP `1.0.11`, DXC release zip; copies DXC DLLs into `C:\Windows\System32`; enables Developer Mode registry key.
- **Dependencies:** NuGet/GitHub downloads; admin permissions.
- **Integration role:** Prepares D3D user-mode runtime artifacts consumed by piglit/dEQP/vainfo runs.
- **Risks:** System-wide DLL placement and registry edits are invasive; version mismatch can break tests.
- **Study notes:** Header comment notes changing this file requires updating CI image tags.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_deps_libva.ps1`
- **Purpose:** Builds and installs libva and libva-utils for Windows VA-on-D3D testing.
- **Important symbols/configuration:** Checks out `2.21.0` for both repos; installs to `C:\mesa-deps`; pkg-config path explicitly set for libva-utils.
- **Dependencies:** MSVC shell, git, Meson/Ninja.
- **Integration role:** Provides `vainfo` and VA runtime binaries used by `vainfo_run.ps1`.
- **Risks:** Uses floating clone then checkout (window for upstream mutation before checkout); builddir assumptions.
- **Study notes:** Performs symlink/deps cleanup to keep image size down.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_deps_msvc.ps1`
- **Purpose:** Installs Visual Studio 2022 build tools/components needed by Mesa CI.
- **Important symbols/configuration:** Downloads `vs_buildtools.exe`; installs specific VC/SDK components including ASAN, LLVM/Clang, Win10/Win11 SDKs.
- **Dependencies:** Microsoft installer endpoints; admin privileges.
- **Integration role:** Establishes compiler/linker/debug toolchain baseline.
- **Risks:** Large installer surface can fail transiently; component IDs can deprecate.
- **Study notes:** Explicit `--installPath C:\BuildTools` aligns with fallback logic in `mesa_init_msvc.ps1`.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_deps_packages.ps1`
- **Purpose:** Installs OS capabilities, winget packages, and Python build dependencies.
- **Important symbols/configuration:** Refreshes root cert store; retries DirectX tools via `DISM`; winget installs pinned versions (WDK, Python 3.13, Ninja, CMake, Git, win_flex_bison, pkg-config-lite); sets PATH; enables long paths.
- **Dependencies:** Windows Update service, winget bootstrap, pip.
- **Integration role:** Supplies general-purpose tools required across build and test scripts.
- **Risks:** High external dependency count; PATH mutation complexity; direct cert import and DISM behavior vary across images.
- **Study notes:** Includes win_flex symlink workaround and global git `core.autocrlf=false`.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_deps_rust.ps1`
- **Purpose:** Installs Rust toolchain via rustup.
- **Important symbols/configuration:** Downloads `rustup-init.exe` for `x86_64-pc-windows-msvc`; runs non-interactive `-y`.
- **Dependencies:** Rust static distribution endpoint; admin context.
- **Integration role:** Enables Rust-based tools/dependencies (e.g., `deqp-runner` install path in deqp script).
- **Risks:** Unpinned rustup payload can drift; network dependency.
- **Study notes:** File header flags CI image tag update requirement when changed.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_deps_test.ps1`
- **Purpose:** Fetches fixed revision of `spirv-samples` for SPIR-V to DXIL checks.
- **Important symbols/configuration:** Initializes local repo and fetches commit `36372636...`; strips `.git` afterwards.
- **Dependencies:** Git and GitHub access.
- **Integration role:** Provides test corpus consumed by `spirv2dxil_check.ps1`.
- **Risks:** Single pinned commit availability required; minimal validation beyond fetch success.
- **Study notes:** Keeps source lightweight with shallow fetch.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_deps_test_deqp.ps1`
- **Purpose:** Builds Vulkan/GL CTS (dEQP), stages mustpass data, and installs deqp-runner.
- **Important symbols/configuration:** Pins VK-GL-CTS commit `d48899f...`; runs `fetch_sources.py --insecure`; builds with CMake/Ninja; creates `mustpass/vk-main.txt`; installs `deqp-runner` tag `v0.16.1`; hard-links Agility/WARP DLLs.
- **Dependencies:** Git, Python, CMake/Ninja, cargo, preinstalled D3D binaries.
- **Integration role:** Produces test executables and metadata for `deqp_runner_run.ps1`.
- **Risks:** `--insecure` source fetch, cargo/git availability, cleanup pattern removes files by regex and may be brittle.
- **Study notes:** Uses hard links instead of copies for runtime DLL placement.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_deps_test_piglit.ps1`
- **Purpose:** Builds Waffle and Piglit, then injects D3D runtime DLLs for execution.
- **Important symbols/configuration:** Pins Waffle commit `950a1f...` and Piglit commit `814046...`; downloads `glext.h`; Piglit CMake uses Waffle static install and custom include paths.
- **Dependencies:** GitLab/GitHub sources, Meson/Ninja/CMake, preinstalled D3D artifacts.
- **Integration role:** Produces Piglit suite used by `piglit_run.ps1`.
- **Risks:** External header download without pin hash; cleanup by name pattern may remove unintended paths.
- **Study notes:** Hard-link strategy mirrors dEQP packaging pattern.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_deps_vulkan_sdk.ps1`
- **Purpose:** Installs a pinned Vulkan SDK/runtime.
- **Important symbols/configuration:** `VULKAN_SDK_VERSION=1.4.304.0`; persists machine env var; runs LunarG installer with silent args `--am --al -c in`.
- **Dependencies:** LunarG download endpoint; admin privileges.
- **Integration role:** Provides Vulkan toolchain bits (`spirv-as`, headers/libs) and version anchor used by other scripts.
- **Risks:** Installer URL/version coupling; machine-level env mutation.
- **Study notes:** Header warns image tags must be updated when version changes.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_deps_winget.ps1`
- **Purpose:** Bootstraps winget in Windows container context where it is not preconfigured.
- **Important symbols/configuration:** Installs VC redistributable; pulls `getwinget` bundle; extracts `winget.exe` + DLLs to `C:\winget-cli`; updates user PATH.
- **Dependencies:** Microsoft download endpoints and archive extraction.
- **Integration role:** Prerequisite step enabling later package installs in `mesa_deps_packages.ps1`.
- **Risks:** Manual unpack process is brittle to package layout changes; PATH precedence issues.
- **Study notes:** Script references known winget issue for containerized setup.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_deps_winget_settings.json`
- **Purpose:** Provides winget settings override.
- **Important symbols/configuration:** `installBehavior.archiveExtractionMethod = "tar"`.
- **Dependencies:** Consumed by winget settings path under ContainerAdministrator profile.
- **Integration role:** Stabilizes package extraction behavior in CI image.
- **Risks:** Schema/setting compatibility may change with winget versions.
- **Study notes:** Tiny but important for deterministic installs.

### `sources/graphics/mesa/.gitlab-ci/windows/mesa_init_msvc.ps1`
- **Purpose:** Enters a configured Visual Studio developer shell for x64 builds.
- **Important symbols/configuration:** `vswhere.exe` lookup with fallback `C:\BuildTools`; imports `Microsoft.VisualStudio.DevShell.dll`; default `-vcvars_ver=14`; `Enter-VsDevShell` with `-arch=x64 -host_arch=amd64`.
- **Dependencies:** Visual Studio installation and DevShell module.
- **Integration role:** Shared bootstrap included by most compile scripts.
- **Risks:** Assumes vswhere path exists; vcvars version argument semantics can differ by VS updates.
- **Study notes:** Embedded comments map VC toolset versions to VS generations.

### `sources/graphics/mesa/.gitlab-ci/windows/piglit_run.ps1`
- **Purpose:** Runs Piglit through deqp-runner with CI suites/baselines.
- **Important symbols/configuration:** Sets `PIGLIT_NO_FAST_SKIP=1`, `PIGLIT_SPIRV_AS_BINARY`; copies Mesa-built `opengl32.dll` and `libgallium_wgl.dll` into `C:\Piglit\bin`; supports `FDO_CI_CONCURRENT`.
- **Dependencies:** `_install` artifacts, Piglit binaries, deqp-runner.
- **Integration role:** Functional graphics regression execution stage.
- **Risks:** Hardcoded `C:\Piglit\bin` target and expected env vars (`PIGLIT_SUITE/SKIPS/BASELINE/FLAKES`).
- **Study notes:** Delegates pass/fail to deqp-runner exit code.

### `sources/graphics/mesa/.gitlab-ci/windows/spirv2dxil_check.ps1`
- **Purpose:** Validates `spirv2dxil` behavior against a corpus of `.spvasm` shaders.
- **Important symbols/configuration:** Maps execution modes to stages (`Fragment/Vertex/GLCompute`); assembles via Vulkan SDK `spirv-as`; runs `_install\bin\spirv2dxil.exe`; sanitizes diagnostics for stable output.
- **Dependencies:** `C:\spirv-samples\spvasm`, Vulkan SDK tools, built `spirv2dxil`.
- **Integration role:** Produces deterministic textual results consumed by diff-based gate script.
- **Risks:** Only first entry-point match is handled; regex parsing assumptions on shader text.
- **Study notes:** Emits `Pass/Fail/Skip` lines structured for reference comparison.

### `sources/graphics/mesa/.gitlab-ci/windows/spirv2dxil_run.ps1`
- **Purpose:** Gates CI by comparing current `spirv2dxil` results to a checked-in reference.
- **Important symbols/configuration:** Executes `_install\spirv2dxil_check.ps1`, writes `spirv2dxil_results.txt`, compares with `_install\spirv2dxil_reference.txt` via `Compare-Object`.
- **Dependencies:** Check script and reference output file.
- **Integration role:** Regression detector for translator behavior drift.
- **Risks:** Any intended output format change fails CI until reference is updated.
- **Study notes:** Explicitly fails if either reference or result is empty.

### `sources/graphics/mesa/.gitlab-ci/windows/vainfo_run.ps1`
- **Purpose:** Deploys VA runtime/test dependencies and validates VA entrypoint support, with and without Application Verifier.
- **Important symbols/configuration:** Functions `Deploy-Dependencies` and `Check-VAInfo-Entrypoint`; sets `LIBVA_DRIVER_NAME=vaon12`, `LIBVA_DRIVERS_PATH`; checks `VAEntrypointVideoProc`; toggles `appverif.exe` and exports logs.
- **Dependencies:** Built Mesa VA driver in `_install\bin`, `C:\mesa-deps` binaries, Application Verifier tooling.
- **Integration role:** Runtime smoke/leak check for VA-on-D3D12 path in CI.
- **Risks:** Uses `Invoke-Expression` command strings; verifier setup/logging can be environment-sensitive.
- **Study notes:** Diagnostic fallback runs verbose `vainfo -a` commands on failure.

