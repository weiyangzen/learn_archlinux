# Research: sources/graphics/mesa/src/gallium/frontends/glx/xlib/glx_getproc.c

Source group: `group-021180-6441b6eb8911`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/frontends/glx/xlib/glx_api.c`

- **Purpose**: Implements a “fake” GLX API on top of `XMesa*` functions for Xlib/Gallium software paths. Exposes core GLX 1.0–1.4 and several extensions.
- **Important symbols/config**
  - `struct __GLXcontextRec` stores GLX-side context state (`currentDpy`, draw/read drawables, `XMesaContext`).
  - Thread-local current context: `thread_local GLXContext ContextTSD`, via `SetCurrentContext` / `GetCurrentContext`.
  - Visual cache: `VisualTable`, `NumVisuals`; visual creation/lookup via `save_glx_visual`, `create_glx_visual`, `find_glx_visual`.
  - Version/vendor/extension strings: `CLIENT_*`, `SERVER_*`, `VENDOR`, `EXTENSIONS`.
  - Env knobs: `MESA_BACK_BUFFER`, `MESA_GLX_FORCE_ALPHA`, `MESA_GLX_DEPTH_BITS`, `MESA_GLX_ALPHA_BITS`, `MESA_RGB_VISUAL`, `SP_NO_RAST`, `MESA_DEBUG`.
  - `PBUFFER_MAX_SIZE` caps pbuffer dimensions.
- **Dependencies**
  - X11/GLX (`XGetVisualInfo`, `XAddExtension`, error handling/event machinery).
  - Internal Mesa/Xlib glue: `xm_api.h`, `dispatch.h`, `glapi`, `_mesa_warning/_mesa_error`.
- **Integration role**
  - Entry point layer for apps calling GLX symbols.
  - Translates GLX visual/context/pbuffer/pixmap semantics to `XMesaCreate*`, `XMesaMakeCurrent2`, `XMesaSwapBuffers`, etc.
  - Registers per-display cleanup callback (`close_display_callback`) to release buffers/visuals/display state.
- **Risks / quirks**
  - Many extension functions are placeholders/stubs returning success/0 with minimal behavior.
  - Some attribute handling is permissive/approximate (fake extension support vs real server capabilities).
  - Global visual table and thread-local context model can be fragile under complex multithread/display lifetimes.
  - Error generation emulates GLX/X errors manually; mismatch risk with strict clients/tests.
- **Study notes**
  - Follow call chains: `glXChooseVisual/glXChooseFBConfig -> choose_visual -> save_glx_visual`.
  - Compare behavior of `glXCreateContext`, `glXCreateNewContext`, `glXCreateContextAttribsARB`.
  - Track resource lifecycle: create/destroy of contexts, buffers, display-close callback.

---

## `sources/graphics/mesa/src/gallium/frontends/glx/xlib/glx_getproc.c`

- **Purpose**: Implements `glXGetProcAddressARB` / `glXGetProcAddress` lookup.
- **Important symbols/config**
  - Static dispatch table `GLX_functions[]` maps function-name strings to function pointers.
  - `_glxapi_get_proc_address()` searches table; fallback to `_mesa_glapi_get_proc_address()` for core/extension GL entrypoints.
- **Dependencies**
  - `GL/glx.h` declarations.
  - Mesa GLAPI resolver (`glapi/glapi/glapi.h`).
- **Integration role**
  - Dynamic function resolution bridge used by loaders/apps querying GLX and GL entrypoints at runtime.
- **Risks / quirks**
  - Table is manual; omissions or typo mismatches break symbol discovery.
  - Conditional entries depend on build macros (`_VL_H`, `_DM_BUFFER_H_`), so availability varies.
- **Study notes**
  - Treat this file as authoritative list of exported fake-GLX symbols for this frontend build.

---

## `sources/graphics/mesa/src/gallium/frontends/glx/xlib/glx_usefont.c`

- **Purpose**: Implements fake `glXUseXFont` by rasterizing X11 glyphs into bitmaps and compiling GL display lists.
- **Important symbols/config**
  - `fill_bitmap()` renders one glyph into 1-bit pixmap, reads via `XGetImage`, flips rows to GL convention.
  - `isvalid()` validates glyph index and resolves corresponding `XCharStruct`.
  - `glXUseXFont()` loops `[first, first+count)`, emits `glNewList + glBitmap + glEndList`.
  - Saves/restores `GL_UNPACK_*` pixel store state for correctness.
- **Dependencies**
  - Xlib font APIs (`XQueryFont`, `XDrawString16`, `XGetImage`).
  - Mesa dispatch macros (`CALL_*`, `GET_DISPATCH()`).
- **Integration role**
  - Legacy compatibility path for font-to-display-list workflows in GLX apps.
- **Risks / quirks**
  - Uses display lists and bitmap path (legacy GL); modern compatibility may be limited.
  - Potentially expensive per-glyph X operations.
  - Relies on current display/context being set (`glXGetCurrentDisplay()`).
- **Study notes**
  - Useful for understanding old fixed-function text pipelines and pixel-store invariants.

---

## `sources/graphics/mesa/src/gallium/frontends/glx/xlib/meson.build`

- **Purpose**: Build definition for this Xlib GLX frontend static library.
- **Important symbols/config**
  - Builds `static_library('xlib', ...)` from `glx_api.c`, `glx_getproc.c`, `glx_usefont.c`, `xm_api.c`, `xm_st.c`.
  - `gnu_symbol_visibility : 'hidden'` to reduce exported symbols.
  - Includes Mesa/gallium include dirs and deps: `dep_x11`, `dep_xext`, `dep_xcb`, `dep_glproto`, `idep_mesautil`, `idep_dispatch_h`.
- **Integration role**
  - Packaging boundary for Xlib-based fake GLX frontend implementation.
- **Risks / quirks**
  - Static-link composition means symbol availability depends on top-level link decisions.
- **Study notes**
  - This file is the quickest map of compilation units and external library requirements.

---

## `sources/graphics/mesa/src/gallium/frontends/glx/xlib/xm_api.c`

- **Purpose**: Core XMesa implementation: display/context/buffer management, swap/flush/copy, texture-from-pixmap bridging, and Gallium/ST hookup.
- **Important symbols/config**
  - Display registry: `XMesaExtInfo` list keyed by `Display*`; initialized by `xmesa_init_display`, cleaned by `xmesa_close_display`.
  - Buffer registry: global `XMesaBufferList` with creation/find/free/GC paths.
  - Env/config:
    - `XMESA_STRICT_INVALIDATE` (`xmesa_strict_invalidate`) controls resize/invalidations tradeoff.
    - `MESA_XSYNC` enables synchronous X for debugging.
    - `MESA_INFO` prints visual diagnostics.
  - Visual/pixel format selection: `choose_pixel_format`, `choose_depth_stencil_format`.
  - Context creation path: `XMesaCreateContext` builds `st_context_attribs` from GLX profile/version/flags and creates ST context.
  - Front-buffer present/swap hooks into `xm_st.c` (`xmesa_swap_st_framebuffer`, etc.).
- **Dependencies**
  - Gallium pipe interfaces (`pipe_screen`, `pipe_context`, formats/resources).
  - State tracker APIs (`st_api_create_context`, `st_api_make_current`, flush/invalidate).
  - Xlib drawables/geometry and synchronization.
  - HUD integration (`hud_create/hud_run`).
- **Integration role**
  - Middle layer translating GLX-facing operations into Gallium/ST rendering and Xlib drawable presentation.
- **Risks / quirks**
  - Global linked lists + manual locking (`simple_mtx`, `_Xglobal_lock`) are sensitive to lifetime/concurrency errors.
  - Some cleanup intentionally deferred (comments about not destroying screens due to dangling refs), implying leak/safety tradeoffs.
  - `XMesaReleaseTexImage` is empty; texture-from-pixmap release semantics are minimal.
  - Window existence checks and async invalidation can race with external X window lifecycle.
- **Study notes**
  - Read in sequence: display init -> visual creation -> buffer creation -> `XMesaMakeCurrent2` -> swap/flush paths.
  - Compare strict vs non-strict invalidation behavior with `xm_st.c` validation logic.

---

## `sources/graphics/mesa/src/gallium/frontends/glx/xlib/xm_api.h`

- **Purpose**: Public/internal interface for XMesa types and functions used by the fake GLX frontend and ST bridge.
- **Important symbols/config**
  - Opaque handles and backing structs: `XMesaDisplay`, `XMesaVisual`, `XMesaContext`, `XMesaBuffer`.
  - `struct xmesa_visual` includes `gl_config` + `st_visual`.
  - `struct xmesa_buffer` holds drawable metadata, pbuffer flags, texture-from-pixmap metadata, linked-list pointer, size.
  - API surface: create/destroy visual/context/buffer, make-current, swap/copy/flush, texture binding, buffer lookup/GC.
- **Dependencies**
  - Mesa core config (`gl_config`), frontend API, Xlib internals, thread primitives.
- **Integration role**
  - Contract layer between GLX wrapper (`glx_api.c`) and implementation (`xm_api.c`, `xm_st.c`).
- **Risks / quirks**
  - Exposes internal structs broadly; tight coupling across translation units.
- **Study notes**
  - Use this header as the canonical map of object ownership and lifecycle expectations.

---

## `sources/graphics/mesa/src/gallium/frontends/glx/xlib/xm_st.c`

- **Purpose**: State-tracker drawable backend for XMesa; manages attachment textures, validation, front-buffer flush, and swap/copy behavior.
- **Important symbols/config**
  - `struct xmesa_st_framebuffer` wraps `pipe_frontend_drawable` with attachment textures and display resource.
  - Validation pipeline:
    - `xmesa_st_framebuffer_validate()` computes requested attachment mask, handles resize/new allocs.
    - `xmesa_st_framebuffer_validate_textures()` allocates/removes pipe resources.
  - Present/swap:
    - `xmesa_st_framebuffer_display()` calls `screen->flush_frontbuffer`.
    - `xmesa_swap_st_framebuffer()` displays back-left then swaps front/back texture pointers.
  - Utility accessors: `xmesa_get_attachment`, `xmesa_get_context`, `xmesa_get_framebuffer_resource`.
- **Dependencies**
  - Gallium pipe resource/context/screen APIs.
  - ST context attachment contracts.
  - XMesa invalidate/size-check helpers from `xm_api.c`.
- **Integration role**
  - Owns drawable-side resource lifecycle and the critical bridge from rendered textures to Xlib display output.
- **Risks / quirks**
  - Resize/invalidate behavior depends on `xmesa_strict_invalidate`; correctness/perf tradeoff is deliberate.
  - `xmesa_get_context` caches one pipe context per display (`display->pipe`), which may constrain threading/scalability.
- **Study notes**
  - Key mental model: ST asks for attachments -> this layer validates/allocates -> rendering writes textures -> flush/swap presents via xlib winsys.

---

## `sources/graphics/mesa/src/gallium/frontends/glx/xlib/xm_st.h`

- **Purpose**: Declarations for XMesa state-tracker framebuffer helpers.
- **Important symbols/config**
  - Creation/destruction: `xmesa_create_st_framebuffer`, `xmesa_destroy_st_framebuffer`.
  - Presentation/copy: `xmesa_swap_st_framebuffer`, `xmesa_copy_st_framebuffer`.
  - Resource/context access: `xmesa_get_attachment`, `xmesa_get_context`, `xmesa_get_framebuffer_resource`.
  - Validation helper: `xmesa_st_framebuffer_validate_textures`.
- **Dependencies**
  - `frontend/api.h`, `xm_api.h`, compiler helpers.
- **Integration role**
  - Minimal interface boundary between `xm_api.c` and `xm_st.c`.
- **Risks / quirks**
  - Thin header; most behavioral guarantees are implicit in implementation.
- **Study notes**
  - Best read alongside `xm_st.c`; header alone is intentionally lightweight.

