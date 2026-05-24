# Research: sources/graphics/mesa/src/compiler/nir/nir_lower_view_index_to_device_index.c

Source group: `group-020866-e661dab5e699`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_tex_shadow.c`
- **Purpose:** Lowers shadow texture ops (`tex/txb/txl/txd` with `is_shadow`) into explicit compare logic, producing a regular non-shadow tex result.
- **Key symbols/config:** `nir_lower_tex_shadow_filter`, `nir_lower_tex_shadow_impl`, `sampler_state { compare_func[], tex_swizzles[], is_fixed_point_format }`, `strip_shadow_with_array`.
- **Dependencies/integration:** Uses NIR tex IR (`nir_tex_instr_*`), compare builder helper `nir_compare_func`, and rewrites sampler type/deref type from shadow sampler to non-shadow. Invoked via `nir_shader_lower_instructions`.
- **Risks/study notes:** Depends on correct sampler binding indexing and state array bounds; falls back to `COMPARE_FUNC_ALWAYS` if missing state. Projection and fixed-point clamp behavior can subtly affect visual results.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_texcoord_replace.c`
- **Purpose:** Early texcoord replacement pass for fragment shaders: conditionally replaces `TEX0..TEX7` input loads with point-coord (`PNTC` or system value).
- **Key symbols/config:** `coord_replace` bitmask, `point_coord_is_sysval`, `yinvert`, `get_io_index` for arrayed input indexing.
- **Dependencies/integration:** Operates on `load_deref` intrinsics; updates `shader->info.inputs_read` / `system_values_read`; uses `nir_bcsel` with per-texcoord bit test.
- **Risks/study notes:** Assumes deref chains are array-only below var; unsupported deref types are `UNREACHABLE`. Late optimizations are expected to fold emitted index arithmetic.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_texcoord_replace_late.c`
- **Purpose:** Later-stage variant of texcoord replacement targeting `load_input` / `load_interpolated_input`.
- **Key symbols/config:** `struct opts { coord_replace, point_coord_is_sysval }`, `pass` callback.
- **Dependencies/integration:** Requires constant IO offsets (`assert(nir_src_is_const)`), rewrites semantics to `VARYING_SLOT_PNTC` when not sysval, updates `inputs_read` mask before instruction pass.
- **Risks/study notes:** No indirect IO offset support by design; relies on prior lowering/simplification pipeline to guarantee constant offsets.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_two_sided_color.c`
- **Purpose:** Emulates two-sided color in FS by selecting front/back color using face orientation.
- **Key symbols/config:** `pass`, helper `load_input`, `face_sysval` toggle controlling `load_front_face` vs FACE varying.
- **Dependencies/integration:** Matches `COL0/COL1` loads and replaces with `bcsel(face, COLn, BFCn)`. Requires `shader->info.io_lowered`.
- **Risks/study notes:** Assumes correct backend provision of front-face info (sysval or varying); any mismatch causes front/back color inversion bugs.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_ubo_vec4.c`
- **Purpose:** Converts `load_ubo` (byte addressing) into `load_ubo_vec4` (vec4-indexed) with straddle handling.
- **Key symbols/config:** `nir_lower_ubo_vec4_lower`, `create_load`, alignment fields (`align_mul/align_offset`), fast-path/special-path/fallback path.
- **Dependencies/integration:** Uses NIR intrinsic metadata (`access`, `component`, alignment) and generates extra loads/selects for cross-vec4 cases.
- **Risks/study notes:** Correctness depends on careful alignment math; fallback path can increase instruction count significantly for packed/scalar layouts.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_undef_to_zero.c`
- **Purpose:** Replaces `undef` SSA defs with zero constants to avoid undefined behavior from buggy shaders/apps.
- **Key symbols/config:** `lower_undef_instr_to_zero`, `nir_imm_zero`, `nir_def_rewrite_uses`.
- **Dependencies/integration:** Intended right after `nir_opt_undef`; runs as generic instruction pass.
- **Risks/study notes:** Can inhibit optimizations if run too early/late; semantics become deterministic but may hide uninitialized-variable bugs.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_uniforms_to_ubo.c`
- **Purpose:** Remaps `load_uniform` to default UBO (binding 0), and shifts existing UBO bindings by +1 when needed.
- **Key symbols/config:** `nir_lower_uniforms_to_ubo_state { dword_packed, load_vec4 }`, handling of `first_ubo_is_default_ubo`.
- **Dependencies/integration:** Emits `load_ubo` or `load_ubo_vec4`, sets alignment/range metadata, updates UBO variables and creates synthetic `uniform_0` UBO interface.
- **Risks/study notes:** Packed-vs-vec4 mode must match driver/hardware expectations; binding/location shifts can break pipelines if descriptor layout assumptions drift.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_var_copies.c`
- **Purpose:** Lowers `copy_deref` into explicit load/store sequences, including wildcard array expansion.
- **Key symbols/config:** `emit_deref_copy_load_store`, `build_deref_to_next_wildcard`, `nir_lower_deref_copy_instr`.
- **Dependencies/integration:** Uses deref path walking and recursive wildcard iteration; preserves access qualifiers with `_with_access` variants.
- **Risks/study notes:** Wildcard expansion can explode code size for large arrays; assumes source/destination structures are shape-compatible.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_variable_initializers.c`
- **Purpose:** Lowers variable constant/pointer initializers into executable stores; includes helpers to zero/clear shared memory.
- **Key symbols/config:** `build_constant_load`, `lower_const_initializer`, `nir_zero_initialize_shared_memory`, `nir_clear_shared_memory`.
- **Dependencies/integration:** Works on selected variable modes; inserts stores in entrypoint/locals; uses barriers and loop constructs for workgroup memory initialization.
- **Risks/study notes:** Strong assumptions on `shared_size % chunk_size == 0`; shared-memory clear/zero logic is synchronization-sensitive.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_vars_to_ssa.c`
- **Purpose:** Major pass converting function-temp variable deref load/store/copy patterns into SSA with phi insertion.
- **Key symbols/config:** `deref_node` tree model, alias checks (`path_may_be_aliased`), copy lowering, `nir_phi_builder`, `rename_variables`.
- **Dependencies/integration:** Requires block/dominance metadata; handles indirect/wildcard/copy interactions conservatively; touches debug naming.
- **Risks/study notes:** Complex alias logic is correctness-critical. Handles OOB derefs by converting loads to `undef` / dropping stores. High maintenance surface.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_vec3_to_vec4.c`
- **Purpose:** Replaces vec3-typed storage paths with vec4 to satisfy backends preferring 4-wide vectors.
- **Key symbols/config:** `glsl_type_replace_vec3_with_vec4`, load/store widening plus trim/swizzle fixups.
- **Dependencies/integration:** Applies to selected variable modes across globals/locals and corresponding deref intrinsics.
- **Risks/study notes:** Copy handling checks dst/src mode symmetry. The `copy_deref` case assigns `src` from `intrin->src[0]` (same as dst), which looks suspicious and worth verification.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_vec_to_regs.c`
- **Purpose:** Lowers `vecN` ALU construction into partial `store_reg` writes + `load_reg` uses, with coalescing when possible.
- **Key symbols/config:** `insert_store`, `try_coalesce`, `has_replicated_dest`, optional writemask filter callback.
- **Dependencies/integration:** Uses register intrinsics and ALU reswizzling; integrates with backend constraints via callback.
- **Risks/study notes:** Registerization may increase pressure; coalescing logic is delicate around swizzles/use-dominance but reduces move overhead when it succeeds.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_view_index_to_device_index.c`
- **Purpose:** Rewrites system-value variable location `VIEW_INDEX` to `DEVICE_INDEX`.
- **Key symbols/config:** Single pass over `nir_var_system_value` variables; preserves all metadata.
- **Dependencies/integration:** Variable-level rewrite only (no instruction transform).
- **Risks/study notes:** Comment hints uncertainty about multiple variables; behavior currently rewrites all matches.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_viewport_transform.c`
- **Purpose:** Lowers writes to `gl_Position` into screen-space (viewport transformed) coordinates for hardware expecting transformed position output.
- **Key symbols/config:** `MAX_W_RECIP_ABS` clamp, handling of `store_deref/store_output/store_per_view_output`.
- **Dependencies/integration:** Loads viewport scale/offset sysvals; rewrites position source in VS/GS/TES passes before lower_vars/lower_io.
- **Risks/study notes:** W reciprocal clamping is precision/safety tradeoff; ordering constraints are strict to avoid exposing transformed position to user code.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_workgroup_size.c`
- **Purpose:** Large compute-stage transform that emulates larger logical workgroups on smaller real workgroups via predicated duplication of control flow.
- **Key symbols/config:** `nlwgs_state`, per-logical-subgroup remap/predicate state, CF extraction/reinsertion, barrier-aware splitting, loop/if augmentation, sysval remapping.
- **Dependencies/integration:** Requires prior lowering (`nir_lower_compute_system_values`, convert from SSA), then repairs SSA and lowers regs back; adjusts shader workgroup size metadata.
- **Risks/study notes:** Very high complexity and CF sensitivity. Explicitly unsupported variable workgroup sizes (`abort`). Barrier/jump semantics are correctness-critical and hard to validate.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_wpos_center.c`
- **Purpose:** Adjusts `gl_FragCoord` by sample position/center to enforce Vulkan-style half-integer center behavior.
- **Key symbols/config:** Matches `load_frag_coord`, adds `load_sample_pos_or_center` padded to vec4.
- **Dependencies/integration:** FS-only; expected before `nir_lower_io`.
- **Risks/study notes:** Narrow-scope pass; if combined with broader coord transforms, pass ordering determines final coordinate semantics.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_wpos_ytransform.c`
- **Purpose:** General FS coord-origin/pixel-center correction pass for `FragCoord`, derivatives, barycentric offsets, and sample position.
- **Key symbols/config:** `nir_lower_wpos_ytransform_options`, lazily-created `gl_FbWposYTransform` state uniform, `emit_wpos_adjustment`, `lower_ddy`.
- **Dependencies/integration:** Requires `io_lowered`; transforms multiple intrinsics and system-value deref loads consistently.
- **Risks/study notes:** Option matrix (origin + pixel-center + FBO inversion) is subtle; errors typically show as Y flip/half-pixel and derivative artifacts.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_wrmasks.c`
- **Purpose:** Splits memory stores with non-contiguous writemasks into contiguous chunk stores plus offset adjustments.
- **Key symbols/config:** Targets `store_ssbo/shared/global/scratch`; loops over contiguous writemask runs.
- **Dependencies/integration:** Uses `nir_add_io_offset`, preserves alignment metadata where available.
- **Risks/study notes:** Deprecated relative to `nir_lower_mem_access_bit_sizes`; can increase instruction count and should not be used in newer driver flows when broader pass is available.

### `sources/graphics/mesa/src/compiler/nir/nir_metadata.c`
- **Purpose:** Central metadata lifecycle management (require, preserve/invalidate, debug validation hooks).
- **Key symbols/config:** `nir_metadata_require`, `nir_progress`, `nir_metadata_invalidate`, debug helpers (`set/check_validation_flag`).
- **Dependencies/integration:** Invokes block/instr indexing, dominance, liveness, divergence, loop analysis as needed; handles loop-analysis varargs options.
- **Risks/study notes:** Passes must call `nir_progress` correctly or metadata becomes stale. Frees large liveness structures eagerly when invalidated to reduce memory use.

### `sources/graphics/mesa/src/compiler/nir/nir_mod_analysis.c`
- **Purpose:** Static analysis for `val % div` (power-of-two divisors), used to reason about alignment/modulo properties.
- **Key symbols/config:** `nir_mod_analysis`, recursive handling of const, `iadd`, `ishl`, `ishr`, `imul` variants.
- **Dependencies/integration:** Relies on scalar extraction from ALU defs; expects `div` power-of-two.
- **Risks/study notes:** Conservative by design (returns false often), especially with negatives/unknown ops; correctness more important than coverage.

### `sources/graphics/mesa/src/compiler/nir/nir_move_output_stores_to_end.c`
- **Purpose:** Moves trivially movable `store_output` instructions to shader end (vertex/tess-eval), with position forced last.
- **Key symbols/config:** `output_stores_state` tracks per-slot single vs multiple writes; only top-level-block stores are considered.
- **Dependencies/integration:** Gather pass + reinsertion at `nir_after_impl`; uses `nir_progress` for metadata.
- **Risks/study notes:** Intentionally skips components written multiple times. Assumes no hazards from reordering selected stores; only safe subset is moved.

### `sources/graphics/mesa/src/compiler/nir/nir_move_vec_src_uses_to_dest.c`
- **Purpose:** “Inverse copy-prop” for vec ops: rewrites downstream ALU users to read vec destination channels instead of original scalar sources.
- **Key symbols/config:** Dominance check `ssa_def_dominates_instr`, block walker `move_vec_src_uses_to_dest_block`, optional `skip_const_srcs`.
- **Dependencies/integration:** Requires dominance and instruction indices; ALU-only use rewriting.
- **Risks/study notes:** Adds dependencies intentionally to help vec4 backends coalesce moves. Contains an early `return false` path in a per-instr loop for a store-output special case, worth re-checking for unintended short-circuit behavior.

### `sources/graphics/mesa/src/compiler/nir/nir_normalize_cubemap_coords.c`
- **Purpose:** Normalizes cubemap texture coordinates so max-abs xyz component is ±1, handling projector first.
- **Key symbols/config:** `normalize_cubemap_coords`, use of `nir_fmax_abs_vec_comp`, projector steal/removal.
- **Dependencies/integration:** Tex pass for `GLSL_SAMPLER_DIM_CUBE`; preserves array layer component when coord has 4 components.
- **Risks/study notes:** Correct projector ordering is critical; wrong order yields incorrect sampling direction.

### `sources/graphics/mesa/src/compiler/nir/nir_normalize_sin_cos.c`
- **Purpose:** Rewrites `fsin/fcos` to normalized-argument versions (`*_normalized_2_pi`) by scaling input by `1/(2π)`.
- **Key symbols/config:** `normalize_sin_cos`, constant `0.15915493667125702`, preserves `fp_math_ctrl`.
- **Dependencies/integration:** ALU pass over scalar/vector sin/cos defs using builder helpers.
- **Risks/study notes:** Numeric behavior can differ slightly from backend native sin/cos paths; intended to align argument range and potentially improve consistency/perf depending on backend lowering.

