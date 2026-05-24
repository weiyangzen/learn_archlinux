# Research: sources/gaming/wine/dlls/wined3d/swapchain.c

Source group: `group-019736-fe3790bf8530`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wined3d/swapchain.c`

- **Purpose:** Core swapchain lifecycle and present path for WineD3D across three backends: OpenGL, Vulkan, and no-3D/GDI fallback. Handles creation/destruction of front/back buffers, fullscreen/windowed transitions, display mode management, gamma, and present scheduling via command stream (`cs`).
- **Important symbols/configuration:**  
  - `wined3d_swapchain_init()`, `wined3d_swapchain_cleanup()`, `wined3d_swapchain_resize_buffers()` manage swapchain resources and mode-dependent behavior.  
  - Backend ops tables: `swapchain_gl_ops`, `swapchain_vk_ops`, `swapchain_no3d_ops` select present/frontbuffer update implementations.  
  - Present paths: `swapchain_gl_present()`, `swapchain_vk_present()`, `swapchain_gdi_present()`, plus `swapchain_blit_gdi()` fallback.  
  - Fullscreen/window state control: `wined3d_swapchain_state_set_fullscreen()`, `..._setup_fullscreen()`, `..._restore_from_fullscreen()`, `set_window_state()` with cross-thread window-style handling and topmost timer workaround.  
  - VK-specific objects: `vk_surface`, `vk_swapchain`, `vk_images`, per-image semaphores; recreated on interval/resize/out-of-date.  
  - Notable flags/knobs: `WINED3D_SWAPCHAIN_ALLOW_MODE_SWITCH`, `...RESTORE_WINDOW_RECT`, `...NO_WINDOW_CHANGES`, `...REGISTER_TOPMOST_TIMER`, `swap_interval`, `max_frame_latency`, global `wined3d_settings.sample_count`.
- **Dependencies:** Heavy coupling to device/context/resource systems (`wined3d_device`, `wined3d_texture`, `wined3d_cs`), output/display APIs (`wined3d_output_*`), Win32 window/DC APIs, D3DKMT escape/DC-from-memory calls, GL/WGL extension support, Vulkan KHR surface/swapchain APIs.
- **Integration role:** Bridge between high-level D3D Present semantics and backend-specific frame submission. It also keeps swapchain-owned textures coherent (location validation/invalidation + backbuffer rotation) and coordinates with device focus/activation flows.
- **Risks and sharp edges:**  
  - Multiple `FIXME`/`WARN` paths indicate partial feature coverage (ignored present flags, swap interval limits, Vulkan format/present mode fallback behavior, windowed frontbuffer readback caveat).  
  - Complex fullscreen window-state restoration can race with app-driven style changes; cross-thread mitigation exists but is brittle.  
  - GDI fallback relies on format compatibility (`ddi_format`) and can become a performance/behavior divergence path.  
  - Resource lifetime ordering is delicate (explicit note that `back_buffers[0]` must die last for context lookup assumptions).
- **Study notes:**  
  - Trace present flow by backend: API call `wined3d_swapchain_present()` → CS emit/backend present → buffer rotation → front-buffer location state updates.  
  - For Vulkan debugging, focus on `wined3d_swapchain_vk_blit()` barriers/layout transitions and recreate triggers (`VK_ERROR_OUT_OF_DATE_KHR`, `VK_SUBOPTIMAL_KHR`).  
  - For fullscreen bugs, inspect `wined3d_swapchain_state_*` plus `wined3d_swapchain_activate()` and message filtering behavior.

## `sources/gaming/wine/dlls/wined3d/texture.c`

- **Purpose:** Central texture state machine and resource plumbing: sub-resource tracking, memory-location transitions (sysmem/BO/GL/VK drawable states), mapping/unmapping, dirty tracking, DC interop, uploads/downloads, and texture creation validation.
- **Important symbols/configuration:**  
  - Location management core: `wined3d_texture_load_location()`, `...prepare_location()`, `...validate_location()`, `...invalidate_location()`, `...get_memory()`.  
  - Map path: `texture_resource_sub_resource_map()/unmap()` via `texture_resource_ops`; enforces map-count and DC-in-use rules, invalidates non-map-binding locations on writes.  
  - Creation and constraints: `wined3d_texture_init()` validates format/usage/NPOT/multisample/size and builds sub-resource offsets/sizes.  
  - DC support: `wined3d_texture_get_dc()/release_dc()`, helper CS objects `wined3d_texture_create_dc()/destroy_dc()` using D3DKMT memory DCs.  
  - Update paths: `wined3d_texture_update_desc()`, `wined3d_texture_update_sub_resource()`, `wined3d_texture_upload_from_texture()`, `...download_from_texture()`.  
  - Key constants/flags: `WINED3D_TEXTURE_DYNAMIC_MAP_THRESHOLD`, `WINED3D_TEXTURE_CREATE_*`, `WINED3D_MAP_*`, `WINED3D_LOCATION_*`, map binding possibly switched to `WINED3D_LOCATION_BUFFER` when PBO is appropriate.
- **Dependencies:** Relies on resource core (`resource_init`, `resource_unload`, map binding), context APIs (BO map/copy/unmap, command submission), adapter/device limits, format metadata/caps, command stream emits, and swapchain linkage for frontbuffer/DC behavior.
- **Integration role:** Serves as the canonical data-coherency layer between CPU-visible memory, upload buffers, and GPU texture/renderbuffer representations. Swapchain, blit, view, and pipeline code depend on these invariants.
- **Risks and sharp edges:**  
  - Correctness depends on strict location-flag invariants; a missed validate/invalidate can yield stale reads or “no up-to-date location” errors.  
  - Several `FIXME`/unsupported paths (no3d upload/download, some multi-subresource descriptor updates) imply backend-dependent gaps.  
  - DC interop and map binding updates require careful synchronization (`cs_finish`, `wait_idle`), with potential contention/perf impact.  
  - Dynamic-texture perf sensitive: mapping without `DISCARD` is warned and may stall.
- **Study notes:**  
  - Build a mental model around per-subresource `locations` bitmasks and transitions during map/write/unmap/present.  
  - Follow `texture_resource_ops` to understand how generic resource APIs delegate to texture-specific behavior.  
  - For corruption/debug issues, inspect `wined3d_texture_update_desc()` and `texture_resource_sub_resource_map()` first; they reshape memory ownership and pitch/size assumptions.

