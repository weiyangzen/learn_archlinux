# Research: sources/graphics/mesa/src/mesa/state_tracker/st_nir_lower_position_invariant.c

Source group: `group-021634-9780ab5ddb22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_manager.c`
- **Purpose:** State-tracker “manager” bridge between Mesa core context/framebuffer state and frontend drawables (`pipe_frontend_drawable`), including context binding, drawable validation, flush paths, and winsys framebuffer lifecycle.
- **Important symbols/configuration:** `st_context_validate`, `st_framebuffer_validate`, `st_framebuffer_create`, `st_api_make_current`, `st_context_flush`, `st_manager_flush_frontbuffer`, `st_api_create_context`, drawable hash helpers (`drawable_lookup/insert/remove`) guarded by `st_screen::st_mutex`.
- **Dependencies:** Mesa core framebuffer/texture/context APIs, Gallium `pipe_screen/pipe_context`, atomic stamps (`p_atomic_read`), util hash table and list utilities.
- **Integration role:** Central entrypoint used by frontend API glue (GLX/EGL/WGL-like paths) to create contexts, attach drawables, synchronize stamp-based drawable changes, and propagate driver-state dirtiness bits (`ST_NEW_*`).
- **Risks:** stamp races and stale drawable references (mitigated by revalidate loops + purge); ownership/refcount mistakes for `pipe_resource`/framebuffers; subtle sRGB behavior split between desktop GL and GLES defaults.
- **Study notes:** Track the stamp model (`drawable->stamp`, `stfb->drawable_stamp`, `st->draw_stamp/read_stamp`) first; then read `st_api_make_current` + `st_framebuffer_validate` as the critical correctness path.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_manager.h`
- **Purpose:** Public header for state-tracker manager-facing framebuffer/flush APIs.
- **Important symbols/configuration:** declarations for `st_manager_flush_frontbuffer`, `st_manager_validate_framebuffers`, `st_manager_add_color_renderbuffer`, `st_manager_flush_swapbuffers`, `st_set_ws_renderbuffer_surface`, `st_manager_invalidate_drawables`.
- **Dependencies:** `gl_context`/`gl_framebuffer`/`gl_renderbuffer` and Gallium `pipe_surface` types.
- **Integration role:** Thin contract consumed by other state-tracker modules without exposing internals from `st_manager.c`.
- **Risks:** API misuse if caller passes user FBOs where winsys FBOs are required.
- **Study notes:** Use this file as the quick map of manager-side services.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_nir.h`
- **Purpose:** Shared interface for state-tracker NIR lowering/finalization helpers.
- **Important symbols/configuration:** lowering entrypoints (`st_nir_lower_*`), built-in shader creation helpers, `nir_lower_drawpixels_options`, `st_finalize_nir`, sampler/uniform lowering APIs.
- **Dependencies:** `st_context`, shader enums, NIR forward declarations, program parameter infrastructure.
- **Integration role:** Connects shader variant creation (`st_program.c`) and helper shader generation (`st_pbo.c`, builtins) to reusable lowering passes.
- **Risks:** Call-order dependence (many passes require `io_lowered`, pre/post sampler lowering).
- **Study notes:** This is the pass catalog; cross-reference each declaration to implementation file.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_nir_builtins.c`
- **Purpose:** Finalize and compile built-in NIR shaders; generate simple passthrough VS and clear-color FS.
- **Important symbols/configuration:** `st_nir_finish_builtin_nir`, `st_nir_finish_builtin_shader`, `st_nir_make_passthrough_vs`, `st_nir_make_clearcolor_shader`.
- **Dependencies:** NIR pass pipeline (`nir_lower_system_values`, compute sysval lowering, `gl_nir_opts`), `st_nir_lower_samplers/uniforms`, `st_create_nir_shader`.
- **Integration role:** Used by internal helper paths (e.g., PBO shaders and utility shaders) to ensure consistent final lowering before driver compilation.
- **Risks:** Mismatch with driver expectations if finalization steps are skipped or reordered; dependence on `screen->finalize_nir`.
- **Study notes:** Compare this finalize path with `st_finalize_nir` usage in variant compilation to understand differences between built-in and user program flows.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_nir_lower_alpha_test.c`
- **Purpose:** Implements fixed-function alpha test by injecting `discard_if` around fragment color output stores.
- **Important symbols/configuration:** `st_nir_lower_alpha_test`, `alpha_test_state`, `st_nir_state_variable_create("gl_AlphaRefMESA")`, `nir_compare_func`.
- **Dependencies:** NIR intrinsic pass machinery; Mesa compare func enum; program parameter list for state-backed uniform.
- **Integration role:** Activated from fragment variant key when `lower_alpha_func != ALWAYS`.
- **Risks:** Only touches `FRAG_RESULT_COLOR/DATA0`; behavior depends on pass running on `io_lowered` shaders.
- **Study notes:** Small, self-contained example of state-uniform insertion + store_output interception.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_nir_lower_builtin.c`
- **Purpose:** Lowers GLSL built-in uniform derefs (`gl_*`) into explicit state-vector loads with correct packing/swizzle semantics.
- **Important symbols/configuration:** `st_nir_state_variable_create`, `lower_builtin_instr`, descriptor lookup via `_mesa_glsl_get_builtin_uniform_desc`, `nir_lower_indirect_var_derefs_to_if_else_trees`.
- **Dependencies:** NIR deref path utilities, Mesa built-in uniform descriptors, program state token system.
- **Integration role:** Ensures built-in uniform accesses match legacy packing rules before driver compile.
- **Risks:** Assumes indirect derefs are lowered first; dynamic indexing corner cases can break lowering if preconditions are violated.
- **Study notes:** Focus on `get_element` + `get_variable`; that is where descriptor mapping and array token fixups happen.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_nir_lower_drawpixels.c`
- **Purpose:** Rewrites fragment shader inputs for `glDrawPixels` emulation to texture fetches, optional scale/bias, and optional pixel-map lookup.
- **Important symbols/configuration:** `nir_lower_drawpixels_options`, `st_nir_lower_drawpixels`, helper state vars (`gl_PTscale`, `gl_PTbias`, `gl_MultiTexCoord0`), hidden sampler uniforms.
- **Dependencies:** NIR builder, program parameter list, sampler binding slots from caller.
- **Integration role:** Enabled by fragment variant key flags `drawpixels`, `scaleAndBias`, `pixelMaps` in `st_program.c`.
- **Risks:** Sampler slot allocation correctness is external; incorrect slot bookkeeping can collide with user samplers.
- **Study notes:** Read together with `st_create_fp_variant` to see how option bits and sampler indices are selected.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_nir_lower_fog.c`
- **Purpose:** Injects fixed-function fog blend into fragment outputs using fog coordinate input and optimized fog state uniforms.
- **Important symbols/configuration:** `st_nir_lower_fog`, `fog_result`, tokens `STATE_FOG_PARAMS_OPTIMIZED` and `STATE_FOG_COLOR`, modes `FOG_LINEAR/EXP/EXP2`.
- **Dependencies:** NIR builder + built-in helper macros; program parameter list; fog mode enum.
- **Integration role:** Used for ATI fragment shader compatibility variants.
- **Risks:** Correctness tied to optimized fog parameter encoding (`density/ln2` etc.); wrong uniforms produce subtle image errors.
- **Study notes:** Good reference for translating fixed-function math to explicit NIR code.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_nir_lower_point_size_mov.c`
- **Purpose:** Guarantees `gl_PointSize` output by loading clamped point-size state uniform and writing `VARYING_SLOT_PSIZ`.
- **Important symbols/configuration:** `st_nir_lower_point_size_mov`, `"gl_PointSizeClampedMESA"`, `lower_point_size_mov_after`.
- **Dependencies:** NIR intrinsic pass; state token passed by caller; non-fragment/non-compute shader stages.
- **Integration role:** Used by common variant key (`export_point_size`) and compatibility paths lacking fixed hardware point-size state.
- **Risks:** Existing code conditionally removes old writes, but local `var` is always `NULL` in shown code path; behavior relies on insertion-after-store rather than replacement.
- **Study notes:** Check intended dead-write cleanup logic if debugging duplicated PSIZ writes.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_nir_lower_position_invariant.c`
- **Purpose:** Implements ARB position-invariant rule by synthesizing `gl_Position = MVP * gl_Vertex`.
- **Important symbols/configuration:** `st_nir_lower_position_invariant`, loads of `STATE_MVP_MATRIX_TRANSPOSE` rows, write to `VARYING_SLOT_POS`.
- **Dependencies:** NIR builder, program parameter list/state slots, vertex input location constants.
- **Integration role:** Compatibility lowering for ARB vertex programs to match fixed-function VS behavior.
- **Risks:** Depends on exact fixed-function state definition and transpose conventions.
- **Study notes:** Straightforward matrix-vector expansion; easy file to verify uniform/state-slot plumbing.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_nir_lower_tex_src_plane.c`
- **Purpose:** Converts `nir_tex_src_plane` (planar YUV access) into extra sampler bindings and rewrites texture/sampler derefs or indices.
- **Important symbols/configuration:** `st_nir_lower_tex_src_plane`, `assign_extra_samplers`, `sampler_map`, `add_sampler`.
- **Dependencies:** NIR tex instruction rewriting, uniform sampler variable manipulation, free-slot bitmasks.
- **Integration role:** Must run after sampler lowering; used with external YUV lowering in FP variants.
- **Risks:** Free-slot exhaustion/collision, assumptions on constant plane indices, and deref/index mode split (`nir_samplers_as_deref`).
- **Study notes:** Pair with external sampler key creation in `st_program.h` for end-to-end YUV lowering flow.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_pbo.c`
- **Purpose:** Graphics-pipeline PBO helper path: address computation, upload/download draw setup, and generation/cache of helper VS/GS/FS shaders.
- **Important symbols/configuration:** `st_pbo_addresses_setup/pixelstore/invert_y`, `st_pbo_draw`, shader builders (`st_pbo_create_vs/gs`, `create_fs`), conversion enum handling, `st_init_pbo_helpers` capability gating.
- **Dependencies:** Gallium CSO and upload managers, NIR builder + builtin shader finalize, pixelstore rules from Mesa core, pipe caps.
- **Integration role:** Provides non-compute fast path for texture transfer conversions and rendering-based PBO operations.
- **Risks:** Address math/alignment overflow bugs, pixelstore edge cases, shader cache lifecycle complexity (`upload_fs`/`download_fs` arrays, formatless vs per-format store modes).
- **Study notes:** Start from `st_init_pbo_helpers` to see feature enablement, then trace a transfer through address setup → FS selection → draw.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_pbo.h`
- **Purpose:** Public interface and data structures for PBO helper system (graphics + compute implementations).
- **Important symbols/configuration:** `st_pbo_addresses`, `st_pbo_conversion`, address setup APIs, shader getter APIs, compute deinit hook.
- **Dependencies:** GL pixelstore/types, pipe formats/targets, `st_context`.
- **Integration role:** Shared contract used by texture readback/transfer code and helper implementations.
- **Risks:** Struct field semantics are split by setup phase; callers must respect fill-order comments.
- **Study notes:** Useful as quick reference for transfer constants layout consumed by shaders.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_pbo_compute.c`
- **Purpose:** Compute-shader based `GetTexSubImage` conversion/readback pipeline with async shader creation, specialization, format conversion, swizzle/clamp logic, and SSBO writes.
- **Important symbols/configuration:** `st_GetTexSubImage_shader`, `download_texture_compute`, `create_conversion_shader`, `pbo_data` packed bitfield payload, async caches (`pbo_async_data`, `pbo_spec_async_data`), specialization threshold `SPEC_USES_THRESHOLD`.
- **Dependencies:** Mesa image/pbo helpers, NIR compute building + format conversion helpers, Gallium compute launch/sampler view/SSBO APIs, util queue fences/hash/set.
- **Integration role:** Optional high-performance path chosen when compute likely faster than CPU/memcpy path and capability constraints are met.
- **Risks:** High complexity in packed metadata decoding and conversion branches; async lifecycle/fence correctness; many format-specific exclusions and swizzle rules can regress obscure formats.
- **Study notes:** Follow control flow in `st_GetTexSubImage_shader` first (eligibility + fallback), then inspect shader-key caching and specialization strategy.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_program.c`
- **Purpose:** Core shader program/variant lifecycle for state tracker: NIR translation, variant keying, pass pipelines, driver shader creation, serialization, and cleanup.
- **Important symbols/configuration:** `st_set_prog_affected_state_flags`, `st_create_nir_shader`, `st_get_common_variant`, `st_get_fp_variant`, `st_finalize_program`, `st_program_string_notify`, `st_prog_to_nir_postprocess`, variant deletion/zombie handling.
- **Dependencies:** Mesa program/shader objects, NIR/GLSL passes, draw module, Gallium shader state APIs, stream output translation, state dirty bit macros.
- **Integration role:** Main bridge from Mesa GL programs (ARB/ATI/GLSL-derived NIR) to Gallium driver shader objects, including compatibility lowering and variant recompilation on dynamic state needs.
- **Risks:** Variant explosion and compile-time overhead; context-specific shader ownership/zombie cleanup edge cases; strict pass ordering (IO lowering/unlowering/finalize) required for correctness.
- **Study notes:** Read in layers: (1) translation to NIR, (2) variant key effects, (3) final compile handoff, (4) destruction/teardown behavior.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_program.h`
- **Purpose:** Declarations and key structs for shader variant system and external sampler (YUV) lowering metadata.
- **Important symbols/configuration:** `st_external_sampler_key`, `st_get_external_sampler_key`, `st_fp_variant_key`, `st_common_variant_key`, `st_variant`/`st_fp_variant`/`st_common_variant`.
- **Dependencies:** `st_context`, program/texture objects, pipe formats, TGSI varying index helper.
- **Integration role:** Defines the variant key contract used by `st_program.c` to decide when to compile/reuse shader variants.
- **Risks:** Key growth increases variant permutations; missing perf_debug updates or inconsistent key population can hide recompilation causes.
- **Study notes:** `st_get_external_sampler_key` is the authoritative mapping table for external YUV formats to lowering bits; keep it in sync with NIR external texture lowering capabilities.

