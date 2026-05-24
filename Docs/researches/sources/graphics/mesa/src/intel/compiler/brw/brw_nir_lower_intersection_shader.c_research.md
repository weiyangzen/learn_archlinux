# Research: sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_intersection_shader.c

Source group: `group-021478-45ff28d381a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/compiler/brw/brw_nir.c`

- **Purpose**
  - Central Intel NIR pipeline orchestration file: stage-specific I/O lowering (VS/GS/TES/TCS/FS/Mesh/Task), URB/task-payload transforms, memory access shaping, shader-link-time varying cleanup, and pre/post backend optimization scheduling.

- **Important symbols/config**
  - URB/scratch lowering core: `swizzle_scratch`, `intel_nir_lower_scratch`, `load_urb`, `store_urb`, `urb_offset`, `brw_nir_lower_*_to_urb_intrinsics`.
  - Tessellation remap logic: `remap_tess_levels_legacy`, `remap_tess_levels_reversed`, `remap_tess_levels`.
  - FS-specific behavior: `brw_nir_lower_fs_inputs`, `brw_nir_lower_frag_shading_rate`, `brw_nir_lower_msaa_config`, `brw_needs_vertex_attributes_bypass`, `fragment_top_block_or_after_wa_18019110168`.
  - Global optimization pipelines: `brw_preprocess_nir`, `brw_nir_optimize`, `brw_postprocess_nir_opts`, `brw_postprocess_nir_out_of_ssa`.
  - Memory vectorization/bit-size control: `brw_nir_should_vectorize_mem`, `get_mem_access_size_align`, `brw_vectorize_lower_mem_access`.
  - Backend mapping helpers: `brw_cmod_for_nir_comparison`, `lsc_op_for_nir_intrinsic`, `brw_type_for_*`.
  - Register pressure heuristic: `brw_nir_quick_pressure_estimate`.
  - VS input packing: `brw_nir_pack_vs_input`.

- **Dependencies**
  - Heavy dependency on NIR pass framework and builders (`nir_shader_intrinsics_pass`, `nir_opt_*`, lowering helpers).
  - Intel-specific hardware/device config (`intel_device_info`, `intel_nir_*`, WA-dependent paths, LSC vs vec4 message paths).
  - Cross-links with compiler keys/prog_data (`brw_fs_prog_key`, `brw_pass_tracker`, stage info, vue/mue maps).

- **Integration role**
  - Acts as the main policy layer between generic NIR and Intel backend expectations.
  - Encodes per-generation behavior switches (e.g., `devinfo->ver >= 20` LSC paths) and stage ABI assumptions (URB layout, payload fields).
  - Ensures late pipeline invariants required by backend (`nir_divergence_analysis`, out-of-SSA sequencing).

- **Risks**
  - High regression surface: pass ordering is critical; small reorderings can break metadata, divergence, or backend legality.
  - Generation-specific branches (Gfx11/12/20+/30) can drift and silently skew behavior.
  - Several assumptions/asserts on layout maps and offsets (`varying_to_slot`, per-primitive offsets) can hard-fail if upstream mapping changes.
  - Complex lowering of dynamic TES/mesh/per-primitive paths makes corner-case testing essential.

- **Study notes**
  - Read in layers: (1) stage IO lowering funcs, (2) global preprocess/postprocess pipelines, (3) memory/vectorization helpers.
  - Track where `devinfo->ver` gates switch message families.
  - Follow metadata-sensitive spots: explicit divergence recomputation and `nir_progress(...metadata...)` calls.


## `sources/graphics/mesa/src/intel/compiler/brw/brw_nir.h`

- **Purpose**
  - Public interface and inline utility header for Intel BRW NIR pipeline.

- **Important symbols/config**
  - Core API declarations: preprocess/postprocess, stage lowerers, URB transforms, linking, cmat lowering, memory/vectorization hooks.
  - Shared config structs: `brw_nir_compiler_opts`, `brw_lower_urb_cb_data`, `brw_mem_access_cb_data`, `brw_nir_vectorize_mem_cb_data`.
  - Inline helpers with policy impact:
    - `brw_nir_ubo_surface_index_is_pushable`, `brw_nir_ubo_surface_index_get_bti`.
    - `brw_nir_fs_needs_null_rt`.
    - `brw_uniform_block_size`.
    - `brw_nir_no_indirect_mask`.
    - WA predicates: `brw_nir_mesh_shader_needs_wa_18019110168`, `brw_nir_fragment_shader_needs_wa_18019110168`.

- **Dependencies**
  - NIR core headers, BRW compiler/reg definitions, Intel device/workaround helpers, shader stage info.

- **Integration role**
  - Defines the contract between stage compilers and NIR lowering/optimization passes.
  - Central place where pass inputs/flags are standardized.

- **Risks**
  - Inline helper semantics are easy to misuse; many rely on specific intrinsic source shapes or stage assumptions.
  - Struct fields (especially `brw_lower_urb_cb_data`) are tightly coupled to `brw_nir.c` logic; mismatched population can miscompile IO.

- **Study notes**
  - Treat this as a map of pipeline entry points; cross-reference each declaration with implementation site.
  - Focus on inline helpers first; they hide key policy decisions reused in many passes.


## `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_fence_shared_stores.c`

- **Purpose**
  - Injects a shared-memory release barrier when unfenced shared writes/atomics exist, preventing SLM write-after-write hazards (notably with LSC).

- **Important symbols/config**
  - `block_is_in_loop`: loop ancestry detection.
  - `brw_nir_fence_shared_stores`: scans blocks for unfenced shared writes (`store_shared`, shared atomics, block store), tracks if multiple writer blocks exist, inserts `nir_barrier` with:
    - `execution_scope = SCOPE_NONE`
    - `memory_scope = SCOPE_WORKGROUP`
    - `memory_semantics = NIR_MEMORY_RELEASE`
    - `memory_modes = nir_var_mem_shared`.

- **Dependencies**
  - NIR CFG/block iteration and intrinsic barrier metadata.

- **Integration role**
  - Late safety pass in postprocess pipeline after memory lowering/vectorization setup.

- **Risks**
  - Conservative insertion can add extra synchronization cost.
  - Single-pass block scan may miss nuanced control-flow relationships (coarse heuristic by block and loop presence).

- **Study notes**
  - Verify intended placement (`end block` vs `write block`) and interaction with existing barriers in representative compute/task/mesh shaders.


## `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_alpha_to_coverage.c`

- **Purpose**
  - Rewrites FS sample-mask output to apply deterministic alpha-to-coverage dithering in shader.

- **Important symbols/config**
  - `build_dither_mask`: computes 16-level dither pattern from `color.a`.
  - `brw_nir_lower_alpha_to_coverage`:
    - Locates `store_output` to `FRAG_RESULT_SAMPLE_MASK` and first color output containing alpha.
    - Reorders sample-mask write after color write if needed.
    - Replaces sample-mask source with `sample_mask & dither_mask` when `INTEL_FS_CONFIG_ALPHA_TO_COVERAGE` is set.

- **Dependencies**
  - FS output intrinsics, io semantics, `nir_test_fs_config_intel`.

- **Integration role**
  - Feature-correctness pass for alpha-to-coverage without relying solely on fixed-function behavior.

- **Risks**
  - Assumes final output stores in entrypoint tail block; unusual control flow or stale shader_info may prevent transform.
  - Behavior depends on availability and correctness of alpha channel write.

- **Study notes**
  - Check interactions with output-temporary lowering and any later pass that may reorder/merge output stores.


## `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_cooperative_matrix.c`

- **Purpose**
  - Lowers cooperative matrix IR ops (`cmat_*`) into subgroup-friendly scalar/vector operations and Intel DPAS-based paths.

- **Important symbols/config**
  - State/types: `slice_info`, `lower_cmat_state`, mapping hash tables from matrix vars to slice vars.
  - Core lowerers:
    - Data movement/layout: `lower_cmat_load_store`, `lower_cmat_deref`.
    - ALU/convert ops: `lower_cmat_convert`, `lower_cmat_unary_op`, `lower_cmat_binary_op`, `lower_cmat_scalar_op`, `emit_packed_alu1`.
    - Per-element callback lowering: `lower_cmat_per_element_op`.
    - DPAS path: `nir_intrinsic_cmat_muladd` lowering to `nir_dpas_intel`.
  - Entry point: `brw_nir_lower_cmat`.

- **Dependencies**
  - GLSL cmat type metadata (`glsl_cmat_description`), NIR cmat instructions, subgroup invocation ID, DPAS intrinsic support.

- **Integration role**
  - Bridges high-level cooperative matrix semantics to hardware-executable NIR patterns, including packing/transposition behavior per matrix role (A/B/C/result).

- **Risks**
  - Packing/layout logic is subtle (row-major vs column-major, packing factor); easy source of silent numerical/layout errors.
  - Strong assumptions on supported matrix sizes/subgroup sizing.
  - Heavy temporary generation and loop-based per-element lowering may affect compile/runtime cost.

- **Study notes**
  - Validate with shape/layout matrix test cases first (especially B-matrix and mixed layout).
  - Trace one op end-to-end: cmat deref -> slice var mapping -> packed element manipulation.


## `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_cs_intrinsics.c`

- **Purpose**
  - Lowers compute/task/mesh subgroup/workgroup-related system-value intrinsics (`local_invocation_id/index`, `num_subgroups`) to explicit NIR expressions or push-data access.

- **Important symbols/config**
  - `lower_intrinsics_state`: per-impl state and cached per-block computations.
  - `compute_local_index_id`: main policy logic for local ID/index mapping across derivative modes:
    - `DERIVATIVE_GROUP_NONE`, `LINEAR`, `QUADS`
    - heuristic walk order (X-major, Y-major, 1x4 blocks)
    - optional hardware-generated local ID path for XeHP+ constraints.
  - `brw_nir_lower_cs_intrinsics`: orchestrates lowering and programs `prog_data->{walk_order,generate_local_id}` hints.
  - `brw_nir_lower_cs_subgroup_id`: pre-12.5 fallback replacing subgroup ID with push-data load.

- **Dependencies**
  - Shader stage/workgroup metadata, Intel device generation, CS program data structure.

- **Integration role**
  - Aligns API-visible invocation semantics with backend payload/walk order strategy and hardware capabilities.

- **Risks**
  - Heuristic path choices can impact memory locality/perf significantly.
  - Derivative-group correctness constraints are strict; incorrect mapping breaks derivatives behavior.
  - Mixed variable/static workgroup size logic can be fragile.

- **Study notes**
  - Compare lowered formulas against spec equations for local ID/index.
  - Pay attention to conditions enabling `hw_generated_local_id`; those affect backend contract.


## `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_fs_barycentrics.c`

- **Purpose**
  - Rewrites FS barycentric/input behavior when per-vertex inputs are present or flat interpolation semantics require explicit control.

- **Important symbols/config**
  - `lower_flat_inputs`: converts `load_input` for flat vars into `load_input_vertex` selecting provoking first/last vertex via FS config bit.
  - `lower_coord_barycentrics`: lowers `load_barycentric_coord_*` to delta loads and reconstructs 3-component barycentrics.
  - `lower_fs_interp_deltas`: computes interpolation deltas from explicit per-vertex loads.
  - Entry: `brw_nir_lower_fs_barycentrics`, then rewrites flat interpolation mode to smooth in variable metadata.

- **Dependencies**
  - Barycentric intrinsics, FS config test intrinsic, per-vertex input load intrinsic.

- **Integration role**
  - Ensures consistent interpolation semantics when hardware payload mode cannot mix needed forms directly.

- **Risks**
  - Metadata mutation (`INTERP_MODE_FLAT -> SMOOTH`) is intentional but easy to misinterpret in later setup stages.
  - Provoking-vertex handling depends on FS config correctness.

- **Study notes**
  - Validate against flat shading and per-vertex attribute conformance tests, including at-sample/at-offset variants.


## `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_fs_load_output.c`

- **Purpose**
  - Lowers fragment `load_output` reads into framebuffer texture fetches (`txf`), used for FS self-read style behavior.

- **Important symbols/config**
  - `brw_nir_lower_fs_load_output_instr`:
    - Maps output semantic location to render target index.
    - Uses `txs` (3D dim query) + `load_pixel_coord` + `load_layer_id` to build arrayed coordinates.
    - Handles 1D framebuffer case by placing layer in `.y`.
    - Uses MS or non-MS `txf` based on `key->multisample_fbo`.
  - Entry: `brw_nir_lower_fs_load_output`.

- **Dependencies**
  - FS key (`brw_fs_prog_key`), texture sampling intrinsics, io semantics.

- **Integration role**
  - Converts abstract output-load intrinsic into explicit texture path compatible with hardware sampling pipeline.

- **Risks**
  - Assumes `FRAG_RESULT_DATA0+N` mapping and target indexing are aligned with runtime bindings.
  - Multi-sample behavior depends on key correctness and sample-id validity.

- **Study notes**
  - Confirm behavior for layered + 1D array + MSAA combinations in Iris-focused paths (comment notes Iris-only assumption).


## `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_fsign.py`

- **Purpose**
  - Generates algebraic lowering pass source (`brw_nir_lower_fsign`) for `fsign` and related multiply-by-sign/zero simplifications.

- **Important symbols/config**
  - `lower_fsign` pattern table:
    - Rewrites `fsign`-based multiply patterns into `fcsel`/`bcsel` forms.
    - Handles 32-bit and 16-bit variants with NaN/NSZ constraints.
    - Includes standalone `fsign` bit-manipulation forms and `fmul(..., 0)` simplifications.
  - `run()` emits C pass via `nir_algebraic.AlgebraicPass`.

- **Dependencies**
  - Mesa’s Python codegen flow and `nir_algebraic` module.

- **Integration role**
  - Source-of-truth for generated C lowering used in NIR optimization/postprocess pipelines.

- **Risks**
  - Pattern-condition subtleties (`is_only_used_as_float`, `nsz`, `nnan`, `is_finite`) can introduce correctness issues if changed casually.
  - Generated-pass drift if not regenerated in sync with edits.

- **Study notes**
  - Review this alongside generated C output and tests around NaN/signed-zero semantics.


## `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_fully_covered.c`

- **Purpose**
  - Lowers `load_fully_covered` system value to explicit mask comparison logic, gated by conservative raster mode.

- **Important symbols/config**
  - `load_expected_mask`: computes expected full-coverage mask from MSAA rate and coarse fragment shading rate (`frag_shading_rate_intel`).
  - `lower_fully_covered`:
    - compares `coverage_mask` vs expected mask.
    - returns true only when `INTEL_FS_CONFIG_CONSERVATIVE_RASTER` is enabled.
  - Entry: `brw_nir_lower_fully_covered` runs only if system value is read.

- **Dependencies**
  - FS config intrinsic, Intel-specific sample/coverage intrinsics.

- **Integration role**
  - Makes fully-covered semantics explicit and robust for coarse-pixel/conservative-raster cases.

- **Risks**
  - Correctness depends on hardware-reported frag shading rate and sample count alignment.
  - Conservative-raster gate means behavior intentionally false when disabled; callers must expect that.

- **Study notes**
  - Validate for variable-rate shading and coarse pixel dispatch combinations.


## `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_immediate_offsets.c`

- **Purpose**
  - Adjusts Intel memory message immediates (`base`) vs dynamic offsets so immediates fit hardware encoding constraints (especially LSC descriptor rules).

- **Important symbols/config**
  - `lower_immediate_offsets`:
    - Targets Intel-specific SSBO/UBO/global/shared intrinsics.
    - Determines `max_bits` by access type + bindless/BTI constness.
    - If immediate unavailable, folds `base` into runtime offset and zeroes `base`.
    - Otherwise clamps/aligned `base` to allowed bit range (4-byte alignment), moves delta into offset source.
  - Entry: `brw_nir_lower_immediate_offsets`.

- **Dependencies**
  - `brw_eu.h` LSC bit-width constants, `nir_intrinsic_resource_intel` handling, IO source helpers.

- **Integration role**
  - Late normalization pass to maximize legal immediate usage and avoid illegal SEND encoding states.

- **Risks**
  - Misclassification of resource/bindless/const BTI path can produce invalid descriptors or lost performance.
  - Relies on `nir_intrinsic_has_base` and consistent offset source wiring.

- **Study notes**
  - Cross-check with backend message encoding docs (BSpec refs in comments) when touching this logic.


## `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_intersection_shader.c`

- **Purpose**
  - Lowers RT intersection shaders, optionally inlining transformed any-hit logic and rewriting `reportIntersection` control/data flow.

- **Important symbols/config**
  - `lower_any_hit_for_intersection`:
    - Adds synthetic params (`commit*`, `hit_t`, `hit_kind`) to any-hit entrypoint clone.
    - Rewrites any-hit intrinsics (`ignore_ray_intersection`, ray sysvals), normalizes jumps/returns.
  - `build_accept_ray`: sets valid bit in hit record + emits `accept_ray_intersection`.
  - `brw_nir_lower_intersection_shader`:
    - Creates `commit` state var.
    - Rewrites `report_ray_intersection` with range checks, optional any-hit call (except opaque leaves), hit record updates, terminate-on-first-hit handling.
    - Handles Xe3+ packing constraint preserving `hitGroupIndex0` upper bits.

- **Dependencies**
  - RT helper layers (`brw_nir_rt*`), NIR inlining/call machinery, device-gen-specific hit-record format rules.

- **Integration role**
  - Converts high-level intersection/any-hit semantics into explicit memory/control-flow behavior expected by Intel RT backend and hardware traversal interface.

- **Risks**
  - RT control-flow correctness is high-stakes: wrong commit/ignore/terminate sequencing breaks ray semantics.
  - Device-specific hit record packing (Xe3+ upper 8 bits) is easy to regress.
  - Any-hit inlining/remap complexity can affect SSA indexing/metadata validity.

- **Study notes**
  - Step through one shader with and without any-hit, plus terminate-on-first-hit and opaque/non-opaque cases.
  - Keep focus on memory layout writes to mem_hit/mem_ray fields.

