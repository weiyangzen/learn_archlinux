# Research: sources/graphics/mesa/src/compiler/nir/nir_opt_frag_coord_to_pixel_coord.c

Source group: `group-020869-f3bae7f9a026`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_barriers.c`
- **Purpose:** Barrier-specific cleanup: combines adjacent barriers, removes redundant acquire/release barriers around atomic chains, and prunes unused barrier memory modes/scope.
- **Important symbols/config:** `nir_opt_combine_barriers`, `nir_opt_acquire_release_barriers`, `nir_opt_barrier_modes`; callback `nir_combine_barrier_cb`; scope guard `max_scope`; mode set `nir_var_image|nir_var_mem_ssbo|nir_var_mem_shared|nir_var_mem_global`.
- **Dependencies:** Uses NIR dominance/instr index metadata for mode pruning (`nir_metadata_dominance`, `nir_metadata_instr_index`), worklist (`nir_instr_worklist`), and `u_vector`.
- **Integration role:** Late/mid optimization for synchronization lowering quality; especially useful after SPIR-V AcquireRelease lowering and before backend barrier emission.
- **Risks/study notes:** Conservative pattern matching (directly adjacent barriers around atomics, unused atomic result) avoids semantic breakage; `nir_opt_barrier_modes` must run before deref lowering (`nir_lower_explicit_io`), per file comment.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_barycentric.c`
- **Purpose:** Simplifies `load_barycentric_at_sample/at_offset` into cheaper barycentric intrinsics when equivalent.
- **Important symbols/config:** `opt_bary_at_sample`, `opt_bary_at_offset`, `src_is_vec2_sample_pos_minus_half`; option `lower_sample_to_pos`.
- **Dependencies:** `nir_builder`, intrinsic pattern checks (`load_sample_id`, `load_sample_pos`, const zero offset, `sample_pos - 0.5` forms).
- **Integration role:** Peephole pass to canonicalize interpolation forms and expose simpler backend lowering paths.
- **Risks/study notes:** Assumes non-flat interpolation and strict algebraic form matching; misses semantically equivalent but differently structured expressions.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_call.c`
- **Purpose:** Reduces values live across indirect calls by rematerializing cheap SSA chains after the call.
- **Important symbols/config:** `can_remat_instr`, `can_remat_chain` (length cap 16), `remat_ssa_def`, `nir_phi_builder`-based cross-block repair, `nir_minimize_call_live_states`.
- **Dependencies:** Liveness (`nir_get_live_defs`), dominance/block metadata, hash tables, sparse bitsets, phi builder.
- **Integration role:** Register-pressure reduction pass around call boundaries; intended before final RA-sensitive stages.
- **Risks/study notes:** Only indirect calls (`call->indirect_callee.ssa`) are handled; aggressive remat can increase ALU if overused; comment warns `nir_opt_cse` later can undo rematerialization.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_clip_cull_const.c`
- **Purpose:** Removes clip/cull output writes proven to be no-op (constants that never clip/cull).
- **Important symbols/config:** `analyze_clip_cull_value` (`>=0`, not NaN/INF), stage-specific logic for VS/TES vs GS (`gs_info` component tracking).
- **Dependencies:** Intrinsic IO semantics, `nir_remove_sysval_output`, assumes scalar `store_output` behavior and prior temp-lowering.
- **Integration role:** Output cleanup pass to reduce unnecessary clip/cull plumbing to fragment stage.
- **Risks/study notes:** Geometry shader path is component-wise conservative; relies on direct/scalar stores and no indirect IO offset assertions in helper.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_combine_stores.c`
- **Purpose:** Combines sequential stores to same vector deref within a block, removing dead overwritten pieces.
- **Important symbols/config:** `combined_store`, `update_combined_store`, alias flush points (`barrier`, loads, calls, atomics, RT intrinsics), target `modes` parameter.
- **Dependencies:** Deref comparison/aliasing (`nir_compare_derefs`), builder scalar assembly, write-mask maintenance, linear allocator/freelist reuse.
- **Integration role:** Memory traffic and IR-size reduction pass; improves later DCE/CSE opportunities.
- **Risks/study notes:** Per-block only; careful volatile handling prevents combining across volatile stores; indirect array derefs of vectors terminate combine path.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_comparison_pre.c`
- **Purpose:** Partial redundancy elimination for float compares used in conditions, reusing dominating arithmetic (`a cmp b` via `a-b cmp 0`).
- **Important symbols/config:** Dominator-path stack (`block_queue`), `is_compatible_condition`, `rewrite_compare_instruction`, handled ops `flt/fge/fneu/feq` with `fadd` patterns.
- **Dependencies:** Dominance metadata, `nir_search_helpers` matching helpers, vector of candidate compares per block.
- **Integration role:** Hoists/reuses arithmetic already computed in dominated regions, reducing repeated compare work.
- **Risks/study notes:** Narrow pattern scope (scalar compares, if-usage oriented); rewrite inserts extra `mov` nodes and depends on later cleanup passes.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_constant_folding.c`
- **Purpose:** Central SSA constant folding for ALU, intrinsics, and selected texture instruction simplifications.
- **Important symbols/config:** `nir_try_constant_fold_alu` (including bcsel-of-constants strategy), `try_fold_intrinsic`, `try_fold_tex`; state tracks `load_constant` usage for constant-data cleanup.
- **Dependencies:** `nir_constant_expressions`, deref constant initializer walking, float math (`isfinite`), IO semantic/base+offset normalization.
- **Integration role:** Foundational early/mid optimization pass that canonicalizes constants and simplifies many instruction classes.
- **Risks/study notes:** Contains policy guards to avoid fighting other passes (`nir_lower_bit_size`, `nir_lower_load_const_to_scalar`); folding rules are intentionally selective for cost/perf tradeoffs.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_copy_prop_vars.c`
- **Purpose:** Variable/deref-aware copy propagation beyond pure SSA, including indirect-aware load/store/copy optimization.
- **Important symbols/config:** `copy_entry` with SSA or deref source forms, `gather_vars_written` prepass, alias-kill logic, wildcard specialization for deref paths.
- **Dependencies:** Extensive deref path comparison (`nir_compare_derefs_and_paths`), hash tables + dynarrays, CF traversal with cloned copy states per branch.
- **Integration role:** Bridges optimization gap for variable memory operations where normal SSA copy-prop/CSE is insufficient.
- **Risks/study notes:** Alias precision is conservative in several TODO-marked write-mask places; high complexity means correctness depends heavily on barrier/call invalidation logic.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_copy_propagate.c`
- **Purpose:** Lightweight SSA copy-prop for `mov`/`vecN` producers into uses.
- **Important symbols/config:** `is_swizzleless_move`, `copy_propagate_alu`, `merge_vec_and_mov` fallback for multi-def vec use in `mov`.
- **Dependencies:** ALU-use rewrites and swizzle propagation; no heavy metadata requirements.
- **Integration role:** Cheap canonicalization pass reducing indirections and enabling DCE/CSE.
- **Risks/study notes:** Only handles vector/move-like producers; can create temporary duplication (`merge_vec_and_mov`) and relies on later cleanup.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_cse.c`
- **Purpose:** Global-value-numbering-like CSE over function impl, not just textual instruction equality.
- **Important symbols/config:** `nir_instr_set_add_or_rewrite`, dominance-based replacement policy (`dominates`), skip semantics encoded in instr-set equality rules.
- **Dependencies:** Dominance metadata required; uses `nir_instr_set`.
- **Integration role:** Major redundancy eliminator across blocks, often after algebraic/copy-prop to collapse equivalent recomputations.
- **Risks/study notes:** Behavior depends on instruction equivalence model in `nir_instr_set`; may extend live ranges in some shapes (as with most global CSE).

## `sources/graphics/mesa/src/compiler/nir/nir_opt_dce.c`
- **Purpose:** Backward liveness-driven dead instruction elimination, including cyclic dead def-use cases.
- **Important symbols/config:** `defs_live` bitset, `is_live`, loop fixpoint with `header_phis_changed`, delayed removal in loop bodies.
- **Dependencies:** Structured CF traversal, SSA indexing, instruction-side-effect flags (`NIR_INTRINSIC_CAN_ELIMINATE`).
- **Integration role:** Core cleanup pass removing unused computations and dead cycles that use-count heuristics miss.
- **Risks/study notes:** Loop handling is subtle (multiple backward scans for phi/backedge interactions); preserves call/jump and non-eliminable intrinsic semantics.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_dead_cf.c`
- **Purpose:** Removes unreachable/dead control flow (constant-condition ifs, post-jump unreachable tails, side-effect-free dead if/loop nodes).
- **Important symbols/config:** `opt_constant_if`, `node_is_dead`, `dead_cf_list`; post-transform `nir_repair_ssa_impl` and deref rematerialization.
- **Dependencies:** CF manipulation helpers (`nir_control_flow.h`), SSA use checks inside/outside node, intrinsic side-effect/reorder checks.
- **Integration role:** Structural CFG simplification pass that enables stronger downstream instruction-level optimization.
- **Risks/study notes:** Correctness depends on conservative dead-node test around memory/barrier-sensitive loads; explicitly repairs SSA dominance after destructive CF edits.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_dead_write_vars.c`
- **Purpose:** Local dead-write elimination for deref stores/copies overwritten before observable read/use.
- **Important symbols/config:** `write_entry` (`intrin`, `mask`, `dst`), `update_unused_writes`, invalidation by reads/barriers/calls/RT ops.
- **Dependencies:** Deref alias compare, write-mask logic, block-index metadata; local per-block dynarray tracking.
- **Integration role:** Reduces memory writes and shrinks IR before lowerings that harden memory ops.
- **Risks/study notes:** Local analysis only, so end-of-block writes are generally kept; special-case removes shared writes at program end when provably unobservable.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_find_array_copies.c`
- **Purpose:** Detects repeated element-wise local array copies and emits a single wildcard `copy_deref` for whole-array transfer.
- **Important symbols/config:** Trie-like `match_node` hierarchy keyed by deref path components; `handle_read`, `handle_write`, wildcard index matching and overwrite tracking.
- **Dependencies:** Deref path APIs, alias traversal across var/cast trees, builder insertion of wildcard derefs.
- **Integration role:** Targeted peephole for common frontend-generated scalarized array copy sequences.
- **Risks/study notes:** Pattern is intentionally strict (ordered, mostly direct, local temp-focused); out-of-order or indirect-heavy copies are skipped.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_fp_math_ctrl.c`
- **Purpose:** Removes unnecessary FP preservation flags (`signed_zero`, `inf`, `nan`) using FP class/range analysis and backward signed-zero demand propagation.
- **Important symbols/config:** `opt_alu_fp_math_ctrl`, `opt_intrin_fp_math_ctrl`, `src_mark_preserve_sz`, `can_prop_nsz`; state uses `nir_fp_analysis_state`.
- **Dependencies:** `nir_range_analysis` class queries (`FP_CLASS_*`), per-instr `pass_flags` for signed-zero necessity propagation, IO semantics `no_signed_zero`.
- **Integration role:** Precision/perf policy pass to relax overly conservative frontend math flags (notably DXVK-like workloads).
- **Risks/study notes:** Backedge handling is conservative (loop-header phi handling disables some propagation); correctness relies on sound FP class analysis.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_frag_coord_to_pixel_coord.c`
- **Purpose:** Replaces `load_frag_coord(.xy)` with `load_pixel_coord` when uses are only integer-like conversions.
- **Important symbols/config:** `opt_frag_pos` use-check allows only `f2i/f2u/ftrunc/ffloor`; rewrites consumer opcodes to uint16-based conversion path.
- **Dependencies:** Intrinsics pass over `load_frag_coord`/`load_frag_coord_xy`, ALU-use inspection, bit-size==32 constraint.
- **Integration role:** Fragment-stage specialization to avoid unnecessary float frag-coord path when integer pixel coords suffice.
- **Risks/study notes:** Strict use-pattern gating avoids mixed `xy` and `zw` complexity; conversion opcode rewrite assumes frag-coord positivity semantics.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_fragdepth.c`
- **Purpose:** Removes no-op `gl_FragDepth = gl_FragCoord.z` assignment when it is the only depth write.
- **Important symbols/config:** `nir_def_is_frag_coord_z`, scan for single store to `FRAG_RESULT_DEPTH` via `store_deref` or `store_output`.
- **Dependencies:** Fragment-stage check, io semantics/location checks, scalar-resolution helper.
- **Integration role:** Small fragment output cleanup, preserving implicit depth behavior while deleting redundant write.
- **Risks/study notes:** Optimization aborts if multiple depth writes or non-exact source; intentionally conservative.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_gcm.c`
- **Purpose:** Global Code Motion with optional value numbering, scheduling movable instructions earlier/later to improve placement and redundancy.
- **Important symbols/config:** Pin/schedule flags (`GCM_INSTR_*`), early/late scheduling (`gcm_schedule_early_*`, `gcm_schedule_late_*`), heuristics for loops/ifs (`MAX_LOOP_INSTRUCTIONS`, `set_block_for_loop_instr`).
- **Dependencies:** Dominance + LCA + loop analysis metadata; instruction set/GVN support via `nir_instr_set`; uniformity checks for binding-sensitive ops.
- **Integration role:** Major motion/scheduling pass that can expose CSE-like wins and improve placement around control flow.
- **Risks/study notes:** Heuristic nature means compile-time/perf tradeoffs; aggressive motion can increase live ranges, so loop/if constraints are deliberately conservative.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_generate_bfi.c`
- **Purpose:** Recognizes boolean-mask blend patterns and replaces with `bfi`/`bitfield_select`.
- **Important symbols/config:** `parse_iand`, `nir_opt_generate_bfi_instr`; accepted roots `ior/ixor/iadd`; mask complement check and odd-mask rule for `bfi`.
- **Dependencies:** Scalar pattern chasing APIs, shader option gates (`has_bfi`, `has_bitfield_select`), builder replacement.
- **Integration role:** Late peephole for bit-manip idioms not easily covered by generic algebraic matching.
- **Risks/study notes:** Includes explicit guard against infinite lowering/raising loops with two-constant `iand` patterns; vector handling is conservative for source swapping.

