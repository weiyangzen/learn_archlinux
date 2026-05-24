# Research: sources/graphics/mesa/src/egl/drivers/haiku/egl_haiku.cpp

Source group: `group-020891-be591aec5b85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/egl/drivers/haiku/.editorconfig`

- **Purpose**: Local editor policy for Haiku EGL C++ sources.
- **Important configuration**:
  - Applies to `*.cpp`.
  - `charset=utf-8`, `end_of_line=lf`, `insert_final_newline=true`.
  - Tab-indented style with `indent_style=tab`, `indent_size=4`.
  - `trim_trailing_whitespace=true`.
- **Dependencies**: No runtime/code dependency; affects contributor tooling and formatting consistency.
- **Integration role**: Keeps style consistent for this driver subtree, reducing diff noise and merge friction.
- **Risks**:
  - Mixed tab/space conventions across repository can cause inconsistent formatting if global settings differ.
- **Study notes**:
  - Scope is only `*.cpp`; headers and other files are not explicitly covered here.

## FILE: `sources/graphics/mesa/src/egl/drivers/haiku/egl_haiku.cpp`

- **Purpose**: Implements Mesa EGL driver glue for Haiku platform: display init/teardown, context lifecycle, surface creation/destruction, `MakeCurrent`, and `SwapBuffers`.
- **Important symbols/configuration**:
  - Driver-private structs: `haiku_egl_display`, `haiku_egl_config`, `haiku_egl_context`, `haiku_egl_surface`.
  - Exported driver vtable: `extern "C" const _EGLDriver _eglDriver`.
  - Surface paths:
    - `haiku_create_window_surface` creates ST framebuffer from native window (`BitmapHook`), clears prior bitmap.
    - `haiku_create_pbuffer_surface` allocates offscreen framebuffer, sets size/stamp.
    - `haiku_create_pixmap_surface` is stubbed (`NULL`).
  - Swap path (`haiku_swap_buffers`):
    - Flushes resources/context, fences for throttling, flushes frontbuffer, swaps front/back texture pointers, invalidates FB state.
  - Display init:
    - `haiku_initialize_impl` creates software winsys/screen/display (`hgl_create_sw_winsys`, `sw_screen_create`, `hgl_create_display`).
    - Advertises EGL APIs/extensions (including context priority bits, colorspace, reusable sync, etc.).
    - Adds one hard-coded config in `haiku_add_configs_for_visuals`.
  - Context path:
    - `haiku_create_context`, `haiku_destroy_context`, `haiku_make_current`.
- **Dependencies**:
  - Mesa EGL core internals (`_egl*` APIs, config/context/surface helpers).
  - Gallium/State Tracker (`pipe_screen`, `st_context`, `st_api_make_current`, fences/flush).
  - Haiku-specific HGL wrappers (`hgl_*`, `BitmapHook`, `<Bitmap.h>`).
  - SW raster path (`inline_sw_helper.h`, `sw_screen_create`).
- **Integration role**:
  - Bridges EGL frontend calls into Haiku windowing + Gallium ST backend.
  - Owns resource handoff between EGL objects and HGL framebuffer/context objects.
  - Declares platform compatibility for `_EGL_PLATFORM_HAIKU`, `_EGL_PLATFORM_SURFACELESS`, and `_EGL_PLATFORM_DEVICE`.
- **Risks**:
  - `haiku_create_pixmap_surface` unimplemented, but config advertises `EGL_PIXMAP_BIT`; potential capability mismatch.
  - Single hard-coded config (`ConfigID=1`) with several TODO/default values may misrepresent real hardware/software capabilities.
  - `haiku_make_current` destroys old bound surfaces/contexts after rebinding; lifecycle expectations depend on EGL refcount semantics and could be fragile.
  - Multiple unconditional `printf` diagnostics (not guarded by `MESA_DEBUG`) can cause noisy stdout.
  - Limited error-path checks around winsys/screen/display creation.
- **Study notes**:
  - Trace object ownership transitions: `_eglInit*` / `_eglPut*` vs `hgl_destroy_*`.
  - Verify extension flags against actual backend support (especially colorspace/context-priority bits).
  - Review fence throttling behavior in `haiku_swap_buffers` for performance/latency tradeoffs.
  - Check whether pixmap support should be removed from advertised `SurfaceType` or implemented.

