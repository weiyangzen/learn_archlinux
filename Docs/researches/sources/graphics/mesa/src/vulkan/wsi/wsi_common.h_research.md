# Research: sources/graphics/mesa/src/vulkan/wsi/wsi_common.h

Source group: `group-021845-3ec19468618e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/vulkan/wsi/meson.build`

- **Purpose**
  - Defines how Vulkan WSI common code is composed and built in Mesa, with platform-conditional source inclusion and generated WSI entrypoint code.
- **Important symbols/configuration**
  - `files_vulkan_wsi`, `links_vulkan_wsi`, `platform_deps`: central build aggregation lists.
  - Platform gates: `with_platform_x11`, `with_platform_wayland`, `with_platform_windows`, `with_platform_macos`, `system_has_kms_drm`, `with_platform_android`.
  - Wayland protocol sources from `wp_files[...]` (fifo, commit-timing, dmabuf, presentation-time, tearing-control, syncobj, color-management).
  - `wsi_entrypoints` custom target runs `vk_entrypoints_gen` over `vk_api_xml` and emits `wsi_common_entrypoints.{h,c}` with `--weak` and `--prefix wsi`.
  - `libvulkan_wsi` is a `static_library` with hidden symbols and `build_by_default: false`.
  - `idep_vulkan_wsi`: uses `link_whole` (non-VS) to preserve weak overload behavior; VS backend uses `link_with` workaround.
- **Dependencies**
  - Core deps include `vulkan_wsi_deps`, `dep_libdrm`, `dep_libudev`, Vulkan util/runtime headers, XML config, mesautil, `idep_blake3`, plus platform-specific deps like `dep_dxheaders`.
- **Integration role**
  - Produces reusable WSI static lib + dependency handles consumed by Vulkan drivers/backends.
  - Encodes cross-platform feature matrix at build time.
- **Risks**
  - Build behavior differs by backend (`vs` vs others), which can hide link/entrypoint issues.
  - Platform feature mismatches can silently exclude functionality if flags/deps are missing.
- **Study notes**
  - Track where `idep_vulkan_wsi` is consumed by drivers to understand link-whole impact.
  - Inspect `vk_entrypoints_gen` output for generated dispatch behavior.

---

## `sources/graphics/mesa/src/vulkan/wsi/wsi_common.c`

- **Purpose**
  - Implements shared Vulkan WSI runtime logic: device init/teardown, surface/swapchain entrypoints, image allocation/blit paths, synchronization, present flow, and EXT present timing support.
- **Important symbols/configuration**
  - Global debug parsing via `MESA_VK_WSI_DEBUG` into `WSI_DEBUG` flags (`buffer`, `sw`, `linear`, `dxgi`, `nowlts`, etc.).
  - Present-mode override via `MESA_VK_WSI_PRESENT_MODE`; headless override via `MESA_VK_WSI_HEADLESS_SWAPCHAIN`.
  - `wsi_device_init()` loads Vulkan function pointers, queries physical-device capabilities, initializes per-platform WSI backends, and sets feature flags (`has_present_wait`, timeline semaphore/export support, timestamp support).
  - Swapchain lifecycle: `wsi_swapchain_init()`, `wsi_CreateSwapchainKHR()`, `wsi_swapchain_finish()`, `wsi_DestroySwapchainKHR()`.
  - Acquire/present path: `wsi_common_acquire_next_image2()`, `wsi_common_queue_present()` with semaphore/fence signaling, optional blit queues, DMA-BUF/explicit-sync handling.
  - Present timing extension path:
    - Capability plumbing (`wsi_surface_capabilities_add_present_stages`, `wsi_GetPhysicalDeviceSurfaceCapabilities2KHR`).
    - Request queueing and completion (`wsi_common_allocate_timing_request`, `wsi_swapchain_present_timing_notify_completion`).
    - Query APIs (`wsi_GetPastPresentationTimingEXT`, `wsi_GetSwapchainTimingPropertiesEXT`, `wsi_GetSwapchainTimeDomainPropertiesEXT`).
  - Memory/type helpers: `wsi_select_memory_type()` with fallbacks; CPU/buffer/image blit configuration and command recording.
- **Dependencies**
  - Mesa Vulkan common infrastructure (`vk_device`, `vk_queue`, `vk_sync`, `vk_util`, `vk_format`, alloc helpers, outarray helpers).
  - Optional DRM/libudev/libdrm pathways for DMA-BUF and explicit sync.
  - Platform-specific backend hooks (`wsi_x11_*`, `wsi_wl_*`, `wsi_win32_*`, `wsi_display_*`, `wsi_metal_*`, headless).
- **Integration role**
  - Serves as the central backend-agnostic WSI engine; platform files provide surface/swapchain backend implementations through `wsi_interface`.
  - Exposes Vulkan ICD entrypoints for surface/swapchain operations and routes work to backend interface methods.
- **Risks**
  - High complexity in synchronization and multi-queue submit sequencing; easy regression area for deadlocks, missed signals, and ordering bugs.
  - Many conditional compile/runtime paths (`HAVE_LIBDRM`, platform macros, feature checks) increase behavior variance across environments.
  - Manual resource lifetime management is extensive; partial-failure cleanup correctness is critical.
  - Queue family bitmasks assume `<=64` queue families; relies on assertions.
  - Present timing code contains CTS-driven behavior quirks; spec/CTS divergence can create fragile logic.
- **Study notes**
  - Follow `wsi_interface` implementations per platform to understand `create_swapchain`, `queue_present`, and capability methods.
  - Trace one end-to-end frame through `wsi_common_acquire_next_image2` → `wsi_common_queue_present`.
  - Focus review/testing on explicit sync, separate blit queues, and EXT_present_timing state transitions.

---

## `sources/graphics/mesa/src/vulkan/wsi/wsi_common.h`

- **Purpose**
  - Declares shared WSI public/internal interfaces, device state (`struct wsi_device`), helper macros, and common entrypoints used across Vulkan drivers/platform backends.
- **Important symbols/configuration**
  - Entry point tables: `wsi_instance_entrypoints`, `wsi_physical_device_entrypoints`, `wsi_device_entrypoints`.
  - `VK_ICD_WSI_PLATFORM_MAX` and per-platform interface array `wsi[VK_ICD_WSI_PLATFORM_MAX]`.
  - `struct wsi_device`:
    - Capability/state fields (memory props, queue support bitmasks, timestamps, DRM/PCI info, semaphore handle support).
    - Behavior toggles (software path, linear preference, adaptive sync, present wait, headless/extent overrides, unordered submit disabling).
    - Platform-specific callback groups (`x11`, `win32`, `metal`, `wayland`).
    - Core Vulkan function pointers (`PFN_vk*`) loaded at init.
    - Driver hooks (`set_memory_ownership`, `can_present_on_device`, `get_blit_queue`).
  - API surface includes init/finish, acquire/present helpers, swapchain-image creation helper, usage/capability helpers.
  - Handle cast helpers/macros for ICD surface types.
- **Dependencies**
  - Vulkan headers (`vulkan.h`, `vk_icd.h`) plus Mesa utility and Vulkan helper headers (`vk_alloc`, `vk_dispatch_table`, `vk_internal_exts`, `vk_util`, util list/log).
- **Integration role**
  - Contract layer between common WSI logic (`wsi_common.c`), platform-specific WSI backends, and driver-specific Vulkan plumbing.
- **Risks**
  - Large mutable state struct increases coupling; field semantics must remain consistent with `wsi_common.c` expectations.
  - Function-pointer table correctness is essential; missing/invalid pointers fail late at runtime.
- **Study notes**
  - Read alongside `wsi_common_private.h` and platform backend headers to map full `wsi_interface` contract.
  - Use this file as the canonical map of feature flags/callbacks before debugging runtime behavior.

