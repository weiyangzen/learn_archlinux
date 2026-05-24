# Research: sources/graphics/mesa/src/gallium/frontends/hgl/hgl_context.h

Source group: `group-021181-066624e1cde1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/frontends/hgl/.editorconfig`
- **Purpose:** Enforces tab-based indentation for C/C++ source/header files in this frontend.
- **Important config:** `indent_style = tab` for `*.{c,h,cpp,hpp}`.
- **Integration role:** Keeps style consistent with surrounding Mesa/Gallium code conventions.
- **Risks:** Mixed editor settings can still produce whitespace churn if tab width differs locally.
- **Study notes:** Small but useful signal that this subtree expects hard tabs, not spaces.

### `sources/graphics/mesa/src/gallium/frontends/hgl/hgl.c`
- **Purpose:** Implements the Haiku GL (HGL) Gallium frontend bridge: display/context creation, framebuffer lifecycle, attachment validation, and front-buffer flushing.
- **Important symbols/configuration:**
  - Cast helpers: `hgl_st_context`, `hgl_st_framebuffer`.
  - Drawable hooks: `hgl_st_framebuffer_flush_front`, `hgl_st_framebuffer_validate`.
  - Texture allocation path: `hgl_st_framebuffer_validate_textures`.
  - Frontend screen param hook: `hgl_st_manager_get_param` returns `1` for `ST_MANAGER_BROKEN_INVALIDATE`.
  - Object constructors/destructors: `hgl_create_st_framebuffer`, `hgl_destroy_st_framebuffer`, `hgl_create_context`, `hgl_destroy_context`, `hgl_create_display`, `hgl_destroy_display`.
  - Visual setup: `hgl_get_st_visual`.
  - Debug macros gated by `MESA_DEBUG`.
- **Dependencies:**
  - Gallium/mesa state tracker APIs (`st_api_create_context`, `st_context_flush`, `st_destroy_context`, `st_screen_destroy`).
  - Pipe interfaces (`pipe_screen`, `pipe_resource`, `pipe_frontend_drawable`).
  - Mesa util helpers (`p_atomic_*`, `pipe_resource_reference`, format helpers).
- **Integration role:** Acts as the frontend adapter between Haiku-side windowing/winsys context (`winsysContext`) and Gallium state tracker drawable/context expectations.
- **Risks/edge cases:**
  - `hgl_get_st_visual` uses `visual->buffer_mask |= ...`; caller must provide a zeroed `st_visual` or stale bits persist.
  - Resize/attachment logic relies on `buffer->newWidth/newHeight` being updated externally before validate; otherwise allocations may lag or mismatch.
  - Front flush currently passes `NULL` pipe context to `flush_frontbuffer` (comment notes possible hw renderer caveat).
  - `hgl_st_context` helper is defined but not used in this file, suggesting dead code or missing call sites.
- **Study notes:**
  - The texture-creation switch maps `st_attachment_type` to `pipe_format`/bind flags; this is the key place to inspect when adding MSAA/stereo/new attachment support.
  - Front/back/depth attachment masks are derived from `st_visual.buffer_mask`, so visual construction directly controls allocation behavior.

### `sources/graphics/mesa/src/gallium/frontends/hgl/hgl_context.h`
- **Purpose:** Public interface/types for HGL frontend objects and visual option flags.
- **Important symbols/configuration:**
  - Visual option bitflags: `HGL_*` (`HGL_DOUBLE`, `HGL_ALPHA`, `HGL_DEPTH`, `HGL_STENCIL`, etc.).
  - Core structs: `hgl_buffer`, `hgl_display`, `hgl_context`.
  - `hgl_buffer` embeds `pipe_frontend_drawable` and tracks attachments, dimensions, mask, winsys handle.
  - API surface: create/destroy framebuffer, context, display; visual derivation via `hgl_get_st_visual`.
- **Dependencies:**
  - Mesa/Gallium headers (`frontend/api.h`, `pipe/p_screen.h`, util headers).
  - Thread primitive type (`mtx_t`) in `hgl_display`.
- **Integration role:** Defines ABI contract used by `hgl.c` and any Haiku-side caller wiring Gallium frontend objects.
- **Risks:**
  - `CONTEXT_MAX` and `context_id` are defined but unused here; may indicate legacy/partial API remnants.
  - `hgl_display` includes a mutex that is not used in the provided implementation path.
- **Study notes:** This header is the fastest entry point for understanding ownership boundaries and which fields are frontend-managed vs Gallium-managed.

### `sources/graphics/mesa/src/gallium/frontends/hgl/meson.build`
- **Purpose:** Builds HGL frontend as a static library `libsthgl`.
- **Important configuration:**
  - Sources: `hgl_context.h`, `hgl.c`.
  - Target: `static_library('sthgl', ...)`.
  - Include dirs: Mesa/Gallium include sets (`inc_include`, `inc_util`, `inc_mesa`, `inc_src`, `inc_gallium`, `inc_gallium_aux`).
  - `gnu_symbol_visibility : 'hidden'`.
- **Dependencies:** Relies on parent Meson project exposing the include directory variables and Gallium build graph.
- **Integration role:** Packages this frontend for linkage into higher-level Mesa/Gallium components without exporting broad symbol surface.
- **Risks:** Hidden visibility can break external symbol expectations if consumers incorrectly rely on non-exported internals.
- **Study notes:** Static build suggests this frontend is intended as an internal component, not a standalone shared API artifact.

