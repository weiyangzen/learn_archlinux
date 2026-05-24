# Research: sources/graphics/mesa/src/gallium/drivers/softpipe/sp_state_rasterizer.c

Source group: `group-021138-935707ed8d68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_setup.c`
- **Purpose:** Core primitive setup+raster path for softpipe points, lines, triangles; computes interpolation coefficients and emits 2x2 quads into the quad pipeline.
- **Important symbols/config:** `setup_context`, `edge`, `MAX_QUADS`, `sp_setup_tri`, `sp_setup_line`, `sp_setup_point`, `setup_tri_coefficients`, `setup_line_coefficients`, `setup_fragcoord_coeff`, `subtriangle`, `flush_spans`, `quad_clip`, `sp_setup_prepare`.
- **Dependencies:** `sp_context`, `sp_quad`/`sp_quad_pipe`, `sp_state` (`softpipe_update_derived`), TGSI shader info, rasterizer state, cliprects/scissors/framebuffer metadata.
- **Integration role:** Consumes post-draw vertices (float attrib arrays), applies culling/scissor/viewport/layer routing, prepares `tgsi_interp_coef` for FS inputs, and pushes quads to `sp->quad.first->run`.
- **Risks:** Precision loss noted in coefficient `a0` computation for large gradients; fragile assumptions around mask width and `MAX_QUADS`; line path is basic (no wide/stipple, delegated to draw); face/layer/viewport handling depends on correct slot mapping from derived state.
- **Study notes:** Read with `sp_state_derived.c` (slot mapping), `sp_quad*` (consumers of quads), and rasterizer flags (`half_pixel_center`, `front_ccw`, cull/fill modes).

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_setup.h`
- **Purpose:** Public interface/types for setup stage.
- **Important symbols/config:** `enum sp_interp_mode` (`POS`, `CONSTANT`, `LINEAR`, `PERSPECTIVE`), `struct sp_setup_info` (`valid`, per-FS-input `interp` + `src_index`), setup entrypoints, `sp_clamp_viewport_idx`.
- **Dependencies:** Gallium constants like `PIPE_MAX_SHADER_OUTPUTS`, `PIPE_MAX_VIEWPORTS`.
- **Integration role:** Contract between derived-state builder and raster setup code.
- **Risks:** `src_index` is 8-bit signed field; relying on small index space and consistent layout.
- **Study notes:** Pair with `softpipe_compute_vertex_info()` to see how `sp_setup_info` is filled.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_state.h`
- **Purpose:** Central softpipe state declarations and dirty-bit API.
- **Important symbols/config:** `SP_NEW_*` dirty flags, shader state structs (`sp_fragment_shader_variant`, `sp_fragment_shader`, `sp_vertex_shader`, `sp_geometry_shader`, `sp_compute_shader`), function prototypes for all state init/update paths.
- **Dependencies:** Gallium `pipe_*` state types, TGSI scan/interpreter types.
- **Integration role:** Shared ABI across `sp_state_*` modules and context update flow.
- **Risks:** Dirty-bit discipline is correctness-critical; missed flag updates can cause stale derived state.
- **Study notes:** Use as index file for navigating state modules.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_state_blend.c`
- **Purpose:** Implements blend/depth-stencil-alpha state object lifecycle and bindings.
- **Important symbols/config:** `softpipe_create_bind_delete_blend_state`, `softpipe_set_blend_color` (also stores clamped copy), depth-stencil bind/setters, `set_sample_mask` stub.
- **Dependencies:** `draw_flush`, `SP_NEW_BLEND`, `SP_NEW_DEPTH_STENCIL_ALPHA`.
- **Integration role:** Updates context state then triggers revalidation via dirty flags.
- **Risks:** `set_sample_mask` is empty; behavior depends on other layers for sample-mask semantics.
- **Study notes:** Cross-check with quad pipeline build in `softpipe_update_derived`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_state_clip.c`
- **Purpose:** Clip/viewport/scissor/polygon-stipple state plumbing.
- **Important symbols/config:** `softpipe_set_clip_state`, `softpipe_set_viewport_states`, `softpipe_set_scissor_states`, dirty bits `SP_NEW_VIEWPORT`/`SP_NEW_SCISSOR`.
- **Dependencies:** draw module APIs, softpipe context scissor/viewport arrays.
- **Integration role:** Draw handles clip+viewport transforms; softpipe keeps copies for raster cliprect computation.
- **Risks:** Requires consistent scissor array bounds and flush-before-change semantics.
- **Study notes:** See `compute_cliprect()` in `sp_state_derived.c`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_state_derived.c`
- **Purpose:** Derived-state validation hub; recomputes shader variant, vertex layout mapping, cliprects, sampler bindings, and quad pipeline on dirty changes.
- **Important symbols/config:** `softpipe_compute_vertex_info`, `softpipe_get_vbuf_vertex_info`, `compute_cliprect`, `update_tgsi_samplers`, `update_fragment_shader`, `softpipe_update_derived`.
- **Dependencies:** draw shader-output discovery, FS `tgsi_shader_info`, sampler/tile-cache layer, framebuffer/scissor/rasterizer state.
- **Integration role:** Bridges high-level state changes to executable raster/FS sampling state; sets up slots like `viewport_index_slot`, `layer_slot`, `psize_slot` used later by setup.
- **Risks:** Comments note fragility in output prep and potential misrender/assert paths; slot mapping and “pointless index map” assumptions are subtle.
- **Study notes:** This is the control-plane center; read before debugging interpolation, layer/viewport routing, or stale state bugs.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_state_image.c`
- **Purpose:** Binds shader image views and shader storage buffers.
- **Important symbols/config:** `softpipe_set_shader_images`, `softpipe_set_shader_buffers`, trailing unbind support for images.
- **Dependencies:** TGSI image/buffer view arrays in context, `pipe_resource_reference`.
- **Integration role:** Updates interpreter-visible image/buffer bindings for shader stages.
- **Risks:** No explicit dirty-bit update here; assumes consumers read updated arrays directly or are synchronized elsewhere.
- **Study notes:** Compare with sampler path where dirty flags drive additional validation.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_state_rasterizer.c`
- **Purpose:** Rasterizer state object lifecycle and bind pass-through.
- **Important symbols/config:** create/bind/delete rasterizer; `draw_set_rasterizer_state`; `SP_NEW_RASTERIZER`.
- **Dependencies:** draw module, softpipe context.
- **Integration role:** Updates raster rules used by setup/culling/fill/scissor behavior.
- **Risks:** Relies on downstream derived update to refresh dependent state.
- **Study notes:** Minimal but high fan-out impact through `SP_NEW_RASTERIZER`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_state_sampler.c`
- **Purpose:** Sampler object/view binding, texture view propagation to TGSI sampler structs, and VS/GS mapped-texture preparation.
- **Important symbols/config:** `softpipe_bind_sampler_states`, `softpipe_set_sampler_views`, `prepare_shader_sampling`, `softpipe_prepare_vertex_sampling`, `softpipe_prepare_geometry_sampling`.
- **Dependencies:** `sp_tex_sample` types, tile cache (`sp_tex_tile_cache_set_sampler_view`), draw mapped texture APIs, winsys displaytarget map/unmap.
- **Integration role:** Connects Gallium sampler/view state to both draw module and softpipe TGSI interpreter samplers.
- **Risks:** Mapping/unmapping display targets must stay balanced; stale cache timestamps can cause incorrect sampling if invalidation is missed.
- **Study notes:** Pair with `update_tgsi_samplers()` in derived state and sampling logic in `sp_tex_sample.c`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_state_shader.c`
- **Purpose:** Shader state creation/bind/delete for FS/VS/GS/CS; NIR->TGSI conversion; FS variant management.
- **Important symbols/config:** `softpipe_create_shader_state`, `softpipe_create_*_state`, `softpipe_bind_*_state`, `softpipe_find_fs_variant`, `softpipe_set_constant_buffer`.
- **Dependencies:** NIR, TGSI tools (`scan/dump/dup/free`), draw shader objects, softpipe FS executor backend (`softpipe_create_fs_variant_exec`).
- **Integration role:** Produces executable shader artifacts and marks dirty bits so derived-state and sampling pipelines reconfigure.
- **Risks:** Variant key currently trivial (`dummy`), so future variant dimensions must be added carefully; user constant buffers wrap through temporary resources.
- **Study notes:** FS bind sets `fs_variant=NULL` intentionally; actual variant chosen in derived update.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_state_so.c`
- **Purpose:** Stream-output target creation/binding/destruction.
- **Important symbols/config:** `softpipe_create_so_target`, `softpipe_set_so_targets`, mapping pointer assignment for draw SO.
- **Dependencies:** draw SO target structure, resource backing via `softpipe_resource()->data`.
- **Integration role:** Exposes transform feedback buffers to draw module.
- **Risks:** Direct `mapping` to raw buffer memory assumes stable backing and coherence.
- **Study notes:** Check interaction with buffer reallocation/lifetime elsewhere.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_state_surface.c`
- **Purpose:** Framebuffer binding and cache retargeting.
- **Important symbols/config:** `softpipe_set_framebuffer_state`, flush per changed cbuf/zsbuf tile cache, `draw_set_zs_format`, dirty bits `SP_NEW_FRAMEBUFFER | SP_NEW_TEXTURE`.
- **Dependencies:** tile cache APIs, draw flush and ZS format API.
- **Integration role:** Switches render targets/depth surfaces safely and updates downstream sampling/raster constraints.
- **Risks:** Correctness depends on flushing caches before surface switch; partial changes handled per-buffer.
- **Study notes:** Key entrypoint for render-target transitions.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_state_vertex.c`
- **Purpose:** Vertex element and vertex buffer state management.
- **Important symbols/config:** `sp_velems_state`, `softpipe_set_vertex_buffers`, draw pass-through setters.
- **Dependencies:** util vertex-buffer helpers, draw module.
- **Integration role:** Supplies IA layout/buffers and marks `SP_NEW_VERTEX`.
- **Risks:** State object alloc/copy is straightforward; correctness mostly in caller-provided format/layout.
- **Study notes:** Combined with `softpipe_compute_vertex_info` to understand end-to-end VS output -> setup input path.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_surface.c`
- **Purpose:** Surface operations: blit, clear RT, clear depth/stencil, resource flush hook.
- **Important symbols/config:** `sp_blit`, `softpipe_clear_render_target`, `softpipe_clear_depth_stencil`, `sp_init_surface_functions`.
- **Dependencies:** util blitter/copy/clear helpers, render condition checks, tile cache flush for write hazards.
- **Integration role:** Implements Gallium surface ops while preserving/restoring softpipe pipeline state around blits.
- **Risks:** MSAA color resolve is unimplemented path; `sp_flush_resource` is empty; correctness relies on conservative state saves and cache flushes.
- **Study notes:** Good place to inspect softpipe’s utility-blitter integration and hazard handling.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_surface.h`
- **Purpose:** Declaration for surface-function initialization.
- **Important symbols/config:** `sp_init_surface_functions`.
- **Dependencies:** `softpipe_context` forward declaration.
- **Integration role:** Small header used during context setup.
- **Risks:** None significant.
- **Study notes:** Pure interface file.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_tex_sample.c`
- **Purpose:** Full software texture sampling engine for TGSI: wrapping, filtering, mip/LOD, compare sampling, cube conversion, gather, anisotropic EWA, texel fetch.
- **Important symbols/config:** wrap helpers (`wrap_*`), lambda helpers (`compute_lambda_*`), image filters (`img_filter_*`), mip filters (`mip_filter_*`), `sample_compare`, `do_swizzling`, `sample_mip`, `convert_cube`, `sp_tgsi_get_samples/get_texel/query_lod`, `softpipe_create_sampler_state`, `softpipe_create_sampler_view`.
- **Dependencies:** `sp_tex_tile_cache` for texel access, TGSI sampler interface, Gallium sampler/view/resource metadata, util format/math helpers.
- **Integration role:** Runtime backend for shader texture instructions; called via `sp_tgsi_sampler` vtable used by TGSI interpreter.
- **Risks:** Very branch-heavy and format/target-sensitive; edge cases around cube seamless/corners, gather swizzle mapping, LOD control modes, border color type handling; global `weightLut` lifecycle is process-static.
- **Study notes:** Break study into layers: coordinate wrap -> texel fetch -> per-level image filter -> mip selection -> compare/swizzle -> TGSI entrypoints. Verify behavior with control modes (`LOD_*`, `GATHER`, explicit derivs).

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_tex_sample.h`
- **Purpose:** Sampling subsystem types/function-pointer contracts.
- **Important symbols/config:** `sp_sampler_view`, `sp_sampler`, `sp_filter_funcs`, function typedefs (`wrap_*`, `compute_lambda_*`, `img_filter_func`, `mip_filter_func`), `sp_tgsi_sampler`.
- **Dependencies:** TGSI exec types and Gallium sampler/view structs.
- **Integration role:** Shared ABI between sampler-state setup (`sp_state_sampler.c`) and sampling implementation (`sp_tex_sample.c`).
- **Risks:** Function-pointer composition is flexible but easy to misconfigure if state flags are inconsistent.
- **Study notes:** Read first before diving into `sp_tex_sample.c` to understand call graph and data ownership.

