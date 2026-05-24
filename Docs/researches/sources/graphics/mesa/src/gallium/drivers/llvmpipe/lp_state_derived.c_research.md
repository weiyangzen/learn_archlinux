# Research: sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_derived.c

Source group: `group-021066-5841f2843e32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state.h`
- **Purpose:** Central llvmpipe state contract: dirty-bit definitions, small state wrapper structs, and cross-file function declarations for state update/init paths.
- **Important symbols/configuration:** `LP_NEW_*` (graphics/task/mesh dirty flags, including 64-bit-range values), `LP_CSNEW_*` (compute-only dirty flags), shader wrapper structs (`lp_geometry_shader`, `lp_tess_ctrl_shader`, `lp_tess_eval_shader`), `lp_velems_state`, `lp_so_state`.
- **Dependencies:** Gallium `pipe/p_state.h`, llvmpipe JIT/state headers (`lp_jit.h`, `lp_state_fs.h`), Gallivm build layer.
- **Integration role:** Shared header tying together state setters (`lp_state_*.c`) and derived-state recomputation (`llvmpipe_update_derived`, task/mesh/compute update helpers).
- **Risks:** Dirty flags extend beyond 32 bits; any consumer storing `dirty` in too-small type would silently break high bits (task/mesh flags). Function families for per-stage prepare/cleanup must stay paired to avoid resource mapping lifetime bugs.
- **Study notes:** Track where each `LP_NEW_*` is set vs consumed; this file is the map for state invalidation flow.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_blend.c`
- **Purpose:** Implements blend/depth-stencil/sample-state creation, binding, deletion, and dynamic state setters.
- **Important symbols/configuration:** `llvmpipe_create_blend_state`, `llvmpipe_create_depth_stencil_state`, `llvmpipe_set_blend_color`, `llvmpipe_set_stencil_ref`, `llvmpipe_set_sample_mask`, `llvmpipe_set_min_samples`, `llvmpipe_set_sample_locations`; perf gates `PERF_NO_BLEND`, `PERF_NO_DEPTH`, `PERF_NO_ALPHATEST`.
- **Dependencies:** `llvmpipe_context`, draw module flushing (`draw_flush`), util memory helpers (`mem_dup`, `FREE`), debug/perf flags.
- **Integration role:** Registers `pipe_context` callbacks in `llvmpipe_init_blend_funcs`; drives downstream recompilation/reconfiguration via dirty bits like `LP_NEW_BLEND`, `LP_NEW_DEPTH_STENCIL_ALPHA`, `LP_NEW_SAMPLE_MASK`, `LP_NEW_SAMPLE_LOCATIONS`.
- **Risks:** Flush behavior is not uniform across setters (e.g., `set_min_samples` and sample-locations updates avoid flush), so ordering assumptions are sensitive. Sample-location copy compares only `size` bytes; tail bytes can remain stale (likely benign if consumer keys off enable+size semantics, but worth checking).
- **Study notes:** Confirm how `LP_NEW_SAMPLE_LOCATIONS` affects FS/setup variant keys and whether state transitions are safe without immediate draw flush.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_clip.c`
- **Purpose:** Handles clip/viewport/scissor/polygon-stipple state handoff to draw/setup-facing llvmpipe state.
- **Important symbols/configuration:** `llvmpipe_set_clip_state`, `llvmpipe_set_viewport_states`, `llvmpipe_set_scissor_states`, `llvmpipe_set_polygon_stipple`, init via `llvmpipe_init_clip_funcs`.
- **Dependencies:** draw context APIs (`draw_set_clip_state`, `draw_set_viewport_states`, `draw_flush`), llvmpipe context arrays for `viewports`/`scissors`.
- **Integration role:** Updates cached state and sets invalidation bits (`LP_NEW_VIEWPORT`, `LP_NEW_SCISSOR`, `LP_NEW_STIPPLE`) that are consumed later in derived-state/setup update.
- **Risks:** No equality check before memcpy/dirty set, so redundant calls still invalidate. Assertions guard viewport-index ranges only in scissor path.
- **Study notes:** Follow `LP_NEW_VIEWPORT` and `LP_NEW_SCISSOR` into `lp_state_derived.c`/setup to understand final raster impact.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_cs.c`
- **Purpose:** Full compute/task/mesh pipeline state engine: shader object lifecycle, LLVM/NIR variant generation, cache lookup/insert, resource binding updates, and dispatch execution (including mesh draw bridging).
- **Important symbols/configuration:**  
  `generate_compute` (core JIT emission), `CS_ARG_*` ABI enum, coroutine path (`use_coro` for barriers/mesh), variant machinery (`make_variant_key`, `generate_variant`, `llvmpipe_update_cs_variant`), dispatch (`llvmpipe_launch_grid`, `cs_exec_fn`), task/mesh paths (`llvmpipe_update_task_shader`, `llvmpipe_update_mesh_shader`, `llvmpipe_draw_mesh_tasks`, `lp_mesh_call_draw`), cache keying via `nir_serialize` + BLAKE3 (`lp_cs_get_ir_cache_key`).
- **Dependencies:** Gallivm LLVM builders/coroutines, NIR/TGSI conversion, llvmpipe JIT resource structs, disk cache, threadpool (`lp_cs_tpool`), draw mesh frontend (`draw_mesh_prim_run`, `draw_mesh`), query/statistics accounting.
- **Integration role:** Connects API-level `pipe_context` compute/task/mesh callbacks to executable JIT functions and runtime resource snapshots (`lp_cs_context`), then schedules work over llvmpipe’s CS threadpool.
- **Risks:** Very high complexity/ABI sensitivity; `CS_ARG_*` ordering must exactly match call sites and generated function signatures. Several memory/error paths are fragile (e.g., early `return` inside mesh-task loops can bypass freeing already-allocated payload/vbuf in outer scopes). `fill_grid_size` has no explicit error propagation; failed indirect map can leave caller using old/default grid values.
- **Study notes:** Best reading order is: lifecycle (`create/bind/delete`) -> key/caching -> `generate_compute` -> `llvmpipe_cs_update_derived` -> dispatch (`launch_grid` / mesh tasks). Validate coroutine control-flow separately from non-coro path.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_cs.h`
- **Purpose:** Type/interface definitions for compute/task/mesh state execution and variant metadata.
- **Important symbols/configuration:** `lp_cs_job_info`, `lp_compute_shader_variant_key` and variable-size layout helpers (`lp_cs_variant_key_size`, `lp_cs_variant_key_samplers`, `lp_cs_variant_key_images`), `lp_compute_shader_variant`, `lp_compute_shader`, `lp_cs_exec`, `lp_cs_context`.
- **Dependencies:** Gallium `pipe/p_state.h`, thread primitives, Gallivm sample/static-state structs, llvmpipe JIT definitions.
- **Integration role:** Shared schema used by `lp_state_cs.c` for compilation, caching, dispatch, and resource tracking.
- **Risks:** Variant key uses packed variable-tail memory conventions; any mismatch in size calculation or cast logic corrupts key comparisons/cache hits. Bitfield widths (`nr_*:8`) cap counts at 255 (safe for Gallium limits but still implicit constraint).
- **Study notes:** Understand tail-packed key memory first; it is central to variant cache correctness and performance.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_state_derived.c`
- **Purpose:** Derived-state orchestrator for graphics path; consumes dirty bits and updates draw/setup/FS-facing runtime state right before clear/draw.
- **Important symbols/configuration:** `compute_vertex_info` (VS-output/FS-input semantic matching and slot assignment), `check_linear_rasterizer` (fast-path enable criteria), `llvmpipe_update_derived_clear`, `llvmpipe_update_derived`.
- **Dependencies:** draw module (`draw_prepare_shader_outputs`, semantic lookup/emission, clipping config), setup module (`lp_setup_set_*`), FS update/setup update hooks, shader semantic conversion helpers.
- **Integration role:** Central “state validation” checkpoint that translates high-level invalidations (`LP_NEW_*`) into concrete setup and shader-update operations; also triggers task/mesh derived updates.
- **Risks:** Ordering is critical; wrong sequencing can desync FS variants vs setup state. Fast linear-rasterizer mode depends on narrow framebuffer conditions and single viewport assumptions; regressions here can cause clipping/scissor correctness issues.
- **Study notes:** Build a dirty-bit-to-action matrix from this function; it is the best entry point for understanding when llvmpipe recompiles/retunes rendering state.

