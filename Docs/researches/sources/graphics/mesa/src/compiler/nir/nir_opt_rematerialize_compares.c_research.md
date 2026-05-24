# Research: sources/graphics/mesa/src/compiler/nir/nir_opt_rematerialize_compares.c

Source group: `group-020871-479170cddd96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_loop_unroll.c`
- **Purpose:** Full/partial loop unrolling for several loop shapes (exact trip count, dual-terminator complex loops, single-terminator unknown trip count, wrapper loops).
- **Important symbols/config:** `LOOP_UNROLL_LIMIT` (26), `check_unrolling_restrictions()`, `simple_unroll()`, `complex_unroll()`, `complex_unroll_single_terminator()`, `partial_unroll()`, `wrapper_unroll()`.
- **Dependencies:** `nir_loop_analyze` metadata, CFG utilities (`nir_cf_extract/reinsert/clone`), LCSSA conversion, phi-to-reg lowering, hash remap tables, shader options (`max_unroll_iterations*`, indirect-unroll flags).
- **Integration role:** Core mid-end structural transform; often followed by SSA cleanup, DCE, if/cf simplification, and register-pressure-sensitive scheduling.
- **Risks:** CFG surgery is delicate (terminator ordering, remap correctness); aggressive unrolling can inflate code/register pressure; guessed trip-count/out-of-bounds heuristics are conservative but easy to mis-handle.
- **Study notes:** Trace `process_loops()` decision tree first, then each unroll variant; pay special attention to `loop_prepare_for_unroll()` preconditions and metadata invalidation/recovery path.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_memcpy.c`
- **Purpose:** Remove/normalize `memcpy_deref` into simpler ops (`copy_deref`, load/store, or delete no-op copies).
- **Important symbols/config:** `opt_memcpy_deref_cast()`, `type_is_tightly_packed()`, `try_lower_memcpy()`, `complex_vars` set.
- **Dependencies:** GLSL explicit size/stride metadata, deref analysis (`nir_deref_instr_has_complex_use`), access qualifiers propagation.
- **Integration role:** Canonicalization pass that makes later copy-prop / vars-to-SSA / DCE more effective.
- **Risks:** Padding/alignment semantics; cast removal can be unsafe if size/alignment constraints are violated; heuristics intentionally avoid adding harmful casts.
- **Study notes:** The “tightly packed” checks are key to correctness; also track why only some var modes are preferred for cast-based lowering.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_move.c`
- **Purpose:** Intra-block downward motion of movable instructions toward first use to reduce live ranges and improve compare+select patterns.
- **Important symbols/config:** `nir_opt_move_block()`, `nir_can_move_instr(options)`, `last_instr` barrier handling for certain intrinsics.
- **Dependencies:** Instruction indices, `nir_move_options` flags, divergence metadata when selective movement is requested.
- **Integration role:** Local scheduling tweak; typically useful outside tight iterative optimization loops.
- **Risks:** Can increase pressure in some patterns; must not cross jumps or critical-section-like intrinsics (`export_*`, interlock begin).
- **Study notes:** The reverse walk/index logic preserves relative order for same-use groups; that stability is intentional.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_move_discards_to_top.c`
- **Purpose:** Hoist `demote_if`/`terminate_if` (and dependencies) toward function top when safe.
- **Important symbols/config:** `MAX_DISCARDS`=254, `pass_flags` encoding (`MOVE_INSTR_FLAG`, `STOP_PROCESSING_INSTR_FLAG`), `try_move_discard()`, `can_move_intrinsic_after_discard()`.
- **Dependencies:** Fragment-stage semantics, derivative/quadgroup safety checks, dynamic worklist via `util_dynarray`.
- **Integration role:** Helps flattening / non-CF backends by making kill/discard behavior explicit early.
- **Risks:** Very semantics-sensitive around helper invocation, implicit derivatives, and returns; early stop markers prevent unsafe reordering.
- **Study notes:** Understand two phases: mark movable dependency cones, then stable-order relocation with per-discard cursors.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_move_to_top.c`
- **Purpose:** Move selected intrinsics (and required ALU/load_const/undef deps) to function top or entry block.
- **Important symbols/config:** `nir_opt_move_to_top_options`, flags `PASS_FLAG_CAN_MOVE/CANT_MOVE/MOVED`, `can_move_src_to_top()`, `handle_load()`.
- **Dependencies:** Speculation checks (`nir_instr_can_speculate`), intrinsic whitelist (input loads, SMEM load variants), pass flags.
- **Integration role:** Backend-oriented global code motion (e.g., prefetch/scheduling or backend constraints).
- **Risks:** Global motion may increase register lifetimes; strict speculative safety and intrinsic filtering are required.
- **Study notes:** Entry-block-only mode behaves differently from full-top mode; follow cursor initialization and recursive source movement.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_mqsad.c`
- **Purpose:** Pattern-match multiple `msad_4x8` (+ `shfr`) into one `mqsad_4x8`.
- **Important symbols/config:** `struct mqsad`, `parse_msad()`, `is_mqsad_compatible()`, `create_msad()`.
- **Dependencies:** Scalar-chasing helpers, instruction index metadata, worklist-based dependency check to avoid MSAD interdependence.
- **Integration role:** ISA-friendly combine pass reducing instruction count for SAD-style workloads.
- **Risks:** Must ensure matched MSAD lanes are independent and source-compatible; only scalar/specific pattern forms.
- **Study notes:** The mask accumulation (`0xf` complete set) is the core trigger condition.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_non_uniform_access.c`
- **Purpose:** Detect and clear unnecessary `ACCESS_NON_UNIFORM`/non-uniform tex flags when handle/index is actually uniform.
- **Important symbols/config:** classifiers (`is_ubo_intrinsic`, `is_ssbo_intrinsic`, `is_image_*`), `opt_non_uniform_tex_access()`, `opt_non_uniform_access_intrin()`.
- **Dependencies:** Divergence analysis (`nir_divergence_analysis`), intrinsic access flags, tex non-uniform bits.
- **Integration role:** Reduces over-conservative non-uniform lowering/barriers, enabling better backend codegen.
- **Risks:** Misclassification of divergence would be correctness-critical; pass relies on up-to-date divergence metadata.
- **Study notes:** Distinguish texture access/query/offset categories and their separate lowering flags.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_offsets.c`
- **Purpose:** Fold constant additions from dynamic offset expressions into intrinsic base/offset fields under backend limits.
- **Important symbols/config:** `try_extract_const_addition()`, `try_fold_load_store*()`, `try_fold_shared2()`, callbacks in `nir_opt_offsets_options`.
- **Dependencies:** Overflow helpers, optional unsigned-bound proof cache (`range_ht` + `nir_unsigned_upper_bound`), many backend-specific intrinsics (AMD/NV/Intel/IR3).
- **Integration role:** Canonical address formation for later CSE, smaller ALU, and better ISA immediate usage.
- **Risks:** Offset range/sign rules differ across targets (notably NV); nowrap assumptions and callback policies must match backend legality.
- **Study notes:** Read per-intrinsic switch mapping carefully; that table is effectively target contract documentation.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_peephole_select.c`
- **Purpose:** Flatten eligible `if`+`phi` patterns into `bcsel`; also collapses certain nested-if forms.
- **Important symbols/config:** `block_check_for_allowed_instrs()`, `get_options_for_if()`, `rewrite_intrinsic_conds()`, `nir_opt_collapse_if()`.
- **Dependencies:** CF/phi manipulation helpers, intrinsic speculation/reorder rules, driver options (`limit`, `indirect_load_ok`, `discard_ok`, `expensive_alu_ok`).
- **Integration role:** Key CFG-to-predication lowering pass, especially for limited/no-CF hardware.
- **Risks:** Unsafe flattening around indirect loads/discards/returns; option overrides for `flatten`/`dont_flatten` controls are intentionally strict.
- **Study notes:** Two paths exist: direct if->bcsel conversion and parent/child if collapse; both can rewrite discard-like intrinsics.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_phi_precision.c`
- **Purpose:** Reduce phi bit-size by moving narrowing conversions to sources or moving widening conversions to phi result.
- **Important symbols/config:** `try_move_narrowing_dst()`, `try_move_widening_src()`, conversion-op detection helpers, `concrete_conversion()`.
- **Dependencies:** ALU conversion opcode families, constant representability checks for 16-bit conversion.
- **Integration role:** Precision optimization that can reduce register footprint and improve lower-precision execution.
- **Risks:** Must preserve conversion semantics (including mixed “mp” forms and rounding variants); only safe patterns are rewritten.
- **Study notes:** The pass is phi-centric and complements algebraic opts that often cannot see through phis.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_phi_to_bool.c`
- **Purpose:** Convert non-1bit boolean-encoded phi values (0/1, 0/-1, 0/1.0) into true 1-bit phis plus boundary conversions.
- **Important symbols/config:** `enum bool_type`, pass-flag propagation with worklist, `phi_to_bool()`.
- **Dependencies:** Instruction-type bool inference (`const`, `alu`, `phi`, `undef`), loop preheader handling for phi bootstrap.
- **Integration role:** Normalizes boolean representation for simpler later algebraic cleanup.
- **Risks:** Representation inference must stay conservative; pass rewrites loop-header phis carefully due to cyclic dependencies.
- **Study notes:** Worklist propagation phase is essential to converge bool-type masks before rewriting.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_preamble.c`
- **Purpose:** Hoist draw/dispatch-invariant computations into a shader preamble function and replace with `load_preamble`.
- **Important symbols/config:** `nir_shader_get_preamble()`, `def_state`, `opt_preamble_ctx`, candidate benefit/size packing, reconstruction analysis.
- **Dependencies:** Backend callbacks (`instr_cost_cb`, `rewrite_cost_cb`, `def_size`, capacity/class limits), speculation checks, CF reconstruction helpers, remap tables.
- **Integration role:** Major cross-stage cost optimization (shifts work out of main shader body; enables SALU/preamble execution models).
- **Risks:** Complex correctness surface: speculation safety, phi/if reconstruction, storage-class capacity, alignment/class packing heuristics.
- **Study notes:** Follow the 5-step pipeline in `nir_opt_preamble`: can-move, candidate marking, value propagation, selection/packing, replacement+reconstruction.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_ray_queries.c`
- **Purpose:** (1) Remove unused ray query ops; (2) merge non-overlapping ray query variables by lifetime/range analysis.
- **Important symbols/config:** `nir_find_ray_queries_read()`, `nir_opt_ray_queries()`, `struct rq_range`, `nir_opt_ray_query_ranges()`.
- **Dependencies:** Ray-query intrinsics, dominance/instr-index metadata, loop-parent tracking, variable/deref cleanup passes.
- **Integration role:** Reduces ray-query scratch/state pressure and dead query overhead.
- **Risks:** Range merging is conservative but complex around control flow and loops; non-dominated uses invalidate a whole query candidate.
- **Study notes:** The merge phase uses interval collision + loop-set intersection checks; good place for targeted tests.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_reassociate.c`
- **Purpose:** Reassociate scalar associative+commutative binary chains to improve constant folding, preamble opportunities, and cross-chain CSE.
- **Important symbols/config:** `MAX_CHAIN_LENGTH`=16, chain builder (`build_chain`), pair-frequency map (`pair_key`), heuristics (`rank`, global CSE).
- **Dependencies:** Divergence metadata (for rank), SSA indexing, pass flags for interior-node marking, cleanup loop (`nir_opt_reassociate_loop` runs algebraic/folding/CSE/DCE).
- **Integration role:** High-impact algebraic shaping pass; meant to be followed by cleanup passes.
- **Risks:** Reassociation can increase register pressure; fast-math control is merged conservatively; heuristics are intentionally approximate.
- **Study notes:** Understand chain discovery and why roots are rewritten in place (to avoid dangling references across pre-analyzed chains).

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_reassociate_bfi.c`
- **Purpose:** Reassociate a specific nested-`bfi` constant-mask pattern into a cheaper equivalent.
- **Important symbols/config:** `nir_opt_reassociate_bfi_instr()`, constraints on constants `A`, `C`, `find_lsb(A)==0`, disjointness `(A & C)==0`.
- **Dependencies:** ALU pattern matching, single-use requirement, source swizzle preservation with `nir_mov_alu`.
- **Integration role:** Targeted peephole for bitfield composition idioms seen in shaders.
- **Risks:** Highly pattern-specific; correctness depends on strict mask/disjointness predicates.
- **Study notes:** The algebraic derivation in comments is the correctness proof; keep it in sync if extending pattern coverage.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_rematerialize_compares.c`
- **Purpose:** Clone compares (and some ALU feeding compare-with-zero) closer to bcsel/if users across blocks.
- **Important symbols/config:** `is_two_src_comparison()`, `all_uses_are_bcsel()`, `all_uses_are_compare_with_zero()`, two impl paths.
- **Dependencies:** ALU clone helpers, block/if use rewriting, control-flow metadata updates.
- **Integration role:** Backend-friendly rematerialization to improve condition-code/cmod opportunities and reduce boolean transport.
- **Risks:** Duplicates instructions intentionally (possible code-size tradeoff); assumes no later CSE cleanup in this phase.
- **Study notes:** Separate compare remat vs ALU remat logic; ALU path is intentionally restricted to safe/simple ops.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_remove_phis.c`
- **Purpose:** Eliminate redundant phis (all equivalent sources, undef-only, or single-source cases) with dominance-safe rematerialization when needed.
- **Important symbols/config:** `phi_srcs_equal()`, `can_rematerialize_phi_src()`, `remove_phis_instr()`, `nir_remove_single_src_phis_block()`.
- **Dependencies:** Dominance metadata, instruction equality checks (`nir_instrs_equal` plus `fp_math_ctrl`), phi iteration helpers.
- **Integration role:** SSA cleanup canonicalization; simplifies CFG joins for later optimization.
- **Risks:** Loop-header/self-referential phi handling is subtle; rematerialization legality depends on source dominance and instruction class.
- **Study notes:** The nested-phi backedge special-case is easy to regress; include loop tests when modifying.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_shrink_stores.c`
- **Purpose:** Trim trailing unused store components (write-mask/image-format aware) to reduce data width.
- **Important symbols/config:** `opt_shrink_store_instr()`, `opt_shrink_vectors_image_store()`, optional `shrink_image_store`.
- **Dependencies:** Intrinsic write masks, image format component count (`util_format_get_nr_components`), vector trim helpers.
- **Integration role:** Late scalar/vector cleanup that can reduce bandwidth and instruction complexity.
- **Risks:** Must preserve valid component counts and intrinsic-specific source indices; image format `PIPE_FORMAT_NONE` is a hard stop.
- **Study notes:** For non-image stores, `last_bit(write_mask)` rounding rules drive correctness of trimmed vector size.

