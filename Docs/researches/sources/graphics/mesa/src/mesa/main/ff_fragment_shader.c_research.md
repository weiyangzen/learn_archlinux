# Research: sources/graphics/mesa/src/mesa/main/ff_fragment_shader.c

Source group: `group-021609-47a17f12037f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/main/fbobject.c`

- **Purpose**: Core Mesa implementation of framebuffer/renderbuffer object lifecycle and API entrypoints (bind/create/delete, attach textures/renderbuffers, storage allocation, completeness checks, parameter/query paths, invalidate/discard, sample-location controls).
- **Important symbols/configuration**:
  - Placeholder objects: `DummyFramebuffer`, `DummyRenderbuffer`; surfaceless sentinel: `IncompleteFramebuffer`.
  - Object lookup/creation paths: `_mesa_lookup_*`, `_mesa_lookup_framebuffer_dsa`, `allocate_renderbuffer_locked`, `create_framebuffers/create_render_buffers`.
  - Attachment mutation: `set_texture_attachment`, `set_renderbuffer_attachment`, `_mesa_framebuffer_texture`, `_mesa_framebuffer_renderbuffer`.
  - Completeness pipeline: `test_attachment_completeness`, `do_validate_attachment`, `do_validate_framebuffer`, `_mesa_test_framebuffer_completeness`.
  - Format legality gates: `_mesa_is_legal_color_format`, `is_format_color_renderable`, `_mesa_base_fbo_format`.
  - Extension-conditioned behavior: `ARB_framebuffer_object`, `ARB_framebuffer_no_attachments`, `ARB_sample_locations`, `MESA_framebuffer_flip_y`, `EXT_multisampled_render_to_texture`, `OVR_multiview`, `AMD_framebuffer_multisample_advanced`, GLES version checks.
- **Dependencies**:
  - Mesa core state/context/hash/refcount infra (`context.h`, `hash.h`, `mtypes.h`, `renderbuffer.h`, `framebuffer.h`).
  - State tracker/Gallium integration (`st_context`, `st_format`, `st_validate_state`, `pipe_screen->is_format_supported`, `invalidate_resource`).
  - Texture/renderbuffer internals (`texobj.h`, `teximage.h`, format helpers).
- **Integration role**:
  - Front-door for GL framebuffer APIs (`glBindFramebuffer*`, `glFramebufferTexture*`, `glRenderbufferStorage*`, `glCheckFramebufferStatus*`, `glInvalidate*`, etc.).
  - Bridges GL spec validation to driver capability checks and state tracker invalidation (`ctx->NewState`, `ST_NEW_SAMPLE_STATE`, buffer invalidation).
  - Maintains cross-object consistency when deleting/retargeting attachments.
- **Risks / tricky areas**:
  - Many extension/profile-dependent branches; regression risk is highest in error code differences (`INVALID_ENUM` vs `INVALID_OPERATION`) and DSA semantics.
  - Concurrency-sensitive hash table paths (`_HashLockMutex` + dummy replacement) require lock discipline.
  - Completeness rules are dense (layered/multiview/sample counts/depth-stencil pairing) and easy to break subtly.
  - `discard`/invalidate paths intentionally partial (some are validation-only no-op), which can surprise performance tuning.
- **Study notes**:
  - Read in this order: lookup/create/bind paths -> attachment mutation -> completeness rules -> API wrappers.
  - Track distinctions between user FBO (`Name != 0`) and winsys FBO (`Name == 0`); many legality checks pivot on this.
  - Map each API family to shared helpers (`frame_buffer_texture`, `framebuffer_renderbuffer`, `renderbuffer_storage`) to avoid duplicated reasoning.

## `sources/graphics/mesa/src/mesa/main/fbobject.h`

- **Purpose**: Public internal header exposing framebuffer/renderbuffer helper APIs used across Mesa main/state code.
- **Important symbols/configuration**:
  - Inline identity helpers: `_mesa_is_user_fbo`, `_mesa_is_winsys_fbo`.
  - Exported operations: lookup/error lookup/DSA lookup, attachment helpers, completeness test, storage, detach, bind pair, status query.
- **Dependencies**:
  - `util/glheader.h`, forward declarations for `gl_context`, `gl_texture_object`, plus `gl_framebuffer`/`gl_renderbuffer` types from included graph.
- **Integration role**:
  - Contract surface between `fbobject.c` and other modules that need FBO-aware operations without reimplementing validation/state rules.
- **Risks / tricky areas**:
  - Callers must respect semantic differences among lookup variants (`_err`, `_dsa`, plain lookup), especially around auto-creation and error generation.
- **Study notes**:
  - Treat this as the index for `fbobject.c`: function names here map directly to major subsystems.

## `sources/graphics/mesa/src/mesa/main/feedback.c`

- **Purpose**: Implements legacy OpenGL feedback and selection render modes (`GL_FEEDBACK`, `GL_SELECT`) including buffer management, name stack operations, and mode transitions.
- **Important symbols/configuration**:
  - Feedback format mask bits: `FB_3D`, `FB_4D`, `FB_COLOR`, `FB_TEXTURE`.
  - Selection data flow: `_mesa_SelectBuffer`, `_mesa_update_hitflag`, `write_record`, `update_hit_record`, name stack ops (`_mesa_InitNames`, `_mesa_LoadName`, `_mesa_PushName`, `_mesa_PopName`).
  - Hardware-accelerated selection path: `alloc_select_resource`, `SaveBuffer`, `Result` buffer object, `ResultUsed`, `ResultOffset`.
  - Mode switch orchestration: `_mesa_RenderMode` flushes, finalizes old mode results, validates new mode setup, calls `st_RenderMode`.
- **Dependencies**:
  - Core context/state and dispatch (`context.h`, `api_exec_decl.h`, `macros.h`).
  - Buffer object helpers for GPU-assisted select (`bufferobj.h`).
  - State tracker bridge (`st_cb_feedback.h`).
- **Integration role**:
  - Coordinates CPU/GPU hit data into GL selection buffer contract; ties legacy API semantics into modern driver path via dispatch hooks.
- **Risks / tricky areas**:
  - Overflow semantics are intentional (`result = -1` on overrun); easy to mishandle if refactoring.
  - Dual hit sources (CPU raster pos vs GPU draws) require careful merge/reset logic.
  - GL_SELECT path depends on correct flush timing around name-stack mutation.
- **Study notes**:
  - Follow `_mesa_RenderMode` first, then trace helper calls for enter/exit behavior.
  - Hardware and software selection paths diverge; compare both branches in `update_hit_record`.

## `sources/graphics/mesa/src/mesa/main/feedback.h`

- **Purpose**: Header for feedback/selection support primitives.
- **Important symbols/configuration**:
  - Inline token writer `_mesa_feedback_token` (buffer write-if-space + count increment).
  - Exports: `_mesa_feedback_vertex`, `_mesa_update_hitflag`, init/free routines.
- **Dependencies**:
  - `main/mtypes.h` for context and scalar types.
- **Integration role**:
  - Shared lightweight API for emitting feedback stream tokens from rasterization/transform paths.
- **Risks / tricky areas**:
  - `_mesa_feedback_token` always increments count even on overflow write suppression; callers rely on this for overflow detection.
- **Study notes**:
  - Pair with `feedback.c` to understand final count/overflow behavior in `glRenderMode`.

## `sources/graphics/mesa/src/mesa/main/ff_fragment_shader.c`

- **Purpose**: Generates and caches fixed-function fragment “shader” equivalents in NIR (texture env combine, fog, separate specular/color sum), used when no user fragment shader/program overrides fixed-function behavior.
- **Important symbols/configuration**:
  - Key structures: `state_key` (captures texenv/fog/specular/inputs/draw buffers), `texenv_fragment_program` (NIR build context).
  - Key generation/filtering: `make_state_key`, `filter_fp_input_mask`.
  - Combiner emission: `emit_combine_source`, `emit_combine`, `emit_texenv`, `load_texture`, `emit_instructions`.
  - Program creation/cache: `create_new_program`, `_mesa_get_fixed_func_fragment_program`, `_mesa_search_program_cache`, `_mesa_program_cache_insert`.
  - Feature interactions: point sprite inputs, shadow compare samplers, fog lowering (`st_nir_lower_fog`), draw-buffer count fallback for alpha test.
- **Dependencies**:
  - Mesa state/program systems (`program.h`, cache/statevars, texenv state).
  - NIR builder/tooling and state tracker shader hooks (`st_program`, `st_nir`).
- **Integration role**:
  - Runtime compiler path from legacy fixed-function fragment state to executable IR; integrates with program cache and driver shader upload/notification.
- **Risks / tricky areas**:
  - `state_key` bitfields and variable-sized key (`nr_enabled_units`) are correctness-critical for cache hits/misses.
  - Input-availability filtering must match vertex pipeline mode; mistakes cause missing varyings or wrong fallbacks to current attrib state.
  - Texenv combine edge cases (dot3/shift/saturate/source matching) can silently alter color math.
- **Study notes**:
  - Start from `_mesa_get_fixed_func_fragment_program` and expand into `make_state_key` + `create_new_program`.
  - Validate understanding of two-pass texenv emission: preload referenced texture sources, then combine stages in unit order.

