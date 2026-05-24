# Research: sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_rt_intrinsics_pre_trace.c

Source group: `group-021479-16f805845f2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_ray_queries.c`
- **Purpose**: Lowers SPIR-V ray query opaque variables/intrinsics into explicit Intel RT memory operations, including query state management and proceed/commit/load semantics.
- **Important symbols/config**:
  - `struct lowering_state`, `struct brw_ray_query`, `need_spill_fill()`.
  - `get_ray_query_shadow_addr()` computes per-query shadow/hw stack addresses with lane-group handling.
  - `update_trace_ctrl_level()` packs control + BVH level into 16-bit state.
  - Handles intrinsics: `rq_initialize/proceed/confirm_intersection/generate_intersection/terminate/load`.
  - Uses `devinfo->ver` indirectly via RT helpers and stack sizing.
- **Dependencies/integration role**:
  - Heavy use of `brw_nir_rt_builder.h` helpers (`brw_nir_rt_*`, `nir_trace_ray_intel`).
  - Runs as a NIR lowering pass before dead deref/var cleanup.
- **Risks**:
  - Address math bugs (array deref offsets, SIMD32 lane split) can corrupt query state.
  - Control-level packing/unpacking correctness is critical for hardware trace progression.
  - Uses `UNREACHABLE` on unexpected derefs/intrinsics; malformed IR will hard-fail.
- **Study notes**:
  - Trace one full `rq_proceed` path: mark-done -> fill -> trace -> spill -> update control.
  - Compare single-query (no spill/fill) vs multi-query behavior.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_rt_intrinsics.c`
- **Purpose**: Replaces generic RT system-value intrinsics with explicit loads from RT globals, MemRay, MemHit, BVH leaves, and stack structures.
- **Important symbols/config**:
  - `build_leaf_is_procedural()` stage-dependent procedural/triangle decision.
  - `lower_rt_intrinsics_impl()` handles many `nir_intrinsic_load_*` and RT stack intrinsics (`rt_resume`, `btd_stack_push_intel`).
  - Asserts around `load_shader_record_ptr` in resume shaders.
- **Dependencies/integration role**:
  - Depends on `brw_nir_rt_load_globals`, `brw_nir_rt_load_mem_{ray,hit}`, BVH leaf loaders.
  - Key mid-pipeline RT lowering; keeps optimization opportunities in NIR rather than backend-only lowering.
- **Risks**:
  - Stage-specific semantics (closest-hit vs miss vs intersection) are easy to regress.
  - Resume stack offset updates must match call-stack protocol exactly.
- **Study notes**:
  - Map each intrinsic to its memory source (globals vs MemHit vs BVH node).
  - Verify handling differences for `devinfo->ver >= 30` in underlying helpers.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_rt_intrinsics_pre_trace.c`
- **Purpose**: Hoists selected RT memory-reading intrinsics before trace-ray calls to avoid recursive trace overwriting read sources.
- **Important symbols/config**:
  - `add_intrinsics_to_set()` collects a fixed whitelist (world/object ray origin/direction, tmin/tmax, object_to_world, flags).
  - Uses dominance/LCA to move instructions safely.
  - Applies only to `MESA_SHADER_CLOSEST_HIT` and `MESA_SHADER_MISS`.
- **Dependencies/integration role**:
  - Intended to run **before** `nir_lower_shader_calls()`.
  - Uses NIR dominance metadata and set utilities.
- **Risks**:
  - Over-hoisting could increase register pressure.
  - Incorrect LCA placement could violate ordering if assumptions change.
- **Study notes**:
  - Review interaction with bindless shader calls and recursive tracing cases.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_sample_index_in_coord.c`
- **Purpose**: For multisampled image load/store intrinsics, inserts sample index into coordinate component 3.
- **Important symbols/config**:
  - Targets `{image,bindless_image}_{load,store}` with `GLSL_SAMPLER_DIM_MS`.
  - Rewrites `src[1]` using `nir_vector_insert_imm(..., sample_index, 3)`.
- **Dependencies/integration role**:
  - Small canonicalization pass before later image lowering.
- **Risks**:
  - Assumes coord/sample source layout expected by these intrinsics.
- **Study notes**:
  - Validate against sparse/load/store variants elsewhere to ensure no missing opcode family.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_shader_calls.c`
- **Purpose**: Lowers RT shader-call intrinsics (`trace_ray`, `execute_callable`), inserts return/retire behavior, and builds helper/null shaders.
- **Important symbols/config**:
  - `brw_nir_lower_shader_returns()` adds stage-specific tail actions.
  - `store_resume_addr()` writes resume BSR + payload pointer to callee scratch.
  - `lower_shader_trace_ray()` builds MemRay packet fields, SBT addresses, and emits `nir_trace_ray_intel`.
  - Handles Xe3+ (`devinfo->ver >= 30`) packet format differences.
- **Dependencies/integration role**:
  - Core call-stack protocol layer, tightly coupled to `brw_nir_rt_builder.h` stack helpers and RT globals intrinsics.
  - Produces NIR used by later intrinsic lowering.
- **Risks**:
  - Stack offset / call index mismatches break resume flow.
  - Bit-masking semantics (SPIR-V-defined low bits) are correctness-critical.
- **Study notes**:
  - Follow end-to-end: caller stores resume info -> trace/call spawn -> callee return path.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_storage_image.c`
- **Purpose**: Lowers typed storage image load/store format conversions when hardware/native typed behavior differs from API format semantics.
- **Important symbols/config**:
  - `convert_color_for_load()` / `convert_color_for_store()` handle pack/unpack, sign extension, UNORM/SNORM/float conversions.
  - Special-cases `R11G11B10_FLOAT`, `R64_PASSTHRU`.
  - Option-driven lowering via `brw_nir_lower_storage_image_opts`:
    - loads, stores, loads-without-format, 64-bit store control.
- **Dependencies/integration role**:
  - Uses ISL format metadata and NIR format-convert helpers.
  - Runs with `nir_lower_image` pre-pass and then intrinsic pass.
- **Risks**:
  - Format/channel bit-width mismatches can silently corrupt data.
  - Sparse-load lane handling (extra residency component) must remain intact.
- **Study notes**:
  - Build a matrix of tested formats vs lowered formats; include read/write symmetry checks.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_texel_address.c`
- **Purpose**: Computes byte addresses for texels (linear or tiled) for image texel-address intrinsics.
- **Important symbols/config**:
  - `adjust_coords()` normalizes coords to u/v/r shape.
  - `image_linear_address()` and `image_tiled_address()` implement pitch/qpitch and swizzle-based tile math.
  - `image_address()` chooses linear vs tiled based on runtime tile mode and tiling support.
- **Dependencies/integration role**:
  - Uses ISL tile info/swizzle coefficient APIs and surface params loaded from image handles.
  - Must run before deref lowering for certain intrinsic forms.
- **Risks**:
  - Bit-level swizzle errors cause incorrect memory addressing.
  - Dim/array coordinate packing mistakes for 1D/2DArray/3D are high-impact.
- **Study notes**:
  - Validate with format bpp variations and arrayed 2D tiling edge cases.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_lower_texture.c`
- **Purpose**: Pre-lowers texture/intrinsic ops to hardware-compatible forms and packs sampler payload fields (LOD/array index/offsets/header fields).
- **Important symbols/config**:
  - `pre_lower_tex_instr()` rewrites `txs`, `query_levels`, txb/tg4 bias cases.
  - `pre_lower_intrinsic_instr()` lowers SSBO/image size queries to `resinfo`.
  - Payload packers: `pack_lod_and_array_index`, `pack_lod_or_bias_and_offset`, `pack_offset_*`, `pack_header_offset`.
  - `brw_nir_texture_backend_opcode()` assigns backend sampler opcode.
  - `brw_nir_lower_mcs_fetch()` synthesizes MCS fetch for `txf_ms`/`samples_identical`.
- **Dependencies/integration role**:
  - Driven by `brw_sampler_payload_desc` and sampler opcode mapping.
  - Bridges frontend NIR texture model to Intel sampler message formats.
- **Risks**:
  - Bit packing rules vary by opcode/hardware generation; regressions are subtle.
  - Constant vs dynamic offset paths differ and can diverge behavior.
- **Study notes**:
  - Correlate each payload param enum with exact bit layout in comments/spec.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_opt_divergent_atomics.c`
- **Purpose**: Optimizes divergent atomics by subgroup-fusing identical-address lanes into one atomic when safe.
- **Important symbols/config**:
  - `supported_atomic_reduction()` whitelist.
  - `opt_divergent_atomic_single_message()` builds first-lane/fusing condition, inclusive-scan reduction, conditional cloned atomic.
  - Returning-value recovery only for `iadd` (reconstruct per-lane result).
  - Controlled by `brw_divergent_atomics_flags` for buffer/image scopes.
- **Dependencies/integration role**:
  - Requires divergence metadata and subgroup ops (`read_first_invocation`, `inclusive_scan`, etc.).
  - NIR intrinsic pass over SSBO/shared/global/image atomics.
- **Risks**:
  - Correctness depends on subgroup semantics and reduction op properties.
  - Result reconstruction is specialized; misuse on unsupported ops would miscompile.
- **Study notes**:
  - Verify with mixed-address subgroups and partially uniform patterns.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_opt_fsat.c`
- **Purpose**: Moves/synthesizes `fsat` closer to defining ALU ops across phi webs to enable backend saturate-destination propagation.
- **Important symbols/config**:
  - Worklist/set helpers (`collect_reaching_defs`, `verify_users`, `fixup_defs`).
  - Ensures all reachable uses are fsat/phi-only before rewrite.
  - Converts original `fsat` to `mov` after inserting upstream fsats.
- **Dependencies/integration role**:
  - NIR-level profitability/correctness prep for later backend `brw_opt_saturate_propagation`.
- **Risks**:
  - Phi-web traversal correctness and avoiding IF users is crucial.
  - Can affect register pressure/scheduling on large shaders (noted in file comment).
- **Study notes**:
  - Good candidate for targeted perf/regression A/B on large RT shaders.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_rt.c`
- **Purpose**: RT stage orchestration: lower RT IO/scratch, lower ray-walk intrinsics, and generate raygen trampoline shader.
- **Important symbols/config**:
  - `lower_rt_io_derefs()` remaps shader-call-data and hit-attribute derefs to explicit pointers.
  - `lower_rt_io_and_scratch()` applies explicit type lowering + explicit IO lowering to 64-bit global.
  - `lower_ray_walk_intrinsics()` lowers `ignore/accept/terminate_ray`.
  - Stage entrypoints: `brw_nir_lower_{raygen,any_hit,closest_hit,miss,callable,...}`.
  - `brw_nir_create_raygen_trampoline()` builds compute shader that spawns raygen BSRs.
- **Dependencies/integration role**:
  - Central RT NIR flow coordinator, depending on many `brw_nir_rt_builder` helpers and RT intrinsic pass.
- **Risks**:
  - Any mismatch in stack/payload pointer conventions breaks cross-shader communication.
  - Control-flow insertion with halts/jumps is sensitive to follow-up CFG cleanup assumptions.
- **Study notes**:
  - Trace lifecycle of payload pointer from caller scratch to deref-cast replacement.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_rt.h`
- **Purpose**: Public RT-NIR interface and shared constants for stack/callee layout.
- **Important symbols/config**:
  - Stack layout macros: `BRW_BTD_STACK_*`, alignment constants.
  - Declarations for all RT lowering passes and helper shader constructors.
  - Inline `brw_nir_build_vec3_mat_mult_col_major()` matrix-vector helper.
- **Dependencies/integration role**:
  - Contract header consumed across RT lowering/build files.
- **Risks**:
  - Constant/macro drift from implementation code would cause ABI/protocol breakage.
- **Study notes**:
  - Treat as API surface; validate call sites after changing macros.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_rt_builder.h`
- **Purpose**: Inline helper layer for RT memory structures, address computations, load/store utilities, and MemRay/MemHit/BVH encoding/decoding.
- **Important symbols/config**:
  - Core helpers: `brw_nir_rt_load/store`, stack/hotzone address builders, globals loader.
  - Data structs: `brw_nir_rt_globals_defs`, `brw_nir_rt_mem_hit_defs`, `brw_nir_rt_mem_ray_defs`, BVH leaf defs.
  - Major version split: many `devinfo->ver >= 30` layout differences (Xe3+).
  - Utility ops: `brw_nir_memcpy_global`, query done/init/commit/generate helpers.
- **Dependencies/integration role**:
  - Foundational utility header used by almost all RT lowering passes.
- **Risks**:
  - Bitfield/layout errors here fan out to all RT functionality.
  - Inline heavy logic increases chance of subtle duplicated assumptions.
- **Study notes**:
  - Build a side-by-side map of Xe<30 vs Xe>=30 field layouts to avoid mistakes.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_wa_18019110168.c`
- **Purpose**: Implements gfx12.5 WA for per-primitive data corruption when mesh shader also writes `gl_ClipDistance`.
- **Important symbols/config**:
  - Mesh-side conversion `mesh_convert_attrs_prim_to_vert()` remaps per-primitive outputs to flat per-vertex outputs and duplicates provoking vertices when needed.
  - Fragment-side conversion functions update derefs or do indirect payload remapping.
  - Uses compile params callbacks (`wa_18019110168_*`) for provoking vertex and remap table data.
- **Dependencies/integration role**:
  - Cross-stage workaround touching mesh output layout and fragment input interpretation.
  - Requires post-pass cleanup (`nir_opt_dce`, dead-var removal, split/lower var copies).
- **Risks**:
  - Varying-slot exhaustion or increased vertex output size can fail or corrupt behavior (explicitly documented).
  - Complex control/data transformations are high regression risk.
- **Study notes**:
  - Validate with heavy varying usage and large mesh output limits; inspect URB pressure.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_nir_workarounds.py`
- **Purpose**: Codegen script producing algebraic workaround passes for trig/sqrt quirks.
- **Important symbols/config**:
  - `TRIG_WORKAROUNDS`: scale `sin/cos` by `0.99997`.
  - `LIMIT_TRIG_INPUT_RANGE_WORKAROUND`: wrap input with `fmod(x, 2π)`.
  - `SQRT_WORKAROUND`: `sqrt(max(x, 1e-12))`.
  - Emits C via `nir_algebraic.AlgebraicPass(...).render()`.
- **Dependencies/integration role**:
  - Build-time generator; depends on `nir_algebraic` python module import path.
- **Risks**:
  - Workaround ordering/activation policy not shown here; over-application can alter numerics.
- **Study notes**:
  - Track generated C output and where each pass is enabled per platform.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt.cpp`
- **Purpose**: Main backend optimization pipeline orchestration for `brw_shader`.
- **Important symbols/config**:
  - `brw_optimize()` pass loop and phase checkpoints.
  - Macro `OPT(...)` wraps pass invocation, debug snapshots, validation.
  - Includes post-loop lowerings and architecture-conditional passes (`ver >= 30` send-gather transforms).
  - Additional utilities in file: zero-sample optimization, send splitting, halt cleanup, live-channel elimination, rounding-mode cleanup.
- **Dependencies/integration role**:
  - Central backend pass scheduler; coordinates analyses invalidation/updates.
- **Risks**:
  - Pass ordering dependencies are delicate; moving one pass can cascade perf/correctness changes.
  - Multiple “if progress then run more passes” regions can hide brittle assumptions.
- **Study notes**:
  - Start by understanding phase boundaries (`AFTER_OPT_LOOP`, early/middle/late lowering).

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_address_reg_load.cpp`
- **Purpose**: Peephole optimization folding `mov a0 <- vgrf(add(...))` into direct address-register ALU op.
- **Important symbols/config**:
  - `opt_address_reg_load_local()` scans for address-dst `MOV`, inspects defining instruction via def analysis.
  - Re-emits uniform scalar op to address register and removes MOV.
- **Dependencies/integration role**:
  - Backend pass using `brw_def_analysis`; run after descriptor lowering where address register use appears.
- **Risks**:
  - Must avoid ops with implicit address-register behavior or incompatible source counts.
- **Study notes**:
  - Inspect interaction with later copy-prop / instruction scheduling around `a0` hazards.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_algebraic.cpp`
- **Purpose**: Backend algebraic simplification + constant folding on BRW IR instructions.
- **Important symbols/config**:
  - Helpers for immediate decoding/encoding by type (`src_as_uint`, `src_as_float`, `brw_imm_for_type`).
  - `brw_opt_constant_fold_instruction()` handles many opcodes (`ADD`, `MUL`, `MAD`, `OR`, `SHL`, broadcast/shuffle, derivatives).
  - Additional algebraic rewrites (identity, commutation, cmod simplifications, CSEL cleanups).
- **Dependencies/integration role**:
  - Core iterative pass in optimization loop; feeds copy propagation/DCE/coalescing.
- **Risks**:
  - Type/precision corner cases (accumulator semantics, saturate + float/int behavior, NaN-sensitive transforms).
  - Platform-specific execution-size assumptions in broadcast/shuffle rewrites.
- **Study notes**:
  - High-value area for unit tests around integer width, saturate folding, and special op semantics.

