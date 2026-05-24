# Research: sources/graphics/mesa/src/compiler/nir/nir_lower_clamp_color_outputs.c

Source group: `group-020861-3cbb9c23ad6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/nir/nir_loop_analyze.c`
- **Purpose:** Computes `nir_loop_info` for each loop: induction vars, terminators, trip-count estimates, and unroll heuristics/cost.
- **Important symbols/config:** `loop_info_state`, `compute_induction_information`, `find_loop_terminators`, `find_trip_count`, `instr_cost`, `guess_loop_limit`, `nir_loop_analyze_impl`; uses compiler options like `max_unroll_iterations`, `lower_*64`, `max_samples`, and caller-provided `indirect_mask` / `force_unroll_sampler_indirect`.
- **Dependencies:** `nir.h`, `nir_constant_expressions.h`, `nir_search_helpers.h`, hash tables/ralloc; relies on block indices metadata and NIR scalar/chase helpers.
- **Integration role:** Feeds later loop unroll/optimization decisions (`force_unroll`, `exact_trip_count_known`, `max_trip_count`, `instr_cost`, `has_soft_fp64`, etc.).
- **Risks:** Heuristic trip counts can be conservative/unknown; complex control-flow quickly disables exact analysis; pass-flags are reused for foldability hints (sensitive to ordering/scope assumptions).
- **Study notes:** Key logic split is “structural loop validity” -> “induction detection” -> “trip count solving (exact/guessed)” -> “unroll pressure/benefit scoring”.

### `sources/graphics/mesa/src/compiler/nir/nir_loop_analyze.h`
- **Purpose:** Inline helpers to validate “trivial” loop `if` terminators and supported terminator-condition forms.
- **Important symbols/config:** `contains_other_jump`, `nir_is_trivial_loop_if`, `nir_is_terminator_condition_with_two_inputs`, `nir_is_supported_terminator_condition`.
- **Dependencies:** Core NIR CF/instruction utilities and `nir_scalar` ALU predicates.
- **Integration role:** Guardrail layer used by loop analysis to reject loops with unsupported jumps/conditions.
- **Risks:** Assumes dead CF cleanup guarantees jump placement; unsupported CF shapes are intentionally excluded.
- **Study notes:** This file defines admissible loop-terminator patterns; it effectively bounds what `nir_loop_analyze.c` can reason about.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_alpha.c`
- **Purpose:** Lowers alpha-to-coverage and alpha-to-one behavior into explicit NIR operations.
- **Important symbols/config:** `alpha_to_coverage`, `nir_lower_alpha_to_coverage(shader, has_intrinsic, dyn_enable)`, `nir_lower_alpha_to_one`; handles RT0 alpha sourcing and optional dynamic enable.
- **Dependencies:** `nir_builder`, fragment output store intrinsics, optional `nir_alpha_to_coverage` intrinsic.
- **Integration role:** Converts fixed-function blend-like behavior into shader-side sample-mask/discard and output rewrite.
- **Risks:** Requires expected store layout (last block assumptions from prior IO lowering); undefined alpha cases intentionally no-op.
- **Study notes:** Fallback A2C path uses a deterministic 16-bit dithering mask plus pixel-based rotation.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_alu.c`
- **Purpose:** Lowers selected ALU ops when backend options request emulation/normalization.
- **Important symbols/config:** `lower_alu_instr`, `nir_lower_alu`; options: `lower_bitfield_reverse`, `lower_bit_count`, `lower_mul_high`, `lower_fminmax_signed_zero`.
- **Dependencies:** `nir_builder`, `nir_shader_alu_pass`, opcode metadata.
- **Integration role:** Canonical “misc ALU lowering” pass before backend codegen.
- **Risks:** Expansion can increase instruction count; signed-zero-preserving `fmin/fmax` correctness depends on careful math-control handling.
- **Study notes:** Implements bit hacks and high-mul decomposition; keeps pass idempotent for fmin/fmax lowering path.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_alu_width.c`
- **Purpose:** Scalarizes/splits vector ALU ops to target vector width (or full scalar), including specialized lowering for reductions/dot/pack-unpack cases.
- **Important symbols/config:** `nir_lower_alu_width`, `nir_lower_alu_to_scalar`, callback-driven width policy; helpers `lower_reduction`, `lower_fdot`, `lower_bfdot_to_bfdot2_bfadd`.
- **Dependencies:** `nir_builder`, opcode metadata, shader options (pack/unpack and bfloat16 capabilities).
- **Integration role:** Adapts IR width to hardware/backend constraints and optimization preferences.
- **Risks:** Swizzle-boundary constraints are subtle; scalarization may trade SIMD efficiency for legality.
- **Study notes:** Contains both generic width splitting and many op-specific legality/quality exceptions.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_amul.c`
- **Purpose:** Rewrites `amul` to `imul` vs `imul24` based on address-range safety for memory offsets.
- **Important symbols/config:** `nir_lower_amul(shader, type_size)`, `lower_large_src`, large UBO/SSBO tracking (`large_ubos`, `large_ssbos`, `has_large_*`), two-pass strategy.
- **Dependencies:** shader variable metadata, intrinsic offset conventions, pass flags for recursion marking.
- **Integration role:** Ensures multiply width/semantics are safe for address computations while preserving `imul24` where profitable.
- **Risks:** Conservative assumptions for unknown sizes/indices; depends on accurate `type_size` callback and variable binding metadata.
- **Study notes:** Intentional two-phase rewrite handles shared CSE’d expressions used by both large and small buffers.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_array_deref_of_vec.c`
- **Purpose:** Lowers vector element array derefs into vector load + extract and masked stores.
- **Important symbols/config:** `nir_lower_array_deref_of_vec(_impl)`, options flags for direct/indirect load/store lowering, optional variable `filter`.
- **Dependencies:** `nir_builder`, deref intrinsics, helper builders for masked writes/extracts.
- **Integration role:** Removes backend-unfriendly array-of-vector deref forms for selected variable modes.
- **Risks:** Indirect store lowering can invalidate metadata (`nir_metadata_none` path); must run after `copy_deref` lowering.
- **Study notes:** Conservative mode checks avoid touching mixed-mode derefs.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_atomics.c`
- **Purpose:** Emulates unsupported atomic arithmetic via load + CAS loop (`cmpxchg` retry).
- **Important symbols/config:** `build_atomic`, `lower_atomics`, `nir_lower_atomics(shader, supported_cb)`; supports ssbo/shared/global/bindless image atomic families.
- **Dependencies:** `nir_builder`, atomic intrinsic APIs, `nir_atomic_op_to_alu`.
- **Integration role:** Portability path when hardware supports cmpxchg but not full atomic op set.
- **Risks:** Potential performance contention due to retry loops; memory ordering/coherency flags must be correct per storage class.
- **Study notes:** Explicitly excludes direct lowering for already-supported ops and xchg/cmpxchg primitives.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_atomics_to_ssbo.c`
- **Purpose:** Remaps GLSL atomic counters to SSBO operations and updates variable/interface metadata.
- **Important symbols/config:** `lower_instr`, `nir_lower_atomics_to_ssbo(shader, offset_align_state)`, `deref_offset_var`, `is_atomic_uint`.
- **Dependencies:** `nir_builder`, atomic counter intrinsics, SSBO atomic/load intrinsics, shader variable lists.
- **Integration role:** Eliminates atomic-counter abstraction for drivers preferring SSBO-based implementation.
- **Risks:** Correctness depends on binding/index remap and optional offset state variable usage; pre/post-decrement semantics need return-value adjustment.
- **Study notes:** Also rewrites uniform `atomic_uint` declarations into SSBO interface blocks and resets `num_abos`.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_bit_size.c`
- **Purpose:** Lowers selected ops/intrinsics/phis to a larger supported bit-size, then converts results back.
- **Important symbols/config:** `nir_lower_bit_size(shader, callback, data)`, `lower_alu_instr`, `lower_intrinsic_instr`, `lower_phi_instr`, plus `nir_lower_64bit_phis`.
- **Dependencies:** callback policy from backend, opcode/intrinsic metadata, conversion helpers, constant folding path.
- **Integration role:** Hardware capability bridge for unsupported narrow/wide forms and subgroup/reduction bit-size mismatches.
- **Risks:** Conversion correctness around shifts/saturation/high-mul/exclusive scan identities is delicate; metadata/control-flow assumptions matter.
- **Study notes:** Includes optimization to skip redundant upcast/downcast chains (`before_conversion`).

### `sources/graphics/mesa/src/compiler/nir/nir_lower_bitmap.c`
- **Purpose:** Implements `glBitmap` behavior via fragment-texture lookup and conditional discard.
- **Important symbols/config:** `nir_lower_bitmap(shader, options)`, hidden uniform sampler creation, `swizzle_xxxx` format handling.
- **Dependencies:** fragment-stage barycentric/input loads, texture op building, discard.
- **Integration role:** Replaces legacy fixed-function bitmap path with shader logic.
- **Risks:** Assumes IO lowered and expected TEX0 usage; format-channel interpretation must match runtime texture swizzle setup.
- **Study notes:** Uses inverse bitmap convention (discard when sampled channel != 0).

### `sources/graphics/mesa/src/compiler/nir/nir_lower_blend.c`
- **Purpose:** Software-lowers blending/writeout (standard, logicop, advanced blend equations) onto shader math + framebuffer fetch.
- **Important symbols/config:** `nir_lower_blend`, `nir_color_blend`, `nir_color_logicop`, `nir_blend_advanced`, `nir_color_mask`; driven by `nir_lower_blend_options` per RT.
- **Dependencies:** blend/format util libs, NIR format conversion helpers, advanced blend helper library, IO store/load intrinsics.
- **Integration role:** Critical path for GPUs/pipelines lacking full fixed-function blend or needing shader-based blend variants.
- **Risks:** High complexity and format-sensitive corner cases (sRGB/float logicop behavior, premultiplied handling, dual-source tracking, colormask/order); potential perf cost due to fbfetch and extra ALU.
- **Study notes:** Pass first consumes dual-source stores, then rewrites color stores at block end with prioritized logicop -> advanced -> standard blend flow.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_blend.h`
- **Purpose:** Declares blend-lowering configuration structs and public APIs.
- **Important symbols/config:** `nir_lower_blend_channel`, `nir_lower_blend_rt`, `nir_lower_blend_options`; APIs `nir_color_logicop`, `nir_color_blend`, `nir_color_mask`, `nir_lower_blend`.
- **Dependencies:** `util/blend.h`, `u_formats.h`, NIR defines.
- **Integration role:** Contract boundary between pipeline state setup and blend lowering implementation.
- **Risks:** Misconfigured per-RT format/factors/masks directly changes generated shader semantics.
- **Study notes:** Encodes both classic blend state and advanced blend parameters (premultiplied/overlap/mode).

### `sources/graphics/mesa/src/compiler/nir/nir_lower_bool_to_float.c`
- **Purpose:** Removes 1-bit bool SSA by representing booleans as 32-bit float-like values and remapping boolean ops.
- **Important symbols/config:** `nir_lower_bool_to_float(shader, has_fcsel_ne)`, `lower_alu_instr`, tex/load_const/intrinsic rewrites; optional `has_fused_comp_and_csel`.
- **Dependencies:** `nir_builder`, opcode mapping rules, pass over all instruction defs.
- **Integration role:** Compatibility path for targets lacking native 1-bit booleans and/or needing float-based condition machinery.
- **Risks:** Semantics rely on encoded 0/1 float conventions; bcsel lowering path varies by backend capabilities.
- **Study notes:** Rewrites comparisons to scalar int/seq/sne style ops and updates `fp_math_ctrl` validity.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_bool_to_int32.c`
- **Purpose:** Removes 1-bit bool SSA by mapping to 32-bit integer boolean conventions.
- **Important symbols/config:** `nir_lower_bool_to_int32`, `lower_alu_instr`, parameter bit-size rewrite for function params.
- **Dependencies:** NIR opcode variants with explicit `32` boolean outputs (`feq32`, `b32csel`, etc.).
- **Integration role:** Preferred bool lowering path for integer-boolean backends.
- **Risks:** Requires full opcode remap coverage; assumes mutation order preserves already-lowered boolean sources for b2b32/b2b1 paths.
- **Study notes:** Also adjusts bool tex dest types and bool load constants to `NIR_TRUE`/`NIR_FALSE` u32.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_calls_to_builtins.c`
- **Purpose:** Lowers call instructions to `nir_*` pseudo-builtins into concrete ALU/intrinsic instructions.
- **Important symbols/config:** `nir_lower_calls_to_builtins`, `lower_builtin_alu`, `lower_builtin_intr`; name parsing supports IA64-style mangling and strips `__suffix`.
- **Dependencies:** NIR op/intrinsic tables (`nir_op_infos`, `nir_intrinsic_infos`), call instruction form with parameter conventions.
- **Integration role:** Enables internal shader languages (notably internal CL workflows) to target NIR builder-like operations through function calls.
- **Risks:** Once call is removed, unknown name is fatal (`UNREACHABLE`); strict parameter count/order contract.
- **Study notes:** Dynamically reconstructs instruction from function name and signature, including intrinsic indices.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_cl_images.c`
- **Purpose:** OpenCL-oriented image/sampler lowering: assigns driver locations/bindings, lowers derefs to indices/offsets, normalizes image intrinsics.
- **Important symbols/config:** `nir_lower_cl_images(shader, lower_image_derefs, lower_sampler_derefs)`, `nir_dedup_inline_samplers`, inline sampler dedup helpers.
- **Dependencies:** NIR variable metadata, texture/intrinsic rewriting helpers, shader info bitsets for images/textures/samplers.
- **Integration role:** Bridges CL frontend object model to backend-friendly explicit resource indexing and usage masks.
- **Risks:** Assumes variable ordering/location invariants; mixed lowering flags can leave partial deref forms; correctness sensitive to 32-bit offset casts.
- **Study notes:** Handles CL-depth image load scalarization and strips/compacts tex sources when replacing deref sources.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_clamp_color_outputs.c`
- **Purpose:** Saturates color outputs (`fsat`) at store time for relevant stage/location outputs.
- **Important symbols/config:** `nir_lower_clamp_color_outputs`, `is_color_output`, `lower_intrinsic`.
- **Dependencies:** lowered IO intrinsics (`store_output`, `store_per_view_output`) and stage/location enums.
- **Integration role:** Enforces clamped color semantics in shader for APIs/states requiring it.
- **Risks:** Requires `shader->info.io_lowered`; clamping all matched outputs may be overkill if upstream state tracking is wrong.
- **Study notes:** Stage-dependent location filter is explicit (VS/GS/TES color varyings and FS color outputs).

### `sources/graphics/mesa/src/compiler/nir/nir_lower_clip.c`
- **Purpose:** User clip-plane lowering across VS/GS/FS: generate clip distances from clip vertex/position; in FS optionally discard by interpolated clip distance.
- **Important symbols/config:** `nir_lower_clip_vs`, `nir_lower_clip_gs`, `nir_lower_clip_fs`; helpers for creating clipdist vars, loading/storing compact arrays, and UCP state-token loading.
- **Dependencies:** NIR IO model (var or lowered intrinsics), stage-specific emit/store behavior, shader info fields (`clip_distance_array_size`, inputs/outputs_written).
- **Integration role:** Replaces fixed-function/user-clip behavior with explicit IR-compatible calculations and kills.
- **Risks:** Strong assumptions about CFG/end-block for VS insertion and GS emit flow; dual paths (`io_lowered` vs variable IO, compact arrays) are easy to misconfigure.
- **Study notes:** Central state struct (`lower_clip_state`) coordinates per-stage behavior and supports optional state-token sourced clip planes.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_clip_disable.c`
- **Purpose:** Rewrites `gl_ClipDistance` stores to zero for disabled clip planes.
- **Important symbols/config:** `nir_lower_clip_disable(shader, clip_plane_enable)`, `lower_clip_plane_store_io`.
- **Dependencies:** lowered IO store intrinsics and clip-distance store semantics (location/component/writemask/offset).
- **Integration role:** Vulkan/driver path to enforce runtime disabled clip planes without fixed-function toggles.
- **Risks:** Requires accurate enabled-plane mask and `io_lowered`; dynamic offset handling is more complex and branchy.
- **Study notes:** Early-exits when all planes written are enabled; otherwise patches each written component.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_clip_halfz.c`
- **Purpose:** Converts clip-space Z convention (full-Z to half-Z) on position output; includes dynamic-coefficient variant.
- **Important symbols/config:** `nir_lower_clip_halfz`, `nir_lower_clip_halfz_dynamic`; rewrites `VARYING_SLOT_POS.z`.
- **Dependencies:** stage checks (VS/GS/TES), store_deref/store_output variants, optional `nir_load_clip_z_coeff`.
- **Integration role:** Adapts NDC depth convention to backend/API expectations.
- **Risks:** Must run in compatible stage/IO form; assumes non-scalarized output component layout in dynamic path.
- **Study notes:** Static form computes `(z + w) * 0.5`; dynamic form does lerp-like `z + c*(w - z)` via FMA chain.

