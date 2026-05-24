# Research: sources/graphics/mesa/src/mesa/main/viewport.h

Source group: `group-021625-a0ff18dc7e01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/main/varray.c`

- Purpose: Central implementation of Mesa vertex array/vertex attribute state, including legacy client arrays, generic attributes, DSA entry points, validation, format translation, VAO/VBO binding, instancing divisors, interleaved arrays, primitive restart index, and related query APIs.
- Important symbols/configuration:
  - Type/format tables: `_mesa_vertex_type_bytes`, `vertex_formats`, `bgra_vertex_formats`, `vertex_format_to_pipe_format`.
  - Validation pipeline: `type_to_bit`, `get_legal_types_mask`, `validate_array_format`, `validate_array`.
  - State mutation core: `_mesa_update_array_format`, `_mesa_vertex_attrib_binding`, `_mesa_bind_vertex_buffer`, `vertex_binding_divisor`.
  - Enable/disable and mapping: `_mesa_enable_vertex_array_attribs`, `_mesa_disable_vertex_array_attribs`, `update_attribute_map_mode`.
  - Compatibility/edge behavior: `_mesa_update_edgeflag_state_explicit`, `_mesa_update_edgeflag_state_vao`.
  - Init/lifecycle: `init_default_vao_state`, `_mesa_init_varray`, `_mesa_free_varray_data`.
- Dependencies:
  - Core Mesa context/types (`context.h`, `mtypes.h`, `arrayobj.h`, `bufferobj.h`), enum/error helpers, extension flags.
  - Gallium state tracker flags (`ST_SET_STATE`, `ST_NEW_VERTEX_ARRAYS`, `ST_NEW_VS_STATE`, `ST_NEW_RASTERIZER`) and pipe formats.
- Integration role:
  - Sits between GL API entrypoints and driver-facing vertex state; converts GL attribute declarations into compact VAO/VBO + pipe-format state consumed during draw setup.
  - Maintains dirty bits and derived masks (`VertexAttribBufferMask`, `NonZeroDivisorMask`, `_EnabledWithMapMode`) that downstream draw validation and vertex element emission rely on.
- Risks:
  - High surface area across legacy/core/ES/DSA/no-error paths; easy to introduce profile-specific regressions.
  - Many mirrored entrypoints with subtle differences (EXT DSA vs ARB DSA vs core), prone to inconsistency.
  - Format-table indexing relies on enum hashing/bit tricks and assertions; wrong assumptions can cause silent mismap in release builds.
- Study notes:
  - Trace one attribute call end-to-end: `glVertexAttribPointer` -> validation -> `update_array` -> `_mesa_bind_vertex_buffer`.
  - Compare “legacy pointer APIs” vs “ARB_vertex_attrib_binding APIs” to understand split between attribute format and binding source.
  - Focus on how `ctx->Array.NewVertexElements` is toggled; it is key for downstream vertex element rebuilds.

## `sources/graphics/mesa/src/mesa/main/varray.h`

- Purpose: Public/internal interface for vertex array helpers and inline utilities used across Mesa core.
- Important symbols/configuration:
  - `struct gl_interleaved_layout` and `_mesa_get_interleaved_layout`.
  - `_mesa_vertex_attrib_address` (client pointer vs VBO offset resolution).
  - `_mesa_get_prim_restart_index` / `_mesa_primitive_restart_index`.
  - `_mesa_bytes_per_vertex_attrib` with perfect-hash lookup via `_mesa_vertex_type_bytes`.
  - Declarations for array format updates, attrib enable/disable, binding, init/free.
- Dependencies:
  - `bufferobj.h` and context/attrib structures from broader Mesa headers.
- Integration role:
  - Defines the compact contracts used by draw/array code to compute addresses, byte sizes, and primitive restart behavior consistently.
- Risks:
  - Inline helpers are performance-critical and assume prior validation; misuse can propagate invalid-type behavior.
  - Hash macro/type-table coupling must stay synchronized with `varray.c`.
- Study notes:
  - Treat `_mesa_bytes_per_vertex_attrib` as a hot-path primitive and verify special-cases (`GL_UNSIGNED_INT_10F_11F_11F_REV`) when auditing format bugs.

## `sources/graphics/mesa/src/mesa/main/version.c`

- Purpose: Computes and overrides advertised GL/GLES/GLSL versions, builds version strings, initializes version-dependent context capability masks, and exposes driver/device UUID/LUID and GLSL version-string queries.
- Important symbols/configuration:
  - Override handling: `get_gl_override`, `_mesa_override_gl_version_contextless`, `_mesa_override_gl_version`, `_mesa_override_glsl_version`.
  - Version computation: `compute_version` (desktop), `compute_version_es2` (ES2+), `_mesa_get_version`.
  - Context finalization: `_mesa_compute_version` (sets `ctx->Version`, `Extensions.Version`, GLSL alignment, `SupportedPrimMask`, seamless cubemap mode).
  - ID queries: `_mesa_get_driver_uuid`, `_mesa_get_device_uuid`, `_mesa_get_device_luid`.
  - Shading language list: `_mesa_get_shading_language_version`.
- Dependencies:
  - Extension/constant matrices in `gl_extensions`/`gl_constants`.
  - Utility env/mutex helpers (`os_get_option`, `simple_mtx`) and Gallium `pipe_screen`.
- Integration role:
  - Gatekeeper for API exposure: decides what version/profile the context claims, which directly controls feature validation and app-visible behavior.
  - Seeds fast draw-time validation via `SupportedPrimMask`.
- Risks:
  - Extension-to-version requirement lists are long/manual; omissions or stale requirements can over/under-advertise versions.
  - Environment overrides can force non-conformant combinations; robustness depends on validation logic.
- Study notes:
  - When debugging feature availability, inspect `_mesa_compute_version` first, then cross-check `compute_version*` predicates and override env vars.

## `sources/graphics/mesa/src/mesa/main/version.h`

- Purpose: Header contract for version computation/override and identifier query APIs.
- Important symbols/configuration:
  - Exported APIs: `_mesa_get_version`, `_mesa_compute_version`, `_mesa_override_gl_version_contextless`, `_mesa_override_gl_version`, `_mesa_override_glsl_version`, UUID/LUID getters, `_mesa_get_shading_language_version`.
- Dependencies:
  - `util/glheader.h`, `menums.h`, forward declarations of core structs.
- Integration role:
  - Lightweight interface layer so context creation/init and query paths can consume version services without pulling implementation details.
- Risks:
  - Minimal logic here; main risk is API drift if declarations and implementation diverge.
- Study notes:
  - Use this as the quick map of all version-related entry points before diving into `version.c`.

## `sources/graphics/mesa/src/mesa/main/viewport.c`

- Purpose: Implements viewport/depth-range/clip-control/subpixel-bias/viewport-swizzle state management for single and arrayed viewports, with validation and driver state invalidation.
- Important symbols/configuration:
  - Core setters: `clamp_viewport`, `set_viewport_no_notify`, `_mesa_set_viewport`.
  - API entrypoints: `_mesa_Viewport*`, `_mesa_ViewportArrayv*`, `_mesa_ViewportIndexed*`.
  - Depth range: `set_depth_range_no_notify`, `_mesa_set_depth_range`, `_mesa_DepthRange*`, `_mesa_DepthRangeArrayv*`, `_mesa_DepthRangeIndexed*`.
  - Clip control: `clip_control`, `_mesa_ClipControl*`.
  - Transform helper: `_mesa_get_viewport_xform`.
  - NV extensions: `_mesa_SubpixelPrecisionBiasNV*`, `_mesa_ViewportSwizzleNV*`.
  - Init: `_mesa_init_viewport`.
- Dependencies:
  - Core context/state macros (`FLUSH_VERTICES`, `_NEW_VIEWPORT`, `ST_NEW_VIEWPORT`, `ST_NEW_RASTERIZER`), extension checks, and state tracker drawable invalidation (`st_manager_invalidate_drawables`).
- Integration role:
  - Converts GL viewport-related commands into canonical per-viewport state consumed by rasterization/transform and notifies Gallium of exact dirty state.
- Risks:
  - Multi-viewport update semantics require careful batching; partial/duplicate notification bugs can hurt correctness or performance.
  - Clip origin/depth mode affects front-face behavior and depth mapping; subtle regressions possible across APIs.
- Study notes:
  - Track “no_error” vs checked paths and where clamping happens.
  - `_mesa_get_viewport_xform` is the key formula bridge from state to clip->window transform behavior.

## `sources/graphics/mesa/src/mesa/main/viewport.h`

- Purpose: Header exposing viewport/depth-range init and transform helpers.
- Important symbols/configuration:
  - `_mesa_set_viewport`, `_mesa_set_depth_range`, `_mesa_init_viewport`, `_mesa_get_viewport_xform`.
- Dependencies:
  - `util/glheader.h`, forward-declared `gl_context`.
- Integration role:
  - Shared interface used by API frontends and other core modules needing viewport state mutation or transform derivation.
- Risks:
  - Low; primarily declaration consistency risk.
- Study notes:
  - Keep aligned with `viewport.c` when adding new viewport state APIs to avoid missing exports.

