# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/si_state_streamout.c

Source group: `group-021121-c997bddec375`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_state_binning.c`

- **Purpose**
  - Programs DPBB/primitive binning registers (`PA_SC_BINNER_CNTL_0`) for GFX9+.
  - Chooses color/depth bin sizes from render target/depth state and GPU topology (RBs/SEs).

- **Important symbols / configuration**
  - `si_find_bin_size`: shared table lookup using `log2(max_render_backends/max_se)` and `log2(max_se)`.
  - `gfx9_get_color_bin_size`, `gfx9_get_depth_bin_size`: table-driven heuristics.
  - `gfx10_get_bin_sizes`: formula-based bin sizing from tag capacities (`ZsTagSize`, `CcTagSize`, `FcTagSize`) and FMASK use.
  - `si_emit_dpbb_disable`: per-GFX disable modes (`LEGACY_SC`, `NEW_SC`, `BINNING_DISABLED`) and GFX12 min-bin constraints.
  - `si_emit_dpbb_state`: master decision path (force-off flags, PS kill/depth reject heuristic, final bin selection, register emit).

- **Dependencies**
  - `si_context` framebuffer/blend/dsa/rasterizer/shader state.
  - `si_screen->info` topology/capability fields.
  - PM4 emission helpers/macros from `si_build_pm4.h`.

- **Integration role**
  - State atom emitter for DPBB; driven by draw/shader state changes (especially PS DB/HiZ control changes).

- **Risks**
  - Table sentinel correctness (`{...,0,0}`) and threshold ordering are critical.
  - Heuristics are perf-sensitive and chip-specific; wrong gating can regress performance or trigger instability.
  - GFX12 constraints (no `BIN_SIZE_X/Y`, min 128) must stay consistent with register programming.

- **Study notes**
  - Compare GFX9 table path vs GFX10+ computed path.
  - Trace how `cb_target_enabled_4bit` and PS iter-sample settings alter effective color cost.
  - Verify conditions that force disable despite DPBB capability.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_state_draw.cpp`

- **Purpose**
  - Main graphics draw backend: shader selection/binding, state emission, draw packet emission (direct/indirect/indexed), VB descriptor upload, prefetch, and many ASIC workarounds.

- **Important symbols / configuration**
  - Template-specialized core paths by `GFX_VERSION`, `HAS_TESS`, `HAS_GS`, `NGG`, etc.
  - `si_update_shaders_shared_by_vertex_and_mesh_pipe` and `si_update_shaders`: shader binding + dependent state dirtying.
  - `si_get_init_multi_vgt_param` / table init / `si_get_ia_multi_vgt_param`: IA/VGT switch policy and HW-bug mitigation.
  - `si_emit_draw_registers`, `si_emit_draw_packets`: primitive type, restart config, direct/indirect packet sequences.
  - `si_upload_and_prefetch_VB_descriptors`: SGPR/in-memory VB descriptor strategy.
  - SQTT path: `hash_shader_for_sqtt`, `upload_shader_for_sqtt`, fake pipeline registration.
  - GFX11/12 SH-reg batching helpers (`*_PAIRS_PACKED`, buffered SH regs).

- **Dependencies**
  - PM4/cmd buffer helpers, `ac_cmdbuf_cp`, shader/compiler structs, uploader APIs, hash/xxhash, tracepoints.
  - Broad `si_context` state: atoms, dirty masks, barriers, buffers, shader states, streamout, rasterizer, framebuffer.

- **Integration role**
  - Provides runtime draw callbacks (`draw_vbo`, `draw_vertex_state`) selected during init.
  - Central coordinator between pipeline state atoms, shader variants, cache/barrier policy, and packet-level submission.

- **Risks**
  - High complexity and many generation-specific branches; regression surface is large.
  - State tracking correctness (`tracked_regs`, `context_roll`, cached `last_*` fields) is fragile.
  - Numerous documented hardware workarounds (primitive restart, scissor/context roll, transform-feedback quirks) must remain ordered correctly.
  - Indirect draw paths overwrite user SGPRs; stale tracking can break subsequent draws.

- **Study notes**
  - Read `si_draw` top-to-bottom once; it defines ordering guarantees.
  - Then isolate three hot paths: indexed direct, indexed indirect, non-indexed TF draw.
  - Track where `dirty_shaders_mask`, `dirty_atoms`, and `prefetch_L2_mask` are consumed/reset.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_state_msaa.c`

- **Purpose**
  - Defines and emits MSAA sample locations/centroid priorities; exposes sample positions to Gallium; handles sample-location-related HW quirks.

- **Important symbols / configuration**
  - Encoding/decoding macros: `FILL_SREG`, `GET_SX/GET_SY`, `convert_locs_to_unsigned`.
  - Canonical DX-ordered sample tables: `sample_locs_{1x,2x,4x,8x,16x}` and `centroid_priority_*`.
  - `si_emit_max_4_sample_locs` / `si_emit_max_16_sample_locs`: context regs + PS SGPR writes for sample locs.
  - `si_emit_sample_locations`: chooses active pattern (including smoothing path), updates small-prim-filter control bug workaround.
  - `si_msaa_max_distance`: register-facing max-distance lookup by `log2(samples)`.

- **Dependencies**
  - Rasterizer/framebuffer state, packed-reg emit support flags, PM4 helpers/macros.

- **Integration role**
  - Hooks `sample_locations` atom emitter and `pipe_context::get_sample_position`.

- **Risks**
  - Shader culling assumptions require standard DX sample positions; altering tables has cross-feature impact.
  - 16x compromise (`-7` vs DX `-8`) is intentional quality tradeoff.
  - Polaris-family small-prim-filter bug path avoids DB flush by toggling filter enable; ordering mistakes can corrupt Z behavior.

- **Study notes**
  - Confirm which shaders consume `SI_SGPR_SAMPLE_LOCS0/1`.
  - Check transitions between MSAA and non-MSAA with smoothing enabled.
  - Review GFX12 context-reg differences (`PA_SC_SAMPLE_PROPERTIES`).

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_state_streamout.c`

- **Purpose**
  - Manages transform feedback/streamout targets, begin/end state emission, enable state, and query-driven streamout behavior.

- **Important symbols / configuration**
  - Target lifecycle: `si_create_so_target`, `si_so_target_destroy`, `si_set_streamout_targets`.
  - Begin/end emitters: `si_emit_streamout_begin`, `si_emit_streamout_end`.
  - Enable control: `si_set_streamout_enable`, `si_emit_streamout_enable`.
  - Query interaction: `si_update_prims_generated_query_state`.
  - GFX12 design: shared ordered-ID/state buffer (`SI_STREAMOUT_STATE_BUF`) and all-target append consistency assertion.

- **Dependencies**
  - Suballocator (`u_suballoc`), internal shader buffer binding, CP copy/data packets, barrier/atom system.

- **Integration role**
  - Implements pipe callbacks for streamout target binding.
  - Cooperates with draw path (`count_from_stream_output`, DrawTransformFeedback) via filled-size bookkeeping and barriers.

- **Risks**
  - Synchronization-heavy transitions; missed barrier/flush can cause stale counts or data hazards.
  - GFX11 workaround flush indicates known fragility under immediate reuse scenarios.
  - Append semantics are constrained (`append_bitmask == enabled_mask` when appending), so partial-append expectations would break.

- **Study notes**
  - Trace `begin_emitted`/`buf_filled_size_valid` across bind → draw → unbind.
  - Compare GFX12 ordered-ID flow vs GFX11 GDS register copy flow.
  - Cross-check DrawTF usage in `si_state_draw.cpp`.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_state_viewport.c`

- **Purpose**
  - Handles viewport/scissor/guardband/window-rectangle state emission, plus NGG small-primitive culling parameter upload.

- **Important symbols / configuration**
  - NGG cull info path: `si_get_small_prim_cull_info`, `si_emit_cull_state`.
  - Scissor math/helpers: viewport-to-scissor conversion, clamp/clip/union, `si_emit_scissors`.
  - Guardband programming: `si_emit_guardband` using `ac_compute_guardband` and quantization mode.
  - Viewport state emitters: `gfx6_emit_viewport_states` vs `gfx12_emit_viewport_states`.
  - Dynamic VS interaction: `si_update_vs_viewport_state` for `writes_viewport_index` and window-space position.
  - Window rectangles: `si_emit_window_rectangles`, `si_set_window_rectangles`.

- **Dependencies**
  - Upload manager, viewport utilities, rasterizer state, PM4 helpers, NGG usage flags.

- **Integration role**
  - Registers atom emit callbacks and Gallium setters for viewport/scissor/window rectangles.
  - Feeds NGG culling shaders through uploaded constant buffer + GS state bits.

- **Risks**
  - Hardware requirements to update full viewport/scissor arrays when any element changes.
  - Quantization-mode heuristics affect guardband range and culling precision; wrong mode can cause clipping/culling artifacts.
  - GFX-specific empty-scissor and screen-offset workarounds (GFX6/GFX12) are correctness-critical.

- **Study notes**
  - Follow quantization selection thresholds (`1024/4096`) and why DPBB-capable Vega10/Raven forces 16.8 mode.
  - Verify interactions between `vs_disables_clipping_viewport`, guardband, and scissor emission.
  - Inspect how coverage sample count feeds NGG small-prim precision fields.

