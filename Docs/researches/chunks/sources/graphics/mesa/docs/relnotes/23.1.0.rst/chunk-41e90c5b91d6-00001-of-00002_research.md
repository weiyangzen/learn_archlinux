## `sources/graphics/mesa/docs/relnotes/23.1.0.rst` (chunk `41e90c5b91d6` 1/2)

### Purpose
- Release notes for **Mesa 23.1.0** (dated **2023-05-10**), marked as a **development release** (explicit stability warning).
- Documents:
  - API level claims (OpenGL 4.6 and Vulkan 1.3, driver-dependent in practice),
  - new features/extensions by driver,
  - a long bug-fix ledger,
  - per-author change log entries.

### Important symbols / configuration surface
- Version/API signaling:
  - `glGetString(GL_VERSION)`, `glGetIntegerv(GL_MAJOR_VERSION/GL_MINOR_VERSION)`
  - Vulkan `VkPhysicalDeviceProperties::apiVersion`
- Release integrity:
  - SHA256 for `mesa-23.1.0.tar.xz`
- Prominent extension/config tokens in this chunk:
  - Vulkan: `VK_EXT_pipeline_library_group_handles`, `VK_EXT_image_sliced_view_of_3d`, `VK_KHR_map_memory2`, `VK_KHR_fragment_shading_rate`, `VK_EXT_mesh_shader`, `VK_EXT_graphics_pipeline_library`, `VK_EXT_swapchain_maintenance1`
  - GL/Gallium: `GL_NV_alpha_to_coverage_dither_control`, `GL_SHADER_BINARY_FORMAT_SPIR_V`
  - Runtime/debug env and flags appearing in changes/bugs: `RADV_PERFTEST`, `RADV_DEBUG`, `AGX_MESA_DEBUG`, `MESA_LOG_FILE`, `MESA_DRICONF_EXECUTABLE_OVERRIDE`, `MESA_PROCESS_NAME`, `ZINK_DEBUG`, `FOZ_DBS_DYNAMIC_LIST`

### Dependencies and subsystem coverage
- Cross-cutting release touching many Mesa layers:
  - frontends/APIs: GLX/EGL/WGL/Vulkan/OpenCL/VAAPI
  - compiler stack: GLSL, NIR, ACO, LLVM paths
  - drivers: RADV, ANV, Iris, RadeonSI, Turnip/Freedreno, Panfrost, Asahi/AGX, Zink, Lavapipe, PVR, dzn, etc.
  - infra: Meson build rules, CI expectations/skips, docs pipeline
- The notes depend on upstream commit metadata and issue tracker references (including regressions and bisects).

### Integration role
- This file is the release-facing “change contract” between Mesa internals and downstream users/distros.
- It bridges implementation churn (huge per-driver commit volume) into consumable release-level signals:
  - what features are now advertised,
  - what regressions were fixed,
  - where stability caveats remain.

### Risks / caveats visible in this chunk
- Explicit risk statement: 23.1.0 is development quality; users needing reliability should wait for 23.1.1.
- Feature availability is highly driver/GPU-generation specific; API headline versions can overstate practical capability.
- Bug list indicates broad regression pressure (GPU hangs, rendering artifacts, build breaks across LLVM/Python/toolchains).
- Chunk is **partial**: contributor list is cut off mid-entry, so full release scope is not fully visible here.
- Minor doc hygiene risks visible: duplicate bug entries, typo-level noise, and one confidential issue placeholder.

### Study notes
- For architecture research, treat this file as a **map**, not implementation detail:
  - Use extension names and driver tags (`radv`, `anv`, `zink`, etc.) to jump to source subsystems.
  - Correlate bug-fix bullets with likely hot paths: synchronization, shader lowering, memory/layout transitions, pipeline caching.
- Prioritize follow-up reading in:
  - driver feature advertisement code,
  - NIR/ACO lowering passes tied to new extensions,
  - WSI and cache/CI changes (many regressions originate there).
