# Research: sources/graphics/mesa/src/egl/drivers/dri2/platform_x11_dri3.c

Source group: `group-020890-2b7f8e569e85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/egl/drivers/dri2/platform_wayland.c`

- **Purpose:** Wayland backend for Mesa EGL DRI2, covering surface creation/destruction, buffer allocation, swap flow, format/modifier negotiation, and platform initialization/teardown across hardware, swrast, and kopper (Vulkan WSI) paths.
- **Important symbols/configuration:**
  - `dri2_wl_visuals[]`: core mapping table between DRM fourcc, Gallium `pipe_format`, fallback `alt_pipe_format`, and opaque variant.
  - Format helpers: `dri2_wl_visual_idx_from_*`, `server_supports_*`, `dri2_wl_is_format_supported`.
  - Dma-buf feedback state machines: `dmabuf_feedback_*`, `surface_dmabuf_feedback_*`, default feedback listeners.
  - Surface lifecycle: `dri2_wl_create_window_surface`, `dri2_wl_destroy_surface`, `resize_callback`, `wl_buffer_release`.
  - Swap/buffer pipeline: `update_buffers`, `get_back_bo`, `create_dri_image*`, `create_wl_buffer`, `dri2_wl_swap_buffers_with_damage`.
  - Alternative vtables: `dri2_wl_display_vtbl`, `dri2_wl_kopper_display_vtbl`, `dri2_wl_swrast_display_vtbl`.
- **Dependencies:**
  - Wayland client protocols (`wl_surface`, `wl_buffer`, `wl_shm`, `wl_drm`, `zwp_linux_dmabuf_v1`, `wp_presentation`).
  - Mesa/DRI internals (`dri2_*`, `dri_create_image*`, `dri2_query_image`, `loader_wayland_*`, kopper APIs).
  - DRM fourcc/modifier ecosystem and GPU fd routing (`fd_render_gpu` vs `fd_display_gpu`).
- **Integration role:**
  - Acts as EGL platform dispatch for Wayland (`dri2_initialize_wayland` selects DRM vs swrast).
  - Negotiates compositor-supported formats/modifiers, then constrains DRI image allocation accordingly.
  - Bridges GL and Vulkan-based presentation paths (classic DRI image loader vs kopper loader extension).
- **Risks / edge cases:**
  - Heavy reliance on async protocol ordering and queue correctness; races if wrappers/queues are wrong.
  - Fallback complexity around implicit modifiers and cross-GPU linear copies can silently degrade performance or fail allocation.
  - Dma-buf feedback table mmap failures or compositor protocol non-compliance are handled, but may force suboptimal paths.
  - Protected-content restrictions explicitly fail when render/display GPU differ.
- **Study notes:**
  - Read in passes: `visual table` → `feedback listeners` → `get_back_bo/create_wl_buffer` → `swap`.
  - Track state flags (`resized`, `received_dmabuf_feedback`, `wl_release`, `locked`, `age`) to understand lifetime.
  - Compare classic and kopper swap paths to see which responsibilities move into Vulkan WSI.

## `sources/graphics/mesa/src/egl/drivers/dri2/platform_x11.c`

- **Purpose:** X11 backend coordinator for EGL DRI2, including connection/bootstrap, config generation from X visuals, surface creation, swrast image transport, kopper hooks, and backend selection (swrast/kopper/DRI3).
- **Important symbols/configuration:**
  - Surface entry points: `dri2_x11_create_*`, `dri2_x11_destroy_surface`, `dri2_query_surface`.
  - SWRAST transport: `swrastPutImage*`, `swrastGetImage*`, optional XSHM path (`swrast_loader_shm_extension`).
  - Config/visual matching: `dri2_x11_add_configs_for_visuals` (shift/mask matching; group selection).
  - Presentation/sync: `dri2_x11_swap_buffers*`, `dri2_x11_get_msc_rate`, `dri2_x11_setup_swap_interval`.
  - Init routing: `dri2_initialize_x11`, `dri2_initialize_x11_*`, `platform_x11_finalize`.
- **Dependencies:**
  - XCB core/XSHM, optional Xlib interop (`XGetXCBConnection`), optional DRM/DRI3 helper paths.
  - Mesa DRI2 core and kopper interface.
- **Integration role:**
  - Platform entrypoint for X11, chooses and wires appropriate loader extensions/vtable.
  - Converts X visual/depth model into EGL configs consumable by upper EGL selection logic.
  - Supplies `KHR_image_pixmap`, sync-control-related behavior, and damage/buffer-age features.
- **Risks / edge cases:**
  - Visual/depth mapping is subtle (alpha handling and red-mask-dependent 30-bit format selection).
  - Large software blits must split X requests by max request length; bugs here can corrupt uploads.
  - Backend gating (multibuffer checks, forced zink override) can produce confusing fallback behavior.
- **Study notes:**
  - Start from `dri2_initialize_x11` decision tree, then inspect each backend init.
  - For format issues, trace `dri2_x11_add_configs_for_visuals` + `dri2_fourcc_for_depth`.
  - For performance/debugging, separate swrast upload path from DRI3/kopper paths.

## `sources/graphics/mesa/src/egl/drivers/dri2/platform_x11.h`

- **Purpose:** Small public header exposing X11-specific helpers to sibling source files.
- **Important symbols/configuration:**
  - `dri2_fourcc_for_depth(...)`
  - `dri2_x11_get_msc_rate(...)`
- **Dependencies:** Includes `egl_dri2.h`; used by DRI3 implementation for shared X11 utility logic.
- **Integration role:** Keeps cross-file linkage explicit and avoids duplicating X11 depth/refresh logic.
- **Risks:** Minimal; API drift risk if declarations and implementations diverge.
- **Study notes:** Use as index for X11 utilities shared outside `platform_x11.c`.

## `sources/graphics/mesa/src/egl/drivers/dri2/platform_x11_dri3.c`

- **Purpose:** DRI3-specific X11 implementation layer using `loader_dri3_helper` drawables for buffer management, present scheduling, and pixmap/image import paths.
- **Important symbols/configuration:**
  - Surface wrapper: `struct dri3_egl_surface` conversion helpers.
  - Loader vtable bridge: `egl_dri3_vtable` callbacks for size/context/screen/flush.
  - DRI3 surface ops: `dri3_create_surface`, `dri3_destroy_surface`, `dri3_set_swap_interval`, `dri3_swap_buffers_with_damage`.
  - EGLImage from pixmap: `dri3_create_image_khr_pixmap*`, multibuffer-aware path selection.
  - Exported platform vtbl: `dri3_x11_display_vtbl`.
  - Device bootstrap: `dri3_x11_connect`.
- **Dependencies:**
  - XCB DRI3/present protocols, loader_dri3 helper infrastructure, DRI2 core EGL objects.
  - Optional Wayland-platform build logic for device-name export/auth warnings.
- **Integration role:**
  - Supplies the accelerated X11 path selected by `platform_x11.c` when DRI3 is available.
  - Encapsulates drawable/present complexity behind loader helper APIs rather than open-coding protocol details.
- **Risks / edge cases:**
  - Protected-content rejected on render/display GPU mismatch.
  - Pixmap import depends on supported depth→fourcc mapping; unsupported depths fail image creation.
  - Front-buffer rendering intentionally unsupported/weakly defined.
- **Study notes:**
  - Follow control flow: `dri3_x11_connect` → `dri2_initialize_x11_dri3` → vtbl entrypoints.
  - Compare `loader_dri3_*` calls to Wayland’s manual buffer lifecycle to understand abstraction differences.

## `sources/graphics/mesa/src/egl/drivers/dri2/platform_x11_dri3.h`

- **Purpose:** Header for DRI3-X11 EGL surface type and exported hooks.
- **Important symbols/configuration:**
  - `struct dri3_egl_surface` embedding `dri2_egl_surface` + `loader_dri3_drawable`.
  - Externs: `dri3_image_loader_extension`, `dri3_x11_display_vtbl`.
  - API: `dri3_x11_connect(...)`.
- **Dependencies:** Pulls `platform_x11.h`; conditionally includes loader helper declarations when `HAVE_LIBDRM` is absent.
- **Integration role:** Contract surface between generic X11 platform init and DRI3 implementation unit.
- **Risks:** Low; mostly structural, but build-flag conditionals can hide missing declaration issues.
- **Study notes:** Treat as the minimal ABI map for the DRI3 submodule.

