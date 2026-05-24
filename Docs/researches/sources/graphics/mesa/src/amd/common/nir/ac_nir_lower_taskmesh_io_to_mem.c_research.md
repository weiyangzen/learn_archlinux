# Research: sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_taskmesh_io_to_mem.c

Source group: `group-020706-41006ae653ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_ngg.c`
- **Purpose:** Lowers VS/TES NIR into NGG “no-GS” execution form, including primitive export setup, optional culling/deferred split, streamout, edge flags, primitive-ID handling, and final position/parameter export sequencing.
- **Important symbols/config:** `lower_ngg_nogs_state`; LDS layout constants (`lds_es_*`); `ac_nir_lower_ngg_nogs`; `add_deferred_attribute_culling`; `compact_vertices_after_culling`; `emit_ngg_nogs_prim_export`; `ac_ngg_get_scratch_lds_size`; options like `can_cull`, `passthrough`, `compact_primitives`, `export_primitive_id(_per_prim)`, `has_param_exports`, `early_prim_export`.
- **Dependencies:** NIR builder/intrinsics, AMD-specific NIR helpers (`ac_nir_*`), GPU feature flags (`ac_compiler_info`, `gfx_level`, `has_attr_ring`, HW bugs), XFB metadata (`nir_xfb_info`), utility containers (`u_vector`).
- **Integration role:** Central NGG lowering for non-GS pipelines; prepares LDS sizes (`out_lds_vertex_size`, `out_lds_scratch_size`) consumed by backend/register programming and coordinates with later cleanup/SSA/scalarization passes.
- **Risks:** Barrier/order correctness around LDS and attr-ring waits is critical; culling split/repack rewrites arguments and can miscompile if divergence assumptions fail; primitive-ID/edge-flag paths are GPU-generation-sensitive; early/late primitive export selection impacts correctness with streamout and wait bugs.
- **Study notes:** Track two-phase shader model (top non-deferred vs deferred); understand how `repack_invocations_in_workgroup` drives both vertex and primitive compaction; verify how export ordering changes with `has_attr_ring_wait_bug`.

### FILE: `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_ngg_gs.c`
- **Purpose:** Lowers geometry shader NIR to NGG GS form: writes GS outputs to LDS, derives primitive flags, optional culling/compaction, streamout, alloc request, and final primitive/vertex exports.
- **Important symbols/config:** `lower_ngg_gs_state`; `ngg_gs_out_vertex_addr` swizzled LDS addressing; intrinsic lowerers (`lower_ngg_gs_emit_vertex_with_counter`, `...set_vertex_and_primitive_count`); `ngg_gs_cull_primitive`; `ngg_gs_build_streamout`; `ngg_gs_finale`; `ac_nir_lower_ngg_gs`.
- **Dependencies:** NIR intrinsics for GS control flow, AMD helper routines for packing/exports/repack/streamout, GPU info for attr-ring and wait-bug behavior.
- **Integration role:** Backend-facing GS lowering path parallel to no-GS/mesh paths; ensures NGG hardware constraints (packed export lanes, proper `gs_alloc_req`) are met.
- **Risks:** LDS layout/swizzle math and primflag semantics are fragile; missing `set_vertex_and_primitive_count` is fatal (explicit abort); culling modifies primflags then “revives” vertices based on successor flags—easy place for regressions.
- **Study notes:** Follow primflag bit meaning (end-prim, odd-tri, live); compare compile-time-known vs dynamic-output paths; understand dual use of LDS primflag bytes for compaction metadata.

### FILE: `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_ngg_mesh.c`
- **Purpose:** Lowers mesh shader outputs/intrinsics into NGG-compatible memory/export flow, selecting per-output storage (LDS, scratch ring, attr ring, local vars), handling API-vs-HW workgroup mismatch, then emitting final exports/queries.
- **Important symbols/config:** `ms_out_mem_layout`; `ms_calculate_output_layout`; `ms_store_arrayed_output(_intrin)` / `ms_load_arrayed_output`; `handle_smaller_ms_api_workgroup`; `set_ms_final_output_counts`; `emit_ms_finale`; `ac_nir_lower_ngg_mesh`.
- **Dependencies:** AMD ring intrinsics (`ring_mesh_scratch`, `ring_attr`), NIR mesh intrinsics, GPU feature gates (`has_attr_ring`, `gfx_level >= GFX11 fast launch 2`), per-output param offsets.
- **Integration role:** Primary mesh-stage lowering for AMD NGG; computes shared-memory footprint, decides scratch-ring need (`out_needs_scratch_ring`), and ensures exported primitive/vertex contracts match hardware.
- **Risks:** Layout overflow/placement policy is complex (31/30KB usable LDS thresholds, special indices/cull storage); barrier rewriting for smaller API workgroups is correctness-critical; attr-ring wait bug path changes export timing.
- **Study notes:** Start with output placement policy (`always_export_mask`, cross-invocation mask) before reading intrinsic lowerers; then trace final export path (`emit_ms_outputs`) with/without attr-ring wait.

### FILE: `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_ps_early.c`
- **Purpose:** Pre-link fragment-pass optimization/lowering for accurate shader info and HW register decisions without introducing AMD-only intrinsics that break linking.
- **Important symbols/config:** `lower_ps_early_state`; barycentric caching (`get_baryc_var*`, `init_interp_param`); output optimization (`optimize_lower_ps_outputs` for kill/clamp/alpha-test/write-mask trim); sample-mask/sample-pos/sample-id lowering; fbfetch handling.
- **Dependencies:** NIR FS intrinsics and helper builders, dynamic-state-driven options (`ac_nir_lower_ps_early_options`) including MSAA/sample shading and color format hints.
- **Integration role:** Runs before varying-link optimizations; canonicalizes/removes output behavior early and rewrites interpolation/sample semantics based on pipeline state.
- **Risks:** State-dependent rewrites can diverge from runtime expectations if options mismatch actual dynamic state; alpha-test injection/discard placement and ddx/ddy ordering for offset barycentrics are sensitive.
- **Study notes:** Distinguish “semantic rewrites” (e.g., sample mask in, sample pos/id) from “dead-output stripping”; verify interactions of `msaa_disabled`, `ps_iter_samples`, and helper invocation handling.

### FILE: `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_ps_late.c`
- **Purpose:** Post-link fragment lowering to AMD exports: gathers FS outputs, emits MRT/MRTZ exports, applies dual-source blending swizzle, and finalizes export flags/order.
- **Important symbols/config:** `lower_ps_state`; `gather_ps_store_output`; `emit_ps_mrtz_export`; `emit_ps_color_export`; `emit_ps_dual_src_blend_swizzle`; `emit_ps_null_export`; `export_ps_outputs`; options like `spi_shader_col_format`, `dual_src_blend`, `alpha_to_one`, `alpha_to_coverage_via_mrtz`, `no_color_export/no_depth_export`.
- **Dependencies:** AMD register encodings (`amdgfxregs.h` SPI format enums), NIR export intrinsics, backend choice (`use_aco`) for swizzle lowering strategy.
- **Integration role:** Final FS export materialization step after linking; critical bridge from logical outputs to hardware export packets and done/valid-mask semantics.
- **Risks:** Format-specific packing/clamping and channel enables are easy regression points; dual-source export ordering/swizzle is delicate; null-export conditions vary by gfx level and POPS/DCC/depth-discard behavior.
- **Study notes:** Read in order: output gather → color/depth export builders → final export list rewrite; pay attention to GFX10/11 compressed export differences and MRT index compaction logic.

### FILE: `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_resinfo.c`
- **Purpose:** Lowers size/levels/samples queries to descriptor bitfield extraction instead of generic `image_resinfo`, including SSBO size lowering.
- **Important symbols/config:** `lower_query_size`, `query_levels`, `query_samples`, `handle_null_desc`, `lower_resinfo`, `ac_nir_lower_resinfo`; gfx-dependent descriptor field masks for GFX8/9/10/12.
- **Dependencies:** AMD descriptor layout constants (`amdgfxregs.h`), NIR tex/image/ssbo intrinsics, helper descriptor-producing intrinsics (`*_descriptor_amd`).
- **Integration role:** Performance-oriented canonical lowering pass for resource queries across texture/image forms (deref/bindless/heap/tex op variants).
- **Risks:** Descriptor bitfield interpretation is architecture-specific; special cases (GFX10.3 DEPTH as pitch, 3D UAV slices, buffer stride on GFX8, cube width/height semantics) are correctness hotspots.
- **Study notes:** Build a table mapping each queried dimension/op to descriptor words per gfx generation; verify null-descriptor behavior path returns zeroed results consistently.

### FILE: `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_taskmesh_io_to_mem.c`
- **Purpose:** Lowers task/mesh cross-stage payload and launch intrinsics into actual ring-buffer memory operations and control signaling required by hardware.
- **Important symbols/config:** `task_ring_entry_index`, `mesh_ring_entry_index`, `task_payload_entry_bytes`, `task_draw_ready_bit`; lowerers for `launch_mesh_workgroups`, `store_task_payload`, `load_task_payload`; passes `ac_nir_lower_task_outputs_to_mem` and `ac_nir_lower_mesh_inputs_to_mem`.
- **Dependencies:** AMD task draw/payload ring intrinsics, workgroup/grid builtins, coherent buffer load/store ops, `nir_lower_task_shader`.
- **Integration role:** Implements the concrete ABI between task and mesh stages; ensures draw-ring entry is populated and ready bit is written so firmware launches mesh workgroups correctly.
- **Risks:** Ordering/barrier requirements are strict; missing/incorrect ready-bit write can hang hardware (explicitly documented); ring-entry indexing assumptions (power-of-two entries, write/read pointer semantics) are critical.
- **Study notes:** Focus first on `lower_task_launch_mesh_workgroups` sequencing (barrier → dimensions write → release barrier → ready bit); then verify payload addressing path shared by task store and task/mesh load.

