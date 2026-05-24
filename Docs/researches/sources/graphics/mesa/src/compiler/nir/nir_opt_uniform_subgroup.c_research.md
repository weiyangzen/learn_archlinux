# Research: sources/graphics/mesa/src/compiler/nir/nir_opt_uniform_subgroup.c

Source group: `group-020872-c66288277063`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/nir/nir_opt_shrink_vectors.c`
- **Purpose:** Shrinks SSA vector defs to only needed channels, including trailing-channel trim for many load intrinsics and channel dedup/remap for ALU/`load_const`/`vec`-like producers.
- **Important symbols/config:**
  - `nir_opt_shrink_vectors(shader, shrink_start)` is the pass entry.
  - `shrink_start` enables dropping leading channels for eligible intrinsics, with component/offset fixups.
  - Core helpers: `shrink_dest_to_read_mask`, `reswizzle_alu_uses`, `opt_shrink_vectors_alu`, `opt_shrink_vectors_phi`, `shrink_intrinsic_to_non_sparse`.
- **Dependencies:** NIR def-use iteration, divergence-agnostic channel-read masks (`nir_def_components_read`), builder insertion for offset adjustments (`nir_add_io_offset`), intrinsic metadata (`component`, alignment fields).
- **Integration role:** Late-ish cleanup pass for vector IR quality; improves downstream backend codegen pressure and enables follow-up copy-prop/DCE.
- **Risks:** Correctness is sensitive around intrinsic component/byte offsets and sparse image/tex result shape changes; pass intentionally avoids non-ALU users in many paths to reduce unsafe rewrites.
- **Study notes:** Pay attention to phi handling: it inserts `mov` shims instead of directly swizzling phi sources, relying on later cleanup passes.

### `sources/graphics/mesa/src/compiler/nir/nir_opt_sink.c`
- **Purpose:** Sinks movable instructions to a preferred use-side block (LCA of uses), balancing register pressure and loop execution costs.
- **Important symbols/config:**
  - `nir_opt_sink(shader, options)` and `nir_can_move_instr`.
  - Option-gated mobility in `can_sink_instr` (`nir_move_*` flags, convergent/divergent filters).
  - Loop-aware placement: `get_preferred_block` + `adjust_block_for_loops`.
- **Dependencies:** Requires dominance/LCA/block-index metadata; optionally divergence metadata for `nir_move_only_{convergent,divergent}`.
- **Integration role:** Scheduling pass to reduce live ranges before register allocation/backend lowering; often paired with CSE/copy-prop style passes.
- **Risks:** Moving across loop boundaries or control-flow regions can trade register pressure vs recomputation; guarded by reorderability checks and loop logic, but option selection is performance-critical.
- **Study notes:** The ALU heuristic for “constant-like + one real varying input” is a key profitability rule worth tracing with real shaders.

### `sources/graphics/mesa/src/compiler/nir/nir_opt_undef.c`
- **Purpose:** Simplifies/propagates `ssa_undef` usage: remove useless select/store channels, collapse all-undef vec/pack forms, and replace some undefs with constants (0/NaN) to unlock algebraic folding.
- **Important symbols/config:**
  - Entry: `nir_opt_undef(shader)`.
  - Two-pass flow: `opt_undef_uses` then `replace_ssa_undef`.
  - Safety policy in `undef_options.disallow_undef_to_nan`, driven by shader BLAKE3 denylist and `use_legacy_math_rules`.
- **Dependencies:** NIR builder + ALU/intrinsic inspection, shader info hash (`source_blake3`), algebraic/dead-CF follow-up expectations.
- **Integration role:** Canonicalization and dead-work exposure pass; improves DCE/algebraic opportunities and trims store writemasks.
- **Risks:** Undef→NaN can change rendering for specific shaders; explicit denylist indicates known real-world regressions.
- **Study notes:** `visit_undef_use` encodes nuanced policy: non-ALU uses tend to preserve undef, ALU uses may prefer constant replacement for better simplification.

### `sources/graphics/mesa/src/compiler/nir/nir_opt_uniform_atomics.c`
- **Purpose:** Rewrites atomics with uniform addresses into subgroup-aggregated forms so one elected lane performs the atomic, reducing contention.
- **Important symbols/config:**
  - Entry: `nir_opt_uniform_atomics(shader, fs_atomics_predicated)`.
  - Detection/eligibility: `parse_atomic`, uniform offset checks, divergence checks, `is_atomic_already_optimized`.
  - Rewrite core: `optimize_atomic` and `optimize_and_rewrite_atomic` (reduce/scan + elect + broadcast/scan reconstruction).
- **Dependencies:** Divergence metadata, subgroup ops (`elect`, scans/reductions, first-invocation reads), stage/workgroup info, atomic-op→ALU mapping.
- **Integration role:** Performance pass for heavy atomic workloads; especially useful in subgroup-capable hardware paths.
- **Risks:** Semantics for return-value atomics are subtle (scan/reduce reconstruction, helper-invocation handling in FS); wrong divergence handling would miscompile.
- **Study notes:** The pass skips 1x1x1 workgroups and already-predicated atomics; those guards are central for avoiding pointless or unsafe rewrites.

### `sources/graphics/mesa/src/compiler/nir/nir_opt_uniform_subgroup.c`
- **Purpose:** Folds subgroup intrinsics when inputs are uniform (or reducible to uniform cases), replacing expensive subgroup ops with simpler scalar/uniform expressions.
- **Important symbols/config:**
  - Entry: `nir_opt_uniform_subgroup(shader, options)`.
  - Pattern extraction: `parse_select_of_con_values` (handles `bcsel`, bool-convert, canonicalized neg patterns).
  - Count/reduce helpers: `get_ballot`, `count_active_invocations`, `conditional_add_xor_reduce`; backend option hook `lower_ballot_bit_count_to_mbcnt_amd`.
- **Dependencies:** Divergence analysis, subgroup lowering options (`nir_lower_subgroups_options`), vote/ballot/mask intrinsics.
- **Integration role:** Reduces subgroup instruction cost and can improve uniform ALU utilization; likely runs after divergence analysis and before final subgroup lowering/codegen.
- **Risks:** Correctness around FP controls (`preserve_nan/inf` for `vote_feq`) and inclusive/exclusive count semantics; cluster-size restrictions are explicitly respected.
- **Study notes:** Divergence is explicitly preserved on replacements (`replacement->divergent = intrin->def.divergent`) to avoid breaking downstream subgroup reasoning.

### `sources/graphics/mesa/src/compiler/nir/nir_opt_uub.c`
- **Purpose:** Uses unsigned upper-bound analysis (`nir_unsigned_upper_bound`) to simplify scalar <=32-bit ALU ops (`iand`, comparisons, min/max, `imul` specialization).
- **Important symbols/config:**
  - Entry: `nir_opt_uub(shader, options)`.
  - State: `opt_uub_state` with range hash table cache.
  - Feature gate: `options->opt_imul`; compiler caps (`has_umul_16x16`, `has_umul24`, `has_imul24`, relaxed variants).
- **Dependencies:** Range analysis API, NIR scalar chasing helpers, shader compiler option capabilities.
- **Integration role:** Arithmetic-strength reduction and constant-result folding pass that can expose backend-specific fast multiply ops.
- **Risks:** Bounds reasoning is 32-bit and scalar-only here; signed-vs-unsigned conversions are carefully guarded but are a key miscompile risk area if extended.
- **Study notes:** The pass early-folds defs with UUB=0 to literal zero and avoids constant-only expressions (left for constant folding), keeping responsibilities separated.

