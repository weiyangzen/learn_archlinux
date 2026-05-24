# Research: sources/graphics/mesa/src/compiler/nir/nir_opt_load_store_vectorize.c

Source group: `group-020870-78774ceda833`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_group_loads.c`

- **Purpose**
  - Reorders instructions inside a basic block to cluster selected memory loads (textures/images/SSBO/global loads and related image queries/atomics) by **indirection level** and optionally by **resource identity**, improving cache locality and bandwidth behavior.

- **Important symbols / configuration**
  - `get_load_resource()`: classifies/groupable load-like ops and extracts resource identity.
  - `is_grouped_load()`: gate for reorderable candidates (`nir_intrinsic_can_reorder` required for intrinsics).
  - `get_num_indirections()`, `gather_indirections()`: computes per-instruction dependency depth within block.
  - `group_loads()`: performs range-local motion (move non-dependent instructions before/after load cluster).
  - `nir_opt_group_loads(shader, grouping, max_distance)`: pass entry; `grouping` is `nir_group_all` or `nir_group_same_resource_only`; `max_distance` limits cluster span.
  - Demote/terminate boundaries (`is_demote`) break grouping ranges.

- **Dependencies**
  - NIR instruction/block traversal and mutation APIs; `util_dynarray`.
  - Requires instruction index metadata (`nir_metadata_instr_index`).

- **Integration role**
  - Scheduling-like NIR optimization pass, intended before backend/hw scheduler.
  - Preserves non-reorderable ordering by only moving safe instructions around grouped loads.

- **Risks**
  - Increased temporary register pressure due to load clustering.
  - Heuristic sensitivity (`max_distance`, same-resource mode) may vary by architecture/workload.
  - Correctness relies on reorderability and local dependency checks.

- **Study notes**
  - Pay attention to the two-phase range cleanup in `group_loads()` (move “uses-after-last” down, “sources-before-first” up).
  - `infos[instr->index].instr_index` is reused for multiple meanings in different phases.

---

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_idiv_const.c`

- **Purpose**
  - Replaces integer div/mod by compile-time constants with cheaper arithmetic sequences (shifts, multiply-high, adjustments), including signed edge cases.

- **Important symbols / configuration**
  - Builders: `build_udiv`, `build_umod`, `build_idiv`, `build_irem`, `build_imod`.
  - Uses fast-div helpers: `util_compute_fast_udiv_info`, `util_compute_fast_sdiv_info`.
  - Handles tricky constants: `0`, `±1`, powers of two, `int_min`.
  - `nir_opt_idiv_const_instr()`: ALU rewrite callback for `udiv/idiv/umod/imod/irem`.
  - `nir_opt_idiv_const(shader, min_bit_size)`: only rewrites defs with bit size >= `min_bit_size`.

- **Dependencies**
  - `util/fast_idiv_by_const.h`, `u_math`, NIR builder/ALU pass infra.

- **Integration role**
  - Canonical arithmetic-strength reduction pass to remove expensive division ops before backend lowering.

- **Risks**
  - Signed semantics are delicate (`int_min`, sign fixups, truncation/mod rules).
  - Vector lane handling depends on per-component constant extraction and correct unsigned masking for <64-bit denominators.

- **Study notes**
  - Compare `irem` vs `imod` behavior (C-style remainder vs GLSL-style modulo sign rules).
  - `nir_def_replace` fully substitutes original ALU result with synthesized vector.

---

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_if.c`

- **Purpose**
  - Large control-flow optimization suite for `if`/loop interactions: simplify ifs, merge adjacent ifs, evaluate known branch conditions, transform loop-header phi/bcsel patterns, peel/split loop constructs.

- **Important symbols / configuration**
  - Loop/header transforms: `opt_peel_loop_initial_if`, `opt_split_alu_of_phi`, `opt_simplify_bcsel_of_phi`.
  - If simplifications: `opt_if_simplification`, `opt_if_phi_is_condition`, `opt_if_merge`.
  - Condition propagation/evaluation: `opt_if_evaluate_condition_use`, `evaluate_condition_use`, `propagate_condition_eval`.
  - Uniform-use rewrite in guarded regions: `opt_if_rewrite_uniform_uses`.
  - Pass staging:
    - `opt_if_safe_cf_list` (metadata-sensitive),
    - `opt_if_cf_list` (general SSA CF rewrites),
    - `opt_if_regs_cf_list` (register-creating transforms).
  - Options bits (`nir_opt_if_options`), including `nir_opt_if_optimize_phi_true_false` and `nir_opt_if_avoid_64bit_phis`.

- **Dependencies**
  - NIR CF manipulation, loop analysis, phi/SSA-reg lowering helpers, deref rematerialization.
  - Requires block index + dominance metadata for safe phase.

- **Integration role**
  - Core CF cleanup/normalization pass that unlocks dead-CF elimination, loop opts, and backend-friendly structure.
  - Explicitly re-lowers regs back to SSA if needed.

- **Risks**
  - High complexity and many structural rewrites; dominance/phi correctness is sensitive.
  - Some transforms intentionally avoid cases that may cause optimization ping-pong (e.g., vec/mov/comparisons/type conversions in split-ALU path).
  - Metadata invalidation boundaries are subtle; staged design mitigates this.

- **Study notes**
  - Track which helpers assume exactly one “continue predecessor” to loop header.
  - Understand why several transforms lower phis/SSA defs to regs before moving CF.

---

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_intrinsics.c`

- **Purpose**
  - Pattern-based optimization across ALU+intrinsic combinations, especially subgroup/shuffle idioms and atomic simplifications.

- **Important symbols / configuration**
  - ALU-side rewrites:
    - `try_opt_bcsel_of_shuffle` (merge two shuffles behind bcsel into one shuffle),
    - `try_opt_front_face_fsign`,
    - `try_opt_quad_vote` (quad broadcast trees -> quad_vote_any/all),
    - `try_opt_inot_inverse_ballot`.
  - Intrinsic-side rewrites:
    - `try_opt_exclusive_scan_to_inclusive`,
    - atomic normalizations: `try_opt_atomic_isub`, `try_opt_atomic_to_exchange`, `try_opt_atomic_exchange_to_store`, `try_opt_atomic_to_load`.
  - `opt_intrinsics_impl()` tracks `block_has_discard` to avoid unsafe subgroup-related rewrites.

- **Dependencies**
  - NIR search helpers, builder APIs, intrinsic metadata and shader options flags.
  - Format/type queries for image atomics.

- **Integration role**
  - Mid-level canonicalization and strength-reduction pass; may convert atomics into plain loads/stores where semantically neutral.
  - Respects target capability flags (`has_atomic_load_store`, `has_atomic_isub`, etc.).

- **Risks**
  - Atomics-to-load/store transforms are semantics-sensitive (ordering/coherency/access flags must remain correct).
  - Discard/helper-lane interactions can break subgroup assumptions; guarded by conservative checks.
  - Scan rewrite excludes fmin/fmax due to SPIR-V NaN/identity semantics.

- **Study notes**
  - Review how access qualifiers are preserved/augmented in atomic lowering paths.
  - The pass is intentionally conservative when format/type info is missing (`PIPE_FORMAT_NONE`).

---

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_large_constants.c`

- **Purpose**
  - Detects large function-temp variables written with constants and replaces loads with shader constant-data loads (or compact synthesized “small constant” decoding), then removes original temp stores/vars.

- **Important symbols / configuration**
  - Data marshaling: `read_const_values`, `write_const_values`.
  - Per-variable tracking: `struct var_info` (`is_constant`, `found_read`, `block`, `constant_data`, `is_small`).
  - Small-constant encoding:
    - `SMALL_CONST_INT`, `SMALL_CONST_FLOAT`, `SMALL_CONST_BCSEL`,
    - `get_small_constant_component`, `build_small_constant_load`.
  - General constant blob load: `build_constant_load`.
  - Entry point: `nir_opt_large_constants(shader, size_align, threshold)`.

- **Dependencies**
  - NIR deref/type APIs, dominance metadata, shader constant-data storage fields.
  - Optional external size/align callback (`glsl_type_size_align_func`).

- **Integration role**
  - Reduces register pressure and enables backend placement of large tables in constant memory/UBO-like storage.
  - Also deduplicates identical constant blobs across temps.

- **Risks**
  - Strict preconditions: constant-only stores, same writer block, reads dominated by stores, no indirect store patterns.
  - Correctness depends on precise layout/offset/bit-size handling (especially booleans as 32-bit storage convention).
  - Small-constant reconstruction adds ALU; profitability depends on target.

- **Study notes**
  - Understand why `copy_deref` is asserted unsupported here.
  - `b.fp_math_ctrl` is set to exact/signed-zero-preserving during synthesized float decode.

---

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_licm.c`

- **Purpose**
  - Loop-Invariant Code Motion: hoists invariant instructions from loops to preheaders, including nested-loop aware traversal.

- **Important symbols / configuration**
  - `licm_state` tracks current loop, terminate presence, optional filter callback.
  - `is_instr_loop_invariant()`: whitelist-based invariance and reorderability checks.
  - `defined_before_loop()` source test relative to preheader.
  - `should_optimize_loop()`: rejects loops with returns; by default rejects terminate-containing loops unless filter provided.
  - `visit_cf_list()` handles nested loops first to enable multi-level hoisting.
  - Entry: `nir_opt_licm(shader, filter)`; filter enables controlled speculative hoisting.

- **Dependencies**
  - Requires block index + dominance metadata.
  - Uses NIR CF/block traversal and instruction movement.

- **Integration role**
  - Classical performance pass reducing repeated loop work and exposing simpler loop bodies for later passes.

- **Risks**
  - Speculative hoisting safety is delicate; default path avoids it unless dominance-to-exit or explicit filter.
  - Current dominance-based execution check is acknowledged approximation vs full post-dominance condition.

- **Study notes**
  - Review interaction with `terminate` and callback contract for speculation.
  - Hoisting order (inner before outer) is intentional and important.

---

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_load_skip_helpers.c`

- **Purpose**
  - Fragment-shader pass that marks eligible loads/tex ops to skip helper invocations (`skip_helpers` / `ACCESS_SKIP_HELPERS`) when dataflow proves helpers are unnecessary.

- **Important symbols / configuration**
  - Seed logic: `instr_never_needs_helpers()` and explicit handling for subgroup ops, control-flow conditions, descriptor-affecting tex sources, `terminate_if`, scratch store.
  - Worklist propagation:
    - bitset `needs_helpers` over SSA defs,
    - backward marking via `set_src_needs_helpers`.
  - Candidate queue: `add_load_to_worklist()` with optional divergence policy (`no_add_divergence`).
  - Entry: `nir_opt_load_skip_helpers(shader, options)` with optional intrinsic callback.

- **Dependencies**
  - `nir_worklist`, SSA indices from entrypoint impl, fragment-stage assumption.

- **Integration role**
  - Late/targeted helper-lane optimization to reduce unnecessary helper memory/texture traffic while preserving semantics for subgroup/control-sensitive computations.

- **Risks**
  - Wrongly skipping helpers can break subgroup behavior or descriptor correctness; code is conservative around these cases.
  - Uniform loads are intentionally excluded from skip path under `no_add_divergence` rationale.

- **Study notes**
  - Pass assumes inlined functions (entrypoint-only analysis).
  - Distinguish `demote` vs `terminate`: only terminate seed path is explicitly special-cased for condition correctness.

---

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_load_store_vectorize.c`

- **Purpose**
  - Combines adjacent/overlapping/identical memory loads and stores into wider vector operations; also updates alignments and has AMD `shared2` specialization.

- **Important symbols / configuration**
  - Op classification table: `get_info()` (`intrinsic_info` per intrinsic kind, source indices, vectorizability, offset scale).
  - Address/key analysis:
    - `parse_offset`, `entry_key` (resource/var + normalized symbolic offset terms),
    - hashing/equality (`hash_entry_key`, `entry_key_equals`).
  - Safety/profitability checks:
    - aliasing (`may_alias`, `check_for_aliasing`, `bindings_different_restrict`),
    - robustness (`check_for_robustness` overflow/OOB concerns),
    - callback-driven legality (`options->callback`), mode filtering, access qualifiers.
  - Rewriters:
    - `vectorize_loads`, `vectorize_stores`,
    - `try_vectorize_shared2` for AMD shared2 ops.
  - CFG/block handling:
    - barriers split vectorization windows (`handle_barrier`),
    - limited cross-block carry (`per_block_ctx` last-entry).
  - Entry points:
    - `nir_opt_load_store_vectorize(shader, options)`,
    - `nir_opt_load_store_update_alignments(shader)`.

- **Dependencies**
  - NIR builder/deref/range analysis/worklist, hash tables, dynarray, xxhash, variable indexing metadata.

- **Integration role**
  - Major memory-traffic shaping pass; can improve instruction count/bandwidth and alignment metadata quality for backend lowering.

- **Risks**
  - Very high complexity around offset normalization, alias conservatism, and cross-mode semantics.
  - Potential sensitivity to backend callback policy; incorrect callback acceptance can cause invalid accesses/perf regressions.
  - Notes in file acknowledge limitations (global vectorization gaps, endian caveat, assumptions about prior scalarization/ALU modifiers).

- **Study notes**
  - Track distinction between `first/second` (program order) and `low/high` (offset order).
  - Understand how metadata/index handling is used to enable one-entry cross-block vectorization safely.

---

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_loop.c`

- **Purpose**
  - Simplifies loop control flow by reducing/merging `break`/`continue`, restructuring loop terminators, and optionally peeling initial break patterns to expose optimization opportunities.

- **Important symbols / configuration**
  - Local simplifiers:
    - `opt_loop_merge_break_continue`,
    - `opt_loop_terminator`,
    - `opt_loop_last_block` (merge tail jump with prior if branch jumps, remove trivial jumps).
  - Peeling/terminator fusion:
    - `opt_loop_peel_initial_break`,
    - `opt_loop_merge_terminators` + `merge_terminators`.
  - Heuristics:
    - `should_peel_initial_break` (constant-foldability, phi-constant-carried sources, unroll intent, do-while guard).
  - Entry: `nir_opt_loop(shader)`; may leave SSA and then re-lower reg intrinsics back to SSA.

- **Dependencies**
  - NIR CF/loop analysis utilities, phi/reg lowering, deref rematerialization, builder ops.

- **Integration role**
  - Control-flow normalization pass for loops, intended to unlock dead-CF cleanup and improve unrolling/other loop analyses.

- **Risks**
  - Structural rewrites can require phi repair/rematerialization; pass handles this explicitly but complexity is nontrivial.
  - Peeling heuristics are constrained to avoid runaway/unhelpful transforms; relaxing them may risk recursion/unroll blowups.

- **Study notes**
  - The pass deliberately handles “single-source phi after jumpy if” cleanup before CF surgery.
  - `loop->do_while` flag mutation after peel is semantically important for downstream passes.

