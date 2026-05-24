# Research: sources/graphics/mesa/src/vulkan/wsi/wsi_common_win32.cpp

Source group: `group-021847-7d721d47e11d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/vulkan/wsi/wsi_common_private.h`

- **Purpose:** private cross-backend WSI contract for Vulkan swapchains/images in Mesa; defines shared structs, callbacks, feature flags, and backend entrypoints.
- **Key symbols/config:**
  - `WSI_DEBUG_*` bitflags and global `WSI_DEBUG`.
  - Image backends via `enum wsi_image_type` (`CPU`, `DRM`, `DXGI`, `METAL`) and per-backend param structs.
  - `struct wsi_image_info`: canonical image creation/config object; holds Vulkan create structs plus WSI-specific callbacks (`create_mem`, `finish_create`, memory-type selectors, `alloc_shm`).
  - Explicit sync model: `explicit_sync` in `wsi_image_info`, timeline slots `WSI_ES_ACQUIRE`/`WSI_ES_RELEASE`, and per-image timeline objects/fds.
  - `struct wsi_swapchain`: shared base object with state plus virtual function table (`acquire_next_image`, `queue_present`, `wait_for_present`, etc.).
  - Present timing tracking (`wsi_presentation_timing`, timing request types, refresh metadata).
- **Dependencies:** Vulkan core/KHR/EXT types, Mesa `vk_object`, `vk_sync`, perf trace (`cpu_trace`), optional `HAVE_LIBDRM` helpers.
- **Integration role:** this header is the glue used by platform backends (`x11`, `wayland`, `win32`, `metal`, `display`, `headless`) and common image/swapchain helpers.
- **Risks:**
  - High complexity from function-pointer-based polymorphism; backend misconfiguration can fail late.
  - Conditional behavior (`HAVE_LIBDRM`, platform defines) changes API surface.
  - Synchronization correctness depends on lock discipline around present timing and explicit/implicit sync transitions.
- **Study notes:** trace `wsi_swapchain_init` → `wsi_*_configure_image` → `wsi_create_image` paths, then compare how each backend fills `wsi_swapchain` vtable and handles explicit sync.

---

## `sources/graphics/mesa/src/vulkan/wsi/wsi_common_queue.h`

- **Purpose:** tiny thread-safe index queue primitive used by WSI code (`uint32_t` payloads).
- **Key symbols/config:**
  - `struct wsi_queue { u_vector, mtx_t, u_cnd_monotonic }`.
  - APIs: `wsi_queue_init/destroy/push/pull`.
  - `wsi_queue_pull` supports Vulkan-style timeout (`uint64_t timeout`) and maps wait results to `VK_SUCCESS`/`VK_TIMEOUT`/error.
- **Dependencies:** Mesa util concurrency/time (`u_cnd_monotonic`, `os_time_get_absolute_timeout`, `timespec_from_nsec`), dynamic vector (`u_vector`).
- **Integration role:** reusable blocking queue utility for swapchain image-index flow control.
- **Risks:**
  - `wsi_queue_init` fail path returns raw thread error code in a `VkResult` function (non-standard mapping risk).
  - Ordering semantics depend on `u_vector_remove` behavior; verify whether this is FIFO vs LIFO in util implementation.
  - No capacity bounding/backpressure beyond vector growth.
- **Study notes:** confirm `u_vector_remove` semantics and audit all callers for expected queue ordering and error handling assumptions.

---

## `sources/graphics/mesa/src/vulkan/wsi/wsi_common_wayland.c`

- **Purpose:** full Wayland WSI backend for Vulkan surfaces/swapchains, including format negotiation, dma-buf paths, presentation feedback, FIFO/commit-timing integration, explicit sync, and color/HDR management.
- **Key symbols/config:**
  - Core objects: `wsi_wl_display`, `wsi_wl_surface`, `wsi_wl_swapchain`, `wsi_wl_image`.
  - Format translation and modifier handling: DRM↔Vulkan↔`wl_shm` helpers and per-format modifier sets.
  - Protocol bindings/listeners: `zwp_linux_dmabuf_v1`, dma-buf feedback, `wp_presentation`, FIFO protocol, commit-timing, syncobj explicit sync, tearing control, color management.
  - Swapchain present/wait logic:
    - explicit sync acquire path via DRM timeline waits;
    - implicit sync path via `busy` flags and Wayland event dispatch;
    - present-id bookkeeping with fallback frame-callback path;
    - `wait_for_present` / `wait_for_present2` with forward-progress heuristics and timeout handling.
  - Color pipeline: colorspace capability discovery, optional color-surface use, HDR metadata validation/translation, Wayland image-description creation.
- **Dependencies:** Wayland client API + many unstable protocol headers, Mesa Vulkan/Wsi core, DRM fourcc, loader Wayland helpers, util threading/time/dynarray/hash/vector.
- **Integration role:** registers `wsi_interface` callbacks in `wsi_wl_init_wsi`; implements Wayland-specific behavior behind generic WSI swapchain API.
- **Risks:**
  - Concurrency complexity around `present_ids.lock`, dispatch ownership (`dispatch_in_progress`), and condition signaling.
  - Heavy protocol-version/feature matrix; behavior differs significantly with/without FIFO, commit-timing, presentation feedback, syncobj.
  - Heuristic fallbacks (e.g., finite-time assumptions for occlusion/frame callback) can trade strictness for forward progress.
  - Frequent `VK_ERROR_SURFACE_LOST_KHR` paths on protocol/setup failure; error recovery must be robust.
  - Modifier feedback reconfiguration marks swapchain `suboptimal`; app behavior depends on reacting correctly.
- **Study notes:** prioritize reading `wsi_wl_surface_create_swapchain`, `wsi_wl_swapchain_queue_present`, `wsi_wl_swapchain_wait_for_present*`, and dma-buf feedback listeners to understand lifecycle and pacing decisions.

---

## `sources/graphics/mesa/src/vulkan/wsi/wsi_common_win32.cpp`

- **Purpose:** Win32 WSI backend with two paths: hardware DXGI/D3D12 composition swapchain and software GDI fallback.
- **Key symbols/config:**
  - Core objects: `wsi_win32`, `wsi_win32_surface`, `wsi_win32_swapchain`, `wsi_win32_image`.
  - Image state machine: `WSI_IMAGE_IDLE` / `DRAWING` / `QUEUED`.
  - Surface capabilities: DXGI path constrains image count to 2; software path allows unbounded max.
  - Format/present mode exposure:
    - formats: `B8G8R8A8_{SRGB,UNORM}` (with optional `force_bgra8_unorm_first`);
    - DXGI present modes include `IMMEDIATE`, `MAILBOX`, `FIFO`; GDI exposes `FIFO` only.
  - DXGI integration: factory + DComp device creation, composition swapchain creation, buffer import via `create_image_memory`, optional image-blit mode (`wsi_dxgi_image_needs_blit`).
- **Dependencies:** Windows APIs (GDI), DXGI 1.4, D3D12, DirectComposition, Mesa Vulkan WSI/common/util threading.
- **Integration role:** populates Win32 `wsi_interface` in `wsi_win32_init_wsi`; bridges Vulkan swapchain calls to DXGI present or software blit.
- **Risks:**
  - DXGI ordering constraints drive strict image/state assumptions (2-image model).
  - Present timing extensions are effectively unsupported (`presentTimingSupported = VK_FALSE`).
  - Dual-path maintenance burden (DXGI vs GDI) and resource lifetime correctness (COM refs, DC/bitmap cleanup).
  - Failure handling in dynamic DLL/proc loading (`DXGI.DLL`, `DComp.DLL`) can disable hardware path.
- **Study notes:** follow `wsi_win32_surface_create_swapchain` branching, `wsi_create_dxgi_image_mem`, and `wsi_win32_queue_present*` to compare DXGI synchronization/state behavior vs software fallback.

