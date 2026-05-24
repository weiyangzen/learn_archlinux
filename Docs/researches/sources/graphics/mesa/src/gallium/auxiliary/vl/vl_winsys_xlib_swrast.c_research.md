# Research: sources/graphics/mesa/src/gallium/auxiliary/vl/vl_winsys_xlib_swrast.c

Source group: `group-021007-ef0c676136b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_winsys_dri3.c`
- **Purpose:** X11/DRI3 `vl_screen` backend for Gallium video presentation, with triple-buffered pixmap present, fence sync, and frame timestamp/MSC tracking.
- **Important symbols/configuration:**  
  - `BACK_BUFFER_NUM = 3` and `struct vl_dri3_buffer` / `struct vl_dri3_screen` define buffer/event state.  
  - Core flow: `vl_dri3_screen_create` → `dri3_set_drawable` → `vl_dri3_screen_texture_from_drawable` → `vl_dri3_flush_frontbuffer`.  
  - Multi-GPU path: `is_different_gpu` allocates `linear_texture` and copies from render texture before present.  
  - Timing: `dri3_handle_stamps`, `vl_dri3_screen_get_timestamp`, `vl_dri3_screen_set_next_timestamp`.
- **Dependencies:** Xlib/XCB (`dri3`, `present`, `xfixes`), `xshmfence`, Gallium `pipe_screen`/`pipe_context`, `pipe_loader`, loader prime-selection (`loader_get_user_preferred_fd`), DRM format modifiers.
- **Integration role:** Implements `vl_screen` callbacks and overrides `pscreen->flush_frontbuffer`; bridges compositor/video output textures into X11 Present protocol with dirty-region support.
- **Risks / caveats:**  
  - Event-driven waiting (`dri3_wait_present_events`) can block if Present events stall.  
  - Multiple XCB round-trips and fd/resource handle operations have limited defensive checks.  
  - Depth support explicitly limited to 24/30.  
  - Pixmap fallback (`BadWindow`) disables `set_back_texture_from_output`, changing behavior.
- **Study notes:** Track buffer lifecycle (`alloc`/`busy`/idle notify/free) and compare single-GPU vs multi-GPU present path to understand copy/sync costs.

## `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_winsys_dri_vgem.c`
- **Purpose:** Minimal VGEM/DRM software winsys `vl_screen` creator using KMS-DRI sw winsys.
- **Important symbols/configuration:** `vl_vgem_drm_screen_create`, `vl_vgem_drm_screen_destroy`; only `destroy` callback is meaningful, drawable/timestamp callbacks are `NULL`.
- **Dependencies:** `kms_dri_create_winsys`, `sw_screen_create`, Gallium software helper/public APIs.
- **Integration role:** Non-display-integrated fallback path where only a software `pscreen` is needed.
- **Risks / caveats:** Assumes `pscreen->destroy` handles underlying winsys ownership; no drawable interop callbacks.
- **Study notes:** Read with other “headless/basic” backends (`vl_winsys_drm.c`) to see common minimal `vl_screen` contract.

## `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_winsys_drm.c`
- **Purpose:** Generic DRM fd-based `vl_screen` creation for Gallium video, with optional DRI_PRIME honoring.
- **Important symbols/configuration:**  
  - `vl_drm_screen_create(int fd, bool honor_dri_prime)`  
  - `loader_get_user_preferred_fd(&fd, &libva_owned_fd)` preserves libva fd ownership while allowing fd override.  
  - Cleanup via `pipe_loader_release` in both failure path and destroy.
- **Dependencies:** `pipe_loader_drm_probe_fd`, `pipe_loader_create_screen`, `loader.h`, Gallium DRM frontend headers.
- **Integration role:** Core Linux DRM backend when X11/Window-system-specific presentation is not required.
- **Risks / caveats:** fd ownership semantics are subtle; correctness depends on keeping “original fd owned by caller” invariant.
- **Study notes:** Focus on fd lifetime comments and the `libva_owned_fd` branch; this is the key behavior difference from naive probe/create code.

## `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_winsys_kopper.c`
- **Purpose:** `vl_screen` backend using Kopper/Zink (Vulkan-based path), with X11 and Win32 creation variants.
- **Important symbols/configuration:**  
  - `struct vl_kopper_screen` extends `vl_screen` with `pipe_context`, drawable texture, dirty area, optional X11 connection/fd.  
  - X11 path: `vl_kopper_screen_create_x11`, `vl_kopper_texture_from_drawable`, `resource_create_drawable` with `VkXcbSurfaceCreateInfoKHR` in `kopper_loader_info`.  
  - Win32 path: `vl_kopper_screen_create_win32` via `zink_win32_create_screen`.
- **Dependencies:** `pipe_loader` (DRM/VK probe), Zink public APIs, Kopper loader info, X11 DRI3 helper (`x11_dri3_*`), Vulkan XCB headers (when enabled by build flags).
- **Integration role:** Modern presentation backend enabling drawable-backed textures through Vulkan/Zink instead of classic DRI3-only flow.
- **Risks / caveats:**  
  - X11 geometry reply/error handling is thin (`reply` is dereferenced without robust null/error guard).  
  - `pipe_loader_create_screen_vk(...)` is called without assignment to `scrn->base.pscreen`; verify whether API is side-effecting or this is a bug.  
  - Error label in X11 create path calls `vl_kopper_screen_destroy(&scrn->base)` even when allocation may have failed; needs careful null-safety review.
- **Study notes:** Check compile-guarded paths separately (`HAVE_X11_PLATFORM`, `HAVE_LIBDRM`, `_WIN32`) and validate assumptions about `pipe_loader_create_screen_vk` API behavior.

## `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_winsys_win32.c`
- **Purpose:** Win32 `vl_screen` creation using D3D12 Gallium screen with GDI software winsys support.
- **Important symbols/configuration:**  
  - `struct vl_win32_screen` stores `base`, optional `adapter_luid`, optional owned `winsys`.  
  - Creators: `vl_win32_screen_create(LUID *adapter)` and `vl_win32_screen_create_from_d3d12_device(IUnknown*, struct sw_winsys*)`.  
  - Destroy path frees winsys (if stored), pscreen, pipe_loader device.
- **Dependencies:** D3D12 public Gallium APIs (`d3d12_create_dxcore_screen*`), GDI sw winsys, COM `IUnknown`.
- **Integration role:** Native Windows hardware path for VA/video stack integration with D3D12-backed Gallium screen.
- **Risks / caveats:** Ownership differs across creators (`winsys` created internally vs passed in externally); destroy behavior relies on how `winsys` is populated.
- **Study notes:** Compare both create entry points to confirm expected winsys ownership and adapter-LUID handling contracts.

## `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_winsys_xlib_swrast.c`
- **Purpose:** Xlib software-raster `vl_screen` backend with drawable-to-texture mapping and dirty-area tracking.
- **Important symbols/configuration:**  
  - `struct vl_xlib_screen` keeps Xlib display/screen, `xlib_drawable` descriptor, cached `drawable_texture`, and `pipe_context`.  
  - Main callbacks: `vl_swrast_texture_from_drawable`, `vl_swrast_get_private`, `vl_swrast_get_dirty_area`, destroy handler.  
  - Reallocates texture on drawable size/format changes; uses `vl_dri2_format_for_depth`.
- **Dependencies:** Xlib/Xutil, Gallium xlib sw winsys (`xlib_create_sw_winsys`), `sw_screen_create`, compositor dirty-area helpers.
- **Integration role:** CPU/software fallback for X11 environments, still exposing `vl_screen` abstraction used by upper video/compositor layers.
- **Risks / caveats:** Xlib attribute/visual queries are assumed successful (limited error handling); repeated attribute queries per call may be nontrivial overhead.
- **Study notes:** This file is a good reference for minimal drawable-backed callback implementation without DRI3/Present complexity.

