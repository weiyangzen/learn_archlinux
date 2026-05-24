# Research: sources/desktop/mutter/cogl/cogl/driver/gl/cogl-pipeline-vertend-glsl-private.h

Source group: `group-011552-766f2d9ddf76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-pipeline-progend-glsl.c`
- Purpose: GLSL “program end” for pipelines; owns GL program creation/link/use, stitches user shaders with generated vert/frag shaders, and flushes uniforms/matrices/flip state.
- Important symbols/configuration: `CoglPipelineProgramState`, `UnitState`, `builtin_uniforms[]`, `program_state_key` (`GQuark` qdata cache), `_cogl_pipeline_glsl_progend` vtable, `UNIFORM_LOCATION_UNKNOWN`, `ATTRIBUTE_LOCATION_UNKNOWN`.
- Dependencies: pipeline cache (`_cogl_pipeline_cache_get_*`), vert/frag backends (`_cogl_pipeline_vertend_glsl_get_shader`, `_cogl_pipeline_fragend_glsl_get_shader`), snippet codegen, GL driver wrapper macros (`GE`, `GE_RET`), matrix entry cache, deprecated user program/shader APIs.
- Integration role: terminal stage of pipeline flush; decides reuse vs rebuild, links program, binds attrib0 (`cogl_position_in`), updates layer uniforms (samplers/constants/texture matrices), custom uniforms, builtin uniforms, per-frame matrices and Y-flip.
- Risks: heavy manual lifetime/refcount/qdata bookkeeping; link/compile failures logged but flow mostly continues; uniform/attrib cache invalidation correctness is critical; logic depends on `last_used_for_pipeline` pointer identity; many code paths differ by GLES/GL and snippet presence.
- Study notes: trace `pre_change_notify` + `layer_pre_change_notify` dirty-bit propagation into `_end()` and `_pre_paint()`; compare with frag/vert backends to understand full shader-program assembly.

### FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-pipeline-vertend-glsl-private.h`
- Purpose: private interface for GLSL vertex backend.
- Important symbols/configuration: `_cogl_pipeline_glsl_vertend`, `_cogl_pipeline_vertend_glsl_get_shader()`, test-exported `cogl_pipeline_vertend_glsl_get_shader_state()`, opaque `CoglPipelineVertendShaderState`.
- Dependencies: `CoglPipeline` internals and GL types.
- Integration role: consumed by program-end and tests/introspection to retrieve generated vertex shader/state.
- Risks: private API coupling; callers must honor pipeline flush ordering assumptions.
- Study notes: use with `cogl-pipeline-progend-glsl.c` to follow shader handle flow into program link.

### FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-pipeline-vertend-glsl.c`
- Purpose: GLSL vertex shader backend; generates/compiles cached vertex shaders from pipeline/layer/snippet state.
- Important symbols/configuration: `CoglPipelineVertendShaderState`, qdata cache key, `_cogl_glsl_shader_set_source_with_boilerplate()`, `glsl_version_string()`, `is_glsl140_syntax()`, backend vtable `_cogl_pipeline_glsl_vertend`.
- Dependencies: snippet system (`_cogl_pipeline_snippet_generate_*`), pipeline cache templates, driver feature/version checks, shader boilerplate constants.
- Integration role: builds per-pipeline vertex shader source (`header` + `source`), injects layer texcoord transforms and snippet hooks, compiles shader for later attachment by progend.
- Risks: compile failures are warned but shader object is still stored; codegen correctness depends on layer index/unit mapping and snippet hooks; cache invalidation must match all vertex-codegen-affecting state.
- Study notes: `_cogl_glsl_shader_set_source_with_boilerplate()` is central and reused by user shader compile path; inspect fragment backend for symmetry.

### FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-texture-2d-gl-private.h`
- Purpose: private declarations for GL-specific `Texture2D` helpers.
- Important symbols/configuration: `cogl_texture_2d_gl_bind_egl_image()` (guarded by `HAVE_EGL`), legacy texobj filter/wrap flush functions.
- Dependencies: EGL headers/extensions, texture/context private types.
- Integration role: shared low-level hooks used by texture allocation/parameter-flush paths.
- Risks: EGL-conditional API availability and runtime extension assumptions.
- Study notes: pair with `cogl-texture-2d-gl.c` and `cogl-texture-driver-gl.c` for complete EGL image lifecycle.

### FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-texture-2d-gl.c`
- Purpose: GL implementation helpers for `CoglTexture2D`, especially EGL image binding and legacy sampler-state flushing.
- Important symbols/configuration: `cogl_texture_2d_gl_bind_egl_image()`, `cogl_texture_2d_new_from_egl_image_external()`, `_cogl_texture_2d_gl_flush_legacy_texobj_filters()`, `_cogl_texture_2d_gl_flush_legacy_texobj_wrap_modes()`.
- Dependencies: transient texture binding helper, GL/EGL calls, feature flag `COGL_FEATURE_ID_TEXTURE_EGL_IMAGE_EXTERNAL`, LOD bias helper.
- Integration role: used by texture driver allocation/upload flow and legacy fixed-function compatibility paths.
- Risks: GL error-based EGL bind failure handling only after call; state caching (`gl_legacy_*`) must stay coherent; mipmap LOD bias behavior depends on feature availability/filter mode.
- Study notes: external EGL-image constructor only sets up loader/base object; allocation work happens later in texture driver.

### FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-texture-driver-gl-private.h`
- Purpose: class contract for GL texture driver specialization.
- Important symbols/configuration: `CoglTextureDriverGL` derivable type and vfuncs `gen`, `upload_subregion_to_gl`, `upload_to_gl`, `gl_get_tex_image`, `find_best_gl_get_data_format`; fallback define `GL_TEXTURE_MAX_LEVEL`.
- Dependencies: `CoglTextureDriver` base class and GL headers.
- Integration role: abstracts GL vs GLES differences (rowstride/subregion upload, `glGetTexImage` availability, format constraints) behind driver vfuncs.
- Risks: many behaviors delegated to subclasses; incorrect vfunc implementation can silently break uploads/readback.
- Study notes: comments document design intent clearly; use as checklist when reviewing GLES-specific subclass behavior.

### FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-texture-driver-gl.c`
- Purpose: core GL texture-driver implementation for 2D textures (allocate/free/upload/copy/mipmap).
- Important symbols/configuration: class init hooks (`texture_2d_*` ops), allocation helpers (`allocate_with_size`, `allocate_from_bitmap`, EGL allocation variants), `cogl_texture_gl_set_max_level()`.
- Dependencies: GL driver format conversion and capability checks, texture loader source types, EGL feature macros, transient binding helper.
- Integration role: main execution path behind `CoglTexture` operations; dispatches by loader source type and routes data through GL-class vfuncs.
- Risks: potential resource-leak edge if `upload_to_gl()` fails after `gen()` (depends on callee cleanup contract); several conditional compile paths (`HAVE_EGL`, `EGL_KHR_image_base`) can diverge behavior; some failure paths return `FALSE` with minimal error detail.
- Study notes: track invariants set on success (`internal_format`, `gl_texture`, `_cogl_texture_set_allocated`); verify each allocation path sets equivalent state.

### FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-texture-gl-private.h`
- Purpose: private GL texture utility declarations and tiny inline helper.
- Important symbols/configuration: pixel pack/unpack alignment prep APIs, legacy wrap/filter dispatchers, `_cogl_texture_gl_get_format()`, inline `_cogl_texture_min_filter_get_lod_bias()`.
- Dependencies: texture class vfuncs and GL enums.
- Integration role: shared utility layer between texture implementations and driver code.
- Risks: alignment handling correctness is performance- and correctness-sensitive for uploads/downloads.
- Study notes: inline LOD-bias rule encodes nearest-mipmap bias tweak used by legacy filter flush.

### FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/cogl-texture-gl.c`
- Purpose: implementation of generic GL texture helpers (alignment setup + vfunc forwarding wrappers).
- Important symbols/configuration: `calculate_alignment()`, `_cogl_texture_gl_prep_alignment_for_pixels_upload()`, `_cogl_texture_gl_prep_alignment_for_pixels_download()`.
- Dependencies: `ffs`, GL pixel-store state, texture class virtual methods.
- Integration role: centralizes pack/unpack alignment policy and forwards legacy wrap/filter/get-format to texture-type-specific implementations.
- Risks: alignment relies on valid positive rowstride assumptions; pixel-store state is global GL state and must be coordinated with other upload/readback code.
- Study notes: download path intentionally forces alignment `1` for tight rows (Mesa Intel optimization note in comment); useful when profiling readback behavior.

