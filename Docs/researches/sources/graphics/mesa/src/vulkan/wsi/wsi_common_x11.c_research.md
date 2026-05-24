# Research: sources/graphics/mesa/src/vulkan/wsi/wsi_common_x11.c

Source group: `group-021848-cd8a2384ab29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/vulkan/wsi/wsi_common_x11.c`

**Purpose**
- Implements Mesa Vulkan WSI backend for X11 (`VK_ICD_WSI_PLATFORM_XCB` and `VK_ICD_WSI_PLATFORM_XLIB`).
- Covers surface support queries, surface creation, swapchain creation/destruction, image acquisition/presentation, present-wait, and X11 capability probing.
- Supports both hardware path (DRI3/Present/XFixes, optional explicit sync) and software path (`xcb_put_image`, optional MIT-SHM).

**Important symbols and configuration**
- Core state structs:
- `wsi_x11_connection`: per-`xcb_connection_t` capability cache (`has_dri3`, `has_present`, `has_dri3_modifiers`, `has_dri3_explicit_sync`, `is_xwayland`, `has_mit_shm`, etc.).
- `wsi_x11`: platform interface object with `mutex` + connection hash table.
- `wsi_x11_vk_surface`: union for Xlib/Xcb surface + `has_alpha`.
- `x11_image`: per-swapchain image (`pixmap`, damage region, fences, pending completion ring, optional syncobjs).
- `x11_swapchain`: swapchain runtime state, queues, two manager threads, status/error tracking, present progress condition variable.
- Public Vulkan entrypoints:
- `wsi_GetPhysicalDeviceXcbPresentationSupportKHR`, `wsi_GetPhysicalDeviceXlibPresentationSupportKHR`.
- `wsi_CreateXcbSurfaceKHR`, `wsi_CreateXlibSurfaceKHR`.
- Init/fini:
- `wsi_x11_init_wsi`, `wsi_x11_finish_wsi`.
- Tunables read from DRI options:
- `vk_x11_override_min_image_count`
- `vk_x11_strict_image_count`
- `vk_x11_ensure_min_image_count`
- `vk_xwayland_wait_ready`
- `vk_x11_ignore_suboptimal`
- Presentation mode policy:
- Exposes `IMMEDIATE`, `MAILBOX`, `FIFO`, `FIFO_RELAXED`.
- Dynamic min image count logic, with Xwayland- and mode-specific adjustments (`X11_SWAPCHAIN_MAILBOX_IMAGES` = 4).
- Suboptimal tracking is sticky via `chain->status` policy in `_x11_swapchain_result`.

**Dependencies**
- X stack: `Xlib-xcb`, XCB core + `dri3`, `present`, `xfixes`, `shm`, `randr`, optional `xshmfence`, optional keysyms.
- Vulkan/Mesa internals: `wsi_common_private.h`, `wsi_common_queue.h`, `vk_*` helpers, `wsi_swapchain_*`, `wsi_create_image`, `wsi_drm_wait_for_explicit_sync_release`.
- OS/util: atomics, threads (`thrd_*`, `mtx_*`, monotonic condvars), shared memory (`sys/shm.h`), BLAKE3 hashing, fd helpers.

**Integration role**
- Acts as the X11-specific adapter between generic Mesa WSI swapchain core and X server presentation mechanisms.
- Registers one `wsi_interface` for both XCB and XLIB, with shared logic and platform-specific extraction helpers.
- Uses per-connection probing/caching to avoid repeated extension/version queries.
- Integrates with app-facing Vulkan lifecycle:
- support checks -> surface creation -> capabilities/formats/modes -> swapchain create -> acquire/present/wait -> teardown.

**Behavioral highlights**
- Xwayland detection uses dedicated `XWAYLAND` extension first, falls back to RandR output-name heuristic.
- DRI3 compatibility check compares X server-provided GPU fd against Vulkan device via `can_present_on_device`.
- Two-thread swapchain model:
- `x11_manage_present_queue`: drains app present queue, optionally waits on render fence, submits Present.
- `x11_manage_event_queue`: blocks on Present special events, handles COMPLETE/IDLE/CONFIGURE, updates status and wakes waiters.
- Damage handling:
- Hardware path uses XFixes region and passes it to Present.
- Software path can upload per-rectangle or line-chunked full image depending on request size limits.
- Present ID / wait support:
- Tracks per-image pending completion serials and propagates `present_id` progress for `wait_for_present`.

**Risks and sharp edges**
- Concurrency complexity:
- Multiple locks/conds/threads with sticky status propagation; correctness depends on careful ordering.
- Pending completion array is bounded (`128`); code blocks when full, but high-rate workloads depend on event draining.
- Xwayland heuristics:
- Legacy detection via output name could be brittle if naming conventions change.
- Suboptimal signaling:
- Intentionally sticky and policy-heavy; some transitions (flip/copy/modifier changes) may produce noisy or conservative `VK_SUBOPTIMAL_KHR`.
- Software path performance:
- `xcb_put_image` row-by-row fallback can be expensive on large frames or remote X latency.
- Allocation callback constraints:
- Worker-thread paths correctly avoid app allocator in some spots, but this area is spec-sensitive and easy to regress.
- Feature variability:
- Behavior differs materially by compile flags (`HAVE_X11_DRM`, `HAVE_DRI3_EXPLICIT_SYNC`, `HAVE_SYS_SHM_H`).

**Study notes**
- First read targets for control flow:
- `x11_surface_create_swapchain`
- `x11_acquire_next_image`
- `x11_queue_present`
- `x11_manage_present_queue`
- `x11_manage_event_queue`
- For status/error semantics, focus on `_x11_swapchain_result` + `x11_swapchain_notify_error`.
- For modifier-driven reallocation behavior, follow:
- `wsi_x11_get_dri3_modifiers`
- `wsi_x11_recompute_dri3_modifier_hash`
- `wsi_x11_swapchain_query_dri3_modifiers_changed`
- For platform-policy debugging, correlate DRI options with:
- min image count decisions
- wait-for-fence workaround on Xorg/Xwayland
- suboptimal suppression via `vk_x11_ignore_suboptimal`.

