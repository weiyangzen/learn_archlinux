# Research: sources/graphics/mesa/src/freedreno/ir3/ir3_nir_lower_load_barycentric_at_offset.c

Source group: `group-020932-80ed0940ba35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir.c`
- Purpose: Core IR3 NIR pipeline orchestration and shared helpers for UBO/driver params, optimization loops, stage-specific lowering, and constant-space allocation.
- Important symbols/configuration: `ir3_optimize_loop()`, `ir3_finalize_nir()`, `ir3_nir_post_finalize()`, `ir3_nir_lower_variant()`, `ir3_setup_const_state()`, `ir3_get_driver_param_info()`, driver-UBO helpers (`ir3_get_driver_ubo`, `ir3_load_driver_ubo*`), `ir3_mem_access_size_align()`. Behavior is heavily gated by `compiler->gen`, `compiler->info->props.*`, shader stage, binning mode, debug flags.
- Dependencies: NIR pass framework (`NIR_PASS`, many `nir_opt_*` / `nir_lower_*`), IR3 compiler/RA/shader state, GLSL type utilities, Mesa shader metadata.
- Integration role: This is the central “pass scheduler” for Freedreno IR3: early finalize, late finalize, per-variant lowering, subgroup handling, and final constant/register layout preparation before backend codegen.
- Risks: Ordering-sensitive pipeline (many comments note required pass order); gen/stage conditionals can regress specific HW paths; binning pass shares const state read-only and depends on main-pass setup; aggressive lowering/vectorization can affect descriptor/offset legality.
- Study notes: Read in three flows: finalize (`ir3_finalize_nir`), post-finalize (`ir3_nir_post_finalize`), variant lowering (`ir3_nir_lower_variant`). Track where const allocations are reserved vs finalized (`reserve` vs `alloc_all_reserved_space`).

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir.h`
- Purpose: Public IR3 NIR interface and contracts for lowering/optimization passes.
- Important symbols/configuration: Declares all pass entry points, `ir3_optimize_options`, driver-UBO APIs, const allocation APIs, driver param query API, helpers (`ir3_bindless_resource`, `is_intrinsic_load/store`, offset helpers).
- Dependencies: NIR core headers, shader enums, IR3 shader/compiler types.
- Integration role: Connects per-file pass implementations into the full backend pipeline.
- Risks: Header drift can silently break pass registration/call order assumptions.
- Study notes: Use as index for locating pass definitions and understanding call graph from `ir3_nir.c`.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_analyze_ubo_ranges.c`
- Purpose: Analyze UBO/global load ranges, plan constant-file uploads, lower eligible loads to `load_const_ir3`, and emit preamble copy ops.
- Important symbols/configuration: `gather_ubo_ranges()`, `assign_offsets()`, `ir3_nir_analyze_ubo_ranges()`, `ir3_nir_lower_ubo_loads()`, `ir3_nir_lower_const_global_loads()`, `ir3_nir_fixup_load_const_ir3()`, `handle_partial_const()`.
- Dependencies: IR3 const-state structures, preamble rematerialization (`ir3_rematerialize_def_for_preamble`), bindless descriptor detection.
- Integration role: Key bridge between generic UBO/global memory loads and IR3 constant-file fast path.
- Risks: Capacity-limited packing can skip ranges; dynamic/block-indirect cases are intentionally conservative; late base-fixup required due immediate-encoding limits.
- Study notes: Follow two phases: analysis (range planning/allocation) then transformation (load rewrite + preamble copy insertion).

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_branch_and_or_not.py`
- Purpose: Generates algebraic pass for inverse DeMorgan transforms to improve branch predicate folding opportunities.
- Important symbols/configuration: `cond_lowering`, generated pass name `ir3_nir_opt_branch_and_or_not`.
- Dependencies: `nir_algebraic` codegen tool.
- Integration role: Pre-backend canonicalization so branch forms better map to IR3 branch ops.
- Risks: Guarded with `is_only_used_by_if`; if that condition misses patterns, benefit is reduced.
- Study notes: This is codegen input, not runtime pass logic.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_imul.py`
- Purpose: Generates algebraic lowering for 32-bit `imul` and late `imul24+iadd -> imad24_ir3`.
- Important symbols/configuration: `imul_lowering`, generated pass `ir3_nir_lower_imul`.
- Dependencies: `nir_algebraic`.
- Integration role: Maps generic multiplication patterns toward IR3-friendly multiply-add forms.
- Risks: Late placement is intentional to avoid fighting constant folding.
- Study notes: Useful for understanding why multiply shapes change late in pipeline.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_lower_64b.c`
- Purpose: Legalizes unsupported/awkward 64-bit forms (undefs, global memory intrinsics, regs, some image ops).
- Important symbols/configuration: `ir3_nir_lower_64b_undef`, `_global`, `_regs`, `_image`; `nir_*_ir3` global intrinsics; R64 image format conversion to `R32G32`.
- Dependencies: NIR builder/intrinsics, IR3-specific intrinsics.
- Integration role: Ensures backend sees addressing/register forms it can encode.
- Risks: Type/format conversion correctness (especially image component semantics) is delicate.
- Study notes: The register path (`lower_64b_reg`) is a clear example of explicit pack/unpack legalization.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_lower_driver_params_to_ubo.c`
- Purpose: Rewrites driver/system-value loads to accesses through driver-managed UBOs.
- Important symbols/configuration: `lower_driver_param_to_ubo()`, UBO loaders for primitive map/params/driver params, `ir3_get_driver_param_info()`.
- Dependencies: const state (mutable vs shared in binning), driver param mapping logic from `ir3_nir.c`.
- Integration role: Enables unified constant delivery path when `load_shader_consts_via_preamble` style workflows are active.
- Risks: Vertex-stage exception for SQE-patched values; wrong stage handling can break draw ID/base vertex semantics.
- Study notes: Track binning behavior: it must only read shared pre-established UBO metadata.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_lower_io_offsets.c`
- Purpose: Moves/normalizes offset math into NIR for SSBO/global IR3 intrinsics to improve optimization and legality.
- Important symbols/configuration: `ir3_nir_try_propagate_bit_shift()`, SSBO intrinsic remap (`*_ir3`), `lower_offset_for_global()`, `ir3_nir_max_imm_offset()`, `ir3_nir_allow_base_offset_wrap()`.
- Dependencies: IR3 compiler generation/features, NIR IO offset helpers.
- Integration role: Produces backend-ready offset units/shifts and exposes arithmetic for CSE/folding.
- Risks: Bit-shift propagation must preserve direction/range; offset unit quirks differ by bit-size and GPU generation.
- Study notes: This file encodes many hardware immediate-field limits used elsewhere (`nir_opt_offsets` callbacks).

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_lower_layer_id.c`
- Purpose: Lowers `load_layer_id` to an explicit `load_input` at the layer varying location.
- Important symbols/configuration: stateful `layer_location` discovery/assignment, `VARYING_SLOT_LAYER`.
- Dependencies: FS input metadata and existing layer input reads.
- Integration role: Harmonizes layer access with normal varying input path.
- Risks: Relies on consistent input slot bookkeeping (`shader->num_inputs`).
- Study notes: Straightforward replacement pass; useful reference for creating explicit IO loads.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_lower_load_barycentric_at_offset.c`
- Purpose: Lowers `load_barycentric_at_offset` to explicit derivative math.
- Important symbols/configuration: smooth vs non-smooth branches, `needs_coarse_quad_helper_invocations` flag.
- Dependencies: NIR derivative ops (`ddx/ddy`), barycentric intrinsics, FS stage.
- Integration role: Replaces higher-level interpolation intrinsic with hardware-compatible ALU sequence.
- Risks: Precision/semantic subtlety in smooth path (`center_w` note) and helper invocation requirements.
- Study notes: Good example of mathematically reconstructing interpolation semantics in NIR.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_lower_load_sample_pos.c`
- Purpose: Rewrites sample position loads to match hardware’s 0.0-centered coordinates.
- Important symbols/configuration: `load_sample_pos` -> `load_sample_pos_from_id` + `0.5` adjustment.
- Dependencies: FS intrinsics for sample ID/position.
- Integration role: Correctness shim before other position transforms.
- Risks: Pass-order sensitive (“needs to happen early”).
- Study notes: Minimal but critical coordinate convention fix.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_lower_push_consts_to_preamble.c`
- Purpose: Emits preamble copy from push constants to uniform/const space.
- Important symbols/configuration: `nir_copy_push_const_to_uniform_ir3`, offset from `IR3_CONST_ALLOC_PUSH_CONSTS`.
- Dependencies: preamble function, const allocation metadata.
- Integration role: Materializes push-constant data for later `load_const_ir3` consumers.
- Risks: Depends on precomputed base/range correctness.
- Study notes: Small pass; mostly wiring between allocation state and copy intrinsic.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_lower_shading_rate.c`
- Purpose: Converts shading-rate encodings between HW and Vulkan conventions using LUTs.
- Important symbols/configuration: `create_lut()`, fragment load lowering, primitive store lowering, LUTs from `freedreno_vrs.h`.
- Dependencies: NIR local arrays/deref ops; VRS LUT tables.
- Integration role: API/ABI compatibility shim for VRS semantics.
- Risks: LUT correctness is single point of truth; local LUT creation may add temporary overhead but should optimize.
- Study notes: Clear bidirectional mapping: FS load (HW->VK), VS/GS store (VK->HW).

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_lower_tess.c`
- Purpose: Major tessellation/GS IO lowering: converts abstract per-vertex/per-patch IO to explicit shared/global memory addressing and rewrites GS emission model.
- Important symbols/configuration: primitive-map machinery (`shader_io_get_unique_index`, `build_primitive_map`), explicit IO transforms (`ir3_nir_lower_to_explicit_input/output`, `ir3_nir_lower_tess_ctrl/eval`, `ir3_nir_lower_gs`), stream-lowering for mixed GS streams.
- Dependencies: stage headers (`load_tcs_header_ir3`, `load_gs_header_ir3`), global/shared IR3 load/store intrinsics, topology and multiview metadata.
- Integration role: Fundamental stage-linking and payload layout logic across VS/TCS/TES/GS.
- Risks: High complexity and stage-specific assumptions; alignment quirks (e.g., 64-byte TCS output alignment) are hardware-sensitive; mixed-stream cloning can inflate CFG.
- Study notes: Study by stage path separately; primitive-map conventions are central to understanding cross-stage offsets.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_lower_tex_prefetch.c`
- Purpose: Detects pre-dispatchable FS texture ops and retags them as `tex_prefetch`.
- Important symbols/configuration: coordinate provenance check (`ir3_nir_coord_offset`), candidate tracking by barycentric mode, single-mode selection policy.
- Dependencies: NIR texture instruction structure, bindless descriptor checks, barycentric system values.
- Integration role: Frontloads safe texture fetches for latency hiding.
- Risks: Strict eligibility filters; only outer-most entry block considered; mixed bary modes reduce hit rate.
- Study notes: Prefetch usefulness depends on coordinate form simplicity and descriptor encodability limits.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_move_varying_inputs.c`
- Purpose: Hoists varying input loads (and dependencies) to start block so `(ei)` handling is uniform and early.
- Important symbols/configuration: recursive precondition check (`nir_intrinsic_can_reorder`), recursive move of def-use chains.
- Dependencies: FS NIR CFG/instruction kinds.
- Integration role: Backend scheduling aid for varying lifetime/end-input behavior.
- Risks: All-or-nothing precondition; any non-movable dependency disables pass entirely.
- Study notes: Conservative correctness-first transform; useful for understanding why some shaders skip input hoisting.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_opt_preamble.c`
- Purpose: Implements preamble optimization strategy, rematerialization helpers, descriptor prefetching in preamble, and final lowering/inlining of preamble storage ops.
- Important symbols/configuration: cost model (`instr_cost`, `rewrite_cost`), rematerialization (`ir3_def_is_rematerializable_for_preamble`, `ir3_rematerialize_def_for_preamble`), descriptor prefetch pass, `ir3_nir_lower_preamble`.
- Dependencies: generic NIR preamble pass, dominance metadata, IR3 const allocation and bindless intrinsics.
- Integration role: Key performance subsystem for hoisting uniform/speculatable work and reducing main-shader latency.
- Risks: Cost heuristics are approximate; speculation safety assumptions may differ across APIs; preamble size budget caps impact behavior.
- Study notes: Separate mental model into three parts: choose/hoist, optionally prefetch descriptors, then materialize `load/store_preamble` into const file accesses.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_trig.py`
- Purpose: Generates trig workaround algebraic pass to range-reduce `fsin/fcos`.
- Important symbols/configuration: generated pass `ir3_nir_apply_trig_workarounds`, uses `!fmad` to preserve precision intent.
- Dependencies: `nir_algebraic`.
- Integration role: Hardware/precision workaround applied late (also ensured in post-finalize run-once section).
- Risks: Numeric behavior sensitivity if reordered by other passes.
- Study notes: Simple generator; rationale is in comments.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_nir_triop_bitwise.py`
- Purpose: Generates triop bitwise combine patterns (`shrg_ir3`, `shlg_ir3`, `shrm_ir3`, `shlm_ir3`, `andg_ir3`).
- Important symbols/configuration: `is_only_used_by_*` guarded patterns, generated pass `ir3_nir_opt_triops_bitwise`.
- Dependencies: `nir_algebraic`.
- Integration role: Canonicalizes bit-manip chains into IR3-specific ternary bit ops.
- Risks: Benefit depends on exact use-shape matching.
- Study notes: Good map of source patterns that backend prefers for predicate/bit pipelines.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_opt_predicates.c`
- Purpose: IR3-level (post-NIR) optimization removing redundant predicate materialization chains and cloning predicate-capable producers.
- Important symbols/configuration: `is_gpr_to_predicate_mov()`, `resolve_predicate_def()`, `can_write_predicate()`, clone cache `predicate_clones`.
- Dependencies: IR3 instruction/register model, hardware predicate capabilities (`has_scalar_predicates`, `bitops_can_write_predicates`).
- Integration role: Cleans predicate write path before final backend optimization/DCE.
- Risks: Requires accurate opcode capability checks; relies on later DCE to remove now-dead cmps chains.
- Study notes: This is backend IR optimization, not NIR; complements NIR canonicalization passes that produce predicate-friendly patterns.

