# Research: sources/graphics/mesa/src/vulkan/wsi/wsi_common_metal_layer.h

Source group: `group-021846-71445a491d50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/vulkan/wsi/wsi_common_display.c`

- **Purpose**
  - Implements Vulkan display-path WSI backend for DRM/KMS (`VK_KHR_display`, `VK_EXT_display_control`, DRM/Xlib acquire/release paths), including connector/mode discovery, swapchain creation, present scheduling, atomic commits, display events, and HDR/colorspace handling.

- **Important symbols / configuration**
  - Core state types: `wsi_display`, `wsi_display_connector`, `wsi_display_mode`, `wsi_display_swapchain`, `wsi_display_image`, `wsi_display_fence`.
  - Property enums map KMS object properties: `connector_property`, `crtc_property`, `plane_property`; optional props include `HDR_OUTPUT_METADATA`, `Colorspace`, CRTC LUT/CTM.
  - Hot paths:
    - Connector/property discovery: `wsi_get_connectors`, `find_properties`, `wsi_display_setup_crtc`, `wsi_display_setup_connector`.
    - Swapchain/present: `wsi_display_surface_create_swapchain`, `_wsi_display_queue_next`, `drm_atomic_commit`, page flip handler `wsi_display_page_flip_handler2`.
  - Present timing/IDs: `wsi_display_wait_for_present`, `wsi_display_set_timing_request`, vblank registration via `drmCrtcQueueSequence`.
  - HDR/colorimetry:
    - EDID parse (`wsi_display_parse_edid`, gated by `HAVE_LIBDISPLAY_INFO`).
    - Colorspace/HDR metadata conversion (`_wsi_display_convert_hdr_metadata`, `vk_colorspace_to_drm_colorspace`).
  - Optional platform/feature gates: `HAVE_LIBUDEV`, `VK_USE_PLATFORM_XLIB_XRANDR_EXT`, `HAVE_X11_DRM`.

- **Dependencies**
  - libdrm/KMS APIs (`drmMode*`, atomic commit, sequence events, syncobj).
  - Mesa util/vk layers (`vk_outarray`, `vk_sync`, `wsi_swapchain`, threading primitives, atomic helpers).
  - Optional: libdisplay-info (EDID/HDR metadata), libudev (hotplug), XRandR/XCB/Xlib interop.

- **Integration role**
  - Acts as backend bound into `wsi_device->wsi[VK_ICD_WSI_PLATFORM_DISPLAY]` in `wsi_display_init_wsi`.
  - Provides function pointers for surface capability/format/present queries and swapchain lifecycle.
  - Bridges Vulkan present semantics to DRM atomic KMS ownership model (master handling, connector/CRTC/plane programming).

- **Risks / edge cases**
  - Heavy statefulness and concurrency (`wait_mutex`, wait/hotplug threads, image state machine); race/regression risk is high.
  - Error mapping is sometimes coarse (`VK_ERROR_OUT_OF_HOST_MEMORY` used for varied DRM failures).
  - Atomic commit cleanup paths and property blob lifetime need care to avoid leaks/stale connector state.
  - VT/master transitions (`-EACCES`, re-acquire master) can produce surface-loss behavior that’s timing-sensitive.
  - VRR/FRR timing logic is complex; wrong timebase handling can skew present timing behavior.

- **Study notes**
  - Trace image state transitions (`IDLE -> DRAWING -> QUEUED/WAITING -> FLIPPING -> DISPLAYING`) first.
  - Then follow atomic commit construction (connector + crtc + plane + optional HDR/colorspace props).
  - Review event flow coupling: `poll/drmHandleEvent` thread drives both acquire wakeups and queued present progression.
  - Compare FRR (`drmCrtcQueueSequence`) vs VRR path (`os_time_nanosleep_until`) for timing behavior.

---

### FILE: `sources/graphics/mesa/src/vulkan/wsi/wsi_common_display.h`

- **Purpose**
  - Public header exposing display-event registration helpers shared across WSI code (`VK_EXT_display_control`).

- **Important symbols / configuration**
  - `wsi_register_device_event(...)`
  - `wsi_register_display_event(...)`
  - `struct vk_sync` forward declaration to avoid deeper include coupling.

- **Dependencies**
  - `wsi_common.h`, libdrm headers, Vulkan types.

- **Integration role**
  - Declares the non-entrypoint helper functions implemented in `wsi_common_display.c` and used by broader Vulkan fence/sync plumbing.

- **Risks**
  - Thin API surface; main risk is signature drift vs implementation/callers.

- **Study notes**
  - Read together with `wsi_RegisterDeviceEventEXT` / `wsi_RegisterDisplayEventEXT` call flow in `.c`.

---

### FILE: `sources/graphics/mesa/src/vulkan/wsi/wsi_common_drm.c`

- **Purpose**
  - Shared DRM/dma-buf sync and image configuration utilities for WSI backends: sync-file import/export, explicit/implicit sync setup, DRM image memory/modifier selection, and DRM device matching helpers.

- **Important symbols / configuration**
  - Sync-file helpers: `wsi_dma_buf_export_sync_file`, `wsi_dma_buf_import_sync_file`.
  - Capability probe + cache: `wsi_drm_check_dma_buf_sync_file_import_export` using `cached_sync_file_import_export_result`.
  - Sync bridge functions:
    - `wsi_signal_dma_buf_from_semaphore`
    - `wsi_create_sync_for_dma_buf_wait`
    - `wsi_create_sync_for_image_syncobj`
  - Explicit sync object lifecycle for images:
    - `wsi_create_image_explicit_sync_drm`
    - `wsi_destroy_image_explicit_sync_drm`
    - `wsi_drm_wait_for_explicit_sync_release`
  - DRM image configuration:
    - `wsi_drm_image_needs_buffer_blit`
    - `wsi_drm_configure_image`
    - Native vs prime paths (`wsi_configure_native_image`, `wsi_configure_prime_image`)
    - Modifier filtering via `GetPhysicalDeviceImageFormatProperties2`.
  - Device identity helpers:
    - `wsi_common_drm_devices_equal`
    - `wsi_device_matches_drm_fd`

- **Dependencies**
  - DRM ioctls (`DMA_BUF_IOCTL_*`, `drmGetDevice2`, syncobj backend ops).
  - Vulkan external memory/semaphore FD extensions.
  - Mesa WSI core image/swapchain helpers and util sync merge (`util/libsync.h`).

- **Integration role**
  - Central shared layer used by multiple platform backends to standardize dma-buf allocation/export and synchronization behavior.

- **Risks / edge cases**
  - Feature probing may collapse diverse failures to `VK_ERROR_FEATURE_NOT_PRESENT`, masking diagnostics.
  - Sync timeline state handling is subtle (materialized vs signaled flags); bugs can stall acquire/release.
  - Modifier filtering assumes at least one usable modifier path; assertion/oom fallback indicates fragile assumptions.

- **Study notes**
  - Study in two passes: (1) sync model (implicit vs explicit), (2) image allocation path (native DRM vs buffer-blit prime).
  - Track ownership/cleanup of FDs and temporary syncobj handles carefully.

---

### FILE: `sources/graphics/mesa/src/vulkan/wsi/wsi_common_drm.h`

- **Purpose**
  - Minimal public declaration header for DRM device equality helper.

- **Important symbols**
  - `wsi_common_drm_devices_equal(int fd_a, int fd_b)`.

- **Dependencies**
  - C/C++ linkage guards only; no heavy WSI structs.

- **Integration role**
  - Provides cross-file access to DRM device identity check.

- **Risks / study notes**
  - Very low complexity; verify inclusion points if expanding API surface.

---

### FILE: `sources/graphics/mesa/src/vulkan/wsi/wsi_common_headless.c`

- **Purpose**
  - Implements `VK_EXT_headless_surface` WSI backend: capability/format/present-mode reporting and a lightweight swapchain with no real display engine.

- **Important symbols / configuration**
  - Backend struct: `wsi_headless`.
  - Swapchain/image structs: `wsi_headless_swapchain`, `wsi_headless_image` with `busy_on_host`/`busy_on_device`.
  - Present modes exposed: `MAILBOX`, `FIFO`.
  - Capability behavior:
    - `minImageCount = 4` (mailbox rationale documented).
    - No present timing support (`VK_PRESENT_TIMING_*` disabled).
  - Swapchain acquire/present:
    - Busy-loop acquire with timeout check (`clock_gettime`).
    - `queue_present` only releases host ownership.

- **Dependencies**
  - WSI core helpers (`wsi_swapchain_init`, `wsi_create_image`, `wsi_destroy_image`).
  - DRM modifier query path is reused when non-software backend is active.

- **Integration role**
  - Registers into `wsi_device->wsi[VK_ICD_WSI_PLATFORM_HEADLESS]`; enables offscreen/presentationless Vulkan workflows.

- **Risks / edge cases**
  - Acquire loop is polling, not condition-variable based; can spin CPU under pressure.
  - `busy_on_device` heuristic is intentionally approximate; not a true compositor/device fence model.

- **Study notes**
  - Compare with display/metal backends to understand what WSI core requires minimally for swapchain semantics.

---

### FILE: `sources/graphics/mesa/src/vulkan/wsi/wsi_common_metal.c`

- **Purpose**
  - Implements Vulkan WSI backend for `VK_EXT_metal_surface` over `CAMetalLayer`, including surface queries and swapchain integration for both hardware and software drivers.

- **Important symbols / configuration**
  - Backend/swapchain/image types: `wsi_metal`, `wsi_metal_swapchain`, `wsi_metal_image`.
  - Surface capabilities and formats:
    - Present modes: `IMMEDIATE`, `FIFO`.
    - Format list includes BGRA8, FP16, 10-bit formats.
    - Color space list expands when `EXT_swapchain_colorspace` enabled.
  - Acquire/present flow:
    - `wsi_metal_layer_acquire_drawable` at acquire time.
    - Hardware path binds drawable to Vulkan image and re-records blit cmd buffer (`wsi_cmd_blit_image_to_image`).
    - Software path CPU-blits then presents via helper context.
  - Image config helper exported for common code: `wsi_metal_configure_image`.

- **Dependencies**
  - WSI core swapchain/image utilities.
  - Metal glue APIs exposed through `wsi_common_metal_layer.h` and device hooks (`wsi->metal.*`).
  - Vulkan command buffer/image barrier/copy operations for blit path.

- **Integration role**
  - Registers backend at `VK_ICD_WSI_PLATFORM_METAL`; adapts Vulkan presentable images to drawable-backed Metal textures.

- **Risks / edge cases**
  - Drawable acquisition may block (comment notes up to ~1s); timeout responsiveness depends on layer behavior.
  - Command-buffer ping-pong and per-acquire re-recording are correctness-critical; easy to regress with queue-count assumptions.
  - Minor code smell: `if (image != VK_NULL_HANDLE)` in destroy path compares pointer to Vulkan handle constant.

- **Study notes**
  - Focus on split between software (`CPU image + layer blit`) and hardware (`bind drawable + Vulkan blit`) execution paths.
  - Follow `wsi_metal_layer_configure` contract to understand format/colorspace validity.

---

### FILE: `sources/graphics/mesa/src/vulkan/wsi/wsi_common_metal_layer.h`

- **Purpose**
  - C-facing interface for Objective-C Metal layer utilities used by the Metal WSI backend.

- **Important symbols**
  - Layer/query/config: `wsi_metal_layer_size`, `wsi_metal_layer_configure`.
  - Drawable lifecycle: `wsi_metal_layer_acquire_drawable`, `wsi_metal_release_drawable`.
  - Software blit support context: `wsi_create_metal_layer_blit_context`, `wsi_metal_layer_blit_and_present`, destroy.

- **Dependencies**
  - Vulkan core + `vulkan_metal.h`; opaque `CAMetalDrawable` typedef.

- **Integration role**
  - Boundary between portable C WSI logic and ObjC Metal/CAMetalLayer implementation file.

- **Risks / study notes**
  - ABI boundary: ownership conventions (retain/release) must remain consistent with `.m` implementation.

---

### FILE: `sources/graphics/mesa/src/vulkan/wsi/wsi_common_metal_layer.m`

- **Purpose**
  - Objective-C implementation of CAMetalLayer helpers: size query, layer configuration, drawable acquire/release, and CPU-buffer blit/present path.

- **Important symbols / configuration**
  - Format mapping: `get_mtl_pixel_format(VkFormat -> MTLPixelFormat)`.
  - Colorspace mapping: `get_cg_color_space(VkColorSpaceKHR -> CGColorSpaceRef)`.
  - `wsi_metal_layer_configure` sets:
    - `allowsNextDrawableTimeout = YES`
    - `framebufferOnly = NO`
    - `maximumDrawableCount`, `drawableSize`, `displaySyncEnabled`, `pixelFormat`, `colorspace`.
  - Drawable ownership: acquire returns retained drawable; explicit `release` helper.
  - Software blit: `wsi_metal_layer_blit_and_present` copies CPU buffer into drawable texture via `MTLBlitCommandEncoder`.

- **Dependencies**
  - QuartzCore `CAMetalLayer`, Metal framework APIs, CoreGraphics color spaces.

- **Integration role**
  - Provides platform-native operations required by `wsi_common_metal.c` while keeping Vulkan-facing code in C.

- **Risks / edge cases**
  - Manual memory management (retain/release/autorelease) is delicate; leaks or over-release can occur.
  - `malloc` result in `wsi_create_metal_layer_blit_context` is not null-checked before `memset`.
  - Color space creation/release lifecycle must stay balanced (currently released after layer assignment).

- **Study notes**
  - Verify ownership transfer semantics between C and ObjC call sites when debugging present/drawable lifetime issues.
  - Layer size uses bounds*contentsScale instead of `drawableSize` to avoid zero-size CTS failures (explicitly documented).

