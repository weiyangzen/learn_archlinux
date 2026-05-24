# Research: sources/graphics/mesa/src/compiler/nir/nir_gather_output_deps.c

Source group: `group-020859-ce3ec3d7dbf9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/nir/nir_from_ssa.c`
- **Purpose**: Main out-of-SSA lowering for NIR, implementing Boissinot-style phi-web coalescing + parallel-copy resolution; also provides block-local fallback helpers (`nir_lower_phis_to_regs_block`, `nir_lower_ssa_defs_to_regs_block`).
- **Important symbols/config**: `from_ssa_state`, `merge_node`/`merge_set`, `def_after`, `merge_sets_interfere`, `isolate_phi_nodes_block`, `resolve_registers_impl`, `resolve_parallel_copy`, `nir_convert_from_ssa(shader, phi_webs_only, consider_divergence)`.
- **Dependencies**: Requires/uses NIR metadata (`block_index`, `instr_index`, `live_defs`, `dominance`, `control_flow`), NIR builder APIs, hash tables, dynarrays, exec lists, liveness/interference (`nir_defs_interfere`).
- **Integration role**: Core transition pass from SSA to regs before lower back-end codegen phases; preserves correctness across CFG/phis and optionally tracks divergence constraints.
- **Risks**: Correctness depends on metadata freshness and dominance order assumptions; parallel-copy cycle handling is subtle; divergence-aware coalescing is conservative and may miss coalesce opportunities.
- **Study notes**: Read in order: phi isolation -> phi web creation/coalescing -> register rewrite -> parallel copy expansion. Compare with cited Boissinot algorithms; this file includes practical deviations.

### `sources/graphics/mesa/src/compiler/nir/nir_functions.c`
- **Purpose**: Function-level transformations: inlining, cross-shader function linking, and dead-function cleanup.
- **Important symbols/config**: `nir_inline_function_impl`, `nir_inline_functions`, heuristic `nir_function_can_inline`, link path `nir_link_shader_functions`, cleanup `nir_cleanup_functions`.
- **Dependencies**: NIR CFG/function clone utilities, instruction-pass framework, deref handling, shader-variable cloning/remap tables, printf metadata structures.
- **Integration role**: Used after return lowering and before many whole-shader opts; resolves calls and merges function bodies, including imported callee impls.
- **Risks**: Requires lowered returns for correctness; local initializer semantics can change if not lowered first; call graph recursion/incomplete linkage can break assumptions.
- **Study notes**: The long comment in `nir_inline_functions` is effectively required pipeline guidance; keep pass ordering with `nir_opt_deref` and non-entrypoint removal.

### `sources/graphics/mesa/src/compiler/nir/nir_gather_info.c`
- **Purpose**: Recomputes `shader->info` usage flags/masks by scanning NIR (IO usage, system values, memory writes, interpolation, subgroup/quad behavior, bindless, resource queries, etc.).
- **Important symbols/config**: `gather_intrinsic_info`, `gather_tex_info`, `gather_alu_info`, `try_mask_partial_io`, `nir_intrinsic_writes_external_memory`, `nir_shader_gather_info`.
- **Dependencies**: NIR deref/path utilities, intrinsic semantics tables, GLSL type helpers, stage-specific shader info structs.
- **Integration role**: Canonical info refresh pass relied on by backend decisions, lowering policies, and pipeline state programming.
- **Risks**: Highly stage- and intrinsic-specific switch logic; missing new intrinsics or incorrect semantics mapping can silently miscompile state setup.
- **Study notes**: Track two paths for IO accounting: deref-based accesses and lowered IO intrinsics; both feed the same masks with different precision.

### `sources/graphics/mesa/src/compiler/nir/nir_gather_output_deps.c`
- **Purpose**: Dataflow analysis from outputs back to contributing instructions, then to input-component dependency sets.
- **Important symbols/config**: `nir_gather_output_dependencies`, `nir_gather_input_to_output_dependencies`, `nir_gather_output_clipper_var_groups`, loop/if stacks, per-instr bitsets.
- **Dependencies**: Requires instruction indices + LCSSA assumption; uses bitset ops, dynarrays, CFG/phi traversal.
- **Integration role**: Enables backend/optimization decisions that need output provenance (e.g., clipper-related partitioning, dependency-sensitive optimizations).
- **Risks**: Explicitly ignores memory-to-memory dependency chains; accuracy depends on scalarized/component-wise IR recommendations.
- **Study notes**: Loop handling is iterative (revisit loop when header-phi deps grow). This is the key nontrivial control-flow fixpoint behavior.

### `sources/graphics/mesa/src/compiler/nir/nir_gather_tcs_info.c`
- **Purpose**: TCS-specific semantic analysis: patch/tess-level write-read patterns, invocation-0-only behavior, barrier behavior, tess-level value ranges, and patch-discard capability.
- **Important symbols/config**: `is_tcs_output_barrier`, `scan_cf_list_defined_by_all_invocs`, `scan_cf_list_for_invoc0`, `analyze_patch_outputs`, `nir_gather_tcs_info`.
- **Dependencies**: NIR CFG traversal, scalar pattern matching (`load_invocation_id` comparisons), FP range/class analysis, tessellation utility functions.
- **Integration role**: Feeds driver tessellation strategy/safety choices (barrier assumptions, patch output ownership, effective tess levels).
- **Risks**: Conservative in complex nested/barrier control flow (can zero out confidence); relies on pattern-recognition for invocation-0 inference.
- **Study notes**: Two separate analyses are merged: “written by all invocations” and “only invoc0 accesses”; don’t conflate them.

### `sources/graphics/mesa/src/compiler/nir/nir_gather_types.c`
- **Purpose**: Fixed-point inference of int-vs-float usage per SSA index.
- **Important symbols/config**: `set_type`, `copy_type(s)`, `nir_gather_types`; special treatment for moves/vecs/bcsel/phis/intrinsics/tex.
- **Dependencies**: SSA indices must be available and bitsets preallocated by caller; uses opcode/intrinsic type metadata.
- **Integration role**: Lightweight type-hint pass for later optimizations/heuristics.
- **Risks**: Greedy and non-disambiguating (a value may end up both int+float); intentionally not full type proof.
- **Study notes**: Converges by repeated propagation until no progress; understand sink behavior for const/undef in `copy_type`.

### `sources/graphics/mesa/src/compiler/nir/nir_gather_xfb_info.c`
- **Purpose**: Builds transform-feedback (`xfb`) layout metadata from shader variables or lowered intrinsics.
- **Important symbols/config**: `nir_gather_xfb_info_with_varyings`, recursive `add_var_xfb_outputs`, `nir_gather_xfb_info_from_intrinsics`, sorting/merging of xfb outputs.
- **Dependencies**: GLSL type layout helpers, shader variable metadata (`xfb.buffer/stride/offset`), dynarray + qsort.
- **Integration role**: Produces `nir->xfb_info` consumed by streamout state setup and backend emission.
- **Risks**: Alignment/component math for 64-bit and split components is fragile; intrinsics path must preserve API-required empty-buffer/stream query semantics.
- **Study notes**: There are two gather modes (variable-based vs intrinsic-based); intrinsic-based path includes post-merge normalization and legacy info preservation.

### `sources/graphics/mesa/src/compiler/nir/nir_gs_count_vertices.c`
- **Purpose**: Extract compile-time geometry shader per-stream emitted vertex/primitive counts from lowered counting intrinsics.
- **Important symbols/config**: `nir_gs_count_vertices_and_primitives`, `nir_intrinsic_set_vertex_and_primitive_count`, contradiction handling -> `-1`.
- **Dependencies**: Requires prior `nir_lower_gs_intrinsics`-style lowering so counting intrinsics exist in expected CFG position.
- **Integration role**: Provides static counts for driver decisions; unknown count represented explicitly.
- **Risks**: Multiple control-flow exits with conflicting constants degrade result to unknown; assumes intrinsics near end-block predecessors.
- **Study notes**: Function scans only predecessors of `impl->end_block` for efficiency, based on placement invariant.

### `sources/graphics/mesa/src/compiler/nir/nir_inline_helpers.h`
- **Purpose**: Inline iteration helpers over defs/sources for all instruction kinds, with callback short-circuiting.
- **Important symbols/config**: `_nir_foreach_def`, `nir_foreach_def`, `_nir_visit_src`, `nir_foreach_src`.
- **Dependencies**: Central NIR instruction type taxonomy and per-op/per-intrinsic source counts.
- **Integration role**: Foundation utility used across many passes for uniform traversal behavior.
- **Risks**: Must be kept in sync with new instruction types/fields; missing coverage silently drops analysis/transforms.
- **Study notes**: `ALWAYS_INLINE` on `_nir_foreach_def` is intentional to preserve callback inlining.

### `sources/graphics/mesa/src/compiler/nir/nir_inline_sysval.c`
- **Purpose**: Tiny pass to replace a chosen system-value intrinsic with a compile-time immediate.
- **Important symbols/config**: `struct ctx {op, imm}`, callback `pass`, API `nir_inline_sysval(shader, op, imm)`.
- **Dependencies**: `nir_shader_intrinsics_pass`, NIR builder immediate constructors.
- **Integration role**: Specialization knob for pipelines with known sysval constants.
- **Risks**: Caller must ensure semantic validity of forcing a sysval constant.
- **Study notes**: Bit-size of replacement immediate follows intrinsic def bit-size (`nir_imm_intN_t`).

### `sources/graphics/mesa/src/compiler/nir/nir_inline_uniforms.c`
- **Purpose**: Finds and inlines strategically valuable uniform loads (UBO-based) to constants, mainly to help branch/loop simplification and register pressure.
- **Important symbols/config**: discovery `nir_find_inlinable_uniforms`, recursive `collect_src_uniforms`, loop-aware `is_induction_variable`, rewrite `nir_inline_uniforms`.
- **Dependencies**: Loop analysis metadata, pass flags cache (`instr->pass_flags`), UBO load intrinsics with constant index/offset, shader info storage (`inlinable_uniform_dw_offsets`).
- **Integration role**: Two-stage workflow: analyze candidate offsets, then apply runtime-provided values for specialization.
- **Risks**: Strict limits (UBO count, offset bounds, 32-bit only); pattern matching is conservative and may miss profitable cases; component-flag storage assumes <=4 components.
- **Study notes**: Vector `load_ubo` rewrite path scalarizes only touched components and preserves alignment/range metadata on generated loads.

### `sources/graphics/mesa/src/compiler/nir/nir_instr_set.c`
- **Purpose**: Hash-set infrastructure for instruction dedup/CSE-style rewriting with structural equality + canonical hashing.
- **Important symbols/config**: `instr_can_rewrite`, `hash_*`, `nir_instrs_equal`, `nir_instr_set_add_or_rewrite`, fp/io-semantics normalization rules.
- **Dependencies**: xxHash, NIR opcode/intrinsic metadata, set API, detailed per-instr compare/hash support.
- **Integration role**: Shared utility for optimization passes that want safe instruction merging.
- **Risks**: Hash/equality/rewrite eligibility must stay lockstep; any divergence causes correctness bugs. Special handling for derivatives, demote/terminate, fp controls, and `no_signed_zero` is easy to regress.
- **Study notes**: Read “normalized_intrinsic_const_indices” and rewrite-time union logic together; they define intentional equality relaxation.

### `sources/graphics/mesa/src/compiler/nir/nir_instr_set.h`
- **Purpose**: Public API contract for instruction-set-based dedup operations.
- **Important symbols/config**: `nir_instr_set_init`, `nir_instr_set_fini`, `nir_instr_set_add_or_rewrite`, `nir_instr_set_remove`.
- **Dependencies**: `util/set.h`, `nir_defines.h`.
- **Integration role**: Small interface layer used by optimization passes without exposing hashing internals.
- **Risks**: Semantics depend on `.c` eligibility/filtering; callers may assume broader support than actually rewrite-safe.
- **Study notes**: Header comments clarify that unsupported/non-reorderable instructions are ignored transparently by API.

