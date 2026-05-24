# Research: sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_depthstencil.c

Source group: `group-021142-f6fe3cfe1245`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_draw_elements.c`
- **Purpose:** Handles indexed draw submission for SVGA HW TNL, including index translation for unsupported primitive modes (for example quads/line-loop style conversions via Gallium index helpers).
- **Important symbols/config:** `translate_indices()`, `svga_hwtnl_simple_draw_range_elements()`, `svga_hwtnl_draw_range_elements()`, translator outputs (`gen_prim/gen_size/gen_nr/gen_func`), translated-index cache on `svga_buffer::translated_indices`, `screen->debug.no_cache_index_buffers`.
- **Dependencies:** Gallium `u_indices`/`u_prim` translators, uploader (`u_upload_*`), SVGA draw command path (`svga_hwtnl_prim`), pipe buffer map/unmap APIs.
- **Integration role:** This is the indexed-draw bridge between frontend draw info and final `SVGA3dPrimitiveRange` submission; it decides pass-through vs translated-buffer path and handles user-index upload.
- **Risks:** Cache key includes mode/offset/count/index size; missing any semantic could reuse wrong translation. Translation path assumes map success and uses OOM return for all allocation/map failures. Bounds sent downstream still come from original draw info even after translation.
- **Study notes:** Follow call chain from `svga_pipe_draw.c` -> `svga_hwtnl_draw_range_elements`; compare behavior when `U_TRANSLATE_MEMCPY` vs generated indices; inspect how `u_trim_pipe_prim` prevents overrun.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_draw_private.h`
- **Purpose:** Internal draw-layer declarations/constants for primitive translation, draw command batching, and HW TNL state tracking.
- **Important symbols/config:** `svga_hw_prims` bitmask (native primitive support), `svga_translate_prim()`, `struct draw_cmd`, `struct svga_hwtnl`, `svga_need_unfilled_fallback()`, `IDX_CACHE_MAX`, `QSZ`.
- **Dependencies:** Mesa primitive enums, SVGA3D primitive enums, Gallium upload/indices helpers, SVGA context and hardware register headers.
- **Integration role:** Central contract shared by draw implementation files; defines what primitive forms HW can consume and how fallback decisions are made.
- **Risks:** `svga_translate_prim()` relies on valid `vcount` assumptions (several `vcount - k` forms). Patch handling depends on `vertices_per_patch` assertions.
- **Study notes:** Good file to map feature flags (`api_pv`, `hw_pv`, `api_fillmode`) to translation behavior and understand when unfilled fallback is mandatory.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_format.c`
- **Purpose:** Master format translation/capability layer between Gallium `pipe_format` and SVGA3D formats across vgpu9/vgpu10 paths.
- **Important symbols/config:** `format_conversion_table[]`, `format_cap_table[]`, flags (`VF_*`, `TF_*`), `svga_translate_format()`, `svga_get_format_cap()`, `svga_get_dx_format_cap()`, `svga_is_format_supported()`, `svga_is_dx_format_supported()`, typeless/sampler/srgb helpers.
- **Dependencies:** Gallium format descriptors/utilities, winsys capability query (`sws->get_cap`), SVGA screen feature bits (`have_vgpu10`, `have_sm5`, `ms_samples`, etc.).
- **Integration role:** Used by resource creation, views, blit/clear/image paths, shader typing, and format-support queries exposed to state tracker.
- **Risks:** Large sparse/static tables are high-maintenance and error-prone; mismatched flags or devcap indices silently alter advertised capability. Compatibility overrides intentionally diverge from host capabilities for consistency, which may hide host-specific optimizations.
- **Study notes:** Trace three layers separately: translation (`pipe_format` -> SVGA format), host capability query, policy overrides. The typeless/sampler mapping is key for CopyRegion and SRV/DSV interoperability.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_format.h`
- **Purpose:** Public interface for SVGA format translation/capability helpers and shared format flag definitions.
- **Important symbols/config:** Vertex flags (`VF_*`), texture flags (`TF_*`), function declarations for translate/capability checks/support checks/shareability/sRGB conversion.
- **Dependencies:** Gallium format headers, SVGA register headers, `svga_context` forward usage.
- **Integration role:** Consumed broadly across draw/resource/view/blit/clear/image code to keep format policy centralized.
- **Risks:** Flag namespace mixes vertex and texture semantics in one `unsigned`; callers must interpret correctly per API.
- **Study notes:** Keep this header and `svga_format.c` aligned; this is the quickest index for where format policy logic lives.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_hw_reg.h`
- **Purpose:** Thin include wrapper for SVGA hardware register definitions.
- **Important symbols/config:** Include guard plus inclusion of `svga3d_reg.h`.
- **Dependencies:** `util/compiler.h`, SVGA3D register header.
- **Integration role:** Compatibility/abstraction include used by multiple SVGA driver files.
- **Risks:** Minimal; mostly organizational.
- **Study notes:** No logic here; useful as dependency anchor only.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_image_view.c`
- **Purpose:** Implements shader image/UAV view setup, binding, lifecycle cleanup, and resource validation/rebind for GL4.3+ image operations.
- **Important symbols/config:** `svga_create_uav_image()`, `svga_set_shader_images()`, `svga_init_shader_image_functions()`, `svga_validate_image_view_resources()`, `SVGA_NEW_IMAGE_VIEW`, dummy-resource path for NULL image resources.
- **Dependencies:** `svga_format` translation with `PIPE_BIND_SHADER_IMAGE`, buffer/texture handle helpers, UAV creation/destruction, winsys `resource_rebind`.
- **Integration role:** Connects Gallium `set_shader_images` API to SVGA UAV objects and keeps resource state coherent before dispatch/draw.
- **Risks:** Dummy resource creation path depends on lazy init and reference correctness. UAV buffer element computations depend on format block size. Rebind failures bubble up and can abort submission paths.
- **Study notes:** Cross-check with compute and graphics validate paths to see when `rebind=true` is requested and how UAV cache purge interacts with state changes.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_image_view.h`
- **Purpose:** Declarations for shader image view structures and UAV/image helper APIs.
- **Important symbols/config:** `struct svga_image_view { desc, resource, uav_index; }`, lifecycle/validate/rebind/create entry points.
- **Dependencies:** Types from `svga_context`, winsys surface, SVGA IDs.
- **Integration role:** Shared interface between state trackers, image bind logic, and command emission code.
- **Risks:** `uav_index` sentinel usage (`-1` written into unsigned) should be treated consistently.
- **Study notes:** Pair with `.c` to understand ownership model (`desc.resource` vs retained `resource` ref).

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_link.c`
- **Purpose:** Performs shader stage linkage by remapping input slots of a consumer shader to producer output semantics.
- **Important symbols/config:** `svga_link_shaders()`, `INVALID_INDEX`, `shader_linkage.input_map`, `prevShader.output_map`, special handling for `TGSI_SEMANTIC_PCOORD` and `TGSI_SEMANTIC_CLIPDIST`.
- **Dependencies:** TGSI scan/semantic name tables, SVGA debug flags.
- **Integration role:** Ensures cross-stage varying wiring for TGSI-based shader pipeline, including built-in varyings allocation.
- **Risks:** Uses fixed-size uint8 maps with sentinel 255; overflow risk if register space grows beyond 255. `free_slot` policy assumes output-space layout conventions.
- **Study notes:** Debug print block is useful for validating linkage in complex shaders; clip-distance shadow copy logic is a notable special case.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_link.h`
- **Purpose:** Declares shader linkage data structure and linker entry point.
- **Important symbols/config:** `struct shader_linkage`, `input_map`, `prevShader.output_map`, `position_index`.
- **Dependencies:** `PIPE_MAX_SHADER_INPUTS/OUTPUTS`, TGSI shader info.
- **Integration role:** Shared ABI for shader translation/emission pieces that need semantic remap tables.
- **Risks:** Fixed-size mapping arrays constrain extensibility.
- **Study notes:** Read with `svga_link.c` and shader variant emit paths.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_mksstats.h`
- **Purpose:** Compile-time stats/timing instrumentation macros.
- **Important symbols/config:** `SVGA_STATS_COUNT_INC`, `SVGA_STATS_TIME_PUSH`, `SVGA_STATS_TIME_POP`, `VMX86_STATS` gate.
- **Dependencies:** `svga_winsys` stats callback interface.
- **Integration role:** Lightweight profiling hooks throughout draw/blit/compile paths, compiled out when disabled.
- **Risks:** Macro-local variable (`timeFrame`) requires careful block scoping.
- **Study notes:** Helps identify performance-critical call sites quickly by searching macro usage.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_blend.c`
- **Purpose:** Implements Gallium blend state creation/bind/delete and blend-color updates, including logicop handling/emulation.
- **Important symbols/config:** `svga_translate_blend_factor()`, `svga_translate_blend_func()`, `translate_logicop()`, `define_blend_state_object()`, `emulate_logicop()`, per-RT state filling in `svga_create_blend_state()`.
- **Dependencies:** SVGA3D blend/logicop enums, device feature checks (`have_vgpu10`, `have_sm4_1`, `haveBlendLogicops`), bitmask ID allocator.
- **Integration role:** Converts Gallium blend model into SVGA HW state objects and driver dirty bits (`SVGA_NEW_BLEND`, `SVGA_NEW_BLEND_COLOR`).
- **Risks:** Logicop emulation is approximate and explicitly non-conformant for several ops. VGPU9 fallback for CONST_ALPHA uses approximation and can conflict with CONST_COLOR usage.
- **Study notes:** Distinguish three modes: native logicop, emulated logicop, normal blending with/without independent blend support.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_blit.c`
- **Purpose:** Implements blit/copy-region flow with prioritized hardware paths (vgpu10 copy/resolve/intra-surface), quad blitter fallback, then CPU fallback.
- **Important symbols/config:** `try_copy_region()`, `try_blit()`, `try_resolve_copy()`, `svga_blit()`, `svga_resource_copy_region()`, format compatibility checks via typeless conversion, sRGB+blending gating logic.
- **Dependencies:** SVGA texture/buffer handle helpers, util blitter/copy helpers, format helpers, render-condition toggling, surface state tracking.
- **Integration role:** Central transfer path for GL/Vulkan-style resource copies, resolves, and format workaround copies used by higher-level APIs.
- **Risks:** Many conditional paths; correctness depends on format/view compatibility checks and sRGB/blend conditions. Temporary-resource conversion path adds extra copies and failure points.
- **Study notes:** Map decision tree in order: validity -> resolve -> copy_region variants -> quad blit -> CPU copy; this file is key for performance and correctness tradeoffs.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_clear.c`
- **Purpose:** Implements full-framebuffer clear, texture clear, render-target clear, with direct vgpu10 clear commands where possible and blitter/software fallback otherwise.
- **Important symbols/config:** `try_clear()`, `clear_buffers_with_quad()`, `ints_fit_in_floats()`, `svga_clear_texture()`, `svga_clear_render_target()`, `begin_blit()`.
- **Dependencies:** SVGA surface-view validation, util_blitter, format unpack/pack utilities, state update/rebind helpers.
- **Integration role:** Handles Gallium clear callbacks and balances direct command clears vs draw-based clears for edge cases (integer values, subrects, depth/stencil formats).
- **Risks:** Integer clear path relies on float representability heuristic; large integers force quad clear path. Subtexture clear for certain targets/formats can fall back to slower map/write loops.
- **Study notes:** Compare behavior across vgpu9 vs vgpu10; note that clear logic shares many state-save patterns with blit.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_constants.c`
- **Purpose:** Implements constant buffer binding for all shader stages, including user-buffer wrapping and dirty tracking.
- **Important symbols/config:** `svga_set_constant_buffer()`, `SVGA_MAX_CONST_BUF_SIZE` clamp, dirty flags split by slot 0 vs nonzero slots, `state.dirty_constbufs` bitmask, `svga_destroy_rawbuf_srv()`.
- **Dependencies:** Gallium constant-buffer API, user-buffer resource creation, SVGA context dirty-state machinery.
- **Integration role:** Feeds constant data/state to shader upload/emit stages; nonzero slots treated as raw/structured buffer-style bindings in later paths.
- **Risks:** Slot-index bitmask uses `(1 << index)` and assumes index range fits bit width. Different dirty paths for slot 0/nonzero can cause subtle update bugs if misused.
- **Study notes:** Track where each dirty flag is consumed in command emission to understand why slot 0 has distinct handling.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_cs.c`
- **Purpose:** Compute shader pipeline hooks: create/bind/delete compute state and dispatch compute grids (direct/indirect).
- **Important symbols/config:** `svga_create_compute_state()`, NIR lowering (`gl_nir_lower_images`) then `nir_to_tgsi`, `svga_launch_grid()`, `svga_validate_compute_resources()`, unimplemented `svga_set_global_binding()`.
- **Dependencies:** NIR/TGSI conversion stack, SVGA shader machinery, resource validation for samplers/constants/images/SSBO-like buffers, SM5 dispatch commands.
- **Integration role:** Connects Gallium compute API to SVGA SM5 command stream and resource state validation.
- **Risks:** `set_global_binding` is TODO (feature gap). Mutating incoming NIR in-place before TGSI conversion may affect reuse assumptions if shared elsewhere.
- **Study notes:** Compute path depends heavily on GL4.3/SM5 capability gates; inspect how compute state update integrates with shared shader/resource subsystems.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_depthstencil.c`
- **Purpose:** Implements depth/stencil/alpha state object lifecycle and dynamic stencil/sample updates.
- **Important symbols/config:** compare/stencil translators, `define_depth_stencil_state_object()`, `svga_create_depth_stencil_state()`, two-sided stencil handling/warnings, `svga_set_stencil_ref()`, `svga_set_sample_mask()`.
- **Dependencies:** SVGA3D depth/stencil enums and object commands, bitmask ID allocator, debug callback for conformance warnings.
- **Integration role:** Converts Gallium DSA state into HW state objects and dirty bits for draw emission.
- **Risks:** Front/back stencil share one mask/writemask in SVGA3D, so true two-sided mask asymmetry is unsupported (warned). Frequent flush-before-state-change on vgpu10 can affect throughput.
- **Study notes:** Important compatibility boundary file; review warnings to understand known conformance limitations.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_draw.c`
- **Purpose:** Top-level draw_vbo entrypoint routing draws to HW TNL, SW TNL fallback, indirect/auto draw paths, and primitive-restart fallbacks.
- **Important symbols/config:** `svga_draw_vbo()`, retry helpers (`retry_draw_*`), `need_fallback_prim_restart()`, stream-output count workaround (`get_vcount_from_stream_output`), state/dirty updates (`vertex_id_bias`, patch vertices).
- **Dependencies:** draw helpers (`u_draw`, `u_prim_restart`), SWTNL/HWTNL subsystems, shader/state update pipeline, SVGA stats/debug.
- **Integration role:** Core draw dispatcher for the driver; synchronizes state transitions and picks execution path per draw characteristics and hardware capabilities.
- **Risks:** Complex branching with multiple fallbacks; subtle regressions can arise from state update ordering or fallback criteria (primitive restart, line loop, stream output). `num_draws > 1` punts to util path, potentially with different perf behavior.
- **Study notes:** Build a flowchart for `svga_draw_vbo` to reason about correctness/perf; this file is the control plane of rendering submission.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_flush.c`
- **Purpose:** Implements context flush and fence import/synchronization callbacks.
- **Important symbols/config:** `svga_flush()`, `svga_create_fence_fd()`, `svga_fence_server_sync()`, optional debug surface dumps.
- **Dependencies:** surface flush helpers, winsys fence APIs, `PIPE_FLUSH_FENCE_FD` hint propagation.
- **Integration role:** Final submission boundary between Gallium context and winsys command queue; also external sync interop point.
- **Risks:** Correctness depends on flushing pending surface/back-copy work before queue flush. Fence FD sync is platform-sensitive.
- **Study notes:** Useful for diagnosing synchronization stalls and cross-process rendering dependencies.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_fs.c`
- **Purpose:** Fragment shader state create/bind/delete path, including TGSI handling for SWTNL draw module.
- **Important symbols/config:** `svga_create_fs_state()`, generic input mask/remap (`svga_get_generic_inputs_mask`, `svga_remap_generics`), dummy shader hook, `draw_create_fragment_shader`.
- **Dependencies:** shader creation infrastructure, NIR->TGSI results stored in `base.tokens`, draw module API.
- **Integration role:** Bridges Gallium FS objects to both HW shader variants and software rasterization path.
- **Risks:** Lifecycle correctness is tied to flushing and variant teardown; deleting active variant requires explicit unbind command.
- **Study notes:** Compare with GS/CS create/delete patterns; common shader variant lifetime model is repeated.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_gs.c`
- **Purpose:** Geometry shader state create/bind/delete, with draw-module integration and stream-output cleanup.
- **Important symbols/config:** `svga_create_gs_state()`, `svga_bind_gs_state()`, `svga_delete_gs_state()`, parent/child shader handling, stream-output deletion.
- **Dependencies:** shader core, draw geometry shader API, stream-output subsystem.
- **Integration role:** Enables GS stage in both HW and SW fallback paths and ties GS lifecycle to stream-output artifacts.
- **Risks:** Parent-linked shader lists require careful deletion traversal to avoid leaks/double free. Active variant unbinding required during destruction.
- **Study notes:** Deletion starts from parent when needed; understand this chain before modifying GS variant generation.

## FILE: `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_misc.c`
- **Purpose:** Misc pipeline state handlers (scissor, viewport, clip, framebuffer, polygon stipple, debug callback) and framebuffer cleanup.
- **Important symbols/config:** `svga_set_framebuffer_state()`, `svga_copy_framebuffer_state()`, `svga_cleanup_framebuffer()`, depth-bias scale selection, `svga_set_polygon_stipple()`, dirty bits (`SVGA_NEW_*`).
- **Dependencies:** surface creation/refcounting, util polygon stipple helpers, SVGA context state and flush paths.
- **Integration role:** Owns mutable non-shader pipeline state and framebuffer object translation into SVGA surfaces consumed by draw/clear/blit.
- **Risks:** Framebuffer transitions require flush beforehand; mixed-size color/depth warnings indicate possible undefined behavior on some hosts. Surface ref management must stay exact to avoid leaks/stale refs.
- **Study notes:** This file is key for understanding state dirtiness propagation and framebuffer-surface object lifetime across the driver.

