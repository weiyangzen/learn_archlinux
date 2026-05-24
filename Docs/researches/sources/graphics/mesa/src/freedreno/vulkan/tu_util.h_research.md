# Research: sources/graphics/mesa/src/freedreno/vulkan/tu_util.h

Source group: `group-020963-245e7a2ff4d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_util.h`

**Purpose**
- Central Vulkan/freedreno utility header for debug controls, enum/format translation helpers, framebuffer tiling hooks, border-color packing, and common low-level macros.

**Important symbols and configuration**
- Debug runtime model:
  - `tu_debug_flags` bitmask defines many driver toggles (`TU_DEBUG_*`).
  - `struct tu_env { std::atomic<uint64_t> debug; uint64_t start_debug; }` and global `tu_env`.
  - `TU_DEBUG(name)` reads live atomic flags (can change at runtime via `TU_DEBUG_FILE`).
  - `TU_DEBUG_START(name)` uses startup snapshot only.
  - `tu_env_init()`, `tu_env_debug_as_string()`.
- Error/reporting helpers:
  - `__vk_startup_errorf` + `vk_startup_errorf` macro (captures file/line).
  - `__tu_finishme`, `tu_finishme` (one-time per callsite), `tu_stub()`.
- Render/tiling integration points:
  - `tu_framebuffer_init_tiling_config(...)`.
  - `tu_framebuffer_get_tiling_config(...)`.
- Shader/stage helpers:
  - `TU_STAGE_MASK`, `tu_foreach_stage(...)`.
  - `tu6_stage2opcode`, `tu6_stage2texsb`, `tu6_stage2shadersb`.
- Vulkan-to-hardware mappings:
  - Primitive topology (`tu6_primtype`, `tu6_primtype_line`, `tu6_primtype_patches`).
  - Blend/logic/depth/stencil/compare/polygon/texture mappings (`tu6_rop`, `tu6_blend_factor`, `tu6_blend_op`, `tu6_pipe2depth`, `tu6_tex_type`, etc.).
- Border color packing:
  - `struct bcolor_entry` fixed 128-byte alignment/layout.
  - `tu6_pack_border_color(...)`, plus `pack_int8`, `pack_int10_2`, `pack_int16`.
- Misc:
  - `perf_debug(...)` gated by `TU_DEBUG(PERF)`.
  - `sizeof_field`, `offsetof_arr`.

**Dependencies**
- Mesa/freedreno and Vulkan internals: `tu_common.h`, `vk_util.h`, shader enums, format pack/zs utilities, math/macros.
- C++ atomics (`<atomic>`), C helpers like `assert`, `memcpy` via included headers.

**Integration role**
- This header is a cross-cutting “translation and policy” layer used by pipeline/build/command paths to convert Vulkan API state into Adreno A6xx register/programming values and to standardize diagnostics/debug behavior.

**Risks**
- Table-based enum mappings rely on Vulkan enum coverage and `assert`; unsupported/new enums may fail hard in debug or be undefined in release if unchecked upstream.
- `TU_DEBUG` runtime mutability can create incoherent behavior if callers assume stable value across a sequence.
- Border color layout/packing is hardware-sensitive; alignment or format-pack mismatch can cause subtle rendering issues.
- `tu_finishme` uses static local `reported` without explicit synchronization; potential race for first report in multithreaded contexts (generally benign for logging).

**Study notes**
- Track where `tu_env_init()` is called before any `TU_DEBUG` use.
- Follow callsites of mapping helpers to understand pipeline-state emission.
- Verify how `VkPrimitiveTopology` patch-list count is later patched (comment references pipeline builder path).
- Review consumers of `bcolor_entry` to confirm exact upload path and cache behavior.

---

## `sources/graphics/mesa/src/freedreno/vulkan/tu_wsi.cc`

**Purpose**
- Implements freedreno Vulkan WSI initialization/teardown glue between `tu_physical_device` and Mesa `wsi_device`.

**Important symbols and configuration**
- `tu_wsi_proc_addr(...)`: resolves Vulkan function pointers via instance dispatch.
- `tu_wsi_can_present_on_device(...)`:
  - With `HAVE_LIBDRM`: checks DRM device equality (`wsi_common_drm_devices_equal(fd, pdevice->local_fd)`).
  - Without `HAVE_LIBDRM`: permissive fallback (`true`).
- `tu_wsi_init(...)`:
  - Calls `wsi_device_init(...)` with `wsi_device_options { .sw_device = false }`.
  - Enables `supports_modifiers = true`.
  - Installs `can_present_on_device` callback.
  - Publishes pointer at `physical_device->vk.wsi_device`.
- `tu_wsi_finish(...)`:
  - Clears `physical_device->vk.wsi_device`.
  - Calls `wsi_device_finish(...)`.

**Dependencies**
- WSI/DRM stack: `wsi_common_drm.h`, `drm-uapi/drm_fourcc.h`.
- Vulkan helper dispatch (`vk_util.h`) and device structs (`tu_device.h`, `tu_wsi.h`).

**Integration role**
- Lifecycle hook used during physical-device setup/shutdown to provide swapchain/presentation capabilities and DRM-presentability policy to common Vulkan WSI infrastructure.

**Risks**
- `HAVE_LIBDRM`-off path may over-allow presentability checks.
- Correct FD ownership/lifetime (`master_fd`, `local_fd`) is critical; stale/invalid FDs would break presentation setup.
- `supports_modifiers = true` assumes modifier path support end-to-end in stack/kernel/display.

**Study notes**
- Correlate with physical-device init flow to ensure `tu_wsi_init` error handling unwinds correctly.
- Check how `can_present_on_device` is consumed by platform surface queries.
- Confirm modifier negotiation behavior in downstream WSI code paths.

---

## `sources/graphics/mesa/src/freedreno/vulkan/tu_wsi.h`

**Purpose**
- Declares freedreno WSI lifecycle API and compile-time platform gating macro.

**Important symbols and configuration**
- `TU_USE_WSI_PLATFORM` is defined if any of:
  - `VK_USE_PLATFORM_WAYLAND_KHR`
  - `VK_USE_PLATFORM_XCB_KHR`
  - `VK_USE_PLATFORM_XLIB_KHR`
  - `VK_USE_PLATFORM_DISPLAY_KHR`
- API declarations:
  - `VkResult tu_wsi_init(struct tu_physical_device *physical_device);`
  - `void tu_wsi_finish(struct tu_physical_device *physical_device);`

**Dependencies**
- `tu_common.h` for shared Vulkan/freedreno types.

**Integration role**
- Small interface boundary for enabling and invoking WSI support from device initialization code, conditioned by platform build defines.

**Risks**
- Missing platform define at build time suppresses `TU_USE_WSI_PLATFORM`, which can alter WSI feature compilation paths.
- Header itself is minimal; correctness depends on consistent use of these platform macros across the driver.

**Study notes**
- Compare with build-system/compiler flags to confirm intended platforms are enabled.
- Trace where `TU_USE_WSI_PLATFORM` is checked to understand conditional compilation scope.

