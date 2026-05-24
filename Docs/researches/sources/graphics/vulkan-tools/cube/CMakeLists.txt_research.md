# Research: sources/graphics/vulkan-tools/cube/CMakeLists.txt

Source group: `group-021959-7b03691a3fb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-tools/cube/BUILD.gn`

- **Purpose**: Fuchsia-only GN build graph for `vkcube` and its packaging into framebuffer/scenic component variants, plus shader compilation wiring.
- **Important symbols/config**:
  - `assert(is_fuchsia)` hard-gates usage to Fuchsia GN builds.
  - `group("cube")` aggregates `vkcube-on-fb`, `vkcube-on-fb-protected`, `vkcube-on-scenic`.
  - `config("cube_config")` injects shader include paths via `CUBE_FRAG_INC` / `CUBE_VERT_INC`, adds `VULKAN_HPP_NO_NODISCARD_WARNINGS`, and sets `-Wno-implicit-int-float-conversion`.
  - `compiled_action("glslang_frag"/"glslang_vert")` runs `glslang_validator -V -x` to generate `cube.*.inc`.
  - `executable("vkcube")` builds C++ entry (`cube.cpp` + Fuchsia Flatland files), optionally defines `TEXTURE_PPM_H`.
- **Dependencies**:
  - Vulkan stack: `Vulkan-Headers`, `Vulkan-Loader`, Fuchsia Vulkan swapchain layers, validation layers.
  - Fuchsia UI/FIDL and component runtime libs (`fuchsia.ui.*`, async-loop, component incoming/outgoing, scenic, syslog).
- **Integration role**:
  - Produces runnable/testable Fuchsia packages/components for different presentation paths (framebuffer vs Scenic, including protected variants).
  - Bridges shader source files into compile-time C/C++ includes for runtime pipeline creation.
- **Risks**:
  - Shader-generated `.inc` files are build-time artifacts; breakage in `glslang_validator` path/tooling blocks builds.
  - `test_specs.environments = []` means long-running tests are manual-only, reducing CI coverage by design.
- **Study notes**:
  - Compare this GN setup with `CMakeLists.txt` to understand platform split: GN is Fuchsia packaging-focused, CMake is cross-platform app-focused.

---

## FILE: `sources/graphics/vulkan-tools/cube/CMakeLists.txt`

- **Purpose**: Cross-platform build orchestration for `vkcube` (C) and `vkcubepp` (C++), including per-OS WSI backends, shader generation, packaging/install behavior.
- **Important symbols/config**:
  - WSI feature toggles: `BUILD_WSI_XCB_SUPPORT`, `BUILD_WSI_XLIB_SUPPORT`, `BUILD_WSI_WAYLAND_SUPPORT`, `BUILD_WSI_DIRECTFB_SUPPORT`, `BUILD_WSI_DISPLAY_SUPPORT`.
  - Platform macro list: `ENABLED_CUBE_PLATFORMS` mapped to `VK_USE_PLATFORM_*` compile defs.
  - Optional shader generation when `COMPILE_CUBE_SHADERS` is on via `glslangValidator`.
  - Apple path: optional bundled MoltenVK ICD JSON rewriting and app bundle runtime dependency staging.
- **Dependencies**:
  - Vulkan headers/loader targets, pthreads on Linux/BSD/GNU, `pkg-config` packages (`xcb`, `x11`, `wayland-*`, optional `directfb`), optional `rt`.
  - Wayland codegen depends on `wayland-scanner` and protocol XMLs.
- **Integration role**:
  - Defines what platform code paths in `cube.c/.cpp` are compiled by controlling `VK_USE_PLATFORM_*`.
  - Ensures generated shader artifacts and protocol stubs are present before linking.
- **Risks**:
  - `target_sources(vkcube PRIVATE PRIVATE ${WAYLAND_ADDITIONAL_SOURCES})` appears malformed (extra `PRIVATE`) and may cause build issues.
  - Many optional platform dependencies are hard-required once toggled, so distro/package mismatches can fail configure.
  - Apple MoltenVK JSON path rewriting uses shell tools (`sed`, `mkdir`) and assumes specific file layout.
- **Study notes**:
  - For debugging runtime WSI behavior, first verify which `BUILD_WSI_*` options were ON and which `VK_USE_PLATFORM_*` compile defs were emitted.
  - The C and C++ variants share most asset/config inputs; differences are mainly source language and app wrapper targets.

---

## FILE: `sources/graphics/vulkan-tools/cube/cube.c`

- **Purpose**: Main Vulkan cube demo implementation in C, covering instance/device/swapchain lifecycle, rendering loop, texture upload, command recording, and multi-platform WSI/event integration.
- **Important symbols/config**:
  - Core state structs: `struct demo`, `SubmissionResources`, `SwapchainImageResources`, `texture_object`.
  - Compile-time limits: `FRAME_LAG=2`, `MAX_SWAPCHAIN_IMAGE_COUNT=8`, `DEMO_TEXTURE_COUNT=1`.
  - WSI abstraction: `WSI_PLATFORM` enum plus `wsi_from_string` / `wsi_to_string`.
  - Debug path: `debug_messenger_callback`, object naming/command-buffer labels (`demo_name_object`, `demo_push_cb_label`).
  - Render pipeline path: `demo_prepare_*` functions, `demo_draw`, `demo_resize`, `demo_cleanup`.
  - Optional extensions: `VK_KHR_incremental_present`, `VK_GOOGLE_display_timing`.
- **Dependencies**:
  - Vulkan runtime + extension function loaders (`cube_functions.h`, `load_vulkan_*` calls).
  - Math/util headers (`linmath.h`, `gettime.h`, object type helper).
  - Platform window/event systems via compile defs: Win32, Xlib/XCB, Wayland, DirectFB, Android, Metal, QNX, Display.
  - Embedded texture source `lunarg.ppm.h`, shader includes `cube.vert.inc`/`cube.frag.inc`.
- **Integration role**:
  - This is the executable behavior behind both CMake `vkcube` and platform-specific build outputs.
  - Build-system-selected `VK_USE_PLATFORM_*` macros directly gate compiled code paths and runtime CLI `--wsi` choices.
- **Risks**:
  - `MAX_SWAPCHAIN_IMAGE_COUNT` is fixed at 8 but swapchain image count is runtime-driven; no explicit guard before indexing fixed arrays.
  - In `demo_create_display_surface`, `for (uint32_t i = 0; i < sizeof(alphaModes); i++)` iterates bytes, not elements, risking out-of-bounds reads.
  - Heavy reliance on `assert(!err)` means release builds (`NDEBUG`) can skip failure checks and continue with invalid state.
  - `loadTexture` parsing is minimal and assumes trusted PPM data format.
  - Many error paths call `exit`, limiting graceful recovery and cleanup.
- **Study notes**:
  - Lifecycle flow to trace: `demo_init` -> `demo_init_vk` -> window/surface creation -> `demo_select_physical_device` -> `demo_init_vk_swapchain` -> `demo_prepare` -> platform `demo_run*` loop -> `demo_cleanup`.
  - For synchronization study, focus on fence/semaphore choreography in `demo_draw` and queue-ownership transfer logic for separate present queues.
  - For portability study, compare per-platform `demo_create_*_window`, event handlers, and `demo_create_surface` branches.

