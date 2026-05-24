# Research: sources/graphics/mesa/src/amd/common/nir/ac_nir_opt_flip_if_for_mem_loads.c

Source group: `group-020707-a5b82e1a6f4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_tess_io_to_mem.c`
- **Purpose**
  - Lowers tessellation stage NIR I/O intrinsics (VS/LS ↔ TCS/HS ↔ TES) into actual LDS/VRAM/ring-buffer memory accesses matching AMD HW execution.
  - Computes tessellation I/O placement decisions (VGPR vs LDS vs VRAM) and emits final TCS epilogue stores/message traffic.

- **Important symbols / configuration**
  - `lower_tess_io_state`: central pass state (gfx level, wave size, TCS info, I/O masks, remap callback, temporary output vars).
  - `ac_nir_get_tess_io_info(...)`: derives `vram_*`, `lds_*`, `vgpr_*` masks and highest remapped output indices.
  - Offsets/layout helpers:
    - `hs_per_vertex_input_lds_offset`, `hs_output_lds_offset`
    - `hs_per_vertex_output_vmem_offset`, `hs_per_patch_output_vmem_offset`
  - Core lowering entry points:
    - `ac_nir_lower_ls_outputs_to_mem`
    - `ac_nir_lower_hs_inputs_to_mem`
    - `ac_nir_lower_hs_outputs_to_mem`
    - `ac_nir_lower_tes_inputs_to_mem`
  - TCS epilogue logic: `hs_finale`, including tess-factor group vote (`hs_tess_level_group_vote`) and conditional tess-factor message behavior (notably GFX11+).
  - Workgroup sizing helper: `ac_nir_compute_tess_wg_info`.

- **Dependencies**
  - NIR builder/intrinsics infrastructure.
  - AMD-specific NIR helpers (`ac_nir_*`), tess constants (`AC_TESS_LEVEL_VOTE_LDS_BYTES`), GPU generation checks.
  - Shader metadata from `nir_tcs_info` and driver-provided varying remap callback.

- **Integration role**
  - Core AMD tessellation pipeline lowering pass; converts abstract cross-stage I/O into concrete LDS/offchip layout expected by ISA/backend.
  - Feeds/depends on later scheduling, memory, and codegen passes; also constrains LDS usage and patch count planning for pipeline setup.

- **Risks**
  - Complex generation- and mode-specific control flow (GFX6..GFX11+, wave/subgroup scopes) is easy to regress.
  - Offset/layout calculations are dense; remap mistakes can silently corrupt TES-visible data.
  - Barrier scope shrinking (`WORKGROUP`→`SUBGROUP`) depends on `tcs_out_patch_fits_subgroup`; incorrect condition risks races.
  - Mixed 16/32-bit channel packing paths are subtle.

- **Study notes**
  - Read in layers: (1) mask computation (`ac_nir_get_tess_io_info`), (2) LDS/VMEM offset math, (3) TCS finale.
  - Track per-vertex vs per-patch vs tess-level paths separately.
  - Verify assumptions around invocation-0-only logic and discard vote semantics (`VOTE_RESULT_*`).

---

### `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_tex_coords.c`
- **Purpose**
  - Normalizes/lowers texture coordinates, especially cube/cube-array handling and derivative transforms.
  - Moves coordinate/derivative work out of divergent control flow in fragment shaders to preserve derivative correctness and improve execution behavior.

- **Important symbols / configuration**
  - Cube transform helpers: `build_cube_select`, `prepare_cube_coords`.
  - Layer rounding path: `lower_array_layer_round_even`.
  - Main tex lowering: `lower_tex_coords`, `lower_tex`.
  - Divergent-CF coordinate movement:
    - `can_move_coord`, `build_coordinate`
    - `move_tex_coords`, `move_ddxy`
    - `move_coords_from_divergent_cf`
  - Entry point: `ac_nir_lower_tex_coords(nir, options)`.
  - Tunables via `ac_nir_lower_tex_coords_options`: e.g. `fix_derivs_in_divergent_cf`, `max_wqm_vgprs`, array-layer rounding behavior, gfx level.

- **Dependencies**
  - NIR texture/intrinsic manipulation, divergence metadata, dominance/index metadata.
  - AMD-specific op `nir_strict_wqm_coord_amd`.
  - Cube helper op `nir_cube_amd`.

- **Integration role**
  - Prepares tex ops for backend expectations and derivative correctness across divergent flow.
  - Also opportunistically converts `txd` to `tex` in safe cases, reducing derivative-path complexity/cost.

- **Risks**
  - Coordinate motion legality depends on dominance/block placement; wrong moves can break semantics.
  - VGPR budget gate (`max_wqm_vgprs`) can limit optimization; tuning-sensitive.
  - Cube derivative math is nontrivial; corner-case behavior can differ from app expectations/spec ambiguity.

- **Study notes**
  - Separate two concerns: coordinate canonicalization vs divergent-CF motion.
  - Follow the `txd` optimization path (`can_optimize_txd` + `optimize_txd`) carefully; it is context-sensitive.
  - Keep track of backend source rewrites (`nir_tex_src_backend1/backend2`) after coordinate lowering.

---

### `sources/graphics/mesa/src/amd/common/nir/ac_nir_meta.h`
- **Purpose**
  - Shared interface for AMD NIR-generated internal meta shaders: PS resolve, compute blit/clear/copy.
  - Defines shader keys, options, workload descriptions, and dispatch outputs.

- **Important symbols / configuration**
  - Key unions:
    - `ac_ps_resolve_key`
    - `ac_cs_blit_key`
    - `ac_cs_clear_copy_buffer_key`
  - Option structs:
    - `ac_ps_resolve_options`
    - `ac_cs_blit_options`
    - `ac_cs_clear_copy_buffer_options`
  - Work description/dispatch structs:
    - `ac_cs_blit_description`, `ac_cs_blit_dispatch`, `ac_cs_blit_dispatches`
    - `ac_cs_clear_copy_buffer_info`, `ac_cs_clear_copy_buffer_dispatch`
  - API entry points:
    - `ac_create_resolve_ps`, `ac_create_blit_cs`, `ac_prepare_compute_blit`
    - `ac_create_clear_copy_buffer_cs`, `ac_prepare_cs_clear_copy_buffer`

- **Dependencies**
  - Radeon GPU info, NIR compiler options/types, Gallium `pipe_box`/formats/surface metadata.

- **Integration role**
  - Contract layer between runtime decision logic and shader-generation code.
  - Key bitfields are cache identity; dispatch structs encode user-data and launch geometry for drivers.

- **Risks**
  - Bitfield packing/versioning changes can invalidate shader cache assumptions if not coordinated.
  - Many behavior toggles are encoded in compact key fields; missing one can produce silent mis-specialization.

- **Study notes**
  - Treat this header as ABI-like for internal shader cache and dispatch setup.
  - Cross-check each key field against corresponding use in `.c` creators/preparers.

---

### `sources/graphics/mesa/src/amd/common/nir/ac_nir_meta_cs_blit.c`
- **Purpose**
  - Builds universal compute blit/clear shader variants and computes optimized dispatch plans (possibly split into multiple sub-blits).

- **Important symbols / configuration**
  - Shader builder: `ac_create_blit_cs(options, key)`.
  - Dispatch planner: `ac_prepare_compute_blit(options, blit, out)`.
  - Helper logic:
    - `apply_blit_output_modifiers` (channel fill/drop, type/sRGB adjustments).
    - Lane/pixel iteration macro `foreach_pixel_in_lane`.
    - Alignment/splitting helpers: `compute_alignment`, `set_trimmed_blit`, `set_work_size`.
  - Uses many key bits: lane dimensions, flip/clamp, sample behavior, integer conversion, `a16/d16`, etc.

- **Dependencies**
  - NIR builder + AMD helpers (`ac_optimization_barrier_vgpr_array`, `ac_average_samples`, etc.).
  - Surface/layout metadata (`ac_surface.h`) and format utilities.

- **Integration role**
  - Runtime chooses key/dispatch via `ac_prepare_compute_blit`; shader cache lookup/compile uses same key.
  - Encapsulates hardware/layout-specific heuristics for throughput (tile mode, BPE, MSAA, gfx level).

- **Risks**
  - Heuristic-heavy path; performance cliffs possible by generation/layout/format.
  - Recursive split path (up to 7 dispatches) increases complexity and correctness burden.
  - Numerous special cases for fallback rejection (`fail_if_slow`) can drift with hardware behavior.

- **Study notes**
  - Study `ac_prepare_compute_blit` first (policy), then `ac_create_blit_cs` (mechanics).
  - Track how `shader_key` and `user_data[]` are paired; mismatches here are high-impact.
  - Pay attention to MSAA resolve shortcuts (`samples_identical`) and clamp/flip semantics.

---

### `sources/graphics/mesa/src/amd/common/nir/ac_nir_meta_cs_clear_copy_buffer.c`
- **Purpose**
  - Generates compute shaders for buffer clear/copy and prepares dispatch/configuration for aligned/unaligned and sparse-safe operation.

- **Important symbols / configuration**
  - Shader generator: `ac_create_clear_copy_buffer_cs(options, key)`.
  - Dispatch planner: `ac_prepare_cs_clear_copy_buffer(options, info, out)`.
  - Sparse-safe load helper: `load_ssbo_sparse` (scalarizes vector loads when needed).
  - Handles:
    - `dwords_per_thread` selection/tuning by gfx level and workload.
    - Unaligned head/tail writes via byte/short/dword stores.
    - Optional `start_thread` offset for 256B alignment behavior.

- **Dependencies**
  - NIR builder, AMD helper for global IDs, utility alignment helpers.
  - GPU capability flags (CP DMA availability/sparse support).

- **Integration role**
  - Chooses compute-path vs CP DMA fallback policy (`fail_if_slow` gates).
  - Produces concrete shader key + user SGPR payload + SSBO ranges + dispatch interleave for command emission.

- **Risks**
  - Unaligned copy/clear paths are intricate; off-by-one or wrong partial-store sequencing corrupts memory.
  - Sparse-buffer correctness depends on scalarization criteria and alignment math.
  - Performance tuning tables are architecture-specific and may age.

- **Study notes**
  - Validate invariants around offsets: `dst_align_offset`, `src_align_offset`, `dst_last_thread_bytes`.
  - For copies, follow `realign_offset` derivation and why bit-size can be 8/16.
  - Keep shader key semantics and prep logic tightly mapped.

---

### `sources/graphics/mesa/src/amd/common/nir/ac_nir_meta_ps_resolve.c`
- **Purpose**
  - Builds internal fragment shader to resolve MSAA textures to single-sample output (or equivalent sample averaging behavior).

- **Important symbols / configuration**
  - Entry: `ac_create_resolve_ps(options, key)`.
  - Sample fetch helper: `build_tex_load_ms`.
  - Behavior controls from key: sample count, array source, channel range, clamp flags, `a16/d16`, ACO preference.
  - Uses `samples_identical` optimization when FMASK-like support exists.

- **Dependencies**
  - NIR texture ops (`txf_ms`, `txs`, barycentric/interpolated input loads).
  - AMD helper for sample averaging/optimization barriers.

- **Integration role**
  - Graphics-queue fallback/alternative resolve path complementing compute resolve logic.
  - Produces final color with channel fill policy (missing channels padded with 0/1).

- **Risks**
  - Precision differences by `d16` and averaging can differ from fixed-function expectations.
  - Clamp-to-edge handling is explicit and must stay consistent with sampler behavior assumptions.

- **Study notes**
  - Understand coordinate path: interpolated input → floor → int conversion → optional clamp.
  - Note where VMEM clause friendliness is preserved (coord precompute barriers).

---

### `sources/graphics/mesa/src/amd/common/nir/ac_nir_opt_flip_if_for_mem_loads.c`
- **Purpose**
  - NIR optimization pass: flips divergent `if` branches when then-side carries VMEM/LDS load-derived phi values and else-side doesn’t, to avoid unfavorable WaW waitcnt patterns on GFX11+.

- **Important symbols / configuration**
  - Classifier flags: `is_vmem_lds`, `is_other`.
  - Dataflow classifier: `is_vmem_or_lds_load(def, depth, begin, end)` (bounded recursive trace through mov/vec/phi chains).
  - Core impl: `opt_flip_if_for_mem_loads_impl`.
  - Public pass: `ac_nir_opt_flip_if_for_mem_loads`.

- **Dependencies**
  - NIR divergence metadata, block indices, CFG manipulation (`nir_cf_extract/reinsert`), phi source rewiring.

- **Integration role**
  - Late-ish optimization improving hazard/wait behavior for divergent control flow around memory loads.
  - Intended run order: after `nir_opt_if`, before `nir_opt_algebraic` (per file comment rationale).

- **Risks**
  - Heuristic may miss/overmatch due to depth and classification limits.
  - CFG/phi rewrites are structurally sensitive; metadata validity and jump-edge exclusions matter.

- **Study notes**
  - Confirm understanding of “then has VMEM/LDS load + else has non-load alternative” detection.
  - Review exclusion rules (jumps, non-divergent conditions, ambiguous both-sides-loads).

---

### `sources/graphics/mesa/src/amd/common/nir/ac_nir_opt_outputs.c`
- **Purpose**
  - Optimizes VS/TES outputs for FS consumption by removing redundant/constant varyings and remapping duplicates.

- **Important symbols / configuration**
  - Structures:
    - `ac_out_info` per varying slot with per-channel tracked value/store.
    - `ac_chan_info`.
  - Constant elimination: `ac_eliminate_const_output` using AMD `DEFAULT_VAL` encodings.
  - Duplicate elimination/merge: `ac_eliminate_duplicated_output` (undef treated as wildcard; can copy missing channels back).
  - Entry: `ac_nir_optimize_outputs(...)` with `slot_remap` and `param_export_index` outputs.

- **Dependencies**
  - Requires scalarized output stores, no indirect indexing.
  - Uses NIR varying removal/store insertion helpers; relies on FS varying slot semantics.

- **Integration role**
  - Helps “separate shader” workflows by reducing need for exact next-stage coupling.
  - Directly impacts param export programming via `param_export_index` and slot remap map.

- **Risks**
  - Aggressive equivalence treatment (`undef` as equal/fill) requires careful correctness assumptions.
  - Transform feedback metadata handling during moved channels is subtle.
  - Skips TEX varyings when sprite coord replacement may occur (`sprite_tex_disallowed` gating).

- **Study notes**
  - Verify prerequisites in pipelines invoking pass (`nir_lower_io_to_scalar` first).
  - Inspect how system-value outputs are handled (`no_sysval_output`) when moving varying portions.

---

### `sources/graphics/mesa/src/amd/common/nir/ac_nir_opt_shared_append.c`
- **Purpose**
  - Peephole optimization replacing eligible shared-memory atomic add/sub patterns with AMD specialized shared append/consume intrinsics.

- **Important symbols / configuration**
  - Matcher/rewrite: `opt_shared_append`.
  - Public pass: `ac_nir_opt_shared_append`.
  - Eligibility:
    - `shared_atomic` `iadd`, 32-bit result.
    - Constant address/data.
    - Data is `+1` (append) or `-1` (consume).
    - Address 4-byte aligned and `< 64K`.

- **Dependencies**
  - NIR intrinsics pass framework, subgroup op `nir_exclusive_scan` for preserving per-lane returned indices.

- **Integration role**
  - Converts generic atomic patterns into hardware-friendlier intrinsics, potentially reducing overhead.
  - Preserves original return semantics when result is used via scan-adjusted index.

- **Risks**
  - Strict pattern constraints; missed opportunities if canonicalization differs upstream.
  - Correctness hinges on matching returned-value semantics of original atomic sequence.

- **Study notes**
  - Note the two paths: dead-result simplification vs value-preserving replacement.
  - Upstream canonicalization of address/data constants likely affects hit rate.

