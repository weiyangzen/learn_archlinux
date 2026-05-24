# Research: sources/graphics/mesa/src/freedreno/vulkan/tu_nir_lower_demote_samples.cc

Source group: `group-020959-1030c7a5957f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/freedreno/vulkan/tu_lrz.cc`
- **Purpose:** Implements LRZ (Low Resolution Z) control in freedreno Vulkan across renderpass begin/end, tiling/sysmem paths, draw-time LRZ enable decisions, out-of-pass LRZ disable/clear, and secondary/suspend boundary handling.
- **Important symbols/config:**
  - State mutators: `tu_lrz_disable_reason()`, `tu_lrz_disable_write_for_rp()`, `tu_lrz_init_state()`, `tu_lrz_init_secondary()`.
  - HW emission helpers: `tu6_emit_lrz_buffer()`, `tu6_write_lrz_reg()`, `tu6_write_lrz_cntl()`, `tu6_disable_lrz_via_depth_view()`.
  - Lifecycle entrypoints: `tu_lrz_begin_renderpass()`, `tu_lrz_tiling_begin/end()`, `tu_lrz_sysmem_begin/end()`, `tu6_emit_lrz()`.
  - Policy logic: `tu6_calculate_lrz_state()` (core LRZ enable/write/disable reasoning).
  - Key flags/props: `TU_DEBUG(NOLRZ|NOLRZFC)`, `has_lrz_dir_tracking`, `has_lrz_feedback`, `lrz_track_quirk`, per-chip branches (`A6XX/A7XX/A8XX`).
- **Dependencies:** `tu_cmd_buffer` state machine, `tu_cs` packet emission, image LRZ layout metadata (`lrz_offset/lrz_fc_offset/...`), trace/perf warnings, Vulkan dynamic depth/stencil/blend state, NIR FS metadata (`writes_pos`, early fragment tests, depth layout hints).
- **Integration role:** Central LRZ coordinator between renderpass construction/runtime state and command stream programming; enforces correctness around depth direction, stencil interaction, blending hazards, secondary command buffers, and BV/BR synchronization.
- **Risks:** Very stateful and chip-conditional; regressions likely around sticky disable flags, secondary inheritance assumptions, depth-compare direction changes, and A7xx BV/BR hazard synchronization (`CP_RESOURCE_LIST`, flip/flush ordering, errata workarounds).
- **Study notes:** Read `tu6_calculate_lrz_state()` first, then lifecycle calls (`begin_*`, `*_before_tile`, `*_end`), then out-of-pass helpers (`tu_disable_lrz`, `tu_lrz_clear_depth_image`) to understand full LRZ validity transitions.

### `sources/graphics/mesa/src/freedreno/vulkan/tu_lrz.h`
- **Purpose:** Declares LRZ state model and LRZ control APIs used by command buffer/rendering paths.
- **Important symbols/config:**
  - Bitmasks: `TU_LRZ_FORCE_DISABLE_LRZ`, `TU_LRZ_FORCE_DISABLE_WRITE`, `TU_LRZ_READS_DEST`.
  - Direction enum: `TU_LRZ_UNKNOWN/LESS/GREATER`.
  - `struct tu_lrz_state`: tracks validity, fast-clear, dir tracking, late-z forcing, reuse of prior state, sticky write-disable, and color-write interaction.
- **Dependencies:** `tu_common.h`, `tu_cmd_buffer`, `tu_image`, `tu_cs`.
- **Integration role:** API contract for LRZ lifecycle hooks across renderpass begin, tile/sysmem phases, per-draw emission, and boundary flushes.
- **Risks:** Bitfield state packing and sticky flags can be misinterpreted; callers must preserve sequencing assumptions established in `tu_lrz.cc`.
- **Study notes:** Treat this as the LRZ “state dictionary” when reading call sites in cmd-buffer and draw emission code.

### `sources/graphics/mesa/src/freedreno/vulkan/tu_nir_lower_demote_samples.cc`
- **Purpose:** NIR pass lowering `nir_intrinsic_demote_samples` into explicit `gl_SampleMask` manipulation, while merging existing SampleMask stores.
- **Important symbols/config:** `tu_nir_lower_demote_samples()`, local temp `sample_mask`, `FRAG_RESULT_SAMPLE_MASK`, `nir_intrinsic_store_output`, `nir_intrinsic_demote_samples`.
- **Dependencies:** NIR builder APIs and shader output location accounting (`nir->num_outputs`).
- **Integration role:** Ensures hardware/backend sees concrete sample mask output behavior rather than demote_samples intrinsic semantics.
- **Risks:** Pass removes original intrinsics; correctness depends on preserving order semantics and correctly selecting/allocating output driver location.
- **Study notes:** Key behavior is `sample_mask &= ~to_demote` for demote ops and `sample_mask &= old_mask` for preexisting sample-mask writes, finalized with one end-of-entrypoint store.

### `sources/graphics/mesa/src/freedreno/vulkan/tu_nir_lower_multiview.cc`
- **Purpose:** Handles multiview lowering with special handling for GPUs lacking non-contiguous view-mask support and multiposition constraints.
- **Important symbols/config:** `lower_multiview_mask()`, `tu_nir_lower_multiview()`, `supports_multiview_mask`, `TU_DEBUG(NOMULTIPOS)`, `nir_can_lower_multiview()`.
- **Dependencies:** NIR multiview passes, IR3 helper `ir3_nir_lower_io_vars_to_temporaries`, device property caps.
- **Integration role:** Chooses between generic per-view loop lowering and multipos path, while rewriting `gl_Position` for inactive views when needed.
- **Risks:** View-mask rewriting correctness relies on finding expected position stores; VPC/output count constraints gate multipos path.
- **Study notes:** Decision tree is in `tu_nir_lower_multiview()`; follow capability checks and `last_stage` behavior first.

### `sources/graphics/mesa/src/freedreno/vulkan/tu_nir_lower_ray_query.cc`
- **Purpose:** Large lowering pass that replaces NIR ray query intrinsics with explicit software-managed query state and traversal logic targeting IR3 ray-intersection primitives.
- **Important symbols/config:**
  - Internal structs: `get_rq_intersection_type()`, `get_rq_type()`, `struct rq_var`.
  - Core lowerers: `lower_rq_initialize/load/proceed/confirm/generate/terminate`.
  - Traversal engine: `build_ray_traversal()`, fixed `MAX_STACK_DEPTH=8`.
  - Descriptor-path optimization: `calc_uav_index()`, `load_tlas()` via UAV vs global loads.
- **Dependencies:** NIR control flow/deref APIs, SPIR-V ray flags, BVH layout definitions (`tu_build_interface.h`), IR3 intrinsics (`nir_ray_intersection_ir3`, `nir_load_uav_ir3`, `nir_load_global_ir3`).
- **Integration role:** Enables ray query functionality without native opaque query object handling by materializing query state and traversal in shader IR.
- **Risks:** Complex CFG mutation and stack traversal are regression-prone; fixed traversal stack depth and underflow/instance-exit logic are correctness hotspots.
- **Study notes:** Read in order: type/state definition, init path, load semantics mapping, then `build_ray_traversal()` loop mechanics.

### `sources/graphics/mesa/src/freedreno/vulkan/tu_pass.cc`
- **Purpose:** Builds/static-creates renderpass objects and dynamic rendering pseudo-renderpasses; computes attachment/subpass metadata, dependencies, GMEM layout, resolves/unresolves, and optimization flags.
- **Important symbols/config:**
  - Dependency processing: `tu_render_pass_add_subpass_dep()`, `tu_render_pass_add_implicit_deps()`.
  - GMEM/input feedback logic: `tu_render_pass_patch_input_gmem()`, `tu_render_pass_gmem_config()`.
  - Resolve optimization: `tu_render_pass_opt_resolve_unresolve()`.
  - Entry points: `tu_CreateRenderPass2()`, `tu_DestroyRenderPass()`, `tu_setup_dynamic_render_pass()`, `tu_setup_dynamic_inheritance()`.
  - Feature flags: debug toggles (`DYNAMIC`, `NOFDM`, `FDM`), MSRTSS, custom resolve, FDM/FSR attachments.
- **Dependencies:** Vulkan renderpass structs/extensions, device caps (tile alignment, GMEM sizes), attachment format helpers, internal subpass/attachment structs.
- **Integration role:** Canonical source of renderpass execution plan used later by cmd buffer emission and GMEM/sysmem path selection.
- **Risks:** High combinatorial complexity (MSRTSS + resolves + dynamic rendering + FDM/FSR + implicit deps); subtle bugs likely in attachment remapping, first/last subpass tracking, or dependency-derived GMEM eligibility.
- **Study notes:** Start with attachment/subpass population in `tu_CreateRenderPass2()`, then post-processing pipeline (patch feedback, optimize resolves, config GMEM/bandwidth/deps).

### `sources/graphics/mesa/src/freedreno/vulkan/tu_pass.h`
- **Purpose:** Declares renderpass/subpass/attachment data model used by static and dynamic rendering setup.
- **Important symbols/config:** `enum tu_gmem_layout`, `struct tu_subpass_barrier`, `struct tu_subpass_attachment`, `struct tu_subpass`, `struct tu_render_pass_attachment`, `struct tu_render_pass`.
- **Dependencies:** Vulkan core types and internal common headers.
- **Integration role:** Shared schema consumed by pass construction (`tu_pass.cc`) and execution paths in command buffer/render code.
- **Risks:** Many booleans encode nuanced policy; misuse can silently misconfigure synchronization/load-store/feedback behavior.
- **Study notes:** Focus on `tu_render_pass_attachment` fields (`used_views`, `resolve_views`, `will_be_resolved`, `first/last_subpass_idx`) since many algorithms pivot on them.

### `sources/graphics/mesa/src/freedreno/vulkan/tu_perfetto.cc`
- **Purpose:** Implements Perfetto tracing for GPU render stages, warnings, queue submits, clock sync, and Vulkan memory events.
- **Important symbols/config:**
  - Data sources: `TuRenderpassDataSource`, `TuMemoryDataSource`.
  - Stage stack engine: `stage_start()`, `stage_end()`, `get_stack()`, sticky warning handling.
  - Clock handling: `sync_clocks()`, `emit_sync_timestamp()`, suspend/resume monotonic fixups.
  - Callback generation: `CREATE_EVENT_CALLBACK` / `CREATE_STICKY_WARNING_EVENT_CALLBACK`.
- **Dependencies:** Perfetto SDK, Mesa perfetto helpers, u_trace callbacks, tu tracepoint-generated payload adapters, device timestamp/suspend APIs.
- **Integration role:** Bridges low-level tracepoints into Perfetto GPU timelines with queue/stage taxonomy and metadata internment.
- **Risks:** Nested stage stack overflow/skips, mismatched start/end events, and clock monotonicity after suspend are key failure modes; sticky warning lifetime is heuristic.
- **Study notes:** Understand stage stack semantics first, then follow submit clock sync path (`begin_submit`/`end_submit`) to interpret timestamps correctly.

### `sources/graphics/mesa/src/freedreno/vulkan/tu_perfetto.h`
- **Purpose:** C-facing Perfetto interface/types for freedreno Vulkan when `HAVE_PERFETTO` is enabled.
- **Important symbols/config:** queue IDs (`ANNOTATIONS`, `BR`, `BV`, `PERF_WARNINGS`), stage IDs enum, `tu_perfetto_stage_stack`, `tu_perfetto_clocks`, `tu_perfetto_state`, public init/submit/log/object-name APIs.
- **Dependencies:** C11 threads, Vulkan core types; intentionally avoids C++-incompatible headers.
- **Integration role:** Shared contract between tracing instrumentation points and Perfetto implementation in `tu_perfetto.cc`.
- **Risks:** Enum ordering must remain synchronized with descriptor tables in `.cc`; stack depth limit (`TU_PERFETTO_MAX_STACK_DEPTH=8`) can drop deeply nested events.
- **Study notes:** Keep this header and `.cc` stage/queue descriptor arrays in sync during future additions.

