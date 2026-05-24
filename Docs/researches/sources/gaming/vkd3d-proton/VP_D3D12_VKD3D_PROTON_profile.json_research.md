# Research: sources/gaming/vkd3d-proton/VP_D3D12_VKD3D_PROTON_profile.json

Source group: `group-018297-8463ed69b93d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/.git`
- **Purpose**: Git submodule pointer file; maps this directory to its real Git metadata location.
- **Important symbols/config**: `gitdir: ../../../.git/modules/sources/gaming/vkd3d-proton`.
- **Dependencies**: Parent repo must have submodule metadata initialized.
- **Integration role**: Makes `sources/gaming/vkd3d-proton` behave as a nested Git working tree.
- **Risks**: Broken/relocated parent `.git/modules/...` path will make Git commands fail here.
- **Study notes**: Confirms this source is vendored as a submodule, not a standalone clone.

## FILE: `sources/gaming/vkd3d-proton/.gitignore`
- **Purpose**: Ignore local build artifacts, release tarballs, extracted release folders, and generated profile data.
- **Important symbols/config**: `build*`, `vkd3d-proton-*.tar.zst`, `vkd3d-proton-*`, `/profiles/vulkan`, `/profiles/profile-test`.
- **Dependencies**: Naming conventions of build/release scripts.
- **Integration role**: Keeps repo clean for development and release packaging workflows.
- **Risks**: Broad patterns like `vkd3d-proton-*` could hide unexpected files if similarly named.
- **Study notes**: Aligns with `package-release.sh` output names.

## FILE: `sources/gaming/vkd3d-proton/.gitmodules`
- **Purpose**: Declares required submodules.
- **Important symbols/config**:
  - `subprojects/dxil-spirv`
  - `khronos/Vulkan-Headers`
  - `khronos/SPIRV-Headers`
- **Dependencies**: Git submodule fetch; external upstream repos.
- **Integration role**: Supplies shader translation backend and Vulkan/SPIR-V headers used in builds.
- **Risks**: Submodule drift/uninitialized submodules break compilation.
- **Study notes**: README’s recursive clone requirement is directly justified by this file.

## FILE: `sources/gaming/vkd3d-proton/.mailmap`
- **Purpose**: Canonicalizes contributor identities in Git history.
- **Important symbols/config**: Name/email mappings for specific contributors.
- **Dependencies**: Git tooling using mailmap (`shortlog`, `blame`, etc.).
- **Integration role**: Improves attribution consistency.
- **Risks**: Incomplete mappings can still fragment stats.
- **Study notes**: Lightweight hygiene; no runtime/build impact.

## FILE: `sources/gaming/vkd3d-proton/AUTHORS`
- **Purpose**: Human-readable contributor list.
- **Important symbols/config**: Plain list of project contributors.
- **Dependencies**: Referenced by licensing/copyright docs.
- **Integration role**: Attribution and legal provenance.
- **Risks**: Manual list can become stale if not maintained.
- **Study notes**: Works with `COPYING` statement that points to this file for full author list.

## FILE: `sources/gaming/vkd3d-proton/CHANGELOG.md`
- **Purpose**: Release history and technical evolution log (2.0 → 3.0.1 in shown content).
- **Important symbols/config**:
  - Version markers (`3.0.1`, `3.0`, …).
  - Recurrent knobs/features: `VKD3D_CONFIG`, DXR modes, shader model exposure, queue/swapchain behavior, workarounds.
- **Dependencies**: Tracks Vulkan extensions, Mesa/NVIDIA driver behavior, Proton/DXVK interoperability.
- **Integration role**: Primary compatibility/perf/regression context for developers and packagers.
- **Risks**:
  - Heavy workaround load implies behavior may vary across driver/game versions.
  - Some features marked experimental/emulated; correctness/perf tradeoffs are explicit.
- **Study notes**:
  - Strong pattern: aggressive modern Vulkan adoption, game-specific mitigation, and fast deprecation of legacy paths.
  - Useful for mapping env vars/workarounds to concrete game issues.

## FILE: `sources/gaming/vkd3d-proton/COPYING`
- **Purpose**: Project-level license notice summary.
- **Important symbols/config**: LGPL `2.1 or later`, warranty disclaimer, FSF contact.
- **Dependencies**: Full legal terms in `LICENSE`; contributor list in `AUTHORS`.
- **Integration role**: Concise legal header shipped with source/distributions.
- **Risks**: Redistribution compliance required; not a substitute for full license text.
- **Study notes**: Confirms this is LGPL library-oriented licensing.

## FILE: `sources/gaming/vkd3d-proton/LICENSE`
- **Purpose**: Full GNU LGPL v2.1 legal text.
- **Important symbols/config**: Sections on modification, linking, redistribution, source/object obligations, warranty disclaimer.
- **Dependencies**: Must accompany distributed binaries/source under terms.
- **Integration role**: Authoritative legal basis for use/distribution.
- **Risks**: Non-compliant linking/distribution practices can create legal exposure.
- **Study notes**: Key operational impact is around relinkability/object availability when distributing linked executables.

## FILE: `sources/gaming/vkd3d-proton/README.md`
- **Purpose**: Main technical/operator documentation.
- **Important symbols/config**:
  - Driver baseline: Vulkan 1.3 + descriptor indexing scale + `VK_EXT_robustness2` + `VK_KHR_push_descriptor`.
  - Build methods: `package-release.sh`, Meson cross/native flows, aarch64 containerized cross-build.
  - Runtime env vars: `VKD3D_CONFIG`, debug/shader/test controls, shader cache paths, profiling/debugging controls.
- **Dependencies**: Meson, glslang, mingw-w64, Wine/`widl`, DXVK (for DXGI), Vulkan driver feature set.
- **Integration role**: Canonical entrypoint for building, deploying, and debugging vkd3d-proton.
- **Risks**:
  - Many debug/perf toggles are unstable API (“might be changed or removed”).
  - Misusing overrides/workarounds can hide or alter bugs.
- **Study notes**:
  - Distinguishes intended deployment (Win32 DLL replacement) vs native Linux dev use.
  - Rich advanced debugging path (descriptor QA, breadcrumbs, shader override/logging).

## FILE: `sources/gaming/vkd3d-proton/VP_D3D12_VKD3D_PROTON_profile.json`
- **Purpose**: Vulkan Profiles definition encoding D3D12 feature-level capability baselines/optimal targets for vkd3d-proton.
- **Important symbols/config**:
  - Capability blocks: `baseline_features`, `fl_12_2_features`, `shader_model_66/67`, `optimal_performance`, vendor optionals (`optional_amd`, `optional_nv`).
  - Profiles: `VP_D3D12_FL_11_0_baseline` through `VP_D3D12_maximum_{radv,nv}`.
  - Quantitative limits: e.g., update-after-bind descriptor counts at `1000000`.
- **Dependencies**: Khronos Vulkan profile schema; Vulkan extension/feature/property names; vendor IDs.
- **Integration role**: Machine-readable requirements/targets for feature gating, validation, and expectation-setting across GPU stacks.
- **Risks**:
  - API version pinned (`1.3.204`) and revision history (2023–2024) may lag latest ecosystem.
  - “TODO: missing sampler feedback” noted for FL12.2 profiles.
- **Study notes**:
  - Encodes both minimum viability and “optimal” performance tracks.
  - Clear split between cross-vendor baseline and vendor-specific optimization surfaces.

## FILE: `sources/gaming/vkd3d-proton/build-widl.txt`
- **Purpose**: Meson cross-file fragment for `widl` fallback binary.
- **Important symbols/config**: `widl-mingw-tools-fallback = 'x86_64-w64-mingw32-widl'`.
- **Dependencies**: mingw-w64 tooling availability.
- **Integration role**: Ensures IDL header generation can work when plain `widl` is absent.
- **Risks**: Tool name/path mismatch on distro variants.
- **Study notes**: Complements `meson.build` fallback probe logic (`widl`, `widl-stable`, fallback).

## FILE: `sources/gaming/vkd3d-proton/build-win32.txt`
- **Purpose**: Meson cross-compilation config for 32-bit Windows target.
- **Important symbols/config**:
  - Binaries: `i686-w64-mingw32-{gcc,g++,ar,strip,widl}`.
  - `[host_machine]`: `system=windows`, `cpu_family=x86`.
  - `needs_exe_wrapper = true`.
- **Dependencies**: 32-bit MinGW cross-toolchain.
- **Integration role**: Produces x86 DLL artifacts (`d3d12.dll`, `d3d12core.dll`) for Wine/Windows use.
- **Risks**: Missing multilib/cross tools cause build failures.
- **Study notes**: Mirrors 64-bit config structure for dual-arch release packaging.

## FILE: `sources/gaming/vkd3d-proton/build-win64.txt`
- **Purpose**: Meson cross-compilation config for 64-bit Windows target.
- **Important symbols/config**:
  - Binaries: `x86_64-w64-mingw32-{gcc,g++,ar,strip,widl}`.
  - `[host_machine]`: `system=windows`, `cpu_family=x86_64`.
  - `needs_exe_wrapper = true`.
- **Dependencies**: 64-bit MinGW cross-toolchain.
- **Integration role**: Default path for producing x64 Windows DLLs.
- **Risks**: Toolchain version/ABI inconsistencies can affect produced binaries.
- **Study notes**: Used by `package-release.sh` `build_arch 64 --cross-file build-win64.txt`.

## FILE: `sources/gaming/vkd3d-proton/meson.build`
- **Purpose**: Central build orchestration for project configuration, feature flags, tool discovery, subprojects, and install outputs.
- **Important symbols/config**:
  - Project version `3.0.1`; C11/C++17.
  - Build options wired into preprocessor defines (`VKD3D_ENABLE_*`, trace/breadcrumb toggles).
  - Tool generators: `widl` for IDL headers, `glslang` for shader headers.
  - Subproject dependency: `dxil-spirv`.
  - Platform branches: Linux vs Windows libs, pkg-config generation, headers install.
  - Git-derived metadata via `vcs_tag` into `vkd3d_build.h` and `vkd3d_version.h`.
- **Dependencies**: Meson/Ninja, Git, submodules, compilers, Vulkan/SPIR-V headers, platform system libs.
- **Integration role**: Build graph root tying libraries/tests/demos/programs into consistent outputs.
- **Risks**:
  - Assumes working Git metadata for version stamping (fallback values otherwise).
  - Platform/compiler-specific link flag logic is intricate; portability regressions are possible.
- **Study notes**:
  - Trace→breadcrumbs coupling is intentional (`enable_breadcrumbs = enable_trace`).
  - x86-specific link and atomic handling reflects legacy/toolchain edge cases.

## FILE: `sources/gaming/vkd3d-proton/meson_options.txt`
- **Purpose**: Declares configurable build-time options consumed by `meson.build`.
- **Important symbols/config**:
  - Booleans: `enable_tests`, `enable_extras`, `enable_profiling`, `enable_renderdoc`, `enable_descriptor_qa`, `enable_extended_emulation`.
  - Combo: `enable_trace` with `false|true|auto` (default `auto`).
- **Dependencies**: Meson option parsing.
- **Integration role**: Feature gating for debug/perf/dev workflows without patching build files.
- **Risks**: Enabling heavy debug options can significantly alter runtime behavior/performance.
- **Study notes**: Default profile is conservative (mostly disabled), suitable for release builds.

## FILE: `sources/gaming/vkd3d-proton/package-release.sh`
- **Purpose**: Release build automation for dual-arch (or native) builds and optional tarball packaging.
- **Important symbols/config**:
  - CLI: `version destdir [--native] [--no-package] [--dev-build] [--debug]`.
  - Build dirs/artifact names: `vkd3d-proton-$VERSION`, `.tar.zst`.
  - `build_arch` wrapper around Meson setup + `ninja install`.
  - `--dev-build` keeps build dirs and disables strip/package.
- **Dependencies**: Bash, Meson, Ninja, cross/native toolchains, tar with zstd support.
- **Integration role**: Standardizes local/release artifact production and directory layout.
- **Risks**:
  - Refuses pre-existing build directory; reruns need cleanup/new version tag.
  - Native 32-bit build expects multilib env (`CC="gcc -m32"` etc).
- **Study notes**: Packaging script also copies installer helper (`setup_vkd3d_proton.sh`) for end-user deployment.

## FILE: `sources/gaming/vkd3d-proton/setup_vkd3d_proton.sh`
- **Purpose**: Installs/uninstalls `d3d12.dll` and `d3d12core.dll` into Wine prefix system dirs and sets/removes DLL overrides.
- **Important symbols/config**:
  - Actions: `install|uninstall`.
  - Optional `--symlink` mode.
  - Detects Wine binary (`wine`/`wine64`), validates prefix, resolves system paths via `winepath`.
  - Backup/restore scheme: `.old` / `.old_none`.
- **Dependencies**: Wine tools (`wine`, `wineboot`, `reg`, `cmd`, `winepath`), writable prefix.
- **Integration role**: Bridges built artifacts into runnable Wine environment with override activation.
- **Risks**:
  - Interactive prompt when multiple Wine installs are detected (not CI-friendly).
  - Incorrect prefix or interrupted run can leave mixed DLL/override state.
- **Study notes**: Handles both pure win32 and wow64 prefixes; preserves previous DLLs for rollback.

## FILE: `sources/gaming/vkd3d-proton/vkd3d_build.h.in`
- **Purpose**: Template for generated build identifier header.
- **Important symbols/config**: `static const uint64_t vkd3d_build = 0x@VCS_TAG@;`.
- **Dependencies**: Meson `vcs_tag()` and Git describe command in `meson.build`.
- **Integration role**: Embeds build fingerprint (commit-ish) into binaries/logging.
- **Risks**: Non-Git builds rely on fallback tag (`12345678`), reducing traceability.
- **Study notes**: Numeric hex form is compact and easy to compare in diagnostics.

## FILE: `sources/gaming/vkd3d-proton/vkd3d_version.h.in`
- **Purpose**: Template for generated human-readable version string header.
- **Important symbols/config**: `static const char vkd3d_version[] = "@VCS_TAG@";`.
- **Dependencies**: Meson `vcs_tag()` using tagged `git describe`.
- **Integration role**: Runtime/reporting version stamp tied to tags/dirty state.
- **Risks**: Fallback (`300001`) can mask exact source provenance outside Git context.
- **Study notes**: Complements numeric `vkd3d_build` for both stable tag and dev-state reporting.

