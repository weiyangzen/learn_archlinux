# Research: sources/graphics/wlroots/include/wlr/version.h.in

Source group: `group-022290-a0dfc49c585d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/include/wlr/backend.h`
- **Purpose**: Declares the core backend abstraction for wlroots (device discovery, lifecycle, output multi-commit/test). Marked explicitly as **unstable API** gated by `WLR_USE_UNSTABLE`.
- **Important symbols/config**:
  - `struct wlr_backend`: implementation pointer, `buffer_caps`, `features.timeline`, and signals (`destroy`, `new_input`, `new_output`).
  - `struct wlr_backend_output_state`: pairs `wlr_output*` with `wlr_output_state` for backend-wide test/commit.
  - Lifecycle/API: `wlr_backend_autocreate`, `wlr_backend_start`, `wlr_backend_destroy`, `wlr_backend_get_drm_fd`, `wlr_backend_test`, `wlr_backend_commit`.
- **Dependencies**: Wayland server core (`wl_signal`, event loop) and output types (`wlr/types/wlr_output.h`), plus forward-declared session/backend impl internals.
- **Integration role**: Primary entry for compositor startup and hardware/session binding; enables multi-output validation/commit where backend constraints are global (not per-output only).
- **Risks**:
  - Unstable header: API/ABI may change without strong guarantees.
  - `wlr_backend_commit()` is not guaranteed atomic even if grouped.
  - `new_input/new_output` may fire immediately on start, so listener registration order matters.
  - DRM FD ownership remains with backend; consumers must not close it.
- **Study notes**: Track how multi-backend composition and “primary backend destroyed” teardown propagate to compositor shutdown handling.

### `sources/graphics/wlroots/include/wlr/config.h.in`
- **Purpose**: Build-time feature configuration template expanded by Meson into `config.h`.
- **Important symbols/config**: `WLR_HAS_*` feature macros for backends (`DRM`, `LIBINPUT`, `X11`), renderers (`GLES2`, `VULKAN`), allocators (`GBM`, `UDMABUF`), and subsystems (`XWAYLAND`, `SESSION`, `COLOR_MANAGEMENT`).
- **Dependencies**: Meson `#mesondefine` substitution; pkg-config feature variables mirrored in generated macros.
- **Integration role**: Central compile-time capability surface for conditional includes/APIs in wlroots consumers and internal components.
- **Risks**:
  - Compile-time flags can diverge from runtime expectations (feature assumed available but not built).
  - Consumer code must guard header/API usage with matching `WLR_HAS_*`.
- **Study notes**: Map each macro to headers/modules it gates (comments already identify several required headers).

### `sources/graphics/wlroots/include/wlr/meson.build`
- **Purpose**: Generates installable public headers `config.h` and `version.h` from templates.
- **Important symbols/config**:
  - Parses `meson.project_version()` into `WLR_VERSION_{MAJOR,MINOR,MICRO}` and `WLR_VERSION_STR`.
  - Iterates `features` map to emit `WLR_HAS_<FEATURE>` via `set10`.
  - `install_headers(..., subdir: versioned_name / 'wlr')`.
- **Dependencies**: Meson build DSL, project version string, a preexisting `features` variable, template files `config.h.in` and `version.h.in`.
- **Integration role**: Connects build configuration to public C API macros consumed by downstream code.
- **Risks**:
  - Assumes semantic version split into three components.
  - Relies on `features` naming normalization (`underscorify().to_upper()`), so naming mismatches can silently affect macro names.
- **Study notes**: Verify where `features` and `versioned_name` are defined to understand full install path and macro population behavior.

### `sources/graphics/wlroots/include/wlr/version.h.in`
- **Purpose**: Public version macro/function template for compile-time and runtime version detection.
- **Important symbols/config**:
  - `WLR_VERSION_STR`, `WLR_VERSION_MAJOR/MINOR/MICRO`.
  - Packed numeric macro: `WLR_VERSION_NUM`.
  - Runtime getters: `wlr_version_get_major/minor/micro()`.
- **Dependencies**: Meson substitution (`#mesondefine`) and corresponding runtime function implementations elsewhere.
- **Integration role**: Lets consumers perform compile-time guards and runtime compatibility checks.
- **Risks**:
  - `WLR_VERSION_NUM` bit packing presumes values fit expected bit widths.
  - Compile-time macro version and runtime linked library version can differ if headers/libs mismatch.
- **Study notes**: Cross-check runtime getter definitions and packaging strategy to see how mismatch detection is expected to work.

### `sources/graphics/wlroots/include/wlr/xcursor.h`
- **Purpose**: Stable wlroots interface for loading/querying Xcursor themes and frame/buffer access for cursor rendering.
- **Important symbols/config**:
  - Data structs: `wlr_xcursor_image`, `wlr_xcursor`, `wlr_xcursor_theme`.
  - APIs: theme load/destroy/get cursor, animation frame resolver, image→`wlr_buffer` bridge, edge→resize cursor name mapping.
  - Stability note: source-compatible evolution (new members/functions), no strict ABI promise.
- **Dependencies**: `<stdint.h>`, `wlr/util/edges.h`, opaque `wlr_readonly_data_buffer` and `wlr_buffer` usage.
- **Integration role**: Supplies compositor-side fallback/override cursor assets and animation timing logic, and bridges cursor image pixels into wlroots buffer pipeline.
- **Risks**:
  - Struct layout may change across versions (recompile requirement).
  - Hotspot validity and frame timing assumptions must be respected by callers.
  - Theme load may fall back implicitly, so “requested theme” may not equal “active theme.”
- **Study notes**: Follow `wlr_xcursor_image_get_buffer()` ownership/lifetime semantics in implementation; that affects renderer upload/cache strategy.

### `sources/graphics/wlroots/include/wlr/xwayland.h`
- **Purpose**: Thin umbrella header re-exporting Xwayland server and API headers.
- **Important symbols/config**: No symbols defined directly; includes:
  - `<wlr/xwayland/server.h>`
  - `<wlr/xwayland/xwayland.h>`
- **Dependencies**: Presence of Xwayland support in build (`WLR_HAS_XWAYLAND` from config path).
- **Integration role**: Convenience include for consumers needing both server and Xwayland interfaces.
- **Risks**:
  - Using this header without Xwayland-enabled build configuration can fail in conditional build contexts.
- **Study notes**: Treat as include aggregator; real behavior/contracts live in the included headers.

