# Research: sources/graphics/mesa/src/virtio/vulkan/vn_wsi.c

Source group: `group-021820-b782445c18e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/virtio/vulkan/vn_wsi.c`

- **Purpose:** Venus (virtio Vulkan) WSI bridge layer over Mesa common WSI, including swapchain lifecycle, WSI image/memory handling, present/acquire synchronization, and async present threading.
- **Important symbols/configuration:**
- `struct vn_swapchain`: per-swapchain bookkeeping with `mutex` and `acquire_mutex`, linked in `dev->chains`.
- `vn_wsi_init` / `vn_wsi_fini`: initialize and tear down `wsi_device`; decides `sw_device` fallback and sets `supports_modifiers`.
- `vn_wsi_create_image`: applies Venus-specific image create tweaks (Intel alias-bit workaround, forced linear tiling for legacy scanout hints).
- `vn_wsi_memory_info_init`: records WSI-dedicated allocations and links memory to buffer/image objects.
- `vn_wsi_validate_image_format_info`: filters DRM modifiers based on perf/debug knobs and multi-plane safety constraints.
- `vn_wsi_fence_wait`, `vn_wsi_sync_wait`, `vn_wsi_flush`: explicit/implicit sync bridging around async present and sync-fd waits.
- `vn_wsi_clone_present_info`: deep copy of `VkPresentInfoKHR` plus recognized `pNext` structs for async handoff.
- `vn_wsi_present_thread` / `vn_wsi_present_async`: background queue present path with lock orchestration and result propagation.
- Vulkan entrypoints: `vn_CreateSwapchainKHR`, `vn_DestroySwapchainKHR`, `vn_AcquireNextImage2KHR`, `vn_QueuePresentKHR`.
- Runtime behavior toggles: `VN_DEBUG(WSI)`, `VN_PERF(NO_TILED_WSI_IMAGE)`, `VN_PERF(NO_ASYNC_PRESENT)`.
- Vendor/compositor special-case logic: Nvidia spoofing of PCI/DRM properties (except app name `"gamescope"`) to force safer WSI path.
- **Dependencies:**
- Mesa common WSI (`wsi_device_init`, `wsi_common_queue_present`, `wsi_common_acquire_next_image2`, etc.).
- Venus core types/modules (`vn_device`, `vn_queue`, `vn_image`, `vn_physical_device`, renderer BO sync export).
- Vulkan extension/property plumbing (`VK_EXT_image_drm_format_modifier`, external memory/sync fd imports, present extension structs).
- Threading/sync primitives (`simple_mtx`, `mtx`, `cnd`, `u_thread_create`, `sync_wait`).
- **Integration role:**
- Sits between app-facing Vulkan WSI calls and Mesa common WSI internals.
- Adapts common WSI assumptions to virtio/renderer realities (modifier constraints, fencing model gaps, platform quirks).
- Coordinates async present thread with per-queue and per-swapchain locking to avoid present/acquire races.
- **Risks / sharp edges:**
- Busy-wait (`while (pending) thrd_yield`) can waste CPU under contention.
- Complex lock choreography (`queue_mutex` + chain mutexes + acquire mutexes) is deadlock-prone if future call ordering changes.
- `vn_wsi_chain_lookup` asserts existence; unexpected lifecycle/order bugs become hard asserts.
- Present result handling for async path is partial (`TODO` for per-chain results).
- Nvidia/compositor spoofing relies on app-name heuristic and may be fragile.
- Multi-plane modifier rejection is conservative; may reduce capability but protects virgl/Xwayland interop.
- **Study notes:**
- Trace call chain from `vn_QueuePresentKHR` to async thread to `wsi_common_queue_present`.
- Verify where `vn_wsi_fence_wait` and `vn_wsi_sync_wait` are invoked in queue submit paths.
- Cross-check extension enablement assumptions in comments versus actual instance/device extension negotiation code.
- Review how `wsi_common_get_memory` and `img->wsi.blit_mem` are populated to understand acquire-time sync-fd import correctness.

### `sources/graphics/mesa/src/virtio/vulkan/vn_wsi.h`

- **Purpose:** Public WSI interface for Venus internals, with platform-enabled declarations and platform-disabled inline stubs.
- **Important symbols/configuration:**
- Guarded by `#ifdef VN_USE_WSI_PLATFORM`.
- Declares lifecycle (`vn_wsi_init/fini`), image/memory helpers, format validation, and sync helpers (`fence_wait`, `sync_wait`, `flush`).
- Stub mode returns success/no-op for most functions, except `vn_wsi_create_image` returns `VK_ERROR_OUT_OF_HOST_MEMORY` (explicit unsupported behavior).
- **Dependencies:**
- `vn_common.h` for Venus common types/macros.
- `wsi_common.h` for WSI shared types like `wsi_image_create_info`.
- **Integration role:**
- Central abstraction boundary so callers can compile with or without platform WSI support.
- Lets higher-level Venus code call WSI helpers uniformly regardless of build configuration.
- **Risks / sharp edges:**
- Stub behavior differences can hide missing WSI support until runtime paths hit `vn_wsi_create_image`.
- Callers must handle no-op sync helpers correctly in non-WSI builds.
- **Study notes:**
- Audit callsites for assumptions that WSI is always active.
- Confirm build configs defining `VN_USE_WSI_PLATFORM` for target platforms and CI coverage of both branches.

