# Research: sources/gaming/dxvk/VP_DXVK_requirements.json

Source group: `group-017765-1c02f8abc794`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk/.git`
- **Purpose:** Declares this directory as a Git submodule working tree, pointing to its real Git metadata.
- **Important symbols/configuration:** `gitdir: ../../../.git/modules/sources/gaming/dxvk`.
- **Dependencies:** Parent repository must have submodule metadata initialized under `.git/modules/...`.
- **Integration role:** Ensures DXVK is tracked as a nested repo in the larger monorepo/research tree.
- **Risks:** Broken relative path or incomplete submodule init will make Git operations in this folder fail.
- **Study notes:** Treat DXVK history/branches independently from the parent repo’s root history.

## FILE: `sources/gaming/dxvk/.gitmodules`
- **Purpose:** Defines DXVK’s own nested submodules used for headers and shader/toolchain components.
- **Important symbols/configuration:** Submodules for `include/native/directx`, `include/vulkan`, `include/spirv`, `subprojects/libdisplay-info` (`branch = windows`), and `subprojects/dxbc-spirv`.
- **Dependencies:** Git + network access to GitHub repos; exact branches/HEADs controlled by recorded submodule commits.
- **Integration role:** Supplies external APIs and helper projects needed at build time.
- **Risks:** Upstream changes, branch drift (`libdisplay-info` windows branch), or uninitialized submodules can break builds/reproducibility.
- **Study notes:** `git clone --recursive` is mandatory for reliable local setup.

## FILE: `sources/gaming/dxvk/LICENSE`
- **Purpose:** License grant and redistribution conditions for DXVK.
- **Important symbols/configuration:** zlib/libpng license terms; named copyright holders.
- **Dependencies:** None technically; legal dependency for distribution/compliance.
- **Integration role:** Enables broad reuse (including commercial) with attribution/non-misrepresentation constraints.
- **Risks:** Downstream packaging that removes/edits notice violates terms.
- **Study notes:** Permissive license simplifies embedding in larger compatibility stacks.

## FILE: `sources/gaming/dxvk/README.md`
- **Purpose:** Primary operational/build/documentation entrypoint.
- **Important symbols/configuration:** Installation steps into Wine prefix, DLL override list, key env vars (`DXVK_HUD`, `DXVK_LOG_*`, `DXVK_FILTER_DEVICE_*`, `DXVK_CONFIG`, etc.), native-vs-Wine notes.
- **Dependencies:** Wine (>=10.0), Meson (>=0.58), MinGW-w64 (>=10.0), glslang, Vulkan-capable drivers.
- **Integration role:** Defines expected deployment flows for release tarballs and development builds; links wiki/releases/artifacts.
- **Risks:** Many debug/workaround options can mask bugs or destabilize multiplayer anti-cheat contexts; driver recency is critical.
- **Study notes:** HUD/log/device-filter/debug sections are high-value for triage workflows; native backend requires explicit `DXVK_WSI_DRIVER`.

## FILE: `sources/gaming/dxvk/RELEASE`
- **Purpose:** Single-source release version marker.
- **Important symbols/configuration:** `2.7.1`.
- **Dependencies:** Packaging/build scripts and metadata likely consume this value manually or conventionally.
- **Integration role:** Aligns release naming with artifacts/tarball paths.
- **Risks:** Version skew if `RELEASE`, `meson.build` version, and VCS tag diverge.
- **Study notes:** Cross-check with `project(... version : '2.7.1')` and generated `version.h`.

## FILE: `sources/gaming/dxvk/VP_DXVK_requirements.json`
- **Purpose:** Vulkan Profile definition for DXVK feature/extension requirements (baseline + optional + API-level targets).
- **Important symbols/configuration:** Capability groups (`dxvk_common_required`, `d3d9_baseline`, `d3d11_level12_0`, etc.); profiles like `VP_DXVK_d3d11_level_11_1_optimal`; schema `profiles-0.8.1`; history revisions through `2025-03-24`.
- **Dependencies:** Khronos Vulkan Profiles schema/tooling; Vulkan driver feature/extension support.
- **Integration role:** Formalizes hardware/driver capability expectations for D3D9/10/11 translation paths and feature levels.
- **Risks:** Required extension creep can reduce compatibility on older drivers; optional paths increase behavior matrix complexity.
- **Study notes:** Good artifact for compatibility gating and CI/device qualification; compare profile sets to runtime capability negotiation logic.

## FILE: `sources/gaming/dxvk/build-win32.txt`
- **Purpose:** Meson cross file for 32-bit Windows target builds.
- **Important symbols/configuration:** Toolchain binaries prefixed `i686-w64-mingw32-*`; host machine `cpu_family='x86'`; `needs_exe_wrapper=true`.
- **Dependencies:** Installed MinGW-w64 32-bit cross toolchain.
- **Integration role:** Used by packaging/manual build scripts to generate x86 DLLs.
- **Risks:** Wrong compiler alternative (e.g., non-posix threading variants) can produce build/runtime issues.
- **Study notes:** Minimal, deterministic cross-target descriptor; pairs with `package-release.sh`.

## FILE: `sources/gaming/dxvk/build-win64.txt`
- **Purpose:** Meson cross file for 64-bit Windows target builds.
- **Important symbols/configuration:** `x86_64-w64-mingw32-*` toolchain; host `cpu_family='x86_64'`; `needs_exe_wrapper=true`.
- **Dependencies:** Installed MinGW-w64 64-bit cross toolchain.
- **Integration role:** Produces x64 DLL set for Wine `system32` deployment.
- **Risks:** Toolchain mismatch/incompatibility leads to ABI/runtime issues.
- **Study notes:** Symmetric with win32 file; both are consumed by release script.

## FILE: `sources/gaming/dxvk/buildenv.h.in`
- **Purpose:** Template for embedding build environment metadata into compiled artifacts.
- **Important symbols/configuration:** `DXVK_TARGET`, `DXVK_COMPILER`, `DXVK_COMPILER_VERSION`.
- **Dependencies:** Meson `configure_file` substitutions from `meson.build`.
- **Integration role:** Supports diagnostics/reproducibility by exposing compiler/target identity at runtime/logging.
- **Risks:** If generation is bypassed, metadata may be stale/missing.
- **Study notes:** Useful when comparing user bug reports across distro/toolchain variants.

## FILE: `sources/gaming/dxvk/dxvk.conf`
- **Purpose:** Comprehensive configuration reference for runtime behavior overrides/workarounds.
- **Important symbols/configuration:** Large matrix of `dxgi.*`, `d3d11.*`, `d3d9.*`, `d3d8.*`, and `dxvk.*` toggles (latency, barriers, descriptor models, memory, GPU spoofing, mode filtering, HDR, etc.).
- **Dependencies:** Runtime parser + corresponding implementation paths in DXVK modules; some options depend on specific Vulkan extensions/drivers.
- **Integration role:** Primary per-title/per-user tuning and compatibility shim surface.
- **Risks:** Many flags are explicitly debug/unsafe and can cause rendering regressions, instability, or misleading bug reports.
- **Study notes:** Keep defaults unless targeting a known game issue; options with “please do not report issues” are intentionally out-of-support paths.

## FILE: `sources/gaming/dxvk/meson.build`
- **Purpose:** Core build orchestration for Windows DLLs and DXVK Native variants.
- **Important symbols/configuration:** Project version `2.7.1`; C++17; compiler/link arg policy; platform split (`windows` vs native); subproject `dxbc-spirv`; fallback `libdisplay-info`; shader header generation via `glslang`; generated `version.h` (`git describe`) and `buildenv.h`.
- **Dependencies:** Meson/Ninja, C/C++ compilers, glslang, Vulkan/SPIRV headers, subprojects, optionally SDL2/SDL3/GLFW for native.
- **Integration role:** Central integration point wiring external deps, compile defs (`DXVK_WSI_*`), resource generation, and `src/` build.
- **Risks:** Mixed fallback/system dependency resolution can cause subtle ABI/version differences; platform conditionals widen test matrix.
- **Study notes:** Non-Windows build path is explicitly “DXVK Native”; Windows path includes MinGW/MSVC-specific alignment/debug behavior.

## FILE: `sources/gaming/dxvk/meson_options.txt`
- **Purpose:** Declares user-configurable Meson build options.
- **Important symbols/configuration:** API toggles (`enable_dxgi`, `enable_d3d8/9/10/11`), `build_id`, native WSI features (`native_glfw`, `native_sdl2`, `native_sdl3`).
- **Dependencies:** Consumed by `meson.build` and downstream Meson invocations.
- **Integration role:** Controls feature surface and artifact composition in CI/packaging/dev builds.
- **Risks:** Disabling APIs can break expected DLL dependency chains documented in README.
- **Study notes:** WSI options are feature-typed (`auto`), enabling adaptive native backend selection.

## FILE: `sources/gaming/dxvk/package-native.sh`
- **Purpose:** Automates building/packaging DXVK Native (Linux-hosted, non-Wine) 32/64-bit outputs.
- **Important symbols/configuration:** CLI flags `--no-package`, `--dev-build`, `--build-id`, `--64-only`, `--32-only`; per-arch `meson setup` with `CC/CXX -m32/-m64`; fallback-for `libdisplay-info`; output tar `dxvk-native-<ver>.tar.gz`.
- **Dependencies:** Bash, Meson, Ninja, native compilers with multilib support, project deps.
- **Integration role:** Reproducible release-like packaging path for native consumers/ports.
- **Risks:** Multilib toolchain gaps (`-m32`) are common failure point; destructive cleanup if directory names collide.
- **Study notes:** `--dev-build` preserves build dirs for incremental `ninja install`.

## FILE: `sources/gaming/dxvk/package-release.sh`
- **Purpose:** Automates standard DXVK Windows DLL release packaging for Wine usage.
- **Important symbols/configuration:** Uses `build-win32/64` cross files; exports `WINEARCH`/`WINEPREFIX` per arch; installs to `x32`/`x64`; prunes non-DLL artifacts unless dev build.
- **Dependencies:** Bash, Meson, Ninja, MinGW cross compilers, Wine environment, cross files.
- **Integration role:** Canonical builder for release tarballs `dxvk-<ver>.tar.gz`.
- **Risks:** Existing output dir aborts run; partial arch builds can confuse downstream install steps; reliance on Wine/MinGW setup quality.
- **Study notes:** Encodes the release artifact layout that README installation instructions expect.

## FILE: `sources/gaming/dxvk/version.h.in`
- **Purpose:** Template for compile-time DXVK version string macro.
- **Important symbols/configuration:** `#define DXVK_VERSION "@VCS_TAG@"`.
- **Dependencies:** Meson `vcs_tag(...)` invoking `git describe --dirty=+`.
- **Integration role:** Embeds source provenance/version for HUD/logging/support diagnostics.
- **Risks:** Non-Git or shallow/exported source trees may yield degraded or missing tag fidelity.
- **Study notes:** Complements static `RELEASE`/Meson version with dynamic VCS state (`dirty` marker).

