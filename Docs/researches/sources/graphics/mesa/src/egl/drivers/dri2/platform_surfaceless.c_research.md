# Research: sources/graphics/mesa/src/egl/drivers/dri2/platform_surfaceless.c

Source group: `group-020889-3e9de1d5d202`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/egl/drivers/dri2/egl_dri2.c`

- **Purpose**
  - Core DRI2 EGL driver implementation: owns driver entrypoints (`_eglDriver`), common context/surface/image/sync flows, config translation, platform dispatch through `dri2_egl_display_vtbl`, and extension exposure.
- **Important symbols / configuration**
  - Config and format plumbing: `dri2_add_config`, `dri2_get_dri_config`, `dri2_add_pbuffer_configs_for_visuals`, `dri2_to_egl_attribute_map`, `dri2_pbuffer_visuals`.
  - Lifecycle: `dri2_initialize`, `dri2_terminate`, `dri2_display_create`, `dri2_display_destroy`, refcount via `p_atomic_*`.
  - Context path: `dri2_create_context`, `dri2_fill_context_attribs`, `dri2_create_context_attribs_error`, API mapping (`__DRI_API_*`).
  - Surface/swap path: `dri2_make_current`, `dri2_swap_buffers`, `dri2_swap_buffers_with_damage`, `dri2_set_damage_region`, fence propagation via `dri2_surf_update_fence_fd`.
  - Image path: `dri2_create_image_khr*`, dma-buf import/export validators (`dri2_check_dma_buf_attribs`, `dri2_check_dma_buf_format`, `dri2_query_dma_buf_*`), `image_lookup_extension`.
  - Sync path: `dri2_create_sync`, `dri2_client_wait_sync`, `dri2_signal_sync`, `dri2_dup_native_fence_fd`.
  - Platform toggles/macros: `HAVE_LIBDRM`, `HAVE_WAYLAND_PLATFORM`, `HAVE_X11_PLATFORM`, `HAVE_ANDROID_PLATFORM`, `HAVE_BIND_WL_DISPLAY`.
- **Dependencies**
  - Mesa EGL core (`_egl*` helpers), DRI interfaces (`dri_*` helpers), Gallium `pipe_screen` caps, DRM fourcc/prime, Wayland/X11 platform helpers, libsync and threading (`mtx_t`, `cnd_t`).
- **Integration role**
  - Acts as the shared “engine room” for all DRI2 platforms; platform files provide vtbl callbacks and loader extensions, while this file handles generic EGL semantics and DRI interop.
- **Risks**
  - Lock/refcount correctness is critical; many paths manually lock/unlock and early-return.
  - Fence FD ownership rules are subtle (close/dup/transfer semantics across Android/native fence and swap paths).
  - dma-buf validation is spec-sensitive and easy to regress (plane/modifier consistency, attribute completeness).
  - Context rebind failure recovery in `dri2_make_current` has complex fallback behavior; hard to test exhaustively.
- **Study notes**
  - Trace one full frame: `eglMakeCurrent` → draw → `eglSwapBuffers` with/without damage and mutable render buffer.
  - Cross-check extension flags in `dri2_setup_screen` against each platform’s actual callback support.
  - Review fd lifecycle around dual-GPU (`fd_render_gpu` vs `fd_display_gpu`) and screen creation.

---

## `sources/graphics/mesa/src/egl/drivers/dri2/egl_dri2.h`

- **Purpose**
  - Shared DRI2 EGL internal header defining platform vtbl contract, driver-private structs (`dri2_egl_display/context/surface/config/image/sync`), and cross-platform helper APIs.
- **Important symbols / configuration**
  - `struct dri2_egl_display_vtbl`: required/optional platform callbacks (surface creation, swap, image, query, shared-buffer mode, etc.).
  - `struct dri2_egl_display`: global per-display state (screens, fds, driver name, caps flags, per-platform fields).
  - `struct dri2_egl_surface`: unified surface state with platform-specific unions/fields, buffer age tracking, fences.
  - Helper inlines: `dri2_egl_display_lock`, `dri2_egl_error_unlock`, `combine_u32_into_u64`.
  - Platform init/teardown declarations with compile-time stubs for disabled platforms.
- **Dependencies**
  - EGL core internal headers, Mesa DRI interfaces, platform headers (X11/Wayland/Android/GBM) under feature macros.
- **Integration role**
  - Defines ABI between shared logic (`egl_dri2.c`) and platform backends (`platform_*.c`); centralizes state layout used across all files in this group.
- **Risks**
  - Struct field coupling is high; changes can silently break platform code.
  - Heavy `#ifdef` matrix can hide bit-rot on less-tested build configurations.
- **Study notes**
  - Use this file as the map before reading platform implementations.
  - Track which vtbl members are mandatory vs optional and where shared code assumes presence.

---

## `sources/graphics/mesa/src/egl/drivers/dri2/platform_android.c`

- **Purpose**
  - Android-specific DRI2 backend: ANativeWindow/gralloc interop, buffer dequeue/queue lifecycle, fence handling, Android extension enablement, and visual/config policy.
- **Important symbols / configuration**
  - Buffer import: `droid_create_image_from_native_buffer` via `u_gralloc_*` metadata and `dri2_from_dma_bufs`.
  - Surface lifecycle: `droid_create_surface`, `droid_destroy_surface`, `update_buffers`, `droid_window_dequeue_buffer`/`enqueue_buffer`/`cancel_buffer`.
  - Sync/fence flow: `handle_in_fence_fd`, `close_in_fence_fd`, out-fence transfer in queue path.
  - Mutable render buffer: `droid_set_shared_buffer_mode`, `droid_display_shared_buffer`, `__DRI_MUTABLE_RENDER_BUFFER_LOADER`.
  - Init path: `dri2_initialize_android` (device probing, swrast fallback, extension toggles, config generation, vtbl install).
  - Visual policy: `droid_add_configs_for_visuals` (HAL format ordering workaround, BGRA suppression when RGBA available).
- **Dependencies**
  - Android NDK window APIs, gralloc abstraction (`u_gralloc`), sync (`sync_wait`), DRM fourcc/modifiers, DRI loader extensions.
- **Integration role**
  - Supplies Android vtbl and loader extensions into common DRI2 core; bridges EGL semantics to ANativeWindow producer-consumer model.
- **Risks**
  - Fence ownership/closure mistakes can leak FDs or deadlock.
  - Buffer age bookkeeping depends on stable ANativeWindow buffer identity; recreation/reset logic is fragile.
  - Behavior differences by `ANDROID_API_LEVEL` and environment flags (`MESA_ANDROID_NO_KMS_SWRAST`) complicate test coverage.
- **Study notes**
  - Validate paths separately for pure swrast, kms_swrast, and hardware.
  - Pay attention to comments documenting intentional spec deviations for pbuffer/front/back behavior.

---

## `sources/graphics/mesa/src/egl/drivers/dri2/platform_android.h`

- **Purpose**
  - Compatibility shim for Android API levels `< 26`, adapting legacy `ANativeWindow` internals to modern `ANativeWindow_*` call surface.
- **Important symbols / configuration**
  - Re-declared query enums (`ANATIVEWINDOW_QUERY_*`) and inline wrappers (`ANativeWindow_*` operations, `ANativeWindow_query` guard).
  - Compiled only when `ANDROID_API_LEVEL < 26`.
- **Dependencies**
  - Legacy Android window structs/APIs plus DRI2 headers.
- **Integration role**
  - Lets `platform_android.c` use one API style across old/new Android builds.
- **Risks**
  - Legacy ABI assumptions can drift from vendor implementations.
  - Limited query whitelist may reject newer query constants unexpectedly on old-path code.
- **Study notes**
  - Keep this file small and strict; any new Android window call in `.c` may need a shim addition here.

---

## `sources/graphics/mesa/src/egl/drivers/dri2/platform_device.c`

- **Purpose**
  - Backend for `EGL_PLATFORM_DEVICE_EXT`: pbuffer-centric rendering on explicit EGLDevice (DRM or software), without window-system surfaces.
- **Important symbols / configuration**
  - Surface/image handling: `dri2_device_create_surface`, `device_image_get_buffers`, `device_alloc_image`, `device_free_images`.
  - Loader extension sets: `image_loader_extensions` vs `swrast_loader_extensions` (includes pbuffer loaders and image lookup).
  - Device selection: `device_get_fd`, `device_probe_device`, `device_probe_device_sw`.
  - Init: `dri2_initialize_device` chooses DRM/software path, creates screen, sets WL bind capability, adds pbuffer configs, installs vtbl.
- **Dependencies**
  - EGL device list/query APIs, libdrm node helpers, Mesa loader and DRI screen creation.
- **Integration role**
  - Reuses common DRI2 core while providing minimal platform vtbl for device-only usage.
- **Risks**
  - FD selection logic must match requested node type and software fallback rules; easy mismatch with caller expectations.
  - ForceSoftware interactions with explicit hardware device are policy-heavy and could surprise apps.
- **Study notes**
  - Compare with surfaceless backend to understand differences between explicit device selection and auto-probing.

---

## `sources/graphics/mesa/src/egl/drivers/dri2/platform_drm.c`

- **Purpose**
  - GBM/DRM platform backend: window-surface creation over `gbm_surface`, BO lifecycle/aging, swap behavior, and DRM-specific image/pixmap/auth flows.
- **Important symbols / configuration**
  - GBM surface hooks: `lock_front_buffer`, `release_buffer`, `has_free_buffers`.
  - Buffer management: `get_back_bo`, `destroy_oldest_unused_bo`, `dri2_drm_swap_buffers`, `dri2_drm_query_buffer_age`.
  - Loader callbacks: `dri2_drm_image_get_buffers`, swrast put/get image paths.
  - Config compatibility: `dri2_drm_config_is_compatible` and `drm_add_configs_for_visuals`.
  - Init/teardown: `dri2_initialize_drm`, `dri2_teardown_drm`; integrates existing or owned GBM device and render/display fd split.
- **Dependencies**
  - libdrm, GBM internals (`gbm_dri_*`), Mesa loader/DRI APIs, EGL device/global device list.
- **Integration role**
  - Connects common DRI2 EGL logic to KMS/GBM allocator + scanout-oriented buffer management.
- **Risks**
  - BO lock/age bookkeeping errors can cause starvation or incorrect reuse.
  - Render/display GPU split requires strict fd/screen compatibility handling.
  - Manual cleanup of BOs and owned device lifetime must stay aligned with gbm ownership flags.
- **Study notes**
  - Follow one swap cycle with buffer age changes and `current/back/locked` transitions.
  - Inspect modifier-aware BO allocation branches for format/protection interactions.

---

## `sources/graphics/mesa/src/egl/drivers/dri2/platform_surfaceless.c`

- **Purpose**
  - Surfaceless EGL backend: creates pbuffer-style offscreen surfaces without native window system, with DRM-probed or pure software driver paths.
- **Important symbols / configuration**
  - Surface/image flow: `dri2_surfaceless_create_surface`, `surfaceless_image_get_buffers`, `surfaceless_alloc_image`, `surfaceless_free_images`.
  - Loader extensions: separate sets for hardware image loader, swrast, and kopper.
  - Device probing: `surfaceless_probe_device` (iterates EGL devices, optional user-preferred GPU), `surfaceless_probe_device_sw`.
  - Init: `dri2_initialize_surfaceless` chooses probe/fallback, runs common screen setup, adds pbuffer configs, installs vtbl.
- **Dependencies**
  - EGL global device list, libdrm node utilities, DRI screen creation, optional Wayland helper path for device naming.
- **Integration role**
  - Provides the simplest non-window platform implementation while still sharing DRI2 core context/image/sync behavior.
- **Risks**
  - Complex probe retry loop with fd/device-name cleanup is error-prone.
  - Loader extension selection (`kopper`/`swrast`/image) must stay consistent with detected driver mode.
  - Duplicate `image_lookup_extension` entry in `kopper_loader_extensions` looks suspicious and merits verification.
- **Study notes**
  - Compare cleanup paths on probe failure to ensure no fd leaks.
  - Confirm behavior when `EGL_DEVICE_EXT` attribute constrains device selection.

