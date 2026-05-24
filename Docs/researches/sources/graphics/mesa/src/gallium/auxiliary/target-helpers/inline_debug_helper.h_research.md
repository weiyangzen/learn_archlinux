# Research: sources/graphics/mesa/src/gallium/auxiliary/target-helpers/inline_debug_helper.h

Source group: `group-020994-6ac285183033`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/target-helpers/drm_helper.h`

- **Purpose:** Central compile-time registry for Gallium DRM drivers. It defines one `drm_driver_descriptor` per driver name, with real create callbacks when enabled and stub callbacks when disabled.
- **Important symbols/configuration:**  
  - `DEFINE_DRM_DRIVER_DESCRIPTOR`, `DRM_DRIVER_DESCRIPTOR`, `DRM_DRIVER_DESCRIPTOR_STUB`, `DRM_DRIVER_DESCRIPTOR_ALIAS`.  
  - Per-driver `pipe_<driver>_create_screen(...)` factories.  
  - `GALLIUM_*` feature macros gate each backend.  
  - `GALLIUM_KMSRO_ONLY` actively `#undef`s several hardware drivers to force kmsro-only behavior.  
  - Optional descriptor fields (e.g. `.probe_nctx`) are passed through variadic macro args.
- **Dependencies:** `frontend/drm_driver.h` (descriptor type), `util/driconf.h` (`driOptionDescription`), many per-driver public headers, and `debug_screen_wrap()` from `inline_debug_helper.h`.
- **Integration role:** Pipe-loader/frontends can reference all descriptor symbols unconditionally; disabled drivers still link via generated stubs that print `"driver missing"` and return `NULL`.
- **Risks:**  
  - Macro-heavy pattern is easy to break with struct layout/API changes.  
  - Stubs only log to `stderr`; failures may be opaque in non-console environments.  
  - Behavioral differences across drivers (some use `config`, some ignore it, some provide `probe_nctx`, aliases share creators).
- **Study notes:** KMSRO ordering constraint is explicit (“kmsro should be last”); this file is effectively the DRM-driver dispatch table plus build-configuration surface.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/target-helpers/drm_helper_public.h`

- **Purpose:** Public extern declarations for all DRM driver descriptor symbols.
- **Important symbols/configuration:** `extern const struct drm_driver_descriptor <name>_driver_descriptor;` for i915/iris/.../kmsro.
- **Dependencies:** Relies on `drm_driver_descriptor` definition from included consumer context (not defined here).
- **Integration role:** Lets code reference descriptor globals without including the full implementation header.
- **Risks:** Symbol list must stay synchronized with `drm_helper.h`; drift causes link errors or missing-driver exposure.
- **Study notes:** Pure declaration surface; no behavior.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/target-helpers/inline_debug_helper.h`

- **Purpose:** Inline post-create wrapper that layers debug Gallium screen drivers.
- **Important symbols/configuration:** `debug_screen_wrap(screen)` applies `ddebug_screen_create`, `trace_screen_create`, `noop_screen_create`, then optional `util_run_tests` when `GALLIUM_TESTS` is true.
- **Dependencies:** debug/trace/noop public APIs, `u_debug` env helpers, `u_tests`, `pipe/p_screen.h`.
- **Integration role:** Shared wrapper used by helper factories to add diagnostics without per-driver duplication.
- **Risks:** TODO notes missing failure audit; wrappers are chained without explicit null-handling between steps, so failure semantics depend on each wrapper implementation.
- **Study notes:** Key env toggle: `GALLIUM_TESTS`.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/target-helpers/inline_sw_helper.h`

- **Purpose:** Header-only software-screen selection for targets wanting inline helper behavior plus debug wrapping.
- **Important symbols/configuration:**  
  - `sw_screen_create_named(winsys, driver)` chooses among `llvmpipe`, `virpipe`, `softpipe`, `zink`, `d3d12`.  
  - `sw_screen_create_vk(..., sw_vk)` builds fallback order using `GALLIUM_DRIVER` and `LIBGL_ALWAYS_SOFTWARE`.  
  - `sw_screen_create_zink(...)`, `sw_screen_create(...)`.
- **Dependencies:** sw winsys, optional backend public headers (`softpipe`, `llvmpipe`, `virgl`, `d3d12`), `debug_screen_wrap`.
- **Integration role:** Runtime driver chooser for software/CPU/Vulkan-adjacent fallback paths, returning debug-wrapped screens.
- **Risks:**  
  - Compile-time optional paths can silently disappear by macro config.  
  - First-choice env override short-circuits fallback when invalid.  
  - `GALLIUM_ZINK` path calls `zink_create_screen` but this header does not directly include zink public header, making include-order dependence possible.
- **Study notes:** This variant wraps returned screens with debug layers, unlike `sw_helper.h`.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/target-helpers/sw_helper.h`

- **Purpose:** Non-inline/public implementation-style software driver selector (similar logic to inline variant).
- **Important symbols/configuration:** Same core entry points as public API: `sw_screen_create_named`, `sw_screen_create_vk`, `sw_screen_create_zink`, `sw_screen_create`.
- **Dependencies:** Includes all needed optional backend headers directly, including zink.
- **Integration role:** Shared chooser used where externally visible (non-static) helper functions are needed.
- **Risks:**  
  - Divergence risk vs `inline_sw_helper.h` (logic appears duplicated).  
  - This file does not call `debug_screen_wrap`; behavior may differ from inline users.
- **Study notes:** `config` is threaded through to zink path here (and API), while many other backends ignore it.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/target-helpers/sw_helper_public.h`

- **Purpose:** Public declarations for software-screen helper APIs.
- **Important symbols/configuration:** Declares `sw_screen_create_vk`, `sw_screen_create_zink`, `sw_screen_create`.
- **Dependencies:** Assumes `bool` and `struct pipe_screen_config` visibility from includer/include order.
- **Integration role:** Stable interface boundary for software driver selection utilities.
- **Risks:** Header minimalism can create include-order fragility (`bool` type and related declarations not self-contained).
- **Study notes:** API reflects multi-strategy selection (`vk` mode, zink-specific creation, default chooser).

