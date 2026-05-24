# Research: sources/graphics/mesa/src/compiler/nir/nir_separate_merged_clip_cull_io.c

Source group: `group-020875-ea2eb349a3cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_range_analysis.c`
- **Purpose:** Implements several NIR dataflow/range analyses: floating-point class inference, unsigned upper-bound inference, bits-used inference, and trailing-zero (LSB-zero) inference.
- **Important symbols/configuration:**  
  `analysis_state` + `perform_analysis` provide a generic non-recursive query engine with memoization; `nir_analyze_fp_class`, `nir_unsigned_upper_bound`, `nir_def_bits_used`, `nir_def_num_lsb_zero` are the public analysis entry points.  
  FP lattice is encoded via `fp_class_mask` and helpers like `fadd_fp_class`, `fmul_fp_class`, `frcp_fp_class`, `fsqrt_fp_class`.
- **Dependencies:** NIR SSA/deref/intrinsic APIs, Mesa hash/set utilities, `util_dynarray`, format metadata (`util_format_description`), shader option limits (`max_workgroup_*`, subgroup sizes).
- **Integration role:** Core analysis backend used by algebraic matching/conditions (via `nir_search_state`), overflow checks, and legality/profitability decisions in optimization/lowering passes.
- **Risks/edge cases:** Conservative approximations are common; several hard caps/heuristics (`search_phi_bcsel` limited to 64 sources, recursion depth in bit-usage analysis), special-case behavior for fp64 precision, denorm/rounding-mode assumptions, and overflow guards that intentionally return loose maxima.
- **Study notes:** Start from `perform_analysis` (shared engine), then track each query family (`process_fp_query`, `process_uub_query`, `ssa_def_bits_used`, `process_num_lsb_query`) to understand precision vs compile-time tradeoffs.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_range_analysis.h`
- **Purpose:** Public API/types for range analysis.
- **Important symbols/configuration:**  
  `nir_fp_analysis_state` cache container (`arr`, `bitset`, `size`, `max`), FP class bit enum (`FP_CLASS_*`), category macros (`FP_CLASS_ANY_*`), APIs: create/invalidate/free fp state and query functions.
- **Dependencies:** `nir_defines.h`, Mesa bitset/hash-table headers.
- **Integration role:** Shared contract between analysis implementation and consumers like algebraic search helpers.
- **Risks:** FP class model is intentionally coarse (12-bit mask), so callers must treat results as “possible classes”, not exact values.
- **Study notes:** Keep macro groupings in mind; many condition helpers rely on these exact masks.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_recompute_io_bases.c`
- **Purpose:** Recomputes IO intrinsic `base` values from IO semantics locations, removing holes and enforcing monotonic base assignment.
- **Important symbols/configuration:**  
  `nir_get_io_intrinsic` filters relevant load/store intrinsics by mode.  
  `nir_recompute_io_bases` gathers used slots into bitsets (`inputs`, `outputs`, `per_prim_inputs`, `color_inputs`, `dual_slot_inputs`, `dual_source_outputs`) then assigns new bases via prefix sums.
- **Dependencies:** NIR IO semantics, shader stage info, options (`nir_io_assign_color_input_bases_after_all_other_inputs`), varying slot constants.
- **Integration role:** Stabilizes/repairs IO base numbering after IO location-changing passes.
- **Risks:** Complex slot-count adjustments (`medium_precision`, compact IO, per-view expansion) can be easy to regress; stage-specific exceptions (FS color/per-primitive handling) are backend-sensitive.
- **Study notes:** Follow two-phase structure: “collect bitmasks” then “rewrite bases + num_inputs/num_outputs”.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_remove_dead_variables.c`
- **Purpose:** Removes dead NIR variables and then strips dead deref/store/copy instructions tied to removed vars.
- **Important symbols/configuration:**  
  `deref_used_for_not_store` distinguishes read/escape-like uses from pure writes.  
  `add_var_use_deref` marks live variables, with special handling for temps/shared aliasing.  
  `remove_dead_var_writes` deletes derefs/intrinsics whose parent mode became `0`.
- **Dependencies:** NIR deref/intrinsic iteration, Mesa pointer set.
- **Integration role:** Dead-variable cleanup pass used after transformations that leave unused locals/globals.
- **Risks:** Alias conservatism for shared/interface blocks; correctness depends on accurate use classification for deref trees.
- **Study notes:** Key design: variable removal is done by mode/list edits first; instruction cleanup is a second pass.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_remove_outputs.c`
- **Purpose:** Removes selected output writes, separately controlling varying outputs vs sysval outputs.
- **Important symbols/configuration:**  
  `nir_remove_outputs_state` (`next_stage`, `remove_varying`, `remove_sysval` bitmasks).  
  `try_remove_shader_output_write` checks store-output intrinsics and per-location bits, then calls `nir_remove_varying`/`nir_remove_sysval_output`.
- **Dependencies:** NIR output intrinsics + IO semantics; varying-slot bitmask conventions.
- **Integration role:** Pipeline specialization (e.g., depth-only paths) without fully disabling all outputs.
- **Risks:** Limited scope: excludes generic per-patch and dedicated 16-bit output slots; only handles locations up to `VARYING_SLOT_VAR31`.
- **Study notes:** FS-next-stage special rule forces some slots as sysval-only (layer/psiz/edge).

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_remove_tex_shadow.c`
- **Purpose:** Converts shadow texture ops to non-shadow ops for selected texture indices by removing comparator source and changing sampler type.
- **Important symbols/configuration:**  
  `strip_shadow` / `strip_shadow_with_array` produce non-shadow sampler types while preserving dimensionality/array wrapping.  
  `remove_tex_shadow` updates `tex->is_shadow`, removes `nir_tex_src_comparator`, mutates sampler var type, and fixes deref types shader-wide.
- **Dependencies:** GLSL sampler type helpers, NIR texture instruction/deref APIs.
- **Integration role:** Normalizes texture operations for backends/pipelines that cannot or should not use shadow form.
- **Risks:** Mutating sampler variable type is global; must match all uses. Texture index bitmask filtering is critical to avoid unintended rewrites.
- **Study notes:** Important two-part edit: instruction source rewrite + type-system consistency for deref chain.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_repair_ssa.c`
- **Purpose:** Repairs broken SSA dominance invariants by inserting phi/undef-equivalent repairs through `nir_phi_builder` and rewriting invalid uses.
- **Important symbols/configuration:**  
  `repair_ssa_def` validates each def against all uses (including if-conditions), creates per-def phi-builder value when needed, rewrites uses to block-local replacement defs.  
  Special-case deref users: wraps replacement in deref-cast to preserve deref metadata.
- **Dependencies:** Dominance metadata, block indices, phi builder APIs.
- **Integration role:** Post-transform safety pass when earlier lowering violates strict SSA form.
- **Risks:** Requires correct dominance metadata; deref cast insertion logic is subtle and easy to break for pointer semantics.
- **Study notes:** Read together with comments on intended use after return-lowering or other CFG-mutating passes.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_scale_fdiv.c`
- **Purpose:** Rewrites `fdiv` to reduce denorm-flush precision loss (notably OpenCL requirements).
- **Important symbols/configuration:**  
  For f16: up-convert to f32 divide, then down-convert.  
  For f32: conditionally scale both operands down (large) or up (small) before divide; uses threshold bit-pattern constants around normal/subnormal boundaries.
- **Dependencies:** NIR builder ALU helpers, float bit-cast constants from `u_math`.
- **Integration role:** Precision-correctness lowering pass before backend lowers divide into reciprocal/mul.
- **Risks:** Only handles 16/32-bit paths; scaling thresholds and finite/NaN behavior are delicate.
- **Study notes:** Verify interaction with later optimization passes that may fold/scalarize the inserted selects/muls.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_schedule.c`
- **Purpose:** Basic-block prepass instruction scheduler to balance latency hiding and register pressure using DDG-based heuristics.
- **Important symbols/configuration:**  
  Core structs: `nir_schedule_node`, `nir_schedule_scoreboard`, `nir_deps_state`.  
  Builds forward+reverse dependencies (SSA, regs, intrinsics, jumps, discard/shared barriers).  
  Heuristics: CSP (`nir_schedule_choose_instruction_csp`), CSR (`..._csr`), fallback (`..._fallback`), pressure threshold switching.  
  Tracks live pressure via `remaining_uses` + `live_values`.
- **Dependencies:** DAG utility, NIR def/use traversal, backend callbacks (`intrinsic_cb`, `instr_delay_cb`) and options.
- **Integration role:** Reorders instructions in-block to improve runtime behavior and avoid RA failures/spills.
- **Risks:** Heuristic quality is workload/backend dependent; dependency modeling is conservative in some places and incomplete in others (`if` uses noted as TODO). Register-pressure model is approximate.
- **Study notes:** Start with dependency construction (`calculate_forward_deps`/`reverse`) then scheduling loop (`nir_schedule_instructions`), then pressure accounting functions.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_schedule.h`
- **Purpose:** Public interface and backend hooks for NIR scheduler.
- **Important symbols/configuration:**  
  `nir_schedule_options` fields: shared-IO stage mask, pressure threshold, fallback mode, intrinsic dependency callback, instruction delay callback.  
  `nir_schedule_dependency` carries backend-specific dependency class + read/write type.
- **Dependencies:** NIR core types and intrinsic enums.
- **Integration role:** Backend tuning/control point for scheduling semantics and cost model.
- **Risks:** Bad callback policies can over-serialize or under-constrain scheduling.
- **Study notes:** Dependency classes are backend-defined; keep class IDs bounded and consistent.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_search.c`
- **Purpose:** Implements algebraic pattern matching/rewrite engine with DFA-like automaton acceleration.
- **Important symbols/configuration:**  
  `match_state` tracks variable bindings, commutative direction bits, fp control accumulation.  
  `match_expression`/`match_value` perform structural + type/bit-size + condition matching.  
  `construct_value` builds replacement trees, tries constant folding, updates automaton states/worklist.  
  `nir_algebraic_impl` drives automaton init + worklist rewrite loop and cache invalidation (`nir_invalidate_fp_analysis_state`, numlsb hash clear).
- **Dependencies:** Generated `nir_algebraic_table` data, NIR builder/worklist, range/numlsb analysis state.
- **Integration role:** Core engine behind `nir_opt_algebraic`-style transforms.
- **Risks:** Swizzle/explicit-size handling and commutative permutations are subtle; incorrect automaton state maintenance can miss or misapply transforms.
- **Study notes:** Trace one transform end-to-end: automaton state -> candidate transform set -> `nir_replace_instr` -> automaton/use updates.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_search.h`
- **Purpose:** Type system and table schema for algebraic search/replace.
- **Important symbols/configuration:**  
  `nir_search_value` union variants (expression/variable/constant), `nir_search_op` abstract opcodes (typed conversion families), `per_op_table`, `transform`, `nir_algebraic_table`, `nir_search_state`.
- **Dependencies:** NIR IR types, range-analysis header, worklist utilities.
- **Integration role:** Shared ABI between generated algebraic tables and runtime matcher.
- **Risks:** Compact bitfields/enums require strict generator/runtime agreement (e.g., automaton states/op mappings).
- **Study notes:** Bit-size semantics (`>0`, `0`, `<0`) in search vs replace are central for correct typed rewrites.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_search_helpers.h`
- **Purpose:** Library of predicate helpers used by algebraic variable/expression conditions.
- **Important symbols/configuration:**  
  Constant-shape tests (`is_pos_power_of_two`, `is_const_bitmask`, etc.), usage-shape tests (`is_used_once`, `is_only_used_by_*`), fp-class relation macros (`RELATION*`) that query `nir_analyze_fp_class`, and multiplicity checks using `nir_def_num_lsb_zero`.
- **Dependencies:** NIR metadata/util helpers, range analysis and search state.
- **Integration role:** Encodes profitability/correctness guards for generated algebraic rules.
- **Risks:** Many predicates assume precise constant typing/bit sizes; overly strict or loose helper logic can swing optimization quality or legality.
- **Study notes:** The `RELATION` macro family is a key bridge between static range analysis and rewrite legality.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_separate_merged_clip_cull_io.c`
- **Purpose:** Re-splits merged clip/cull distance IO by relocating cull components from `CLIP_DIST*` locations back to `CULL_DIST*`.
- **Important symbols/configuration:**  
  `split_clip_cull_arrays` inspects IO semantics location/component, computes linear index, compares against `clip_distance_array_size`, then rewrites location/component for cull tail.  
  Pass asserts scalar IO and `compact_arrays` option.
- **Dependencies:** NIR intrinsic IO semantics, varying slot enums, stage checks (skip VS inputs / FS outputs).
- **Integration role:** Fixup pass for pipelines that merge clip+cull arrays in one layout but need separated slots later.
- **Risks:** Assumes scalarized IO and merged-in-clip layout; indirect indexing semantics must remain consistent after relocation.
- **Study notes:** The index mapping formula is the core: `clip-slot*4 + component` then subtract clip array size to derive cull slot/component.

