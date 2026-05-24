# Research: sources/graphics/mesa/src/gallium/targets/libgl-xlib/libgl-xlib.sym

Source group: `group-021227-fa9c6acee197`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/targets/libgl-xlib/libgl-xlib.sym`

- **Purpose**: GNU ld version-script controlling exported symbols for the `libGL` xlib target.
- **Important symbols/config**:
  - Exports `_mesa_glapi_tls_Dispatch`.
  - Exports `_mesa_glapi_get_dispatch_table_size` and `_mesa_glapi_get_proc_offset` (annotated as test-only).
  - Exports all `gl*` symbols (public GL API surface).
  - Marks everything else `local` (hidden).
- **Dependencies**: Consumed only when linker version-script support is enabled (`with_ld_version_script` in Meson).
- **Integration role**: Enforces ABI boundary for the produced shared `GL` library so internal Mesa/Gallium symbols are not leaked.
- **Risks**:
  - Over-broad `gl*` export can unintentionally expose non-core `gl...` names if present.
  - If test-only internal symbols become externally relied on, ABI cleanup gets harder.
  - Behavior depends on linker support/path; if disabled, symbol surface may differ.
- **Study notes**:
  - Compare against other Mesa target `.sym` files to verify consistency of exported GLAPI/test hooks.
  - Check whether test-only exports are guarded similarly in other targets.

### `sources/graphics/mesa/src/gallium/targets/libgl-xlib/meson.build`

- **Purpose**: Build recipe for Gallium `libGL` xlib target shared library.
- **Important symbols/config**:
  - Conditionally adds `-Wl,--version-script .../libgl-xlib.sym` and link dependency tracking.
  - Builds shared library named `GL` from `xlib.c`.
  - Uses `gnu_symbol_visibility : 'hidden'` plus explicit version-script exports.
  - `link_whole`: `libxlib`, `libglapi_bridge` (forces full object inclusion).
  - `link_with`: `libgalliumvl_stub`, `libws_xlib`, `libglapi`, `libgallium`, `libmesa`.
  - Dependencies include X11, mesautil, threading/clock/unwind, and software drivers (`swrast`, `virgl`, `asahi`).
  - Library versioning: `version: '1.5.0'`, `darwin_versions: '4.0.0'`.
  - Sets `shared_glapi_lib = libgl`.
- **Dependencies**: Strong coupling to Gallium, Mesa core, GLAPI bridge, xlib winsys stack, and selected drivers.
- **Integration role**: Defines how Mesa’s xlib-based `libGL` is assembled and installed, including ABI visibility policy and target linkage composition.
- **Risks**:
  - TODO notes non-static target support gap; build assumptions may be legacy-constrained.
  - `link_whole` can increase binary size and pull unintended code paths.
  - Driver dependency set in this target may affect portability/minimal builds.
- **Study notes**:
  - Trace where `with_ld_version_script` is set to understand platform-specific export behavior.
  - Check why `driver_asahi` is linked in this xlib target and whether it is always expected.

### `sources/graphics/mesa/src/gallium/targets/libgl-xlib/xlib.c`

- **Purpose**: Provides `xlib_create_screen(Display*)`, constructing a Gallium software-rendering screen over an Xlib software winsys.
- **Important symbols/config**:
  - Creates winsys via `xlib_create_sw_winsys(display)`.
  - Creates software screen via `sw_screen_create(winsys)` (from inline software helper stack).
  - Wraps resulting screen with `debug_screen_wrap(screen)`.
  - On failure, destroys winsys via `winsys->destroy`.
- **Dependencies**:
  - `sw/xlib/xlib_sw_winsys.h` for xlib software winsys.
  - `target-helpers/inline_sw_helper.h` and `inline_debug_helper.h` for software screen factory and debug wrapping.
  - Gallium `pipe_screen` and winsys abstractions.
- **Integration role**: Entry point wiring xlib presentation backend to software rasterizer pipeline for this `libGL` target.
- **Risks**:
  - Limited error signaling (`NULL` only), so caller-side diagnostics are important.
  - Debug wrapper always applied here; runtime behavior/perf impact depends on wrapper internals.
  - Ownership assumptions: only winsys is explicitly cleaned on failure before screen creation succeeds.
- **Study notes**:
  - Follow `sw_screen_create` implementation to confirm which rasterizer backend is selected and by what runtime/env controls.
  - Inspect `debug_screen_wrap` to understand when it is a no-op vs active instrumentation.

