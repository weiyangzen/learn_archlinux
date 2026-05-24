# Research: sources/graphics/mesa/src/mesa/state_tracker/st_atom_pixeltransfer.c

Source group: `group-021630-3109d621ae45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atifs_to_nir.c`
- **Purpose:** Translates legacy `ATI_fragment_shader` programs into NIR (`st_translate_atifs_program`) and performs draw-time sampler-dimension fixups (`st_nir_lower_atifs_samplers`).
- **Important symbols/config:** `struct st_translate`, `compile_setupinst`, `compile_instruction`, `prepare_argument`, `emit_arith_inst`, `emit_dstmod`; uses ATI-specific enums (`GL_REG_*_ATI`, `GL_SWIZZLE_*_ATI`, opcodes like `GL_MAD_ATI`).
- **Dependencies/integration:** Depends on Mesa program structures (`gl_program`, `ati_fragment_shader`) and NIR builder/intrinsics; integrated with state tracker shader variant creation and later texture-unit mapping at draw time.
- **Risks/study notes:** Unwritten ATI regs default to zero (behavior-sensitive); sampler placeholders start as 3D then are lowered later (requires `st_nir_lower_atifs_samplers` to run); `texture_index`/coordinate component mismatch would break sampling if lowering is skipped.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atifs_to_nir.h`
- **Purpose:** Public interface for ATI fragment shader translation/lowering.
- **Important symbols/config:** `st_translate_atifs_program`, `st_nir_lower_atifs_samplers`.
- **Dependencies/integration:** Includes `nir.h`, `pipe/p_defines.h`, GL headers; used by state tracker program pipeline.
- **Risks/study notes:** API is narrow but order-sensitive in usage: translation first, sampler lowering when texture targets are known.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom.h`
- **Purpose:** Central state-atom definitions, bitsets, and helper macros for invalidation/update masks.
- **Important symbols/config:** `ST_NEW_*` enum generated via `st_atom_list.h`, `st_state_bitset`, mask helpers (`ST_SET_SHADER_STATES`, `ST_PIPELINE_*_STATE_MASK`).
- **Dependencies/integration:** Shared by most state tracker update modules; drives `st_validate_state` behavior.
- **Risks/study notes:** Macro-generated ordering is critical; incorrect mask composition can cause missed or redundant state updates.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_array.cpp`
- **Purpose:** Converts GL vertex array/binding state into Gallium vertex buffers/elements and binds them efficiently.
- **Important symbols/config:** Templated `setup_arrays`, `st_setup_current`, `st_update_array_templ`, `st_update_array_impl`, `st_update_array_table`; toggles for fast path, popcnt, user buffers, zero-stride attrs, TC batching.
- **Dependencies/integration:** Uses VAO internals, `cso_context`, threaded-context (`tc_*`) APIs, uploader APIs; registered via `st_init_update_array`.
- **Risks/study notes:** High variant complexity; correctness depends on selected specialization flags; transitions between user/non-user buffers force vertex-element updates and are easy regression points.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_atomicbuf.c`
- **Purpose:** Binds atomic counter buffers for each shader stage, with separate paths for HW atomics vs lowered atomics-as-SSBO.
- **Important symbols/config:** `st_binding_to_sb`, `st_bind_atomics`, per-stage wrappers, `st_bind_hw_atomic_buffers`.
- **Dependencies/integration:** Uses `AtomicBufferBindings`, program atomic metadata, and `pipe->set_shader_buffers` / `set_hw_atomic_buffers`.
- **Risks/study notes:** Alignment adjustment in `st_binding_to_sb` is subtle; lowered atomic binding indices are offset above SSBO range and must stay consistent with SSBO binding code.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_blend.c`
- **Purpose:** Converts GL blend/logic-op/color-mask state to `pipe_blend_state`.
- **Important symbols/config:** `translate_blend`, `blend_per_rt`, `allow_rgb_colormask_promotion`, `fix_xrgb_alpha`, `st_update_blend`.
- **Dependencies/integration:** Reads framebuffer characteristics (`_IntegerDrawBuffers`, `_IsRGBDraw`, `_BlendForceAlphaToOneDraw`) and driver caps (`indep_blend_*`); emits via `cso_set_blend`.
- **Risks/study notes:** Per-RT logic is capability-sensitive; RGB colormask promotion is an optimization that can be invalid if independent blending requirements are misdetected.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_clip.c`
- **Purpose:** Uploads user clip plane state.
- **Important symbols/config:** `st_update_clip`, selects `EyeUserPlane` vs `_ClipUserPlane`.
- **Dependencies/integration:** Uses current vertex-program presence and `st->lower_ucp`; calls `pipe->set_clip_state` when not shader-lowered.
- **Risks/study notes:** Correct source plane space (eye vs clip) is shader-path dependent; wrong choice causes clipping artifacts.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_constbuf.c`
- **Purpose:** Uploads program constants to CB0, binds UBOs, and handles inlinable constants.
- **Important symbols/config:** `st_upload_constants`, `st_unbind_unused_cb0`, per-stage `st_update_*_constants`, `st_bind_*_ubos`.
- **Dependencies/integration:** Uses `gl_program_parameter_list`, uploader paths (`prefer_real_buffer_in_constbuf0`), state-parameter loading/upload, bindless residency helpers, ATI FS constant patching.
- **Risks/study notes:** Dual paths (real buffer vs user pointer) must stay semantically identical; stale CB0 unbind prevention is important for deleted shader safety.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_constbuf.h`
- **Purpose:** Declaration for constant upload helper.
- **Important symbols/config:** `st_upload_constants`.
- **Dependencies/integration:** Shared by atom modules and meta ops (e.g., bitmap path).
- **Risks/study notes:** Small surface area; main coupling is function contract on stage/program validity.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_depth.c`
- **Purpose:** Builds depth/stencil/alpha state and stencil refs from GL state.
- **Important symbols/config:** `gl_stencil_op_to_pipe`, `st_update_depth_stencil_alpha`.
- **Dependencies/integration:** Uses framebuffer depth/stencil availability, alpha-test lowering flags, `cso_set_depth_stencil_alpha`, `cso_set_stencil_ref`.
- **Risks/study notes:** Two-sided stencil handling and mask truncation (`&0xff`) are key compatibility details.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_framebuffer.c`
- **Purpose:** Builds and binds Gallium framebuffer state from GL framebuffer attachments.
- **Important symbols/config:** `update_framebuffer_size`, `framebuffer_quantize_num_samples`, `st_update_framebuffer_state`.
- **Dependencies/integration:** Depends on renderbuffer surface updates (`_mesa_update_renderbuffer_surface`), manager validation, and `cso_set_framebuffer`.
- **Risks/study notes:** Width/height derived from actual surfaces (not raw GL fb dims) to handle array/target nuances; multi-view layer/viewmask logic is sensitive to attachment view counts.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_image.c`
- **Purpose:** Converts GL image units to `pipe_image_view` and binds them per shader stage.
- **Important symbols/config:** `st_convert_image`, `st_convert_image_from_unit`, `st_bind_images`.
- **Dependencies/integration:** Uses texture finalization, format mapping (`st_mesa_format_to_pipe_format`), GL access qualifiers, `pipe->set_shader_images`.
- **Risks/study notes:** 3D/layered image handling and buffer-texture offset/size calculations are frequent edge cases.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_list.h`
- **Purpose:** Master ordered list of state atoms and update callbacks.
- **Important symbols/config:** `ST_STATE(...)` entries, comments documenting ordering/dependencies.
- **Dependencies/integration:** Included by `st_atom.h` to generate enum/prototypes; consumed by state validation scheduler.
- **Risks/study notes:** Ordering is semantic, especially atomics before SSBOs and render vs compute partitioning.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_msaa.c`
- **Purpose:** Updates sample mask, programmable sample locations, and sample shading state.
- **Important symbols/config:** `update_sample_locations`, `st_update_sample_state`, `st_update_sample_shading`.
- **Dependencies/integration:** Uses framebuffer sample info/orientation, ARB_sample_locations support, `set_sample_locations`, `cso_set_sample_mask/min_samples`.
- **Risks/study notes:** Coordinate flipping and packed nibble encoding of sample locations can introduce subtle orientation bugs.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_pixeltransfer.c`
- **Purpose:** Maintains pixel transfer color-map texture used by fixed-function pixel maps.
- **Important symbols/config:** `load_color_map_texture`, `st_update_pixel_transfer`.
- **Dependencies/integration:** Uses `st_create_color_map_texture` and sampler-view creation; writes packed RGBA map texture.
- **Risks/study notes:** Legacy path but stateful; map dimensions and channel packing assumptions should match shader consumers.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_rasterizer.c`
- **Purpose:** Converts broad GL rasterization state to `pipe_rasterizer_state`.
- **Important symbols/config:** `translate_fill`, `st_update_rasterizer`; handles culling/fill/orientation, point sprites, line state, clip/depth modes, conservative rasterization, precision bias.
- **Dependencies/integration:** Reads many GL subsystems and driver lowering flags; final state via `cso_set_rasterizer`.
- **Risks/study notes:** Multiple orientation flips (`ClipOrigin`, FBO orientation) are easy to mishandle; many feature interactions (MSAA, smoothing, point sprites, shader lowering).

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_sampler.c`
- **Purpose:** Converts GL sampler+texture object state to Gallium sampler states and binds per stage.
- **Important symbols/config:** `st_convert_sampler`, `st_convert_sampler_from_unit`, `update_shader_samplers`, stage wrappers.
- **Dependencies/integration:** Uses texture base formats, swizzle rules, border color conversion, shadow compare, external/YUV sampler expansion logic.
- **Risks/study notes:** Border-color and swizzle handling is capability-dependent; external multi-plane expansion consumes extra free sampler slots and must match texture-view expansion.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_scissor.c`
- **Purpose:** Updates scissor rectangles and EXT_window_rectangles state.
- **Important symbols/config:** `st_update_scissor`, `st_update_window_rectangles`.
- **Dependencies/integration:** Uses framebuffer geometric size and orientation; sets via `set_scissor_states`/`set_window_rectangles`.
- **Risks/study notes:** Negative/degenerate rectangles and Y inversion are handled explicitly; viewport-count alignment matters.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_shader.c`
- **Purpose:** Selects/binds shader variants for all stages based on GL state and driver lowering requirements.
- **Important symbols/config:** `st_update_fp`, `st_update_vp`, `st_update_common_program`, `update_gl_clamp`, per-stage binders.
- **Dependencies/integration:** Heavily tied to `st_program` variant caches/keys, shared mutex, sampler/texture state (ATI FS texture indices, shadow depth-texture flags, external samplers).
- **Risks/study notes:** Variant key completeness is critical; missing a state bit leads to wrong shader reuse. ATI FS and external samplers force variant paths.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_stipple.c`
- **Purpose:** Uploads polygon stipple pattern with orientation correction.
- **Important symbols/config:** `invert_stipple`, `st_update_polygon_stipple`.
- **Dependencies/integration:** Uses `ctx->DrawBuffer->FlipY`; updates via `set_polygon_stipple`.
- **Risks/study notes:** Correct row rotation depends on window height and origin convention; only updates on pattern change.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_storagebuf.c`
- **Purpose:** Binds SSBOs per stage and clears stale bindings.
- **Important symbols/config:** `st_bind_ssbos` and per-stage wrappers.
- **Dependencies/integration:** Reads `ShaderStorageBufferBindings` and program SSBO metadata; interacts with lowered atomics bookkeeping (`last_used_atomic_bindings`).
- **Risks/study notes:** Unbind logic must account for extra lowered atomic slots when HW atomics are unavailable.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_tess.c`
- **Purpose:** Updates tessellation fixed state (default levels and patch vertex count).
- **Important symbols/config:** `st_update_tess`.
- **Dependencies/integration:** Calls optional driver hooks `set_tess_state` and `set_patch_vertices`.
- **Risks/study notes:** Straightforward, but relies on valid `TessCtrlProgram` defaults in context.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_texture.c`
- **Purpose:** Builds/binds sampler views for textures per stage, including external multi-plane/YUV expansion.
- **Important symbols/config:** `st_update_single_texture`, `st_get_sampler_views`, `update_textures`, stage wrappers.
- **Dependencies/integration:** Depends on texture finalization, sampler objects, sRGB decode rules (`texelFetch` interaction), `pipe->set_sampler_views`.
- **Risks/study notes:** Extra transient views for YUV planes must be released correctly; slot allocation must stay in sync with sampler-state expansion.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_atom_viewport.c`
- **Purpose:** Updates viewport scale/translate and viewport swizzles.
- **Important symbols/config:** `viewport_swizzle_from_glenum`, `st_update_viewport`.
- **Dependencies/integration:** Uses `_mesa_get_viewport_xform`, framebuffer orientation correction, `cso_set_viewport` plus direct `set_viewport_states` for additional viewports.
- **Risks/study notes:** Y inversion for top-origin surfaces must align with scissor/rasterizer conventions.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_bc1_tables.h`
- **Purpose:** Static lookup tables (`stb__OMatch5`, `stb__OMatch6`) for BC1/DXT endpoint matching.
- **Important symbols/config:** 256x2 byte tables generated from `stb_dxt` init output.
- **Dependencies/integration:** Data-only include likely used by texture compression helpers elsewhere in state tracker.
- **Risks/study notes:** Regeneration source is documented; table corruption would silently degrade compression quality.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_cb_bitmap.c`
- **Purpose:** Implements `glBitmap` using textured-quad rendering plus a bitmap cache for batching.
- **Important symbols/config:** `st_make_bitmap_texture`, `draw_bitmap_quad`, cache helpers (`accum_bitmap`, `st_flush_bitmap_cache`, `reset_cache`), `st_Bitmap`.
- **Dependencies/integration:** Uses meta rendering path (`st_draw_quad`), temporary shader variants, constant uploads, sampler/view creation, PBO mapping, state invalidation masks.
- **Risks/study notes:** Cache flush conditions (color/program/scissor/z changes) are correctness-critical; meta path must restore/invalidate all touched state to avoid leakage.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_cb_bitmap.h`
- **Purpose:** Public declarations for bitmap callback/cache lifecycle.
- **Important symbols/config:** `st_destroy_bitmap`, `st_flush_bitmap_cache`, `st_make_bitmap_texture`, `st_Bitmap`.
- **Dependencies/integration:** Used by clear/framebuffer/meta code paths needing bitmap cache flushing.
- **Risks/study notes:** API assumes caller respects flush/lifetime ordering around shared meta state.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_cb_clear.c`
- **Purpose:** Implements `glClear` using fast `pipe->clear` where possible and quad-based fallback for masked/scissored/unsupported cases.
- **Important symbols/config:** `st_init_clear`, `st_destroy_clear`, `set_clearcolor_fs`, `set_vertex_shader(_layered)`, `clear_with_quad`, `st_Clear`.
- **Dependencies/integration:** Tied to framebuffer/scissor/window-rectangle state, shader/meta infrastructure, constant buffer uploads, CSO save/restore and state invalidation.
- **Risks/study notes:** Split clear path is complex; depth+stencil coupling, scissor orientation handling, and masked clear capability checks are major correctness points.

## FILE: `sources/graphics/mesa/src/mesa/state_tracker/st_cb_clear.h`
- **Purpose:** Header for clear subsystem init/destroy and clear entrypoint.
- **Important symbols/config:** `st_init_clear`, `st_destroy_clear`, `st_Clear`.
- **Dependencies/integration:** Called from state tracker context setup and driver clear callback registration.
- **Risks/study notes:** Minimal; behavioral complexity is in the `.c` implementation.

