# Research: sources/graphics/mesa/src/egl/drivers/wgl/egl_wgl.c

Source group: `group-020892-33a23cf2856e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/egl/drivers/wgl/egl_wgl.c`

**Purpose**
- Implements Mesa’s EGL driver backend for Windows via WGL/STW, wiring EGL entrypoints (`Initialize`, `CreateContext`, `MakeCurrent`, surfaces, images, sync, swap) to Gallium state tracker + STW helpers.
- Bridges EGL object lifecycle/state rules to Win32/WGL-specific framebuffer/context primitives.

**Important symbols/configuration**
- Config handling:
  - `wgl_add_config`, `wgl_add_configs`, `wgl_match_config` convert `stw_pixelformat_info` into `_EGLConfig`, merge compatible single/double-buffer variants, and filter unsupported surface types.
  - Rejects non-RGBA pixel formats and accumulation-buffer visuals.
- Display init/teardown:
  - `wgl_initialize_impl`, `wgl_initialize`, `wgl_terminate`, `wgl_display_release`, `wgl_display_destroy`.
  - Tracks `ref_count` to survive `eglTerminate` while a context remains current.
- Context/surface lifecycle:
  - `wgl_create_context`, `wgl_destroy_context`, `wgl_create_window_surface`, `wgl_create_pbuffer_surface`, `wgl_destroy_surface`, `wgl_make_current`.
  - Context profile/flags mapping to WGL attrs (`CORE/COMPAT/ES`, debug, forward-compatible, reset strategy).
- Extension exposure during init:
  - Enables several EGL extensions (`KHR_no_config_context`, `KHR_surfaceless_context`, image/sync extensions, context priority, colorspace when sRGB RT format is supported, etc.).
- Image + sync:
  - `wgl_create_image_khr*` maps EGL image targets to STW image creation.
  - `wgl_create_sync_khr`, `wgl_client_wait_sync_khr`, `wgl_wait_sync_khr`, `wgl_signal_sync_khr` support fence and reusable sync with pipe fences/Win32 events.
- Driver vtable:
  - `_eglDriver` struct exports all function pointers as this backend’s EGL implementation.

**Dependencies**
- EGL core internals: `_egl*` object/init/bind/query/error helpers.
- STW layer: context/framebuffer/image/pixelformat/device/interop APIs (`stw_*`).
- Gallium/pipe: `pipe_screen`, `pipe_context`, fence operations, format checks.
- Mesa state tracker: `st_context_flush`, `st_context_teximage`.
- Win32/WGL APIs: `HDC`, `GetClientRect`, `GetDC/ReleaseDC`, `GdiFlush`, `CreateEvent`, `WaitForSingleObject`, etc.
- GL dispatch/glapi for flush: `CALL_Flush(GET_DISPATCH(), ())`.

**Integration role**
- Acts as the glue layer between EGL frontend semantics and Windows-native rendering objects in Mesa.
- Owns conversion between EGL abstractions and STW/Gallium objects, plus extension capability signaling to applications.
- Handles robustness edge cases around rebinding/reinitialization and preserves EGL-side resource semantics.

**Risks**
- Refcount/lifecycle complexity (`wgl_initialize`/`wgl_display_release`/`wgl_make_current`) can cause leaks or premature destruction if invariants break.
- `wgl_make_current` rollback path is complex; partial failure handling is defensive but hard to reason about.
- Thread/concurrency concerns around sync refcounts (`Interlocked*`) and object state transitions.
- Surface dimension query relies on `GetClientRect` of `hWnd`; assumptions may differ for offscreen/pbuffer behavior.
- Extension advertisement is capability-sensitive; mismatches with actual backend behavior could expose invalid API paths.

**Study notes**
- Trace `eglMakeCurrent` -> `_eglBindContext` -> `stw_make_current` -> cleanup/rollback for correctness understanding.
- Verify config dedup/merge logic (`stw_config[0/1]`) against single vs double buffer usage.
- Follow `CreateImageKHR` and sync paths to confirm error translation and ownership rules.
- Review interaction of `eglTerminate` with current context retention, since comments indicate spec-driven tradeoffs.

---

## FILE: `sources/graphics/mesa/src/egl/drivers/wgl/egl_wgl.h`

**Purpose**
- Declares WGL EGL backend private data structures and type-cast helpers used by `egl_wgl.c`.

**Important symbols/configuration**
- `struct wgl_egl_display`: embeds `pipe_frontend_screen`, parent `_EGLDisplay`, `ref_count`, `pipe_screen`.
- `struct wgl_egl_config`: EGL config + two STW pixel-format slots (`stw_config[2]`) for buffer-mode variants.
- `struct wgl_egl_context`: wraps `_EGLContext` with `stw_context *`.
- `struct wgl_egl_surface`: wraps `_EGLSurface` with `stw_framebuffer *`.
- `struct wgl_egl_image`: wraps `_EGLImage` with `stw_image *`.
- `struct wgl_egl_sync`: wraps `_EGLSync` with refcount + either `pipe_fence_handle *` or Win32 `HANDLE event`.
- Casting macros:
  - `_EGL_DRIVER_STANDARD_TYPECASTS(wgl_egl)`
  - `_EGL_DRIVER_TYPECAST(wgl_egl_image, ...)`
  - `_EGL_DRIVER_TYPECAST(wgl_egl_sync, ...)`

**Dependencies**
- EGL internal headers (`eglconfig.h`, `egldisplay.h`, `egldriver.h`, `eglimage.h`, `eglsync.h`).
- Win32 `windows.h` and STW pixelformat types.

**Integration role**
- Provides the object model that lets EGL core objects carry backend-specific WGL/STW state through driver callbacks.

**Risks**
- `ref_count` is plain `int` in struct; correctness depends on consistent atomic ops by callers.
- Dual config storage (`stw_config[2]`) requires strict index discipline (single vs double buffer) across code paths.

**Study notes**
- Keep this header aligned with lifecycle assumptions in `egl_wgl.c`; most correctness issues come from ownership/refcount handling rather than declarations.

