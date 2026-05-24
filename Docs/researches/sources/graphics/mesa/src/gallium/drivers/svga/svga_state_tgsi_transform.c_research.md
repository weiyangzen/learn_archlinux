# Research: sources/graphics/mesa/src/gallium/drivers/svga/svga_state_tgsi_transform.c

Source group: `group-021145-d12b9b9995a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_sampler.c`
- **Purpose:** Manages VGPU10/SM5 sampler state and shader-resource view (SRV) binding for graphics and compute, including collision checks with framebuffer resources.
- **Important symbols/config:** `svga_validate_pipe_sampler_view`, `update_sampler_resources`, `update_samplers`, `update_cs_sampler_resources`, `update_cs_samplers`; tracked states `svga_hw_sampler_bindings`, `svga_hw_sampler`, `svga_hw_cs_sampler_bindings`, `svga_hw_cs_sampler`.
- **Dependencies:** Uses `svga_cmd` emission (`SetShaderResources`, `SetSamplers`, `DefineShaderResourceView`), format translation helpers, texture/buffer handle helpers, shader variant metadata (polygon stipple sampler units, shadow compare usage).
- **Integration role:** Sits in draw-state update path; converts Gallium sampler views/samplers into device IDs and emits only changed ranges to reduce command traffic.
- **Risks:** Subtle diff/emit batching logic (`numSR`, last-element handling) is fragile; format coercion (BGRA/BGRX) and 3D `arraySize` special-casing can cause correctness bugs if changed; compute and graphics paths duplicate logic.
- **Study notes:** Trace with dirty flags `SVGA_NEW_TEXTURE_BINDING`, `SVGA_NEW_SAMPLER`, `SVGA_NEW_STIPPLE`; compare hw cache arrays (`hw_draw.sampler_views/samplers`) vs current state to understand why commands are skipped.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_tgsi_transform.c`
- **Purpose:** On-the-fly TGSI shader transformation layer (write VPOS, remove dynamic indexing, emulate wide points/point sprites via GS variants).
- **Important symbols/config:** `transform_dynamic_indexing`, `write_vpos`, `emulate_point_sprite`, `add_point_sprite_shader`, `update_tgsi_transform`; tracked state `svga_need_tgsi_transform`.
- **Dependencies:** TGSI transform utilities (`tgsi_write_vpos`, `tgsi_remove_dynamic_indexing`, `tgsi_add_point_sprite`), shader creation/bind hooks, shader linked-list variant cache via `token_key`.
- **Integration role:** Executes before shader variant emission; mutates currently bound shader choice (especially GS) to satisfy hardware limitations and raster rules.
- **Risks:** Variant chain management (`parent/next`) can leak or misbind if list invariants break; point-sprite transform + stream output index rewrites are error-prone; many stage-dependent branches.
- **Study notes:** Follow `token_key` fields and how they encode transform requirements; inspect interactions with `curr.user_gs` vs `curr.gs`.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_ts.c`
- **Purpose:** Builds/compiles/binds tessellation control/eval shader variants (SM5) and auto-inserts passthrough TCS when TES exists without user TCS.
- **Important symbols/config:** `make_tcs_key`, `emit_hw_tcs`, `make_tes_key`, `get_passthrough_tcs`, `emit_hw_tes`; tracked states `svga_hw_tcs`, `svga_hw_tes`.
- **Dependencies:** Shader key common init, shader variant cache/compile pipeline, `svga_set_shader`, tessellation metadata from scanned shader info.
- **Integration role:** Bridges Gallium TCS/TES state to hardware stages HS/DS; aligns TCS key with TES layout requirements.
- **Risks:** Cross-stage dependency is strict (TES compiled first for TCS key fields); passthrough TCS lifecycle and cached pointers can stale if VS/TES changes not tracked correctly.
- **Study notes:** Key fields worth auditing: `vertices_per_patch`, TES tessellation mode fields, `tessfactor_index`, `last_vertex_stage`.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_tss.c`
- **Purpose:** Legacy (non-vgpu10) texture sampler state and texture binding emission (`TS_*` and `TS_BIND_TEXTURE` paths).
- **Important symbols/config:** `update_tss_binding`, `svga_reemit_tss_bindings`, `emit_tss_unit`, `update_tss`; tracked states `svga_hw_tss_binding`, `svga_hw_tss`.
- **Dependencies:** Sampler views that may represent backed texture copies, relocation-based binding emission, raster/stipple state, texture flags (`flag_1d`, `flag_srgb`).
- **Integration role:** Maintains per-unit cached view and TS state; re-emits bindings at command buffer boundaries to ensure paging/residency.
- **Risks:** Cached hw state can desync on OOM path (explicit poison/reset); legacy path has many special cases (LOD clamping, stipple unit override, backed views count).
- **Study notes:** Distinguish “binding” updates from “sampler parameter” updates; both are separate tracked states.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_uav.c`
- **Purpose:** SM5 UAV management for images/shader buffers/atomic buffers across graphics and compute, with UAV object cache and delayed destruction.
- **Important symbols/config:** Cache helpers (`svga_uav_cache_*`), `svga_create_uav_list`, `update_uav`, `update_cs_uav`, `svga_destroy_uav`, `svga_rebind_uav`; tracked states `svga_hw_uav`, `svga_hw_cs_uav`.
- **Dependencies:** `SetUAViews`/`SetCSUAViews`, UAV define/destroy commands, SRV fallback path for readonly shader buffers, per-pipeline timestamp aging.
- **Integration role:** Builds deduplicated UAView ID arrays, tracks per-resource uav slot indices for shader key mapping, avoids redundant command emission via deep state comparison.
- **Risks:** Cache bookkeeping (free-list/index bounds/timestamps) is subtle; shared UAV register space with RTV splice index can trim usable UAVs; memcmp-based state equality depends on stable struct contents.
- **Study notes:** Follow `uavSpliceIndex` and `num_free_uavs`; understand why destruction is deferred via `uav_to_free_id_bm`.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_vdecl.c`
- **Purpose:** Emits hardware vertex declaration/buffer state for hwtnl, including compensation for partially uploaded buffers.
- **Important symbols/config:** `emit_hw_vs_vdecl`, `emit_hw_vdecl`, tracked state `svga_hw_vdecl`; negative index bias computation and `svga_hwtnl_set_index_bias`.
- **Dependencies:** Current vertex elements/buffers, `svga_generate_vdecl_semantics`, hwtnl backend hooks.
- **Integration role:** Ensures valid non-negative hardware offsets while preserving logical indexing.
- **Risks:** Bias math is easy to regress; assumptions around uploaded ranges and stride must hold for all attributes.
- **Study notes:** Read alongside draw submission code where index bias is consumed.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_vs.c`
- **Purpose:** Vertex shader keying/variant compile/bind, including passthrough VS for swtnl+vgpu10 and fallback dummy shader on compile failure.
- **Important symbols/config:** `make_vs_key`, `emit_hw_vs`, `compile_passthrough_vs`, `svga_reemit_vs_bindings`, `svga_get_compiled_dummy_vertex_shader`; tracked state `svga_hw_vs`.
- **Dependencies:** FS input mask for generic remap, raster state (point-size, clip planes), stream-output state, shader compiler pipeline.
- **Integration role:** Central VS stage binder; coordinates with stream-output selection and swtnl path requirements.
- **Risks:** Key construction is high-dimensional; passthrough generation must match swtnl layout assumptions; token replacement in dummy path mutates original shader object.
- **Study notes:** Inspect when `last_vertex_stage` flips and how that changes codegen.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_streamout.h`
- **Purpose:** Declares stream-output object shape and API for create/bind/delete/rebind/query lifecycle.
- **Important symbols/config:** `struct svga_stream_output` (`info`, `pos_out_index`, `streammask`, `declBuf`), function prototypes for query and target rebinding.
- **Dependencies:** `pipe_stream_output_info`, winsys buffers, shader objects/context.
- **Integration role:** Shared contract between shader compilation/emulation paths and runtime stream-output command emission.
- **Risks:** Header-level API only; correctness depends on matching implementation semantics for `pos_out_index` and stream masks.
- **Study notes:** Pair with point-sprite GS emulation code that rewrites stream-output position index.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_surface.c`
- **Purpose:** Surface/view creation, backed-view cloning, render-target/depth view validation, dirty tracking, and propagation between backed and original textures.
- **Important symbols/config:** `svga_texture_view_surface`, `svga_validate_surface_view`, `create_backed_surface_view`, `svga_propagate_surface`, `svga_mark_surfaces_dirty`, `svga_propagate_rendertargets`.
- **Dependencies:** Surface cache (`svga_screen_surface_create/destroy`), sampler collision checks, vgpu10 view define/destroy commands, texture age/state tracking.
- **Integration role:** Core of read/write hazard handling (RTV/DSV vs SRV conflicts) by cloning resources and later syncing back.
- **Risks:** Backed resource age/dirty propagation is complex; context ownership rules can skip view destruction; copy-region subresource math differs by target/sample mode.
- **Study notes:** Understand `handle != tex->handle` path as the main “backed view” mode; this file is key to mipmap-generation and same-resource bind legality.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_surface.h`
- **Purpose:** Public surface data model and helpers for creation, validation, propagation, and reference management.
- **Important symbols/config:** `struct svga_surface` fields (`handle`, `view_id`, `backed`, `age`, `real_*`), helpers `svga_resource_type`, `svga_surface_reference/unref`.
- **Dependencies:** Pipe surface/resource APIs, host surface cache key type.
- **Integration role:** Defines ABI used across framebuffer, sampler-view collision code, and surface propagation logic.
- **Risks:** `backed` semantics and `real_layer/level/zslice` must stay coherent across creators/users.
- **Study notes:** Read comments around simultaneous RT+SR usage; they explain why backing surfaces exist.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_swtnl.h`
- **Purpose:** Public interface for software TNL subsystem init/destroy and draw entrypoint.
- **Important symbols/config:** `svga_init_swtnl`, `svga_destroy_swtnl`, `svga_swtnl_draw_vbo`.
- **Dependencies:** Draw module types and pipe draw structs.
- **Integration role:** Boundary between main context draw path and software-vertex-processing fallback.
- **Risks:** API surface is small; behavior complexity is in implementation files.
- **Study notes:** Use with `svga_swtnl_private.h` for state layout.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_swtnl_backend.c`
- **Purpose:** Implements `vbuf_render` backend for draw module: transient VB allocation/map/unmap and issuing hardware draws from swtnl output.
- **Important symbols/config:** `svga_vbuf_render_*` callbacks, `svga_vbuf_submit_state`, `svga_vbuf_render_create`.
- **Dependencies:** draw/vbuf API, hwtnl draw/flush helpers, pipe buffer mapping, retry/flush logic.
- **Integration role:** Converts draw-module-produced vertices/indices into SVGA hwtnl commands, maintaining dynamic layout/vbuf state.
- **Risks:** Buffer lifetime and offsets (`vdecl_offset`, `vbuf_offset`, bias) are easy to break; retry path sets `new_vbuf`/`new_vdecl` and must stay consistent.
- **Study notes:** Follow callback sequence: allocate -> map -> unmap -> draw; state resubmission happens lazily on `new_vdecl`.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_swtnl_draw.c`
- **Purpose:** Executes one swtnl draw call by mapping current vertex/index/constant buffers into draw module, running `draw_vbo`, then unmapping.
- **Important symbols/config:** `svga_swtnl_draw_vbo`, `svga_init_swtnl`, `svga_destroy_swtnl`.
- **Dependencies:** Gallium draw module stages (AA line/point, stipple), blitter cache, screen caps (`haveLineSmooth`, integer bool support).
- **Integration role:** Runtime control for software pipeline fallback and stage setup.
- **Risks:** Mapping/unmapping many resources each draw can be fragile under OOM/retry; currently destroy only calls `draw_destroy` (other owned objects are handled elsewhere or potentially leaked if not cleaned at failure sites).
- **Study notes:** `in_swtnl_draw` guard prevents state logic from dropping swtnl requirement mid-draw.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_swtnl_private.h`
- **Purpose:** Internal swtnl backend structure and private helper declarations.
- **Important symbols/config:** `struct svga_vbuf_render` fields for dynamic buffer/layout bookkeeping; `svga_swtnl_update_vdecl`.
- **Dependencies:** `vbuf_render`, `vertex_info`, SVGA layout IDs.
- **Integration role:** Shared private contract between swtnl backend and swtnl state updater.
- **Risks:** Packed state is heavily coupled to backend logic; incorrect field updates cascade into invalid draws.
- **Study notes:** Focus on `layout_id`, `vdecl_count`, and index bounds fields.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_swtnl_state.c`
- **Purpose:** Synchronizes Gallium state into draw module for swtnl and builds/updates swtnl vertex declaration + vgpu10 input layout.
- **Important symbols/config:** `update_swtnl_draw`, `set_draw_viewport`, `svga_swtnl_update_vdecl`, tracked states `svga_update_swtnl_draw`, `svga_update_swtnl_vdecl`.
- **Dependencies:** draw module state setters, shader semantic mapping/remap tables, input-layout define/destroy/set commands.
- **Integration role:** Ensures draw module and hardware agree on generated post-VS vertex format in swtnl mode.
- **Risks:** Semantic mapping from VS outputs to FS inputs is delicate; frequent create/destroy of input layouts can churn IDs; viewport adjustment constants are hardware-behavior-specific.
- **Study notes:** Compare `svga_swtnl_update_vdecl` with `compile_passthrough_vs` behavior in VS state path.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_tgsi.c`
- **Purpose:** TGSI scanning and compilation front-end, including vgpu9 text emission buffer management and shader semantic canonicalization.
- **Important symbols/config:** emitter buffer helpers (`reserve`, `svga_shader_emit_*`), `svga_tgsi_vgpu9_translate`, `svga_tgsi_scan_shader`, `svga_tgsi_compile_shader`.
- **Dependencies:** TGSI scan/dump, SVGA shader emitter backend, variant allocation, compile-key interpretation.
- **Integration role:** Supplies normalized shader metadata used across state keying and handles stage-specific translator selection (vgpu9 vs vgpu10).
- **Risks:** vgpu9 translator has strict temp/indexing limits; failure path may mutate shader tokens in fallback scenarios handled elsewhere.
- **Study notes:** `svga_tgsi_scan_shader` is foundational: it populates `svga_shader_info` consumed by many state emitters.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_tgsi.h`
- **Purpose:** TGSI translation/scan API header plus shared helper for generated vertex-declaration semantics.
- **Important symbols/config:** `svga_generate_vdecl_semantics`, compile/translate prototypes.
- **Dependencies:** compile key, shader/variant/context types, SVGA register defs.
- **Integration role:** Connects shader compilation and vertex declaration generation to keep semantic mapping consistent.
- **Risks:** Helper’s simplistic semantic rule (slot0=POSITION, others=TEXCOORD) is an intentional convention; changes require coordinated updates in translators and vdecl code.
- **Study notes:** Read with `svga_state_vdecl.c` and `svga_tgsi_decl_sm30.c`.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_tgsi_decl_sm30.c`
- **Purpose:** TGSI declaration translation for SM3.0-style SVGA shaders (VS/PS inputs/outputs/samplers and semantic mapping).
- **Important symbols/config:** `translate_vs_ps_semantic`, `ps30_input`, `ps30_output`, `vs30_input`, `vs30_output`, `svga_shader_emit_samplers_decl`, `svga_translate_decl_sm30`.
- **Dependencies:** emitter state (`svga_shader_emitter`), sprite coord inversion flags, two-sided lighting settings, semantic remap table.
- **Integration role:** Establishes register/semantic contracts before instruction translation; handles special generated inputs like VFACE/POS/depth-fog sharing.
- **Risks:** Register count limits (`SVGA3D_INPUTREG_MAX` etc.) and special semantic rewrites are brittle; lower-left sprite origin inversion requires coordinated instruction emission later.
- **Study notes:** Track how declarations set up `input_map`/`output_map` consumed by instruction emitter.

## `sources/graphics/mesa/src/gallium/drivers/svga/svga_tgsi_emit.h`
- **Purpose:** Defines TGSI->SVGA emitter state struct and inline token construction helpers.
- **Important symbols/config:** `struct svga_shader_emitter` (maps, temp counters, semantic flags, sampler metadata), helpers `inst_token*`, `dst_register`, `src_token`, swizzle macros.
- **Dependencies:** TGSI scan info, compile key, SVGA shader token structures.
- **Integration role:** Central data contract between declaration translator and instruction translator.
- **Risks:** Large mutable state object with many implicit invariants; helper bitfield packing must match hardware spec exactly.
- **Study notes:** Useful first file when debugging translator issues; inspect map arrays and temp counters before and after problematic shaders.

