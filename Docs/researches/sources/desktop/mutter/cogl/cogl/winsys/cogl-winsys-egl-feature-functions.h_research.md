# Research: sources/desktop/mutter/cogl/cogl/winsys/cogl-winsys-egl-feature-functions.h

Source group: `group-011557-25c754aad144`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/cogl/cogl/winsys/cogl-onscreen-egl.c`

- **Purpose**
  - Implements `CoglOnscreenEgl` (EGL-backed onscreen framebuffer lifecycle + present path).
  - Handles binding, swap, partial damage, buffer-age query, and EGL surface destruction.

- **Important symbols/config**
  - `CoglOnscreenEglPrivate`: stores `EGLSurface egl_surface` and resolved `pf_eglSwapBuffersWithDamage`.
  - `cogl_onscreen_egl_dispose()`: safely unbinds current surface (fallback to dummy/surfaceless) before `eglDestroySurface`.
  - `bind_onscreen_with_context()`: makes context current, selects KHR/EXT swap-with-damage function, sets `eglSwapInterval(..., 1)`.
  - Swap paths:
    - `cogl_onscreen_egl_swap_buffers_with_damage()`
    - `cogl_onscreen_egl_swap_region()`
    - `cogl_onscreen_egl_queue_damage_region()`
  - `cogl_onscreen_egl_get_buffer_age()` gated by `COGL_EGL_WINSYS_FEATURE_BUFFER_AGE`.

- **Dependencies**
  - EGL API (`eglMakeCurrent`, `eglSwapBuffers`, `eglQuerySurface`, extension procs).
  - Cogl internals (`_cogl_winsys_egl_make_current`, framebuffer/context flush helpers).
  - `MtkRegion` conversion via `cogl_region_to_flipped_array()`.

- **Integration role**
  - Concrete `CoglOnscreenClass` backend for EGL winsys (`bind`, `swap`, `damage`, `get_buffer_age` vfuncs).
  - Bridges frame damage tracking with EGL partial update/swap extensions.

- **Risks**
  - Correctness depends on surface being current before swap; code explicitly enforces this.
  - Uses stack allocation (`g_alloca`/`alloca`) sized by rectangle count; extreme region fragmentation can inflate stack use.
  - `warned` static in buffer-age query suppresses repeated logs; may hide recurring failures after first report cycle.

- **Study notes**
  - Compare with platform winsys subclasses to see who creates/assigns `egl_surface`.
  - Trace where `pf_eglSwapBuffersRegion` and `pf_eglSetDamageRegion` are loaded (from EGL feature discovery).

---

## FILE: `sources/desktop/mutter/cogl/cogl/winsys/cogl-onscreen-egl.h`

- **Purpose**
  - Public/internal type declaration for EGL onscreen subclass.

- **Important symbols/config**
  - `G_DECLARE_DERIVABLE_TYPE (CoglOnscreenEgl, ...)`.
  - API:
    - `cogl_onscreen_egl_set_egl_surface()`
    - `cogl_onscreen_egl_get_egl_surface()`

- **Dependencies**
  - `<EGL/egl.h>`, base `CoglOnscreen`.

- **Integration role**
  - Minimal interface used by platform-specific winsys code to attach native-created EGL surfaces to Cogl onscreen objects.

- **Risks**
  - Surface ownership/lifetime is implicit; misuse can create double-destroy or stale-handle scenarios if caller contracts are violated.

- **Study notes**
  - No creation API here: surface creation likely lives in platform-specific EGL winsys files.

---

## FILE: `sources/desktop/mutter/cogl/cogl/winsys/cogl-winsys-egl-feature-functions.h`

- **Purpose**
  - X-macro registry of EGL extensions/features and required function signatures.

- **Important symbols/config**
  - Feature blocks define:
    - detection namespace/extension tokens,
    - implied private flags (e.g., `COGL_EGL_WINSYS_FEATURE_BUFFER_AGE`),
    - proc signatures (`eglSwapBuffersRegion`, `eglCreateImage`, `eglSetDamageRegion`, sync APIs, etc.).
  - Includes both `KHR_swap_buffers_with_damage` and `EXT_swap_buffers_with_damage` variants.

- **Dependencies**
  - Consumed by `cogl-winsys-egl.c` and `cogl-winsys-egl.h` with different macro definitions.
  - Conditional compilation on EGL extension macros (`EGL_KHR_image_base`, `EGL_WL_bind_wayland_display`, sync macros).

- **Integration role**
  - Single source of truth for extension function-pointer fields and feature metadata tables.

- **Risks**
  - Macro-driven design is powerful but brittle: ordering/definition mistakes propagate into both struct layout and feature tables.
  - Compile-time guards may omit functionality depending on EGL headers, not just runtime driver support.

- **Study notes**
  - Good file to audit when adding/removing EGL extension support; change once, propagates to loader + struct.

---

## FILE: `sources/desktop/mutter/cogl/cogl/winsys/cogl-winsys-egl.c`

- **Purpose**
  - Core EGL winsys backend implementation (`CoglWinsysEGL`): renderer connect, extension probing, context creation, display setup/teardown, sync integration.

- **Important symbols/config**
  - X-macro expansion builds:
    - `cogl_egl_feature_*_funcs[]`
    - `winsys_feature_data[]`.
  - `_cogl_winsys_renderer_get_proc_address()`: `eglGetProcAddress` fallback to GL module symbol.
  - `check_egl_extensions()`: parses `eglQueryString(...EGL_EXTENSIONS)`, sets `private_features`, loads procs through `_cogl_feature_check`.
  - `try_create_context()`:
    - chooses EGL config unless `NO_CONFIG_CONTEXT`,
    - creates GL3 core 3.1 forward-compatible or GLES2 context,
    - requests high priority if supported.
  - `_cogl_winsys_egl_make_current()`: state-caching wrapper around `eglMakeCurrent`.
  - `_cogl_winsys_context_init()`: maps EGL private features to generic winsys/driver features.
  - Sync helpers (`_cogl_winsys_update_sync`, `_cogl_winsys_get_sync_fd`) under fence-sync compile guards.

- **Dependencies**
  - EGL + EGL extension APIs.
  - Cogl renderer/display/context/driver private APIs.
  - Platform subclass hooks via `CoglWinsysEGLClass` (`add_config_attributes`, `choose_config`, etc.).

- **Integration role**
  - Central EGL backend layer shared by platform-specific EGL winsys implementations.
  - Provides common context/swap capability plumbing consumed by onscreen and higher-level rendering flow.

- **Risks**
  - `check_egl_extensions()` assumes non-NULL extension string; robustness depends on EGL implementation guarantees.
  - `_cogl_winsys_egl_make_current()` updates cached current handles even when `eglMakeCurrent` fails, which can desync cache vs reality.
  - Context attributes are fixed (GL3.1 core / GLES2); portability relies on fallback at higher levels or compatible drivers.

- **Study notes**
  - Revisit `_cogl_feature_check` behavior to confirm proc loading semantics and failure modes.
  - Inspect platform subclasses to understand config selection constraints and dummy-surface behavior.

---

## FILE: `sources/desktop/mutter/cogl/cogl/winsys/cogl-winsys-egl.h`

- **Purpose**
  - Declares EGL winsys base class, EGL-specific renderer/display state structs, feature flags, and helper APIs.

- **Important symbols/config**
  - `CoglWinsysEGLClass` virtual hooks:
    - `context_created`, `cleanup_context`,
    - `add_config_attributes`, `choose_config`.
  - `CoglEGLWinsysFeature` bitflags (`SWAP_REGION`, `BUFFER_AGE`, `NO_CONFIG_CONTEXT`, `NATIVE_FENCE_SYNC`, etc.).
  - `CoglRendererEGL`:
    - feature bitmask, `EGLDisplay`, version, sync, platform pointer,
    - extension function pointers generated from feature-functions header.
  - `CoglDisplayEGL`:
    - context/config/surfaces and cached “current” tuple.

- **Dependencies**
  - `<EGL/eglext.h>`, Cogl context/winsys types.
  - Optional forward declaration of `wl_resource` for Wayland EGL extension signature compatibility.

- **Integration role**
  - Shared ABI/contracts between EGL core backend and platform-specific implementations.

- **Risks**
  - Feature flags are internal bit positions; mismatches with feature-function definitions can cause subtle runtime capability errors.
  - Cached current-surface/context fields require strict update discipline.

- **Study notes**
  - This header is the map for where runtime EGL state lives (`CoglRendererEGL` vs `CoglDisplayEGL`).

---

## FILE: `sources/desktop/mutter/cogl/cogl/winsys/cogl-winsys.c`

- **Purpose**
  - Implements abstract base `CoglWinsys` GObject and common property/error scaffolding.

- **Important symbols/config**
  - Private data: `name`.
  - Property plumbing for construct-only `"name"`.
  - `_cogl_winsys_error_quark()` defines shared error domain.

- **Dependencies**
  - GLib/GObject (`G_DEFINE_ABSTRACT_TYPE_WITH_PRIVATE`, properties, quark).

- **Integration role**
  - Base class underpinning concrete winsys backends (EGL and others), with standard object identity + error domain support.

- **Risks**
  - Minimal logic; low risk. Main concern is consistent error-domain use across subclasses.

- **Study notes**
  - Useful primarily for class structure; operational behavior is in subclasses.

---

## FILE: `sources/desktop/mutter/cogl/cogl/winsys/cogl-winsys.h`

- **Purpose**
  - Public/internal winsys abstraction header: error enums, DRM modifier filter enum, and `CoglWinsysClass` virtual interface.

- **Important symbols/config**
  - Errors: `COGL_WINSYS_ERROR_INIT`, `CREATE_CONTEXT`, `CREATE_ONSCREEN`, `MAKE_CURRENT`.
  - `CoglDrmModifierFilter` flags for DRM format modifier queries.
  - `CoglWinsysClass` vfunc surface includes renderer connect/bind, display setup/destroy, dma-buf paths, context init, sync update/fd retrieval.

- **Dependencies**
  - Depends on Cogl core types referenced in vfunc signatures (`CoglRenderer`, `CoglDisplay`, `CoglContext`, `CoglDmaBufHandle`, etc.).

- **Integration role**
  - Defines the contract every winsys backend must implement; EGL backend in this group fills a significant subset of these hooks.

- **Risks**
  - Broad vfunc surface means partial implementations must be carefully null-checked by callers.
  - API evolution risk: changing signatures/semantics affects all winsys backends.

- **Study notes**
  - Treat this as the interface boundary; pair with concrete backend (`cogl-winsys-egl.c`) to understand real behavior.

