# Research: sources/gaming/mangohud/subprojects/vulkan-utility-libraries.wrap

Source group: `group-017909-f400745d1ace`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/mangohud/subprojects/cmocka.wrap`
- **Purpose:** Meson wrap definition to fetch `cmocka` as a git subproject.
- **Important symbols/config:** `[wrap-git]`, `url`, pinned `revision = 59dc...ce24c`, `depth = 1`, `branch = master`.
- **Dependencies/integration:** Supplies source checkout only; no `[provide]` alias is declared here, so dependency exposure is likely handled in the subproject’s own Meson files.
- **Integration role:** Supports reproducible test-library fetch via commit pin while keeping clone small.
- **Risks:** Relies on live git access; shallow clone + branch metadata can be fragile if hosting/history changes; no fallback archive URL in this file.
- **Study notes:** Trace where `dependency('cmocka', fallback: ...)` is requested to confirm actual test-path usage.

### `sources/gaming/mangohud/subprojects/imgui.wrap`
- **Purpose:** WrapDB-style archive fetch for ImGui (`v1.91.6`).
- **Important symbols/config:** `[wrap-file]`, `directory = imgui-1.91.6`, tarball URL, SHA-256 `source_hash`, `patch_directory = imgui-1.91.6`; `[provide] imgui = imgui_dep`.
- **Dependencies/integration:** Exposes Meson dependency name `imgui` mapped to `imgui_dep`.
- **Integration role:** Pins a specific ImGui release and allows local patch overlay directory.
- **Risks:** Patch directory must stay aligned with upstream layout/version; hash mismatch breaks bootstrap.
- **Study notes:** Inspect patch directory contents to see API/compile-option changes applied on top of upstream ImGui.

### `sources/gaming/mangohud/subprojects/implot.wrap`
- **Purpose:** Fetch ImPlot (`v0.16`) with WrapDB patching metadata.
- **Important symbols/config:** Source zip + `source_hash`; WrapDB `patch_filename/url/hash`; `source_fallback_url`; `wrapdb_version = 0.16-1`; `[provide] implot = implot_dep`.
- **Dependencies/integration:** Exposes `implot` dependency alias.
- **Integration role:** Uses upstream release plus curated WrapDB patch for Meson/subproject compatibility.
- **Risks:** Two integrity points (source + patch) must both remain valid; upstream/downstream API drift if other deps (e.g., ImGui) move.
- **Study notes:** Check WrapDB patch contents for build-system glue and required ImGui version coupling.

### `sources/gaming/mangohud/subprojects/minhook.wrap`
- **Purpose:** Git-based wrap for `minhook`.
- **Important symbols/config:** `[wrap-git]`, GitHub URL, pinned commit `81d6f8...9d86`, shallow clone, `branch = master`.
- **Dependencies/integration:** No explicit `[provide]` section in this file.
- **Integration role:** Brings in hook library source as a vendored subproject snapshot.
- **Risks:** Same git availability/repro concerns as other git wraps; missing explicit provide means dependency naming must be verified in subproject Meson.
- **Study notes:** Confirm target-platform gating (likely Windows-centric) in parent Meson logic before assuming broad usage.

### `sources/gaming/mangohud/subprojects/spdlog.wrap`
- **Purpose:** WrapDB-managed fetch for `spdlog` (`v1.14.1`).
- **Important symbols/config:** Source tarball/hash, WrapDB patch URL/hash, fallback URL, `wrapdb_version = 1.14.1-1`, `[provide] spdlog = spdlog_dep`.
- **Dependencies/integration:** Exposes dependency name `spdlog`.
- **Integration role:** Provides pinned logging library with Meson compatibility patching.
- **Risks:** Patch and source version lockstep required; logging ABI/config changes across versions could affect consumers.
- **Study notes:** Review patched Meson options (header-only vs compiled mode) because that changes link behavior.

### `sources/gaming/mangohud/subprojects/vulkan-headers.wrap`
- **Purpose:** Archive wrap for `Vulkan-Headers` (`1.4.346`).
- **Important symbols/config:** Fixed source URL/hash, `directory = Vulkan-Headers-1.4.346`, `patch_directory = vulkan-headers`; `[provide] dependency_names = VulkanHeaders`.
- **Dependencies/integration:** Provides Meson dependency name `VulkanHeaders`.
- **Integration role:** Pins Vulkan API header set for deterministic Vulkan build interfaces.
- **Risks:** Header version must match loader/SDK expectations elsewhere; patch directory compatibility must be maintained.
- **Study notes:** Verify consumers use `dependency('VulkanHeaders')` and check if generated headers or registry tooling are required.

### `sources/gaming/mangohud/subprojects/vulkan-utility-libraries.wrap`
- **Purpose:** Archive wrap for `Vulkan-Utility-Libraries` (`1.4.346`).
- **Important symbols/config:** Fixed source URL/hash, `directory = Vulkan-Utility-Libraries-1.4.346`, `patch_directory = vulkan-utility-libraries`; `[provide] dependency_names = VulkanUtilityLibraries`.
- **Dependencies/integration:** Provides Meson dependency name `VulkanUtilityLibraries`.
- **Integration role:** Adds auxiliary Vulkan helper code pinned to same version line as headers.
- **Risks:** Version skew risk if Vulkan headers/libs in tree diverge; patch directory must track upstream file layout.
- **Study notes:** Validate whether this is always required or conditionally enabled by Vulkan feature flags/platform checks.

