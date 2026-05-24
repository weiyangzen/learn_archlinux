# Research: sources/graphics/mesa/src/gallium/winsys/zink/drm/zink_drm_public.h

Source group: `group-021380-1a02da0bb920`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/winsys/zink/drm/meson.build`

- **Purpose**: Defines a Gallium winsys static library target `libzinkwinsys` for Zink DRM integration, built from `zink_drm_winsys.c`.
- **Important symbols/configuration**:
  - `static_library('zinkwinsys', ...)`
  - Source list: `files('zink_drm_winsys.c')`
  - Include dirs: `inc_gallium_aux`, `inc_gallium_drivers`
  - Dependency: `idep_mesautil`
  - `gnu_symbol_visibility : 'hidden'` limits exported symbols from this compilation unit.
- **Dependencies**:
  - Build-time Meson variables from wider Mesa/Gallium build graph (`inc_*`, `idep_mesautil`).
- **Integration role**:
  - Produces the winsys-side object code that implements the DRM entrypoint declared in the corresponding public header.
- **Risks**:
  - Hidden symbol visibility can break linkage if external code expects non-explicit exports.
  - Build depends on correct parent-scope Meson variable wiring.
- **Study notes**:
  - Trace where `libzinkwinsys` is linked to confirm final consumer (driver/shared target).
  - Check whether any ABI-facing symbol needs explicit export control elsewhere.

---

## FILE: `sources/graphics/mesa/src/gallium/winsys/zink/drm/zink_drm_public.h`

- **Purpose**: Public winsys-facing header exposing Zink DRM screen creation API for render-only setups.
- **Important symbols/configuration**:
  - Forward declarations:
    - `struct pipe_screen_config;`
    - `struct pipe_screen;`
    - `struct renderonly;`
  - API:
    - `zink_drm_create_screen_renderonly(int fd, struct renderonly *ro, const struct pipe_screen_config *config);`
- **Dependencies**:
  - Uses Gallium core types (`pipe_screen`, `pipe_screen_config`) and renderonly abstraction without including full definitions (compile-time decoupling).
- **Integration role**:
  - Contract between callers (likely platform/winsys setup code) and DRM implementation in `zink_drm_winsys.c`.
- **Risks**:
  - API requires valid `fd`/`ro` lifetime and ownership conventions not documented here.
  - Minimal header context means misuse risk if caller assumptions differ from implementation.
- **Study notes**:
  - Locate callers to confirm ownership expectations for `fd` and `renderonly`.
  - Verify whether nullability/errno/error signaling conventions are documented elsewhere.

---

## FILE: `sources/graphics/mesa/src/gallium/winsys/zink/drm/zink_drm_winsys.c`

- **Purpose**: Implements render-only DRM screen creation wrapper for Zink via Gallium screen cache/creation utility.
- **Important symbols/configuration**:
  - Includes:
    - `util/os_file.h`
    - `util/u_screen.h`
    - local/public: `zink_drm_public.h`
    - Zink API: `zink/zink_public.h`
  - Function:
    - `zink_drm_create_screen_renderonly(...)`
    - Calls `u_pipe_screen_lookup_or_create(fd, config, ro, zink_drm_create_screen);`
  - Inline comment states `fd` is duplicated inside `zink_drm_create_screen()`.
- **Dependencies**:
  - Relies on Gallium utility `u_pipe_screen_lookup_or_create` for screen reuse/creation path.
  - Relies on `zink_drm_create_screen` callback from Zink public API.
- **Integration role**:
  - Thin adapter from renderonly-specific entrypoint to generic screen lookup/create mechanism, wiring `ro` through as opaque creation data.
- **Risks**:
  - Correctness depends on callback semantics (`zink_drm_create_screen`) matching cache utility expectations.
  - `fd` ownership assumptions are subtle; duplication behavior is only noted in comment.
  - Potential mismatches if `ro` lifetime is shorter than screen/cache lifetime.
- **Study notes**:
  - Review `u_pipe_screen_lookup_or_create` keying/lifetime rules for `fd` and auxiliary creation data.
  - Inspect `zink_drm_create_screen` implementation to confirm duplication, cleanup, and error paths.

